# Contour lines: United Arab Emirates

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [ae-v1](https://github.com/Contournado/contournado/releases/tag/ae-v1)
- The web page: https://contournado.com/country/ae/
- For programs: [ae.json](https://github.com/Contournado/contournado/releases/download/ae-v1/ae.json), every area and file with its size and SHA-256

8 districts, 528 MB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Abu Dhabi (`ae-az`) | [ae-az-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-az-contours.pmtiles) (35 MB) | [ae-az-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-az-contours.gpkg.zip) (84 MB) | [ae-az-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-az-elevation.pmtiles) (127 MB) | 2026-12-31 |
| Ajman (`ae-aj`) | [ae-aj-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-aj-contours.pmtiles) (1 MB) | [ae-aj-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-aj-contours.gpkg.zip) (19 MB) | [ae-aj-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-aj-elevation.pmtiles) (23 MB) | 2026-12-31 |
| Dubai (`ae-du`) | [ae-du-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-du-contours.pmtiles) (2 MB) | [ae-du-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-du-contours.gpkg.zip) (13 MB) | [ae-du-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-du-elevation.pmtiles) (26 MB) | 2026-12-31 |
| Fujairah (`ae-fu`) | [ae-fu-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-fu-contours.pmtiles) (8 MB) | [ae-fu-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-fu-contours.gpkg.zip) (22 MB) | [ae-fu-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-fu-elevation.pmtiles) (17 MB) | 2026-12-31 |
| Other parts of United Arab Emirates (`ae-rest`) | [ae-rest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-rest-contours.pmtiles) (1 MB) | [ae-rest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-rest-contours.gpkg.zip) (1 MB) | [ae-rest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-rest-elevation.pmtiles) (11 MB) | 2026-12-31 |
| Ras al-Khaimah (`ae-rk`) | [ae-rk-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-rk-contours.pmtiles) (9 MB) | [ae-rk-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-rk-contours.gpkg.zip) (31 MB) | [ae-rk-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-rk-elevation.pmtiles) (27 MB) | 2026-12-31 |
| Sharjah (`ae-sh`) | [ae-sh-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-sh-contours.pmtiles) (4 MB) | [ae-sh-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-sh-contours.gpkg.zip) (21 MB) | [ae-sh-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-sh-elevation.pmtiles) (26 MB) | 2026-12-31 |
| Umm al-Quwain (`ae-uq`) | [ae-uq-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-uq-contours.pmtiles) (1 MB) | [ae-uq-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-uq-contours.gpkg.zip) (7 MB) | [ae-uq-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ae-v1/ae-uq-elevation.pmtiles) (13 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
