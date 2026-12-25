# Contour lines: Slovenia

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [si-v1](https://github.com/Contournado/contournado/releases/tag/si-v1)
- The web page: https://contournado.com/country/si/
- For programs: [si.json](https://github.com/Contournado/contournado/releases/download/si-v1/si.json), every area and file with its size and SHA-256

2 districts, 524 MB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Eastern Slovenia (`si-vzhodna`) | [si-vzhodna-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/si-v1/si-vzhodna-contours.pmtiles) (49 MB) | [si-vzhodna-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/si-v1/si-vzhodna-contours.gpkg.zip) (127 MB) | [si-vzhodna-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/si-v1/si-vzhodna-elevation.pmtiles) (119 MB) | 2026-12-25 |
| Western Slovenia (`si-zahodnaslovenija`) | [si-zahodnaslovenija-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/si-v1/si-zahodnaslovenija-contours.pmtiles) (44 MB) | [si-zahodnaslovenija-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/si-v1/si-zahodnaslovenija-contours.gpkg.zip) (104 MB) | [si-zahodnaslovenija-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/si-v1/si-zahodnaslovenija-elevation.pmtiles) (81 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
