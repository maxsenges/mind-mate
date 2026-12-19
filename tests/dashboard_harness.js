// Runs the dashboard's core logic (between CORE START and CORE END in dashboard.html)
// against a real folder on disk. Used by test_dashboard.py; Node 18+.
const fs = require("fs"), path = require("path"), vm = require("vm");
const html = fs.readFileSync(path.join(__dirname, "..", "skill", "mind-mate", "assets", "dashboard.html"), "utf8");
const core = html.split("// ==CORE START==")[1].split("// ==CORE END==")[0];
const sandbox = { module: { exports: {} } };
vm.runInNewContext(core, sandbox);
const MM = sandbox.module.exports;

class NodeAdapter {
  constructor(root) { this.root = root; this.writable = true; }
  async read(p) { try { return fs.readFileSync(path.join(this.root, p), "utf8"); } catch { return null; } }
  async mtime(p) { try { return fs.statSync(path.join(this.root, p)).mtimeMs; } catch { return null; } }
  async write(p, t) { fs.mkdirSync(path.dirname(path.join(this.root, p)), { recursive: true }); fs.writeFileSync(path.join(this.root, p), t); }
  async remove(p) { fs.unlinkSync(path.join(this.root, p)); }
  async list(d) { try { return fs.readdirSync(path.join(this.root, d), { withFileTypes: true }).map((e) => ({ name: e.name, kind: e.isDirectory() ? "directory" : "file" })); } catch { return []; } }
}

(async () => {
  const [root, op] = process.argv.slice(2);
  const store = await new MM.Store(new NodeAdapter(root)).load();
  const out = { sessions: store.sessions.length, ledger: store.ledger.length };
  if (op === "edit") {
    const s = store.sessions.find((d) => d.meta.title === "Arendt first try");
    await store.updateSession(s.path, { title: 'Arendt: "natality", revisited', summary: "Now: with a colon", next_step: "#1 draft, then ask", themes: "Arendt, Politics" });
    await store.addEvent({ theme: "Größe & Café: über Bildung", dimension: "hand", depth: 3, intensity: 4, agency: 5, minutes: 20, mode: "practice", evidence: 'did it "myself"' });
    await store.renameTheme(MM.slugify("Hannah Arendt: natality"), "Arendt: natality");
    await store.addEvidence({ source: "mastery", text: "Explained natality to Lena", theme: "Arendt: natality", attribution: "strategy" });
    out.experiment = await store.createExperiment({ title: "Ask two neighbours for feedback on the agenda", due: "2027-01-10", theme: "Facilitation", question: "Do they join?", action: "Send it" });
    await store.updateExperiment(`experiments/${out.experiment}.md`, { status: "running" });
    await store.saveSettings({ language: "de", update_track: "park", update_check_days: 3, host_name: "Jonas" });
    await store.saveText("compass.md", "# Learning compass\n\n## Current quests\n- Arendt (head)\n");
    out.slugs = [MM.slugify("Größe & Café: über Bildung"), MM.slugify("Ask two neighbours for feedback on the agenda", 40)];
    try { await store.saveSettings({ language: "fr" }); out.badSetting = "accepted"; } catch (e) { out.badSetting = "rejected"; }
    try { await store.addEvent({ theme: "x", dimension: "soul", depth: 1, intensity: 1, agency: 1 }); out.badEvent = "accepted"; } catch (e) { out.badEvent = "rejected"; }
  }
  if (op === "conflict-load") { fs.writeFileSync(path.join(root, "_loaded.json"), JSON.stringify(store.mtimes)); }
  if (op === "delete") {
    const s = store.sessions.find((d) => d.meta.title === "Second session");
    out.deleted = await store.deleteSession(s.path);
    await store.forgetTheme(MM.slugify("Facilitation"));
  }
  if (op === "delete-source") {
    out.sourcesBefore = store.sources.length;
    await store.deleteSource(store.sources[0].path);
    out.sourcesAfter = store.sources.length;
  }
  if (op === "updates-order") {
    const rel = (tag, track) => ({ version: tag.slice(1).split("-")[0], tag, track });
    const feed = { releases: [rel("v0.2.0-seed", "seed"), rel("v0.2.0-seed.3", "seed"), rel("v0.2.0-seed.4", "seed"), rel("v0.2.0", "park"), rel("v0.3.0-seed", "seed")] };
    const st = { skipped: [], remind_after: {} };
    out.order = {
      seed1: MM.availableUpdates(feed, st, {}, { version: "0.2.0", tag: "v0.2.0-seed", track: "seed" }).map((r) => r.tag),
      seed3: MM.availableUpdates(feed, st, {}, { version: "0.2.0", tag: "v0.2.0-seed.3", track: "seed" }).map((r) => r.tag),
      park: MM.availableUpdates(feed, st, {}, { version: "0.2.0", tag: "v0.2.0", track: "park" }).map((r) => r.tag),
    };
  }
  if (op === "conflict") {
    const s = await new MM.Store(new NodeAdapter(root)).load();
    await new Promise((r) => setTimeout(r, 60));
    fs.appendFileSync(path.join(root, "learning/ledger.jsonl"), "");
    const t = new Date(Date.now() + 5000); fs.utimesSync(path.join(root, "learning/ledger.jsonl"), t, t);
    try { await s.addEvent({ theme: "late", dimension: "head", depth: 0, intensity: 1, agency: 3 }); out.conflict = "not detected"; }
    catch (e) { out.conflict = e instanceof MM.ConflictError ? "detected" : "other: " + e.message; }
  }
  console.log(JSON.stringify(out));
})().catch((e) => { console.error(e.stack); process.exit(1); });
