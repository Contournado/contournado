# Contour lines: Austria

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [at-v1](https://github.com/Contournado/contournado/releases/tag/at-v1)
- The web page: https://contournado.com/country/at/
- For programs: [at.json](https://github.com/Contournado/contournado/releases/download/at-v1/at.json), every area and file with its size and SHA-256

9 districts, 2.4 GB in all, updated 2026-12-24, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Burgenland (`at-1`) | [at-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-1-contours.pmtiles) (5 MB) | [at-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-1-contours.gpkg.zip) (18 MB) | [at-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-1-elevation.pmtiles) (46 MB) | 2026-12-24 |
| Kärnten (`at-2`) | [at-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-2-contours.pmtiles) (55 MB) | [at-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-2-contours.gpkg.zip) (154 MB) | [at-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-2-elevation.pmtiles) (117 MB) | 2026-12-24 |
| Niederösterreich (`at-3`) | [at-3-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-3-contours.pmtiles) (46 MB) | [at-3-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-3-contours.gpkg.zip) (116 MB) | [at-3-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-3-elevation.pmtiles) (129 MB) | 2026-12-24 |
| Oberösterreich (`at-4`) | [at-4-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-4-contours.pmtiles) (40 MB) | [at-4-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-4-contours.gpkg.zip) (102 MB) | [at-4-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-4-elevation.pmtiles) (111 MB) | 2026-12-24 |
| Salzburg (`at-5`) | [at-5-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-5-contours.pmtiles) (52 MB) | [at-5-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-5-contours.gpkg.zip) (145 MB) | [at-5-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-5-elevation.pmtiles) (110 MB) | 2026-12-24 |
| Steiermark (`at-6`) | [at-6-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-6-contours.pmtiles) (83 MB) | [at-6-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-6-contours.gpkg.zip) (190 MB) | [at-6-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-6-elevation.pmtiles) (148 MB) | 2026-12-24 |
| Tirol (`at-7`) | [at-7-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-7-contours.pmtiles) (104 MB) | [at-7-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-7-contours.gpkg.zip) (278 MB) | [at-7-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-7-elevation.pmtiles) (171 MB) | 2026-12-24 |
| Vorarlberg (`at-8`) | [at-8-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-8-contours.pmtiles) (19 MB) | [at-8-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-8-contours.gpkg.zip) (58 MB) | [at-8-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-8-elevation.pmtiles) (54 MB) | 2026-12-24 |
| Wien (`at-9`) | [at-9-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-9-contours.pmtiles) (1 MB) | [at-9-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-9-contours.gpkg.zip) (3 MB) | [at-9-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-9-elevation.pmtiles) (16 MB) | 2026-12-24 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
