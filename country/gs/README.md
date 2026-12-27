# Contour lines: South Georgia and the South Sandwich Islands

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [gs-v1](https://github.com/Contournado/contournado/releases/tag/gs-v1)
- The web page: https://contournado.com/country/gs/
- For programs: [gs.json](https://github.com/Contournado/contournado/releases/download/gs-v1/gs.json), every area and file with its size and SHA-256

The whole country, 54 MB in all, updated 2026-12-27, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| South Georgia and the South Sandwich Islands (`gs-all`) | [gs-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gs-v1/gs-all-contours.pmtiles) (18 MB) | [gs-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gs-v1/gs-all-contours.gpkg.zip) (21 MB) | [gs-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gs-v1/gs-all-elevation.pmtiles) (15 MB) | 2026-12-27 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
