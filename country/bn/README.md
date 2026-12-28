# Contour lines: Brunei

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [bn-v1](https://github.com/Contournado/contournado/releases/tag/bn-v1)
- The web page: https://contournado.com/country/bn/
- For programs: [bn.json](https://github.com/Contournado/contournado/releases/download/bn-v1/bn.json), every area and file with its size and SHA-256

4 districts, 108 MB in all, updated 2026-12-28, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Belait (`bn-belait`) | [bn-belait-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-belait-contours.pmtiles) (5 MB) | [bn-belait-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-belait-contours.gpkg.zip) (7 MB) | [bn-belait-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-belait-elevation.pmtiles) (25 MB) | 2026-12-28 |
| Brunei-Muara (`bn-bruneimuara`) | [bn-bruneimuara-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-bruneimuara-contours.pmtiles) (1 MB) | [bn-bruneimuara-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-bruneimuara-contours.gpkg.zip) (1 MB) | [bn-bruneimuara-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-bruneimuara-elevation.pmtiles) (13 MB) | 2026-12-28 |
| Temburong (`bn-temburong`) | [bn-temburong-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-temburong-contours.pmtiles) (5 MB) | [bn-temburong-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-temburong-contours.gpkg.zip) (6 MB) | [bn-temburong-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-temburong-elevation.pmtiles) (23 MB) | 2026-12-28 |
| Tutong (`bn-tutong`) | [bn-tutong-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-tutong-contours.pmtiles) (3 MB) | [bn-tutong-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-tutong-contours.gpkg.zip) (4 MB) | [bn-tutong-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bn-v1/bn-tutong-elevation.pmtiles) (17 MB) | 2026-12-28 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
