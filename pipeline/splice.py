"""Merge coltan_polys.json (from build_coltan_polys.py) into index.html's POLYS_RAW.

Safe to re-run: any footprints already in the page for the incoming mines are
replaced, not duplicated. The previous page is kept as index.html.backup.
"""
import json
import re
import shutil
from pathlib import Path

PAGE = "index.html"

# newline="" keeps the page's LF line endings intact on Windows
with open(PAGE, encoding="utf-8", newline="") as f:
    html = f.read()
records = json.loads(Path("coltan_polys.json").read_text(encoding="utf-8"))

match = re.search(r"const POLYS_RAW = (\[.*?\]);\n", html, re.S)
polys = json.loads(match.group(1))

# each record starts with the index of the mine it belongs to
incoming = {rec[0] for rec in records}
kept = [rec for rec in polys if rec[0] not in incoming]
print(f"before:   {len(polys)}")
print(f"replaced: {len(polys) - len(kept)}")
polys = kept + records
print(f"after:    {len(polys)}")

shutil.copy(PAGE, PAGE + ".backup")
blob = json.dumps(polys, separators=(",", ":"))
html = html[: match.start(1)] + blob + html[match.end(1) :]
with open(PAGE, "w", encoding="utf-8", newline="") as f:
    f.write(html)
print("written")
