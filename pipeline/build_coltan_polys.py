"""Add mined-land footprints for GeoMiner's coltan sites.

Reads the Maus et al. (2022) polygons and index.html's MINES_RAW, and writes
coltan_polys.json for splice.py to merge into the page.
"""
import json
import math
import re
from pathlib import Path

import geopandas as gpd

GPKG = "global_mining_polygons_v2.gpkg"
PAGE = "index.html"
TOLERANCE = 0.0002        # ~22 m, matches GeoMiner's 4-dp coords

# name: (lat, lon, search half-width in km — the search area is a box, not a circle)
# Half-widths are per-site because the published coordinates vary in precision —
# Tanco and Greenbushes are on the workings, the others are nearby towns.
# Left out on purpose:
#   Rubaya: absent from the dataset entirely.
#   Manono-Kitotolo: nearest polygon is 22–28 km away, too far to attribute
#   confidently (check_manono.py exports it for a visual check).
SITES = {
    "Kenticha":        (  5.5167,  39.0333, 10),
    "Tanco":           ( 50.4300, -95.4465,  5),
    "Greenbushes":     (-33.8680, 116.0650,  5),
    "Volta Grande":    (-21.0807, -44.6156,  8),
    "Pitinga":         ( -0.7569, -60.1056, 10),
    "Kamativi":        (-18.5330,  27.1170, 12),
}


def nearby(gdf, lat, lon, km):
    dlat = km / 111
    dlon = km / (111 * math.cos(math.radians(lat)))
    return gdf.cx[lon - dlon : lon + dlon, lat - dlat : lat + dlat]


def rings_of(geom):
    parts = geom.geoms if geom.geom_type == "MultiPolygon" else [geom]
    out = []
    for part in parts:
        flat = []
        for lon, lat in part.exterior.coords:
            flat += [round(lat, 4), round(lon, 4)]
        out.append(flat)
    return out


gdf = gpd.read_file(GPKG)
html = Path(PAGE).read_text(encoding="utf-8")

match = re.search(r"const MINES_RAW = (\[.*?\]);\n", html, re.S)
mines = json.loads(match.group(1))
index_of = {row[0]: i for i, row in enumerate(mines)}

records = []
for name, (lat, lon, km) in SITES.items():
    if name not in index_of:
        print(f"  !  {name}: not in MINES_RAW — check the spelling")
        continue

    fi = index_of[name]
    hits = nearby(gdf, lat, lon, km)
    print(f"  ·  {name:16} r={km:2} km   {len(hits):2} polygons")

    for _, row in hits.iterrows():
        simple = row.geometry.simplify(TOLERANCE, preserve_topology=True)
        if simple.is_empty:
            continue
        records.append([fi, round(row["AREA"], 2), *rings_of(simple)])

print(f"\n{len(records)} records ready")
Path("coltan_polys.json").write_text(json.dumps(records), encoding="utf-8")
