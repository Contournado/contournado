# Contour lines: Jersey

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [je-v1](https://github.com/Contournado/contournado/releases/tag/je-v1)
- The web page: https://contournado.com/country/je/
- For programs: [je.json](https://github.com/Contournado/contournado/releases/download/je-v1/je.json), every area and file with its size and SHA-256

The whole country, 3 MB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Jersey (`je-all`) | [je-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/je-v1/je-all-contours.pmtiles) (1 MB) | [je-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/je-v1/je-all-contours.gpkg.zip) (1 MB) | [je-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/je-v1/je-all-elevation.pmtiles) (3 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
