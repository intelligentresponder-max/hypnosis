#!/usr/bin/env python3
"""Erzeugt docs/sitemap.md und docs/sitemap.json aus index.html (nur Standardbibliothek).
Aufruf: python3 scripts/gen_docs.py        (schreibt)
        python3 scripts/gen_docs.py --check (Exit 1, wenn die Dateien veraltet sind)"""
import re, json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "index.html").read_text(encoding="utf-8")

def block(start, end):
    a = src.index(start); return src[a:src.index(end, a)]

# Modi
modes = []
mb = block("const MODES = {", "};\nMODES.session")
for m in re.finditer(r'^\s{2}(\w+):\s*\{.*?title:\s*"([^"]+)".*?tagline:\s*"([^"]+)"', mb, re.M):
    modes.append({"id": m.group(1), "titel": m.group(2), "beschreibung": m.group(3)})

# Tabs (volle Ansicht)
tm = re.search(r'\[\["start","[^"]*"\](?:,\["\w+","[^"]*"\])*\]', src)
tabs = [{"id": a, "titel": b} for a, b in re.findall(r'\["(\w+)","([^"]*)"\]', tm.group(0))] if tm else []

# Skripte (eingebaut)
sb = block("const BUILTIN_SCRIPTS = [", "/* ---------- Eigene Skripte")
scripts = [{"id": i, "titel": t, "meta": m} for i, t, m in re.findall(r'\{\s*id:"(\w+)",\s*icon:"[^"]*",\s*title:"([^"]+)",\s*meta:"([^"]*)"', sb)]

# Visuals
vb = block("const VISUALS = [", "];")
visuals = [{"id": i, "titel": t} for i, t in re.findall(r'id:"(\w+)",\s*icon:"[^"]*",\s*title:"([^"]+)"', vb)]

# Anliegen
ab = block("const ANL = {", "};")
anliegen = [{"id": k, "titel": t, "pfad": p} for k, t, p in re.findall(r'^\s{2}(\w+):\s*\["([^"]+)",\s*\{\s*path:"(\w+)"', ab, re.M)]

# Ausschlusskriterien
eb = block("const EX = [", "];")
excl = [{"id": i, "text": t, "stufe": s} for i, t, s in re.findall(r'\["(\w+)",\s*"([^"]+)",\s*"(hard|soft)"\]', eb)]

# Speicher-Schlüssel
keys = sorted(set(re.findall(r'"(pho_[a-z_0-9]+)"', src)))

data = {"modi": modes, "tabs": tabs, "skripte": scripts, "visuals": visuals, "anliegen": anliegen, "ausschluesse": excl, "speicherschluessel": keys,
        "masken": ["1 Onboarding", "2 Wortlaut", "3 Medien", "4 Start"]}

def table(rows, cols):
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows: out.append("| " + " | ".join(str(r[c.lower()]) for c in cols) + " |")
    return "\n".join(out)

md = f"""# Sitemap · Hypnose-Tool

> Automatisch erzeugt aus `index.html` mit `scripts/gen_docs.py`. Nicht von Hand ändern.

## Aufbau der Seite
- Eine Datei: `index.html` (keine weiteren Seiten, keine Server-Daten).
- Direktlink zur Live-Sitzung: `/#start`

## Modi
{table(modes, ["ID", "Titel", "Beschreibung"])}

## Bereiche der vollen Ansicht (Tabs)
{table(tabs, ["ID", "Titel"])}

## Einfache Ansicht: vier Masken
{chr(10).join(f"{i+1}. {m[2:]}" for i, m in enumerate(data['masken']))}

## Eingebaute Skripte
{table(scripts, ["ID", "Titel", "Meta"])}

## Visuals
{table(visuals, ["ID", "Titel"])}

## Anliegen im Onboarding
{table(anliegen, ["ID", "Titel", "Pfad"])}

## Ausschlusskriterien (Screening)
{table(excl, ["ID", "Text", "Stufe"])}

## Browser-Speicher (nur auf dem Gerät)
{chr(10).join("- `" + k + "`" for k in keys)}
"""

out_md, out_js = ROOT / "docs" / "sitemap.md", ROOT / "docs" / "sitemap.json"
js = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
if "--check" in sys.argv:
    ok = out_md.exists() and out_md.read_text(encoding="utf-8") == md and out_js.read_text(encoding="utf-8") == js
    print("docs aktuell" if ok else "docs VERALTET"); sys.exit(0 if ok else 1)
out_md.write_text(md, encoding="utf-8"); out_js.write_text(js, encoding="utf-8"); print("geschrieben:", out_md, out_js)
