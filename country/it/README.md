# Contour lines: Italy

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [it-v1](https://github.com/Contournado/contournado/releases/tag/it-v1)
- The web page: https://contournado.com/country/it/
- For programs: [it.json](https://github.com/Contournado/contournado/releases/download/it-v1/it.json), every area and file with its size and SHA-256

6 districts, 3.6 GB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Centro (`it-centro`) | [it-centro-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-centro-contours.pmtiles) (170 MB) | [it-centro-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/it-v1/it-centro-contours.gpkg.zip) (246 MB) | [it-centro-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-centro-elevation.pmtiles) (214 MB) | 2026-12-25 |
| Isole (`it-isole`) | [it-isole-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-isole-contours.pmtiles) (123 MB) | [it-isole-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/it-v1/it-isole-contours.gpkg.zip) (191 MB) | [it-isole-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-isole-elevation.pmtiles) (133 MB) | 2026-12-25 |
| Nord-Est (`it-nordest`) | [it-nordest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-nordest-contours.pmtiles) (231 MB) | [it-nordest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/it-v1/it-nordest-contours.gpkg.zip) (322 MB) | [it-nordest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-nordest-elevation.pmtiles) (318 MB) | 2026-12-25 |
| Nord-Ovest (`it-nordovest`) | [it-nordovest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-nordovest-contours.pmtiles) (251 MB) | [it-nordovest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/it-v1/it-nordovest-contours.gpkg.zip) (343 MB) | [it-nordovest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-nordovest-elevation.pmtiles) (335 MB) | 2026-12-25 |
| Other parts of Italy (`it-rest`) | [it-rest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-rest-contours.pmtiles) (1 MB) | [it-rest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/it-v1/it-rest-contours.gpkg.zip) (1 MB) | [it-rest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-rest-elevation.pmtiles) (78 MB) | 2026-12-25 |
| Sud (`it-sud`) | [it-sud-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-sud-contours.pmtiles) (179 MB) | [it-sud-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/it-v1/it-sud-contours.gpkg.zip) (265 MB) | [it-sud-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/it-v1/it-sud-elevation.pmtiles) (200 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
