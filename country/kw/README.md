# Contour lines: Kuwait

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [kw-v1](https://github.com/Contournado/contournado/releases/tag/kw-v1)
- The web page: https://contournado.com/country/kw/
- For programs: [kw.json](https://github.com/Contournado/contournado/releases/download/kw-v1/kw.json), every area and file with its size and SHA-256

6 districts, 74 MB in all, updated 2026-12-29, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Ahmadi (`kw-ah`) | [kw-ah-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ah-contours.pmtiles) (1 MB) | [kw-ah-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ah-contours.gpkg.zip) (2 MB) | [kw-ah-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ah-elevation.pmtiles) (13 MB) | 2026-12-29 |
| Al Asimah (`kw-ku`) | [kw-ku-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ku-contours.pmtiles) (1 MB) | [kw-ku-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ku-contours.gpkg.zip) (1 MB) | [kw-ku-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ku-elevation.pmtiles) (6 MB) | 2026-12-29 |
| Farwaniya (`kw-fa`) | [kw-fa-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-fa-contours.pmtiles) (1 MB) | [kw-fa-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-fa-contours.gpkg.zip) (1 MB) | [kw-fa-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-fa-elevation.pmtiles) (8 MB) | 2026-12-29 |
| Hawalli (`kw-ha`) | [kw-ha-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ha-contours.pmtiles) (1 MB) | [kw-ha-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ha-contours.gpkg.zip) (1 MB) | [kw-ha-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ha-elevation.pmtiles) (4 MB) | 2026-12-29 |
| Jahra (`kw-ja`) | [kw-ja-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ja-contours.pmtiles) (2 MB) | [kw-ja-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ja-contours.gpkg.zip) (4 MB) | [kw-ja-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-ja-elevation.pmtiles) (25 MB) | 2026-12-29 |
| Mubarak Al-Kabeer (`kw-mu`) | [kw-mu-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-mu-contours.pmtiles) (1 MB) | [kw-mu-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-mu-contours.gpkg.zip) (1 MB) | [kw-mu-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kw-v1/kw-mu-elevation.pmtiles) (6 MB) | 2026-12-29 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
