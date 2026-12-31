# Contour lines: Eswatini

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [sz-v1](https://github.com/Contournado/contournado/releases/tag/sz-v1)
- The web page: https://contournado.com/country/sz/
- For programs: [sz.json](https://github.com/Contournado/contournado/releases/download/sz-v1/sz.json), every area and file with its size and SHA-256

4 districts, 277 MB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Hhohho (`sz-hh`) | [sz-hh-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-hh-contours.pmtiles) (9 MB) | [sz-hh-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-hh-contours.gpkg.zip) (33 MB) | [sz-hh-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-hh-elevation.pmtiles) (41 MB) | 2026-12-31 |
| Lubombo (`sz-lu`) | [sz-lu-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-lu-contours.pmtiles) (7 MB) | [sz-lu-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-lu-contours.gpkg.zip) (22 MB) | [sz-lu-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-lu-elevation.pmtiles) (38 MB) | 2026-12-31 |
| Manzini (`sz-ma`) | [sz-ma-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-ma-contours.pmtiles) (8 MB) | [sz-ma-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-ma-contours.gpkg.zip) (28 MB) | [sz-ma-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-ma-elevation.pmtiles) (38 MB) | 2026-12-31 |
| Shiselweni (`sz-sh`) | [sz-sh-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-sh-contours.pmtiles) (7 MB) | [sz-sh-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-sh-contours.gpkg.zip) (17 MB) | [sz-sh-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sz-v1/sz-sh-elevation.pmtiles) (30 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
