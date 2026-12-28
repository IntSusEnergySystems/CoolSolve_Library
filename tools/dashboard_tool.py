#!/usr/bin/env python3
"""
dashboard_tool.py -- check, screenshot and slider-test the HTML dashboards of the library.

    python3 tools/dashboard_tool.py check  CSL-0043        # static check, size, rules (no solve)
    python3 tools/dashboard_tool.py shot   CSL-0043        # screenshot(s) in work/dashboards/
    python3 tools/dashboard_tool.py sweep  CSL-0043        # solve at both ends of each slider, and each preset
    python3 tools/dashboard_tool.py all    CSL-0043        # the three of them
    python3 tools/dashboard_tool.py info   CSL-0043        # inputs, arrays and fluids of a model, to start a page
    python3 tools/dashboard_tool.py diagram CSL-0043 "ph Water 1-2-3-4-1"   # write diagrams.json, see docs/dashboards.md
    python3 tools/dashboard_tool.py sync [CSL-0043]         # refresh the copies of the helpers in the pages (all, or one)
    python3 tools/dashboard_tool.py minify                 # after a change of a helper (csl-*.js), before sync
    python3 tools/dashboard_tool.py list [--missing]       # models with / without a dashboard

A model is given by its ID, its name or its folder; `check` without argument takes every dashboard.
Options: --coolsolve PATH (or $COOLSOLVE), --set "T_ev=5; P=2e5" (shot: solve with these SI inputs first),
--at 0.5 (shot: position of the player, 0 to 1), --dark, --width 1280.

Nothing is written in the model folders, except by `sync`. The method is in docs/dashboards.md.
"""

import argparse
import hashlib
import html.parser
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "work" / "dashboards"
HELPERS = ROOT / "templates" / "dashboard"     # csl-<name>.js, edited by hand; csl-<name>.min.js is what the pages carry, written by `minify`
SNIPPET_RE = re.compile(r'(<script data-csl="(\w+)">\n).*?(</script>)', re.S)
MAX_BYTES = 30_000          # one page, the copy of csl-draw.js included
TOTAL_BYTES = 4_000_000     # all the pages and their diagrams.json: they are embedded in CoolSolve
FACTOR = {"bar": 1e5, "kPa": 1e3, "MPa": 1e6, "kW": 1e3, "MW": 1e6, "kJ": 1e3, "MJ": 1e6, "kWh": 3.6e6, "kJ/kg": 1e3,
          "kJ/kg-K": 1e3, "g": 1e-3, "mg": 1e-6, "g/s": 1e-3, "kg/h": 1 / 3600, "mm": 1e-3, "cm": 1e-2, "L": 1e-3,
          "cm3": 1e-6, "L/s": 1e-3, "m^3/h": 1 / 3600, "min": 60, "h": 3600, "d": 86400, "%": 1e-2}


def models():
    return json.loads((ROOT / "library.json").read_text(encoding="utf-8"))["models"]


def find(key):
    k = key.rstrip("/")
    for m in models():
        if k in (m["id"], m["name"], m["path"]) or Path(k).resolve() == ROOT / m["path"]:
            return m
    sys.exit("unknown model: " + key)


def page_of(m):
    return ROOT / m["path"] / "dashboards" / "main.html"


class Tags(html.parser.HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.tags = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, {k: v if v is not None else "" for k, v in attrs}))


def run(cs, args, cwd=None, timeout=300):
    try:
        r = subprocess.run([cs, *map(str, args)], cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        return -1, "timeout after %d s" % timeout


def export(cs, folder, main, out, from_sol=True):
    args = ["--dashboard-export", "dashboards/main.html", main] + (["--from-sol"] if from_sol else []) + ["-o", out]
    return run(cs, args, cwd=folder)


def data_of(cs, folder, main):
    """Data document of a model (inputs, values and units), read from its .sol through an empty page."""
    with tempfile.TemporaryDirectory() as t:
        page, out = Path(t) / "p.html", Path(t) / "o.html"
        page.write_text('<!doctype html><html><head><meta name="coolsolve-dashboard" content="1"><title>x</title></head>'
                        '<body><cs-dashboard></cs-dashboard><script src="coolsolve-dashboard.js"></script></body></html>')
        rc, log = run(cs, ["--dashboard-export", page, main, "--from-sol", "-o", out], cwd=folder)
        if rc:
            sys.exit("cannot read the results of %s: %s" % (main, log[-500:]))
        text = out.read_text(encoding="utf-8")
    dec, at = json.JSONDecoder(), text.find('"coolsolve-dashboard-data/1"')
    while at > 0:
        at = text.rfind("{", 0, at)
        try:
            doc, _ = dec.raw_decode(text[at:])
            if "variables" in doc:
                return doc
        except ValueError:
            pass
    sys.exit("no data document in the export of " + main)


def active(bare, values):
    """Blank the lines of the $IF branches that the solver skips, so that an input is changed where it counts."""
    texts = {m[1].lower(): m[2] for m in re.finditer(r"(?m)^[ \t]*(\w+\$)[ \t]*=[ \t]*'([^']*)'", bare)}
    texts.update({k.lower(): v for k, v in values.items() if isinstance(v, str)})

    def holds(cond):        # name$='text' with OR; a parametric table is never running here
        return any(m[2].strip() == texts.get(m[1].lower(), "").strip() for m in re.finditer(r"(\w+\$)\s*=\s*'([^']*)'", cond))
    out, stack = [], []
    for ln in bare.splitlines(True):
        m = re.match(r"\s*\$(ifnot|if|else|endif)\b(.*)", ln, re.I | re.S)
        word = m[1].lower() if m else ""
        if word in ("if", "ifnot"):
            stack.append(holds(m[2]) == (word == "if"))
        elif word == "else" and stack:
            stack[-1] = not stack[-1]
        elif word == "endif" and stack:
            stack.pop()
        out.append(ln if all(stack) and not m else re.sub(r"[^\n]", " ", ln))
    return "".join(out)


def set_inputs(code, values):
    """Rewrite `name = constant` in the code, outside comments. Returns the code and the names not found."""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group())
    bare = re.sub(r"\{.*?\}|\"[^\"]*\"", blank, code, flags=re.S)
    keep = active(bare, values)
    bare = keep if len(keep) == len(code) else bare
    missing = []
    for name, value in values.items():
        num = r"'[^']*'" if isinstance(value, str) else r"[-+]?[\d.]+(?:[eE][-+]?\d+)?(?:[ \t]*[-+*/^][ \t]*[-+]?[\d.]+(?:[eE][-+]?\d+)?)*"
        hits = list(re.finditer(r"(?im)(?:^|;)[ \t]*%s[ \t]*=[ \t]*(%s)(?=[ \t\r]*(?:\[|;|$))" % (re.escape(name), num), bare))
        if not hits:
            missing.append(name)
            continue
        a, b = hits[-1].span(1)
        new = "'%s'" % value if isinstance(value, str) else repr(value)
        code, bare = code[:a] + new + code[b:], bare[:a] + new + bare[b:]
    return code, missing


def parse_set(text):
    out = {}
    for part in filter(None, (p.strip() for p in text.split(";"))):
        k, v = (x.strip() for x in part.split("=", 1))
        try:
            out[k] = float(v)
        except ValueError:
            out[k] = v.strip("'\"")
    return out


def solve_with(cs, m, values, folder):
    """Copy the model to `folder`, set the inputs (SI), solve. Returns (ok, message)."""
    src = ROOT / m["path"]
    shutil.copytree(src, folder, dirs_exist_ok=True)
    f = folder / m["main_file"]
    code, missing = set_inputs(f.read_text(encoding="utf-8"), values)
    if missing:
        return False, "not found as `name = constant`: " + ", ".join(missing)
    f.write_text(code, encoding="utf-8")
    sol = f.with_suffix(".sol")
    sol.unlink(missing_ok=True)
    rc, log = run(cs, [m["main_file"], "-o", "result.json"], cwd=folder)
    if rc or not sol.exists():
        return False, " ".join((log.strip().splitlines() or ["no message"])[-1].split())[:160]
    return True, ""


# ------------------------------------------------------------------ commands

def cmd_check(cs, m, a):
    page, bad = page_of(m), []
    text = page.read_text(encoding="utf-8")
    rc, log = run(cs, ["--dashboard-check", "dashboards/main.html", m["main_file"], "--format", "json"], cwd=ROOT / m["path"])
    try:
        rep = json.loads(log[log.index("{"):log.rindex("}") + 1])
        bad += ["%s: %s" % (i.get("severity"), i.get("message")) for i in rep.get("issues", []) if i.get("severity") != "info"]
    except ValueError:
        bad.append("checker: " + log.strip()[-300:])
    if len(page.read_bytes()) > MAX_BYTES:
        bad.append("size: %d bytes, the limit is %d" % (len(page.read_bytes()), MAX_BYTES))
    if re.search(r"data:image|<img|https?://(?!www\.w3\.org)", text):
        bad.append("no image and no external address in a page: draw with SVG")
    others = [p.name for p in page.parent.iterdir() if p.name != "main.html"]
    if others:
        bad.append("only main.html in dashboards/: " + ", ".join(others))
    tags = Tags(text).tags
    names = [t for t, _ in tags]
    if "cs-status" not in names:
        bad.append("no <cs-status>")
    if "cs-input" in names and not any(t == "cs-button" and d.get("action") == "solve" for t, d in tags):
        bad.append("sliders without a solve button")
    if synced(text) != text:
        bad.append("old copy of a helper (csl-draw, csl-cards): run sync")
    if re.search(r"\bCSL\.", SNIPPET_RE.sub("", text)) and 'data-csl="draw"' not in text:
        bad.append('CSL is used but <script data-csl="draw"> is missing')
    print("%s check: %s (%d bytes)" % (m["id"], "OK" if not bad else "", len(text.encode())))
    for b in bad:
        print("   -", b)
    return not bad


def cmd_shot(cs, m, a):
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        folder = Path(t) / "m"
        if a.set:
            ok, msg = solve_with(cs, m, parse_set(a.set), folder)
            if not ok:
                print("%s shot: the solve failed: %s" % (m["id"], msg))
                return False
        else:
            shutil.copytree(ROOT / m["path"], folder)
        out = Path(t) / "page.html"
        rc, log = export(cs, folder, m["main_file"], out)
        if rc:
            print("%s shot: export failed: %s" % (m["id"], log[-300:]))
            return False
        png = OUT / ("%s%s%s.png" % (m["id"], "_dark" if a.dark else "", "_set" if a.set else ""))
        msgs = []
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": a.width, "height": 900}, color_scheme="dark" if a.dark else "light")
            pg.on("console", lambda c: msgs.append(c.text) if c.type in ("error", "warning") else None)
            pg.on("pageerror", lambda e: msgs.append(str(e)))
            pg.goto(out.as_uri())
            pg.wait_for_timeout(500)
            if a.at is not None:
                pg.evaluate("(k)=>{const p=CoolSolve.player;p.pause();p.seek(p.t0+k*(p.t1-p.t0))}", a.at)
            pg.wait_for_timeout(400)
            pb = pg.query_selector(".cs-problems")
            if pb and pb.is_visible():
                msgs.append("problems reported by the page: " + " ".join((pb.text_content() or "").split())[:600])
            # Words cut by their card, and labels that run over each other in a drawing
            msgs += pg.evaluate("""()=>{const r=[];
              for(const c of document.querySelectorAll('.cs-card,.card')) if(c.scrollWidth>c.clientWidth+2) r.push('content wider than its card: '+(c.querySelector('h2')?.textContent||''));
              for(const s of document.querySelectorAll('svg:not(.cs-diagram):not(.cs-diagram svg)')){ if(s.closest('.cs-diagram,cs-schematic,cs-plot')) continue;
                const v=s.getBoundingClientRect(); const T=[...s.querySelectorAll('text')].filter(t=>t.textContent.trim()&&getComputedStyle(t).visibility!='hidden').map(t=>[t.textContent.trim(),t.getBoundingClientRect()]);
                for(const [n,b] of T) if(b.left<v.left-2||b.right>v.right+2||b.top<v.top-2||b.bottom>v.bottom+2) r.push('text outside its drawing: '+n);
                for(let i=0;i<T.length;i++) for(let j=0;j<i;j++){const a=T[i][1],b=T[j][1];const w=Math.min(a.right,b.right)-Math.max(a.left,b.left),h=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top); if(w>4&&h>5) r.push('texts overlap: "'+T[i][0]+'" and "'+T[j][0]+'"');}}
              for(const e of document.querySelectorAll('cs-value .cs-num,.cs-table td')) if(/NaN|Infinity|^\\s*[–—]\\s*$/.test(e.textContent)) r.push('no value: '+(e.closest('cs-value')?.getAttribute('name')||'table cell'));
              if(typeof C!='undefined'&&Array.isArray(C)&&typeof cards=='function') for(const c of C) if(c.f){const v=CoolSolve.value(c.v),w=c.f(c.at?c.at():CSL.x);
                if(!(Math.abs(w-v)<=1e-4*Math.abs(v))) r.push('the curve '+c.name+' gives '+w+', the model '+v);}
              return [...new Set(r)].slice(0,25)}""")
            pg.screenshot(path=str(png), full_page=True)
            b.close()
    print("%s shot: %s" % (m["id"], png.relative_to(ROOT)))
    for x in dict.fromkeys(msgs):
        print("   -", x)
    return not msgs


def cmd_sweep(cs, m, a):
    tags = Tags(page_of(m).read_text(encoding="utf-8")).tags
    ref = data_of(cs, ROOT / m["path"], m["main_file"])["variables"]
    low = {k.lower(): (k, v) for k, v in ref.items()}
    cases, bad = [], 0
    for t, d in tags:
        if t == "cs-input" and d.get("name", "").lower() in low:
            name, v = low[d["name"].lower()]
            if d.get("options"):
                raw = [x.strip() for x in d["options"].split(",")]
            else:
                raw = [d.get("min"), d.get("max")]
            u = d.get("unit", "")
            k = FACTOR.get(u, 1) if u and u != v.get("units", "") else 1
            for x in filter(None, raw):
                num = not isinstance(v["value"], str)
                cases.append(({name: float(x) * k if num else x}, "%s = %s %s" % (name, x, u)))
        elif t == "cs-input":
            print("   - not a variable of the model:", d.get("name"))
            bad += 1
        if "data-cs-set" in d:
            cases.append((parse_set(d["data-cs-set"]), "preset " + d["data-cs-set"]))
    kp = [d["name"] for t, d in tags if t == "cs-value" and d.get("name")]
    kp = [low[n.lower()][0] for n in dict.fromkeys(kp) if n.lower() in low and not isinstance(low[n.lower()][1]["value"], str)][:6]
    print("%s sweep: %d cases; reference %s" % (m["id"], len(cases), "  ".join("%s=%.4g" % (n, ref[n]["value"]) for n in kp)))

    def one(case):
        values, label = case
        with tempfile.TemporaryDirectory() as t:
            folder = Path(t) / "m"
            ok, msg = solve_with(cs, m, values, folder)
            if ok:
                now = data_of(cs, folder, m["main_file"])["variables"]
                moved = any(k in now and isinstance(v["value"], (int, float)) and isinstance(now[k]["value"], (int, float)) and k not in values
                            and abs(now[k]["value"] - v["value"]) > 1e-9 * abs(v["value"]) for k, v in ref.items())
                nan = [k for k, v in now.items() if isinstance(v["value"], float) and v["value"] != v["value"]]
                msg = "  ".join("%s=%.4g" % (n, now[n]["value"]) for n in kp if n in now)
                msg += "" if moved else "  (same result as the reference)"
                msg += "  NaN: " + ", ".join(nan[:5]) if nan else ""
        return ok, label, msg

    # independent cases, each in its own folder: solved a few at a time, printed in order
    with ThreadPoolExecutor(max_workers=min(6, os.cpu_count() or 1)) as pool:
        for ok, label, msg in pool.map(one, cases):
            bad += not ok
            print("   %s %-34s %s" % ("ok  " if ok else "FAIL", label, msg), flush=True)
    return not bad


def cmd_info(cs, m, a):
    doc = data_of(cs, ROOT / m["path"], m["main_file"])
    arrays, inputs = {}, []
    for k, v in doc["variables"].items():
        g = re.match(r"([^\[]+)\[(\d+)(?:,(\d+))?\]$", k)
        if g:
            arrays.setdefault(g.group(1), []).append(int(g.group(2)))
        if v.get("input"):
            inputs.append("%s = %s %s%s" % (k, v["value"], v.get("units", ""), " options: " + ", ".join(v["options"]) if v.get("options") else ""))
    print(m["id"], m["title"], "\n", m["path"], "\nInputs:", *("  " + i for i in inputs), sep="\n")
    print("Arrays:", ", ".join("%s[%d..%d]" % (k, min(i), max(i)) for k, i in arrays.items()))
    if doc.get("integral"):
        c = doc["integral"]["columns"]
        print("Integral table: over %s, %d rows: %s" % (doc["integral"]["var"], len(next(iter(c.values()))), ", ".join(c)))
    print("Fluids:", ", ".join(m.get("fluids") or []))
    return True


AXES = {"ph": "ph", "ts": "Ts", "hs": "hs", "ps": "ps", "pt": "pT", "prho": "prho", "trho": "Trho", "wt": "WT", "thxw": "ThxW"}
ISOLINES = {"ph": [("T", 8), ("s", 6), ("Q", 5)], "Ts": [("p", 8), ("Q", 5)], "hs": [("p", 8), ("T", 6), ("Q", 5)], "Trho": [("p", 8), ("Q", 5)], "prho": [("T", 8), ("Q", 5)],
            "WT": [("RH", 10), ("h", 8)], "ThxW": [("RH", 10), ("h", 8)]}
LETTER = {"p": "p", "h": "h", "T": "T", "s": "s", "W": "w", "rho": "rho"}


def diagram_def(text, ref):
    """One definition of diagrams.json from `kind fluid [loop ...] [key=value ...]` (docs/dashboards.md)."""
    words = text.split()
    opt = dict(w.split("=", 1) for w in words if "=" in w)
    pos = [w for w in words if "=" not in w]
    if len(pos) < 2 or pos[0].lower() not in AXES:
        sys.exit("diagram: expected `kind fluid loops...` with kind in " + ", ".join(AXES))
    kind = AXES[pos[0].lower()]
    keys = {"ThxW": ("T", "W")}.get(kind, ("W", "T") if kind == "WT" else (kind[0], "rho") if kind.endswith("rho") else tuple(kind))
    low = {k.lower(): k for k in ref}
    states, loops = {}, []
    for lp in pos[2:]:
        ids = lp.split("-")
        loops.append([list(dict.fromkeys(ids)).index(i) + 1 if not i.isdigit() else int(i) for i in ids])
        for n, i in enumerate(ids):
            var = {}
            for key in keys:
                base = opt.get(key.lower() if key != "T" else "T", LETTER[key])
                for cand in ("%s[%s]" % (base, i), "%s_%s" % (base, i), "%s%s" % (base, i)):
                    if cand.lower() in low:
                        var[key] = low[cand.lower()]
                        break
                else:
                    sys.exit("diagram: no variable for %s of state %s (tried %s[%s], %s_%s); say e.g. %s=T_r" % (key, i, base, i, base, i, key))
            number = int(i) if i.isdigit() else loops[-1][n]
            states[number] = {"number": number, "vars": var} if i.isdigit() else {"number": number, "label": i, "vars": var}
    spec = {"diagram": kind, "units": "engineering"}
    d = {"name": opt.get("name", pos[0].lower()), "fluid": pos[1], "spec": spec}
    if kind in ("WT", "ThxW"):
        b = {}
        if "tlim" in opt:
            b["T"] = [float(x) + 273.15 for x in opt["tlim"].split(",")]
        if "wlim" in opt:
            b["W"] = [float(x) for x in opt["wlim"].split(",")]
        if b:
            spec["limits"] = {"bounds": {"T": b.get("T", [263.15, 323.15]), "W": b.get("W", [0, 0.03])}}
        if "pressure" in opt:
            d["p_Pa"] = float(opt["pressure"])
        spec["isolines"] = [{"key": k, "num": n, "labels": True, "rounding": True} for k, n in ISOLINES[kind]]
    else:
        spec["limits"] = opt.get("limits", "ACHP")
        if "tlim" in opt and "plim" in opt:      # °C and bar
            t, q = ([float(x) for x in opt[k].split(",")] for k in ("tlim", "plim"))
            spec["limits"] = {"T_min": t[0] + 273.15, "T_max": t[1] + 273.15, "p_min": q[0] * 1e5, "p_max": q[1] * 1e5}
        spec["isolines"] = [{"key": k, "num": n, "labels": True, "rounding": True} for k, n in ISOLINES.get(kind, [("Q", 5)])]
    spec["settings"] = {"labels": {"mode": "rails", "symbols": "unicode"}}
    if "xlim" in opt and "ylim" in opt:          # SI units of the two axes
        spec["view_SI"] = [[float(x) for x in opt[k].split(",")] for k in ("xlim", "ylim")]
    if "x" in opt:
        d["fractions"], d["basis"] = [float(opt["x"])], "mass"
    d["cycles"] = [{"name": "Process" if kind in ("WT", "ThxW") else "Cycle", "numbers": True, "states": list(states.values()), "loops": loops, "closed": False}] if states else []
    if opt.get("paths") and states:
        d["cycles"][0]["paths"] = opt["paths"]
    return d


def cmd_diagram(cs, m, a):
    ref = data_of(cs, ROOT / m["path"], m["main_file"])["variables"]
    defs = [diagram_def(t, ref) for t in a.specs]
    f = ROOT / m["path"] / "diagrams.json"
    f.write_text('{"format": "coolsolve-diagrams", "version": 1, "diagrams": [\n%s\n]}\n' % ",\n".join(json.dumps(d, ensure_ascii=False) for d in defs), encoding="utf-8")
    OUT.mkdir(parents=True, exist_ok=True)
    ok = True
    with tempfile.TemporaryDirectory() as t:
        shutil.copytree(ROOT / m["path"], Path(t) / "m")
        for d in defs:
            svg = OUT / ("%s_%s.svg" % (m["id"], d["name"]))
            rc, log = run(cs, ["--diagram", "diagrams.json", "--diagram-name", d["name"], "-o", svg, m["main_file"]], cwd=Path(t) / "m")
            print("%s diagram %s: %s %s" % (m["id"], d["name"], "OK" if not rc else "FAILED", log.strip()[-400:]))
            ok = ok and not rc
    return ok


def stamp(name):
    return "/* csl-%s %s: minified copy of templates/dashboard/csl-%s.js, see docs/dashboards.md */\n" % (
        name, hashlib.sha1((HELPERS / ("csl-%s.js" % name)).read_bytes()).hexdigest()[:10], name)


def snippet(name):
    p = HELPERS / ("csl-%s.min.js" % name)
    if not p.exists():
        sys.exit('no helper called "%s" in templates/dashboard' % name)
    return p.read_text(encoding="utf-8")


def synced(text):
    return SNIPPET_RE.sub(lambda g: g.group(1) + snippet(g.group(2)) + g.group(3), text)


def cmd_minify(a):
    """csl-<name>.min.js from csl-<name>.js, with the esbuild of the CoolSolve GUI."""
    esbuild = Path(a.coolsolve).resolve().parent.parent / "gui" / "node_modules" / ".bin" / "esbuild"
    for src in sorted(p for p in HELPERS.glob("csl-*.js") if not p.name.endswith(".min.js")):
        # No shorter names: CoolSolve would take (P,H) in the code for a thermodynamic diagram
        out = subprocess.run([str(esbuild), "--minify-whitespace", "--minify-syntax", "--charset=utf8", "--legal-comments=none"],
                             input=src.read_text(encoding="utf-8"), capture_output=True, text=True, check=True).stdout
        new = src.with_name(src.name[:-3] + ".min.js")
        new.write_text(stamp(src.stem[4:]) + out, encoding="utf-8")
        print("written", new.relative_to(ROOT), new.stat().st_size, "bytes; now run sync")


def cmd_sync(a):
    for src in HELPERS.glob("csl-*.min.js"):
        name = src.name[4:-7]
        if not snippet(name).startswith(stamp(name)):
            sys.exit("%s is older than its source: run minify first" % src.name)
    for p in [page_of(find(k)) for k in a.models] or sorted(ROOT.glob("models/**/dashboards/main.html")):
        text = p.read_text(encoding="utf-8")
        out = synced(text)
        if out != text:
            p.write_text(out, encoding="utf-8")
            print("updated", p.relative_to(ROOT))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["check", "shot", "sweep", "all", "info", "diagram", "sync", "minify", "list"])
    ap.add_argument("models", nargs="*")
    ap.add_argument("--coolsolve", default=os.environ.get("COOLSOLVE", str(ROOT.parent / "CoolSolve" / "build" / "coolsolve")))
    ap.add_argument("--set")
    ap.add_argument("--at", type=float)
    ap.add_argument("--dark", action="store_true")
    ap.add_argument("--missing", action="store_true")
    ap.add_argument("--width", type=int, default=1280)
    a = ap.parse_args()
    a.specs = a.models[1:] if a.command == "diagram" else []
    a.models = a.models[:1] if a.command == "diagram" else a.models
    if a.command in ("sync", "minify"):
        return globals()["cmd_" + a.command](a)
    if a.command == "list":
        for m in models():
            if m["status"] in ("verified", "modified") and page_of(m).exists() != a.missing:
                print(m["id"], m["kind"], m["level"], m["path"])
        return
    cs = str(Path(a.coolsolve).resolve())
    todo = [find(k) for k in a.models] or [m for m in models() if page_of(m).exists()]
    ok = True
    for m in todo:
        if a.command not in ("info", "diagram") and not page_of(m).exists():
            print(m["id"], "has no dashboards/main.html")
            ok = False
            continue
        for c in (cmd_check, cmd_shot, cmd_sweep) if a.command == "all" else (globals()["cmd_" + a.command],):
            ok = c(cs, m, a) and ok
    if a.command == "check" and not a.models:
        size = sum(p.stat().st_size for p in ROOT.glob("models/**/dashboards/*")) + sum(p.stat().st_size for p in ROOT.glob("models/**/diagrams.json"))
        print("%d dashboards, %d kB of %d kB" % (len(todo), size // 1000, TOTAL_BYTES // 1000))
        ok = ok and size <= TOTAL_BYTES
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
