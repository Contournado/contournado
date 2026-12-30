# Contour lines: Saudi Arabia

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [sa-v1](https://github.com/Contournado/contournado/releases/tag/sa-v1)
- The web page: https://contournado.com/country/sa/
- For programs: [sa.json](https://github.com/Contournado/contournado/releases/download/sa-v1/sa.json), every area and file with its size and SHA-256

3 districts, 1.4 GB in all, updated 2026-12-30, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Al Bahah Region (`sa-11`) | [sa-11-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sa-v1/sa-11-contours.pmtiles) (27 MB) | [sa-11-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sa-v1/sa-11-contours.gpkg.zip) (60 MB) | [sa-11-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sa-v1/sa-11-elevation.pmtiles) (53 MB) | 2026-12-29 |
| Al Jawf Region (`sa-12`) | [sa-12-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sa-v1/sa-12-contours.pmtiles) (37 MB) | [sa-12-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sa-v1/sa-12-contours.gpkg.zip) (78 MB) | [sa-12-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sa-v1/sa-12-elevation.pmtiles) (179 MB) | 2026-12-29 |
| Al Madinah Region (`sa-03`) | [sa-03-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sa-v1/sa-03-contours.pmtiles) (209 MB) | [sa-03-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sa-v1/sa-03-contours.gpkg.zip) (421 MB) | [sa-03-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sa-v1/sa-03-elevation.pmtiles) (324 MB) | 2026-12-30 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
