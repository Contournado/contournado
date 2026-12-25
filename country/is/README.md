# Contour lines: Iceland

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [is-v1](https://github.com/Contournado/contournado/releases/tag/is-v1)
- The web page: https://contournado.com/country/is/
- For programs: [is.json](https://github.com/Contournado/contournado/releases/download/is-v1/is.json), every area and file with its size and SHA-256

9 districts, 1.3 GB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Capital Region (`is-1`) | [is-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-1-contours.pmtiles) (3 MB) | [is-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/is-v1/is-1-contours.gpkg.zip) (7 MB) | [is-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-1-elevation.pmtiles) (20 MB) | 2026-12-25 |
| Eastern Region (`is-7`) | [is-7-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-7-contours.pmtiles) (58 MB) | [is-7-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/is-v1/is-7-contours.gpkg.zip) (75 MB) | [is-7-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-7-elevation.pmtiles) (141 MB) | 2026-12-25 |
| Northeastern Region (`is-6`) | [is-6-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-6-contours.pmtiles) (51 MB) | [is-6-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/is-v1/is-6-contours.gpkg.zip) (71 MB) | [is-6-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-6-elevation.pmtiles) (147 MB) | 2026-12-25 |
| Northwestern Region (`is-5`) | [is-5-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-5-contours.pmtiles) (29 MB) | [is-5-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/is-v1/is-5-contours.gpkg.zip) (41 MB) | [is-5-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-5-elevation.pmtiles) (94 MB) | 2026-12-25 |
| Other parts of Iceland (`is-rest`) | [is-rest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-rest-contours.pmtiles) (1 MB) | [is-rest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/is-v1/is-rest-contours.gpkg.zip) (13 MB) | [is-rest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-rest-elevation.pmtiles) (74 MB) | 2026-12-25 |
| Southern Peninsula (`is-2`) | [is-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-2-contours.pmtiles) (1 MB) | [is-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/is-v1/is-2-contours.gpkg.zip) (3 MB) | [is-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-2-elevation.pmtiles) (10 MB) | 2026-12-25 |
| Southern Region (`is-8`) | [is-8-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-8-contours.pmtiles) (43 MB) | [is-8-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/is-v1/is-8-contours.gpkg.zip) (63 MB) | [is-8-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-8-elevation.pmtiles) (130 MB) | 2026-12-25 |
| Western Region (`is-3`) | [is-3-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-3-contours.pmtiles) (23 MB) | [is-3-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/is-v1/is-3-contours.gpkg.zip) (32 MB) | [is-3-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-3-elevation.pmtiles) (77 MB) | 2026-12-25 |
| Westfjords (`is-4`) | [is-4-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-4-contours.pmtiles) (32 MB) | [is-4-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/is-v1/is-4-contours.gpkg.zip) (38 MB) | [is-4-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/is-v1/is-4-elevation.pmtiles) (68 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
