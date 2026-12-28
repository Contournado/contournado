# Contour lines: South Ossetia

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [xo-v1](https://github.com/Contournado/contournado/releases/tag/xo-v1)
- The web page: https://contournado.com/country/xo/
- For programs: [xo.json](https://github.com/Contournado/contournado/releases/download/xo-v1/xo.json), every area and file with its size and SHA-256

The whole country, 117 MB in all, updated 2026-12-28, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| South Ossetia (`xo-all`) | [xo-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/xo-v1/xo-all-contours.pmtiles) (24 MB) | [xo-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/xo-v1/xo-all-contours.gpkg.zip) (29 MB) | [xo-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/xo-v1/xo-all-elevation.pmtiles) (65 MB) | 2026-12-28 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
