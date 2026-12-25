# Contournado

Contournado is a free dataset of contour lines, broken down by country and administrative district, with hillshade (shaded
relief) in preview. Ready for any map, in formats any project can use as they are: vector tiles for web and phone maps, a GeoPackage for GIS, and the
elevation they were made from. The data is licensed CC BY 4.0, the build tools GPL-3.0; a project of [Incognati](https://incognati.com/).
Website: https://contournado.com · Examples of the layers over common maps: https://contournado.com/examples/

## What a district holds

Each country has its own release, named by its two-letter code: [**United States**](https://github.com/Contournado/contournado/releases/tag/us-v1)
(`us-v1`) and [**Canada**](https://github.com/Contournado/contournado/releases/tag/ca-v1) (`ca-v1`). Each holds the files of
its districts and its own list (`us.json`, `ca.json`: every area, every file with its size,
SHA-256 and url). The catalog, [`countries.json`](https://github.com/Contournado/contournado/releases/download/catalog/countries.json)
in the release `catalog`, lists every country and where its list is. The website has a page per country:
https://contournado.com/country/us/ and https://contournado.com/country/ca/. (`us-v1` also keeps `states.json`, the
first list, as it was, for programs that still read it.)

| File | What |
|---|---|
| `us-vt-contours.pmtiles` | Contour lines as vector tiles ([PMTiles](https://github.com/protomaps/PMTiles), Mapbox Vector Tiles), zoom 9 to 14, sharp at any zoom past that. Layer `contours`: `ele` (feet), `ele_m` (meters), `idx` (true every fifth line, the multiples of 100 ft). 500 ft lines from zoom 9, 100 ft from 11, every 20 ft from 13. |
| `us-vt-contours.gpkg.zip` | The same lines, clipped to the district, as a zipped GeoPackage (layer `contours`, EPSG:4326) for QGIS, GDAL and the like. |
| `us-vt-elevation.pmtiles` | The elevation the lines are made from: [Mapterhorn](https://mapterhorn.com/)'s Terrarium tiles (512 px WebP, zoom 0 to 12), cut to the district and a margin. MapLibre draws hillshade and 3D terrain from it, and [maplibre-contour](https://github.com/onthegomap/maplibre-contour) draws lines at any interval. |
| `us-vt.json` | The files, their sizes and SHA-256, the contour settings and the sources. |

Large districts come in pieces cut along simple lines: California (`us-ca-north`, `us-ca-south`), Montana
(`us-mt-west`, `us-mt-east`) and Texas (`us-tx-north`, `us-tx-south`, `us-tx-west`). A release file is at most 2 GB.

No names or labels are in the data: only lines and their heights, so they lie over any base map (OpenStreetMap,
imagery) without repeating it. A map labels the lines from `ele` if its style asks for it.

In the United States and Canada there is a line every 20 feet, with every 100 feet marked (`idx`). Everywhere else there is a
line every 10 meters, with every 50 meters marked; `ele` is then the height in feet, rounded, and `ele_m` the exact one.
District outlines outside the United States come from [geoBoundaries](https://www.geoboundaries.org/), and for a few countries whose files there are
coarse from [OpenStreetMap](https://www.openstreetmap.org/copyright) (`tools/borders.cpp`); each country's own
credit is in its `country.json` and in every manifest. Where an outline's license is share-alike, that country's
GeoPackages hold whole zoom-10 tiles instead of being cut along the outline.

## Districts meet without seams

The lines are made per block (a tile of zoom 10) from the elevation of the block and a ring of tiles around it, and
cut exactly at the block's edge, so neighboring blocks end their lines at the same points. Every district that
touches a block uses the same block. The vector tiles are cut on the web map tile grid, not along the border:
tiles on a shared border are in both districts' files and are identical in both, so either can be drawn, or both together.

## Countries

Each country has its own folder, named by its two-letter code: `country/us/`, `country/ca/`, and more to come. In it:

- `country.json`: where the country's outlines come from, the credit its elevation sources need, how its large areas
  are cut into pieces, the order its areas are built in (`rank` orders the countries) and its release (`release`).
- `released/`: the description (`.json`) of every district or piece in the release.

Canada's provinces are built after the United States: Yukon, the Northwest Territories and Nunavut come later.

## The website's text and languages

`tools/site.py` makes the pages. Its sentences are in English in the code, and the longer texts of the districts are in
`text/en/<cc>.txt`. To add a language, `python3 tools/site.py --strings fr` writes `text/fr.json` with everything there is
to translate; with `"_ready": true` in it the pages are made at contournado.com/fr/ and every page gets a language picker.
What has no translation is shown in English. More in `tools/words.py`.

## Building

    docker build -t contournado-tools -f docker/Dockerfile .
    docker run --rm -u "$(id -u):$(id -g)" -v "$PWD:/work" contournado-tools python3 -I tools/build.py us-vt
    python3 tools/build_all.py [--ship]          # every district in turn, going on where it stopped

The image holds tippecanoe, pmtiles, GDAL and `tools/contours.cpp`. A district such as Vermont takes a few minutes.
`tools/ship.py` adds a built area to its country's release, publishes the country's list and the catalog again,
remakes the website's pages (`tools/site.py`) and removes the area locally (it needs the GitHub CLI, signed in).

## License

- **The data** (contour lines): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Use it for anything,
  commercial use included, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn
  elevation data (USGS 3DEP)*. See DATA-LICENSE.md.
- **The elevation files:** Mapterhorn's tiles, unchanged; in the United States from the USGS 3D Elevation Program,
  public domain. In Canada from Natural Resources Canada (Open Government Licence - Canada) and Copernicus GLO-30,
  which need credit too (see DATA-LICENSE.md). Sources: https://mapterhorn.com/attribution/
- **The code** (the build tools): GNU General Public License, version 3 (LICENSE).

State outlines come from the U.S. Census Bureau's cartographic boundaries (public domain).
