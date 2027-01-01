# Contour lines: Malawi

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [mw-v1](https://github.com/Contournado/contournado/releases/tag/mw-v1)
- The web page: https://contournado.com/country/mw/
- For programs: [mw.json](https://github.com/Contournado/contournado/releases/download/mw-v1/mw.json), every area and file with its size and SHA-256

3 districts, 696 MB in all, updated 2027-01-01, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Central Region (`mw-c`) | [mw-c-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mw-v1/mw-c-contours.pmtiles) (30 MB) | [mw-c-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mw-v1/mw-c-contours.gpkg.zip) (83 MB) | [mw-c-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mw-v1/mw-c-elevation.pmtiles) (113 MB) | 2027-01-01 |
| Northern Region (`mw-n`) | [mw-n-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mw-v1/mw-n-contours.pmtiles) (47 MB) | [mw-n-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mw-v1/mw-n-contours.gpkg.zip) (106 MB) | [mw-n-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mw-v1/mw-n-elevation.pmtiles) (97 MB) | 2027-01-01 |
| Southern Region (`mw-s`) | [mw-s-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mw-v1/mw-s-contours.pmtiles) (33 MB) | [mw-s-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mw-v1/mw-s-contours.gpkg.zip) (81 MB) | [mw-s-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mw-v1/mw-s-elevation.pmtiles) (106 MB) | 2027-01-01 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
