# Contour lines: Gambia

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [gm-v1](https://github.com/Contournado/contournado/releases/tag/gm-v1)
- The web page: https://contournado.com/country/gm/
- For programs: [gm.json](https://github.com/Contournado/contournado/releases/download/gm-v1/gm.json), every area and file with its size and SHA-256

8 districts, 108 MB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Banjul (`gm-banjul`) | [gm-banjul-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-banjul-contours.pmtiles) (1 MB) | [gm-banjul-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-banjul-contours.gpkg.zip) (1 MB) | [gm-banjul-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-banjul-elevation.pmtiles) (3 MB) | 2026-12-31 |
| Basse (`gm-basse`) | [gm-basse-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-basse-contours.pmtiles) (1 MB) | [gm-basse-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-basse-contours.gpkg.zip) (1 MB) | [gm-basse-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-basse-elevation.pmtiles) (15 MB) | 2026-12-31 |
| Brikama (`gm-brikama`) | [gm-brikama-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-brikama-contours.pmtiles) (1 MB) | [gm-brikama-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-brikama-contours.gpkg.zip) (1 MB) | [gm-brikama-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-brikama-elevation.pmtiles) (17 MB) | 2026-12-31 |
| Janjanbureh (`gm-janjanbureh`) | [gm-janjanbureh-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-janjanbureh-contours.pmtiles) (1 MB) | [gm-janjanbureh-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-janjanbureh-contours.gpkg.zip) (1 MB) | [gm-janjanbureh-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-janjanbureh-elevation.pmtiles) (15 MB) | 2026-12-31 |
| Kanifing (`gm-kanifing`) | [gm-kanifing-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-kanifing-contours.pmtiles) (1 MB) | [gm-kanifing-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-kanifing-contours.gpkg.zip) (1 MB) | [gm-kanifing-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-kanifing-elevation.pmtiles) (3 MB) | 2026-12-31 |
| Kerewan (`gm-kerewan`) | [gm-kerewan-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-kerewan-contours.pmtiles) (1 MB) | [gm-kerewan-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-kerewan-contours.gpkg.zip) (1 MB) | [gm-kerewan-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-kerewan-elevation.pmtiles) (19 MB) | 2026-12-31 |
| Kuntaur (`gm-kuntaur`) | [gm-kuntaur-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-kuntaur-contours.pmtiles) (1 MB) | [gm-kuntaur-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-kuntaur-contours.gpkg.zip) (1 MB) | [gm-kuntaur-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-kuntaur-elevation.pmtiles) (15 MB) | 2026-12-31 |
| Mansakonko (`gm-mansakonko`) | [gm-mansakonko-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-mansakonko-contours.pmtiles) (1 MB) | [gm-mansakonko-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-mansakonko-contours.gpkg.zip) (1 MB) | [gm-mansakonko-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gm-v1/gm-mansakonko-elevation.pmtiles) (13 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
