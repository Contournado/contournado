# Contour lines: Bangladesh

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [bd-v1](https://github.com/Contournado/contournado/releases/tag/bd-v1)
- The web page: https://contournado.com/country/bd/
- For programs: [bd.json](https://github.com/Contournado/contournado/releases/download/bd-v1/bd.json), every area and file with its size and SHA-256

8 districts, 751 MB in all, updated 2026-12-28, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Barisal (`bd-a`) | [bd-a-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-a-contours.pmtiles) (2 MB) | [bd-a-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-a-contours.gpkg.zip) (4 MB) | [bd-a-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-a-elevation.pmtiles) (30 MB) | 2026-12-28 |
| Chittagong (`bd-b`) | [bd-b-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-b-contours.pmtiles) (53 MB) | [bd-b-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-b-contours.gpkg.zip) (85 MB) | [bd-b-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-b-elevation.pmtiles) (126 MB) | 2026-12-28 |
| Dhaka (`bd-c`) | [bd-c-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-c-contours.pmtiles) (7 MB) | [bd-c-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-c-contours.gpkg.zip) (13 MB) | [bd-c-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-c-elevation.pmtiles) (71 MB) | 2026-12-28 |
| Khulna (`bd-d`) | [bd-d-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-d-contours.pmtiles) (5 MB) | [bd-d-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-d-contours.gpkg.zip) (9 MB) | [bd-d-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-d-elevation.pmtiles) (50 MB) | 2026-12-28 |
| Mymensingh (`bd-h`) | [bd-h-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-h-contours.pmtiles) (5 MB) | [bd-h-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-h-contours.gpkg.zip) (8 MB) | [bd-h-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-h-elevation.pmtiles) (48 MB) | 2026-12-28 |
| Rajshani (`bd-e`) | [bd-e-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-e-contours.pmtiles) (5 MB) | [bd-e-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-e-contours.gpkg.zip) (8 MB) | [bd-e-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-e-elevation.pmtiles) (55 MB) | 2026-12-28 |
| Rangpur (`bd-f`) | [bd-f-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-f-contours.pmtiles) (6 MB) | [bd-f-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-f-contours.gpkg.zip) (9 MB) | [bd-f-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-f-elevation.pmtiles) (62 MB) | 2026-12-28 |
| Sylhet (`bd-g`) | [bd-g-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-g-contours.pmtiles) (8 MB) | [bd-g-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-g-contours.gpkg.zip) (9 MB) | [bd-g-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bd-v1/bd-g-elevation.pmtiles) (72 MB) | 2026-12-28 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
