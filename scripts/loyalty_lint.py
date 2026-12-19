#!/usr/bin/env python3
"""Loyalty lint: keep the Mind-Mate's promise that nothing about the host leaves their folder.

Rules, checked on every pull request:
1. No Python file in the skill may import a module that can open network connections or
   start other programs, with ONE exception: scripts/channel.py, the update channel.
2. channel.py may use only urllib (request, error, parse), must build every request with
   method="GET", may never pass a request body (data), and is imported by no other file.
3. The Control Dashboard (assets/dashboard.html) must declare a Content-Security-Policy of
   default-src 'none' without any connect-src, and must not contain code that talks to the
   network (fetch, XMLHttpRequest, WebSocket, sendBeacon, EventSource, external scripts).
"""
import ast
import re
import sys
from pathlib import Path

FORBIDDEN = {
    "socket", "ssl", "http", "urllib", "urllib2", "urllib3", "requests", "httpx", "aiohttp",
    "ftplib", "smtplib", "poplib", "imaplib", "nntplib", "telnetlib", "xmlrpc", "socketserver",
    "asyncio", "websocket", "websockets", "subprocess", "multiprocessing", "webbrowser",
    "ctypes", "paramiko", "pycurl", "grpc",
}
FORBIDDEN_CALLS = {("os", "system"), ("os", "popen"), ("os", "execv"), ("os", "execve"),
                   ("os", "spawnv"), ("os", "startfile")}
GATEWAY = "channel.py"
GATEWAY_MODULES = {"urllib", "urllib.request", "urllib.error", "urllib.parse"}
DASHBOARD_FORBIDDEN = [r"\bfetch\s*\(", r"XMLHttpRequest", r"\bWebSocket\b", r"sendBeacon", r"EventSource",
                       r"<script[^>]+\bsrc\s*=", r"<link[^>]+href\s*=\s*[\"']https?:", r"@import", r"url\(\s*[\"']?https?:",
                       r"\bimport\s*\("]


def _name(func):
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        return func.attr
    return None


def check_file(path, gateway=False):
    tree = ast.parse(Path(path).read_text(encoding="utf-8"), filename=str(path))
    problems = []
    for node in ast.walk(tree):
        names = []
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom) and node.module:
            names = [node.module]
        for n in names:
            if gateway and n in GATEWAY_MODULES:
                continue
            if n.split(".")[0] in FORBIDDEN:
                problems.append(f"{path}:{node.lineno} imports {n}")
            if not gateway and n.split(".")[-1] == "channel":
                problems.append(f"{path}:{node.lineno} imports the update channel (only channel.py may use the network)")
        if isinstance(node, ast.Call):
            fname = _name(node.func)
            if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) \
                    and (node.func.value.id, node.func.attr) in FORBIDDEN_CALLS:
                problems.append(f"{path}:{node.lineno} calls {node.func.value.id}.{node.func.attr}")
            if fname in ("__import__", "eval", "exec"):
                problems.append(f"{path}:{node.lineno} calls {fname}()")
            if gateway:
                kws = {k.arg: k.value for k in node.keywords}
                if fname == "Request":
                    method = kws.get("method")
                    if not (isinstance(method, ast.Constant) and method.value == "GET"):
                        problems.append(f"{path}:{node.lineno} builds a request without method=\"GET\"")
                    if "data" in kws or len(node.args) > 1:
                        problems.append(f"{path}:{node.lineno} builds a request with a body")
                if fname in ("urlopen", "urlretrieve") or (fname == "open" and isinstance(node.func, ast.Attribute)
                                                           and isinstance(node.func.value, ast.Name)
                                                           and node.func.value.id.isupper()):
                    if fname == "urlretrieve":
                        problems.append(f"{path}:{node.lineno} uses urlretrieve")
                    if "data" in kws or len(node.args) > 1:
                        problems.append(f"{path}:{node.lineno} sends a request body")
    return problems


def check_dashboard(path):
    text = Path(path).read_text(encoding="utf-8")
    problems = []
    csp = re.search(r'<meta http-equiv="Content-Security-Policy" content="([^"]+)"', text)
    if not csp or "default-src 'none'" not in csp.group(1):
        problems.append(f"{path}: missing Content-Security-Policy with default-src 'none'")
    elif re.search(r"connect-src(?!\s+'none')", csp.group(1)):
        problems.append(f"{path}: the Content-Security-Policy must not allow connect-src")
    for pattern in DASHBOARD_FORBIDDEN:
        for m in re.finditer(pattern, text):
            line = text.count("\n", 0, m.start()) + 1
            problems.append(f"{path}:{line} contains network-capable code ({m.group(0).strip()})")
    return problems


def run(root="skill"):
    root = Path(root)
    problems, files = [], []
    for f in sorted(root.rglob("*.py")):
        if "evals" in f.parts:
            continue
        files.append(f)
        problems += check_file(f, gateway=(f.name == GATEWAY))
    gateways = [f for f in files if f.name == GATEWAY]
    if len(gateways) > 1:
        problems.append(f"more than one {GATEWAY}: {gateways}")
    for f in sorted(root.rglob("dashboard.html")):
        if "evals" in f.parts:
            continue
        files.append(f)
        problems += check_dashboard(f)
    return files, problems


if __name__ == "__main__":
    files, problems = run(sys.argv[1] if len(sys.argv) > 1 else "skill")
    for p in problems:
        print(f"LOYALTY VIOLATION: {p}")
    print(f"checked {len(files)} file(s): " + ("no unauthorized network code found." if not problems else f"{len(problems)} violation(s)."))
    sys.exit(1 if problems else 0)
