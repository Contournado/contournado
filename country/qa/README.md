# Contour lines: Qatar

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [qa-v1](https://github.com/Contournado/contournado/releases/tag/qa-v1)
- The web page: https://contournado.com/country/qa/
- For programs: [qa.json](https://github.com/Contournado/contournado/releases/download/qa-v1/qa.json), every area and file with its size and SHA-256

8 districts, 73 MB in all, updated 2026-12-29, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Al Daayen (`qa-za`) | [qa-za-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-za-contours.pmtiles) (1 MB) | [qa-za-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-za-contours.gpkg.zip) (1 MB) | [qa-za-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-za-elevation.pmtiles) (5 MB) | 2026-12-29 |
| Al Khor and Al Thakhira (`qa-kh`) | [qa-kh-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-kh-contours.pmtiles) (1 MB) | [qa-kh-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-kh-contours.gpkg.zip) (1 MB) | [qa-kh-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-kh-elevation.pmtiles) (6 MB) | 2026-12-29 |
| Al Rayyan (`qa-ra`) | [qa-ra-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-ra-contours.pmtiles) (1 MB) | [qa-ra-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-ra-contours.gpkg.zip) (1 MB) | [qa-ra-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-ra-elevation.pmtiles) (17 MB) | 2026-12-29 |
| Al Shamal (`qa-ms`) | [qa-ms-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-ms-contours.pmtiles) (1 MB) | [qa-ms-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-ms-contours.gpkg.zip) (1 MB) | [qa-ms-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-ms-elevation.pmtiles) (4 MB) | 2026-12-29 |
| Al Sheehaniya (`qa-sh`) | [qa-sh-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-sh-contours.pmtiles) (1 MB) | [qa-sh-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-sh-contours.gpkg.zip) (1 MB) | [qa-sh-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-sh-elevation.pmtiles) (12 MB) | 2026-12-29 |
| Al Wakra (`qa-wa`) | [qa-wa-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-wa-contours.pmtiles) (1 MB) | [qa-wa-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-wa-contours.gpkg.zip) (1 MB) | [qa-wa-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-wa-elevation.pmtiles) (12 MB) | 2026-12-29 |
| Doha (`qa-da`) | [qa-da-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-da-contours.pmtiles) (1 MB) | [qa-da-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-da-contours.gpkg.zip) (1 MB) | [qa-da-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-da-elevation.pmtiles) (4 MB) | 2026-12-29 |
| Umm Slal (`qa-us`) | [qa-us-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-us-contours.pmtiles) (1 MB) | [qa-us-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-us-contours.gpkg.zip) (1 MB) | [qa-us-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/qa-v1/qa-us-elevation.pmtiles) (7 MB) | 2026-12-29 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
