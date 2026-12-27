#!/usr/bin/env python3
"""dashboard_run.py -- the batches of dashboards given to agents, and their progress.

    python3 tools/dashboard_run.py plan              # make the batches from docs/dashboard_backlog.md (once)
    python3 tools/dashboard_run.py status            # what is done, running, waiting
    python3 tools/dashboard_run.py prompt B01        # writes work/dash_reports/B01_prompt.txt for the agent; marks the batch as running
    python3 tools/dashboard_run.py review B01        # check and pictures of the batch: work/dash_reports/B01.png
    python3 tools/dashboard_run.py done B01          # tick the models, keep the notes in docs/dashboard_notes.md, commit

The state is the table of docs/dashboard_run.md, committed after each batch. To resume after an interruption: `status`, then give
the running batches again with `prompt` (the agent finishes what exists), then the waiting ones.
"""
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKLOG, STATE = ROOT / "docs" / "dashboard_backlog.md", ROOT / "docs" / "dashboard_run.md"
NOTES = ROOT / "docs" / "dashboard_notes.md"      # what the agents found, kept for the corrections of the models
REPORTS = ROOT / "work" / "dash_reports"
LINE = re.compile(r"^- \[( |x)\] `(CSL-\d+)` (\S+) · \*\*(\w)\*\*( ★)? · (.*)$")
ROW = re.compile(r"^\| (B\d+) \| (\w+) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|$", re.M)
HEAD = """# Dashboards: progress of the batches

Written by `tools/dashboard_run.py`; the brief of the agents is [dashboard_agent_brief.md](dashboard_agent_brief.md), the list with one hint per model
[dashboard_backlog.md](dashboard_backlog.md). Three Sonnet agents at a time, one batch each; the main session only gives out the batches, looks at the
pictures, sends corrections back and commits. State: `waiting`, `running`, `done`. **To resume**: `python3 tools/dashboard_run.py status`.

| Batch | State | Subject | Models | Date |
|---|---|---|---|---|
"""


def backlog():
    section, out = "", []
    for ln in BACKLOG.read_text(encoding="utf-8").splitlines():
        if ln.startswith("### "):
            section = ln[4:]
        m = LINE.match(ln)
        if m:
            out.append(dict(done=m[1] == "x", id=m[2], name=m[3], type=m[4], hard=bool(m[5]), hint=m[6], section=section))
    return out


def rows():
    return [dict(zip(("batch", "state", "subject", "models", "date"), m)) for m in ROW.findall(STATE.read_text(encoding="utf-8"))]


def save(rs):
    STATE.write_text(HEAD + "".join("| %(batch)s | %(state)s | %(subject)s | %(models)s | %(date)s |\n" % r for r in rs), encoding="utf-8")


def plan():
    if STATE.exists():
        sys.exit("the plan exists: " + str(STATE))
    todo, batches = [m for m in backlog() if not m["done"]], []
    for lib in (False, True):                       # the function libraries come last
        cur, load = [], 0
        for m in (m for m in todo if (m["type"] == "H") == lib):
            w = 2 if m["hard"] else 1.3 if m["type"] == "A" else 1
            if cur and load + w > 8.4:
                batches.append(cur)
                cur, load = [], 0
            cur.append(m)
            load += w
        batches.append(cur)
    save([dict(batch="B%02d" % (i + 1), state="waiting", date="",
               subject="; ".join(dict.fromkeys(m["section"].split(":")[0] for m in b)) + (" (function libraries)" if b[0]["type"] == "H" else ""),
               models=" ".join(m["id"][4:] for m in b)) for i, b in enumerate(batches)])


def ids(r):
    return ["CSL-" + n for n in r["models"].split()]


def main():
    cmd, args = (sys.argv + ["status"])[1], sys.argv[2:]
    if cmd == "plan":
        plan()
    rs = rows()
    by = {r["batch"]: r for r in rs}
    if cmd in ("plan", "status"):
        n = {s: sum(len(ids(r)) for r in rs if r["state"] == s) for s in ("done", "running", "waiting")}
        print(", ".join("%s: %d batches, %d models" % (s, sum(r["state"] == s for r in rs), k) for s, k in n.items()))
        for r in rs:
            if r["state"] == "running":
                print(r["batch"], "running:", " ".join(i + ("+" if list(ROOT.glob("models/**/%s/dashboards/main.html" % folder(i))) else "") for i in ids(r)))
        print("next:", " ".join(r["batch"] for r in rs if r["state"] == "waiting")[:60])
        return
    REPORTS.mkdir(parents=True, exist_ok=True)
    for b in args:
        r = by[b]
        if cmd == "prompt":
            hint = {m["id"]: m for m in backlog()}
            out = ["Repository %s, batch %s. Read docs/dashboard_agent_brief.md and follow it. Notes in work/dash_reports/%s.md.\n\nYour models:\n" % (ROOT, b, b)]
            for i in ids(r):
                m = hint[i]
                out.append("- %s %s — type %s%s — %s" % (i, folder(i, True), m["type"], " (harder: take more care)" if m["hard"] else "", m["hint"]))
            (REPORTS / (b + "_prompt.txt")).write_text("\n".join(out) + "\n", encoding="utf-8")
            print("work/dash_reports/%s_prompt.txt" % b)
            r.update(state="running", date=date.today().isoformat())
        elif cmd == "review":
            tool = [sys.executable, str(ROOT / "tools" / "dashboard_tool.py")]
            for c in ("check", "shot"):
                for ln in subprocess.run(tool + [c] + ids(r), capture_output=True, text=True, cwd=ROOT).stdout.splitlines():
                    if not re.search(r"check: OK|shot: work", ln):
                        print(ln)
            sheet(b, ids(r))
        elif cmd == "done":
            missing = [i for i in ids(r) if not (ROOT / folder(i, True) / "dashboards" / "main.html").exists()]
            if missing:
                sys.exit("no page for " + " ".join(missing))
            text = BACKLOG.read_text(encoding="utf-8")
            for i in ids(r):
                text = text.replace("- [ ] `%s`" % i, "- [x] `%s`" % i)
            BACKLOG.write_text(text, encoding="utf-8")
            notes = REPORTS / (b + ".md")
            if notes.exists() and r["state"] != "done":
                with NOTES.open("a", encoding="utf-8") as f:
                    f.write("\n" + re.sub(r"^#", "##", notes.read_text(encoding="utf-8").strip(), flags=re.M) + "\n")
            r.update(state="done", date=date.today().isoformat())
            save(rs)
            paths = [folder(i, True) for i in ids(r)] + ["docs"]
            subprocess.run(["git", "add", "--"] + paths, cwd=ROOT, check=True)
            subprocess.run(["git", "commit", "-q", "-m", "Dashboards %s: %s (%d models)\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
                            % (b, r["subject"], len(ids(r))), "--"] + paths, cwd=ROOT, check=True)
            print(b, "committed")
    save(rs)


_folders = {}


def folder(i, full=False):
    if not _folders:
        import json
        _folders.update({m["id"]: m["path"] for m in json.loads((ROOT / "library.json").read_text(encoding="utf-8"))["models"]})
    return _folders[i] if full else Path(_folders[i]).name


def sheet(b, names):
    """The pictures of a batch, four per sheet."""
    from PIL import Image, ImageDraw
    for k in range(0, len(names), 4):
        ims = []
        for i in names[k:k + 4]:
            p = ROOT / "work" / "dashboards" / (i + ".png")
            if p.exists():
                im = Image.open(p).convert("RGB")
                im = im.resize((960, im.height * 960 // im.width))
                ImageDraw.Draw(im).text((820, 4), i, fill="red", font_size=22)
                ims.append(im)
        if not ims:
            continue
        cols = [ims[0::2], ims[1::2]]
        out = Image.new("RGB", (1930, max(sum(x.height + 10 for x in c) for c in cols)), "black")
        for c, col in enumerate(cols):
            y = 0
            for im in col:
                out.paste(im, (c * 970, y))
                y += im.height + 10
        p = REPORTS / ("%s_%d.png" % (b, k // 4 + 1))
        out.save(p)
        print(p.relative_to(ROOT))


if __name__ == "__main__":
    main()
