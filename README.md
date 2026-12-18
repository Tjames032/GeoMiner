# GeoMiner

A free, single-page map for exploring about 1,880 coal and metal mines around the world, plus the outlines of the ground they have dug up, traced from satellite images.

Open `index.html` in a browser. There is nothing to install or build.

## Using it

- **Search**: type a mineral (for example *copper*) to highlight every site that produces it, or type a mine's name to fly there and open its details. Press **Enter** to search for places instead.
- **Deposits legend**: click a mineral to show or hide it. Double-click to show only that mineral.
- **Base maps**: *GeoMiner Dark* (key `1`) is best for seeing the minerals. *Esri World Imagery* (key `2`) shows the scars the mines leave on the ground. Zoom in to level 9 or closer to see the dashed outlines of the mined land.
- **Coordinates**: click empty map to drop a pin with its coordinates and elevation. Click any coordinate to copy it.
- **Sharing**: the address bar always holds a link to your current view.
- Press `?` in the app for every keyboard shortcut.

`geoview.html` is the general-purpose map viewer GeoMiner grew out of. It has five base maps and also shows British National Grid references.

## Data sources

| What | Source | Licence |
|---|---|---|
| Mines and production | Jasansky et al. 2023, [Zenodo 7369478](https://zenodo.org/records/7369478) | CC BY 4.0 |
| Mined-land outlines | Maus et al. 2022, [PANGAEA 942325](https://doi.org/10.1594/PANGAEA.942325) | CC BY 4.0 |
| Coltan / tantalum sites | Compiled by hand from Wikipedia, USGS MRDS and company reports | — |
| Base maps | Esri (Dark Gray Canvas, World Imagery) | Esri terms |
| Elevation | [Open-Meteo](https://open-meteo.com/) (Copernicus DEM) | CC BY 4.0 |
| Place search | OpenStreetMap Nominatim | ODbL |

## Rebuilding the coltan outlines

The mine and outline data are embedded in `index.html`. The Python scripts in `pipeline/` add outlines for the 8 hand-compiled coltan sites. You only need them if you change those sites.

1. Download `global_mining_polygons_v2.gpkg` from the PANGAEA link above into the repo's top folder. It is not committed because it is 23.5 MB.
2. Install the one dependency: `pip install geopandas`.
3. Run the scripts from the repo's top folder, for example `python pipeline/check.py`:

| Script | What it does |
|---|---|
| `pipeline/explore.py` | Prints a summary of the polygon dataset. |
| `pipeline/check.py` | Lists every polygon within 50 km of each coltan site, with distances, to help choose search sizes. |
| `pipeline/check_manono.py` | Exports the polygons near Manono to `manono_check.geojson` so you can check them visually. |
| `pipeline/build_coltan_polys.py` | Matches outlines to the sites and writes them to `coltan_polys.json`. |
| `pipeline/splice.py` | Merges `coltan_polys.json` into `index.html`. It replaces outlines already there for those mines and keeps the old page as `index.html.backup`. |

Rubaya and Manono-Kitotolo have no outlines on purpose. Rubaya is not in the dataset, and the nearest polygon to Manono is 22–28 km away, too far to be sure it belongs to that mine.

Rows in the embedded mine list are referred to by position, both by the outlines and by shared links (`#mine=…`). Only ever add new mines to the end.
