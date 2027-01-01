# Contour lines: Uganda

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [ug-v1](https://github.com/Contournado/contournado/releases/tag/ug-v1)
- The web page: https://contournado.com/country/ug/
- For programs: [ug.json](https://github.com/Contournado/contournado/releases/download/ug-v1/ug.json), every area and file with its size and SHA-256

4 districts, 1.0 GB in all, updated 2027-01-01, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Central Region (`ug-c`) | [ug-c-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-c-contours.pmtiles) (27 MB) | [ug-c-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-c-contours.gpkg.zip) (57 MB) | [ug-c-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-c-elevation.pmtiles) (86 MB) | 2027-01-01 |
| Eastern Region (`ug-e`) | [ug-e-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-e-contours.pmtiles) (14 MB) | [ug-e-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-e-contours.gpkg.zip) (35 MB) | [ug-e-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-e-elevation.pmtiles) (69 MB) | 2027-01-01 |
| Northern Region (`ug-n`) | [ug-n-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-n-contours.pmtiles) (48 MB) | [ug-n-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-n-contours.gpkg.zip) (122 MB) | [ug-n-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-n-elevation.pmtiles) (176 MB) | 2027-01-01 |
| Western Region (`ug-w`) | [ug-w-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-w-contours.pmtiles) (70 MB) | [ug-w-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-w-contours.gpkg.zip) (157 MB) | [ug-w-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ug-v1/ug-w-elevation.pmtiles) (145 MB) | 2027-01-01 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
