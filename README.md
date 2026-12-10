# Contournado

Free contour lines for the United States, one state at a time, in formats any project can use as they are:
vector tiles for web and phone maps, a GeoPackage for GIS, and the elevation they were made from.
Website: https://contournado.com

## What a state holds

The files of every state are in the release [**Contour lines**](https://github.com/Contournado/contournado/releases/tag/v1),
with `states.json` listing them all.

| File | What |
|---|---|
| `us-vt-contours.pmtiles` | Contour lines as vector tiles ([PMTiles](https://github.com/protomaps/PMTiles), Mapbox Vector Tiles), zoom 9 to 14, sharp at any zoom past that. Layer `contours`: `ele` (feet), `ele_m` (meters), `idx` (true every fifth line, the multiples of 100 ft). 500 ft lines from zoom 9, 100 ft from 11, every 20 ft from 13. |
| `us-vt-contours.gpkg.zip` | The same lines, clipped to the state, as a zipped GeoPackage (layer `contours`, EPSG:4326) for QGIS, GDAL and the like. |
| `us-vt-elevation.pmtiles` | The elevation the lines are made from: [Mapterhorn](https://mapterhorn.com/)'s Terrarium tiles (512 px WebP, zoom 0 to 12), cut to the state and a margin. MapLibre draws hillshade and 3D terrain from it, and [maplibre-contour](https://github.com/onthegomap/maplibre-contour) draws lines at any interval. |
| `us-vt.json` | The files, their sizes and SHA-256, the contour settings and the sources. |

Large states come in pieces cut along simple lines: California (`us-ca-north`, `us-ca-south`), Montana
(`us-mt-west`, `us-mt-east`) and Texas (`us-tx-north`, `us-tx-south`, `us-tx-west`). A release file is at most 2 GB.

No names or labels are in the data: only lines and their heights, so they lie over any base map (OpenStreetMap,
imagery) without repeating it. A map labels the lines from `ele` if its style asks for it.

## States meet without seams

The lines are made per block (a tile of zoom 10) from the elevation of the block and a ring of tiles around it, and
cut exactly at the block's edge, so neighbouring blocks end their lines at the same points. Every state that
touches a block uses the same block. The vector tiles are cut on the web map tile grid, not along the state line:
tiles on a state line are in both states' files and are identical in both, so either can be drawn, or both together.

## Building

    docker build -t contournado-tools -f docker/Dockerfile .
    docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/work" contournado-tools python3 -I tools/build.py us-vt
    python3 tools/queue.py [--ship]          # every state in turn, going on where it stopped

The image holds tippecanoe, pmtiles, GDAL and `tools/contours.cpp`. A state such as Vermont takes a few minutes.
`tools/ship.py` adds a built state to the release and removes it locally (it needs the GitHub CLI, signed in).

## License

- **The data** (contour lines): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use it for anything,
  commercial use included, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn
  elevation data (USGS 3DEP)*. See DATA-LICENSE.md.
- **The elevation files:** Mapterhorn's tiles, unchanged; in the United States from the USGS 3D Elevation Program,
  public domain. Sources: https://mapterhorn.com/attribution/
- **The code** (the build tools): GNU General Public License, version 3 (LICENSE).

State outlines come from the U.S. Census Bureau's cartographic boundaries (public domain).
