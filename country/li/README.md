# Contour lines: Liechtenstein

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [li-v1](https://github.com/Contournado/contournado/releases/tag/li-v1)
- The web page: https://contournado.com/country/li/
- For programs: [li.json](https://github.com/Contournado/contournado/releases/download/li-v1/li.json), every area and file with its size and SHA-256

The whole country, 37 MB in all, updated 2026-12-24, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Liechtenstein (`li-all`) | [li-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/li-v1/li-all-contours.pmtiles) (2 MB) | [li-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/li-v1/li-all-contours.gpkg.zip) (13 MB) | [li-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/li-v1/li-all-elevation.pmtiles) (22 MB) | 2026-12-24 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
