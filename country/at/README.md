# Contour lines: Austria

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [at-v1](https://github.com/Contournado/contournado/releases/tag/at-v1)
- The web page: https://contournado.com/country/at/
- For programs: [at.json](https://github.com/Contournado/contournado/releases/download/at-v1/at.json), every area and file with its size and SHA-256

2 districts, 395 MB in all, updated 2026-12-24, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Burgenland (`at-1`) | [at-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-1-contours.pmtiles) (5 MB) | [at-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-1-contours.gpkg.zip) (18 MB) | [at-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-1-elevation.pmtiles) (46 MB) | 2026-12-24 |
| Kärnten (`at-2`) | [at-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-2-contours.pmtiles) (55 MB) | [at-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/at-v1/at-2-contours.gpkg.zip) (154 MB) | [at-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/at-v1/at-2-elevation.pmtiles) (117 MB) | 2026-12-24 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
