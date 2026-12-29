# Contour lines: Israel

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [il-v1](https://github.com/Contournado/contournado/releases/tag/il-v1)
- The web page: https://contournado.com/country/il/
- For programs: [il.json](https://github.com/Contournado/contournado/releases/download/il-v1/il.json), every area and file with its size and SHA-256

7 districts, 251 MB in all, updated 2026-12-29, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Central District (`il-m`) | [il-m-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-m-contours.pmtiles) (1 MB) | [il-m-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/il-v1/il-m-contours.gpkg.zip) (1 MB) | [il-m-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-m-elevation.pmtiles) (16 MB) | 2026-12-29 |
| Haifa (`il-ha`) | [il-ha-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-ha-contours.pmtiles) (1 MB) | [il-ha-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/il-v1/il-ha-contours.gpkg.zip) (2 MB) | [il-ha-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-ha-elevation.pmtiles) (15 MB) | 2026-12-29 |
| Jerusalem District (`il-jm`) | [il-jm-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-jm-contours.pmtiles) (2 MB) | [il-jm-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/il-v1/il-jm-contours.gpkg.zip) (2 MB) | [il-jm-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-jm-elevation.pmtiles) (18 MB) | 2026-12-29 |
| Northern District (`il-z`) | [il-z-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-z-contours.pmtiles) (5 MB) | [il-z-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/il-v1/il-z-contours.gpkg.zip) (6 MB) | [il-z-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-z-elevation.pmtiles) (28 MB) | 2026-12-29 |
| Other parts of Israel (`il-rest`) | [il-rest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-rest-contours.pmtiles) (2 MB) | [il-rest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/il-v1/il-rest-contours.gpkg.zip) (2 MB) | [il-rest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-rest-elevation.pmtiles) (19 MB) | 2026-12-29 |
| Southern District (`il-d`) | [il-d-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-d-contours.pmtiles) (21 MB) | [il-d-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/il-v1/il-d-contours.gpkg.zip) (32 MB) | [il-d-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-d-elevation.pmtiles) (68 MB) | 2026-12-29 |
| Tel Aviv (`il-ta`) | [il-ta-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-ta-contours.pmtiles) (1 MB) | [il-ta-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/il-v1/il-ta-contours.gpkg.zip) (1 MB) | [il-ta-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/il-v1/il-ta-elevation.pmtiles) (9 MB) | 2026-12-29 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
