#!/usr/bin/env python3
"""Loyalty lint: the Mind-Mate's code must not be able to reach the network.

Promise 3 of the Loyalty Charter says nothing leaves the host's folder without the
host. The simplest way to keep that promise checkable is a hard rule: no Python file
that ships inside the skill may import a module that can open network connections or
start other programs (which could do it for them). CI runs this on every pull request.
"""
import ast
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


def check_file(path):
    tree = ast.parse(Path(path).read_text(encoding="utf-8"), filename=str(path))
    problems = []
    for node in ast.walk(tree):
        names = []
        if isinstance(node, ast.Import):
            names = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom) and node.module:
            names = [node.module]
        for n in names:
            if n.split(".")[0] in FORBIDDEN:
                problems.append(f"{path}:{node.lineno} imports {n}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            base = node.func.value
            if isinstance(base, ast.Name) and (base.id, node.func.attr) in FORBIDDEN_CALLS:
                problems.append(f"{path}:{node.lineno} calls {base.id}.{node.func.attr}")
            if node.func.attr == "__import__" or (isinstance(node.func, ast.Name) and node.func.id == "__import__"):
                problems.append(f"{path}:{node.lineno} uses dynamic import")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("__import__", "eval", "exec"):
            problems.append(f"{path}:{node.lineno} calls {node.func.id}()")
    return problems


def run(root="skill"):
    problems = []
    files = sorted(Path(root).rglob("*.py"))
    for f in files:
        if "evals" in f.parts:
            continue
        problems += check_file(f)
    return files, problems


if __name__ == "__main__":
    files, problems = run(sys.argv[1] if len(sys.argv) > 1 else "skill")
    for p in problems:
        print(f"LOYALTY VIOLATION: {p}")
    print(f"checked {len(files)} file(s): " + ("no network-capable code found." if not problems else f"{len(problems)} violation(s)."))
    sys.exit(1 if problems else 0)
