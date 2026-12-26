# Contour lines: Costa Rica

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [cr-v1](https://github.com/Contournado/contournado/releases/tag/cr-v1)
- The web page: https://contournado.com/country/cr/
- For programs: [cr.json](https://github.com/Contournado/contournado/releases/download/cr-v1/cr.json), every area and file with its size and SHA-256

7 districts, 918 MB in all, updated 2026-12-26, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Provincia Alajuela (`cr-a`) | [cr-a-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-a-contours.pmtiles) (19 MB) | [cr-a-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-a-contours.gpkg.zip) (59 MB) | [cr-a-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-a-elevation.pmtiles) (51 MB) | 2026-12-26 |
| Provincia Cartago (`cr-c`) | [cr-c-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-c-contours.pmtiles) (14 MB) | [cr-c-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-c-contours.gpkg.zip) (53 MB) | [cr-c-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-c-elevation.pmtiles) (38 MB) | 2026-12-26 |
| Provincia Guanacaste (`cr-g`) | [cr-g-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-g-contours.pmtiles) (20 MB) | [cr-g-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-g-contours.gpkg.zip) (46 MB) | [cr-g-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-g-elevation.pmtiles) (33 MB) | 2026-12-26 |
| Provincia Heredia (`cr-h`) | [cr-h-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-h-contours.pmtiles) (6 MB) | [cr-h-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-h-contours.gpkg.zip) (27 MB) | [cr-h-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-h-elevation.pmtiles) (31 MB) | 2026-12-26 |
| Provincia Limón (`cr-l`) | [cr-l-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-l-contours.pmtiles) (25 MB) | [cr-l-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-l-contours.gpkg.zip) (93 MB) | [cr-l-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-l-elevation.pmtiles) (59 MB) | 2026-12-26 |
| Provincia Puntarenas (`cr-p`) | [cr-p-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-p-contours.pmtiles) (34 MB) | [cr-p-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-p-contours.gpkg.zip) (106 MB) | [cr-p-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-p-elevation.pmtiles) (69 MB) | 2026-12-26 |
| Provincia San José (`cr-sj`) | [cr-sj-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-sj-contours.pmtiles) (21 MB) | [cr-sj-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-sj-contours.gpkg.zip) (67 MB) | [cr-sj-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cr-v1/cr-sj-elevation.pmtiles) (46 MB) | 2026-12-26 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
