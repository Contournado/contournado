# Contour lines: Palestine

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [ps-v1](https://github.com/Contournado/contournado/releases/tag/ps-v1)
- The web page: https://contournado.com/country/ps/
- For programs: [ps.json](https://github.com/Contournado/contournado/releases/download/ps-v1/ps.json), every area and file with its size and SHA-256

2 districts, 84 MB in all, updated 2026-12-29, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Gaza (`ps-gzz`) | [ps-gzz-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ps-v1/ps-gzz-contours.pmtiles) (1 MB) | [ps-gzz-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ps-v1/ps-gzz-contours.gpkg.zip) (1 MB) | [ps-gzz-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ps-v1/ps-gzz-elevation.pmtiles) (10 MB) | 2026-12-29 |
| West Bank (`ps-wbk`) | [ps-wbk-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ps-v1/ps-wbk-contours.pmtiles) (13 MB) | [ps-wbk-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ps-v1/ps-wbk-contours.gpkg.zip) (18 MB) | [ps-wbk-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ps-v1/ps-wbk-elevation.pmtiles) (43 MB) | 2026-12-29 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
