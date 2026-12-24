# Contour lines: Belarus

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [by-v1](https://github.com/Contournado/contournado/releases/tag/by-v1)
- The web page: https://contournado.com/country/by/
- For programs: [by.json](https://github.com/Contournado/contournado/releases/download/by-v1/by.json), every area and file with its size and SHA-256

7 districts, 1.6 GB in all, updated 2026-12-24, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Brest (`by-br`) | [by-br-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-br-contours.pmtiles) (28 MB) | [by-br-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/by-v1/by-br-contours.gpkg.zip) (40 MB) | [by-br-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-br-elevation.pmtiles) (145 MB) | 2026-12-24 |
| Gomel (`by-ho`) | [by-ho-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-ho-contours.pmtiles) (41 MB) | [by-ho-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/by-v1/by-ho-contours.gpkg.zip) (60 MB) | [by-ho-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-ho-elevation.pmtiles) (179 MB) | 2026-12-24 |
| Grodno (`by-hr`) | [by-hr-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-hr-contours.pmtiles) (28 MB) | [by-hr-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/by-v1/by-hr-contours.gpkg.zip) (40 MB) | [by-hr-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-hr-elevation.pmtiles) (138 MB) | 2026-12-24 |
| Minsk (`by-mi`) | [by-mi-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-mi-contours.pmtiles) (42 MB) | [by-mi-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/by-v1/by-mi-contours.gpkg.zip) (62 MB) | [by-mi-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-mi-elevation.pmtiles) (193 MB) | 2026-12-24 |
| Minsk City (`by-hm`) | [by-hm-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-hm-contours.pmtiles) (1 MB) | [by-hm-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/by-v1/by-hm-contours.gpkg.zip) (1 MB) | [by-hm-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-hm-elevation.pmtiles) (12 MB) | 2026-12-24 |
| Mogilev (`by-ma`) | [by-ma-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-ma-contours.pmtiles) (30 MB) | [by-ma-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/by-v1/by-ma-contours.gpkg.zip) (44 MB) | [by-ma-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-ma-elevation.pmtiles) (158 MB) | 2026-12-24 |
| Vitebsk (`by-vi`) | [by-vi-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-vi-contours.pmtiles) (49 MB) | [by-vi-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/by-v1/by-vi-contours.gpkg.zip) (72 MB) | [by-vi-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/by-v1/by-vi-elevation.pmtiles) (215 MB) | 2026-12-24 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
