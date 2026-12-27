# Contour lines: Saint Pierre and Miquelon

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [pm-v1](https://github.com/Contournado/contournado/releases/tag/pm-v1)
- The web page: https://contournado.com/country/pm/
- For programs: [pm.json](https://github.com/Contournado/contournado/releases/download/pm-v1/pm.json), every area and file with its size and SHA-256

The whole country, 3 MB in all, updated 2026-12-27, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Saint Pierre and Miquelon (`pm-all`) | [pm-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/pm-v1/pm-all-contours.pmtiles) (1 MB) | [pm-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/pm-v1/pm-all-contours.gpkg.zip) (1 MB) | [pm-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/pm-v1/pm-all-elevation.pmtiles) (3 MB) | 2026-12-27 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
