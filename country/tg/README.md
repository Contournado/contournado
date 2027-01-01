# Contour lines: Togo

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [tg-v1](https://github.com/Contournado/contournado/releases/tag/tg-v1)
- The web page: https://contournado.com/country/tg/
- For programs: [tg.json](https://github.com/Contournado/contournado/releases/download/tg-v1/tg.json), every area and file with its size and SHA-256

5 districts, 348 MB in all, updated 2027-01-01, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Centrale Region (`tg-c`) | [tg-c-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-c-contours.pmtiles) (11 MB) | [tg-c-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-c-contours.gpkg.zip) (34 MB) | [tg-c-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-c-elevation.pmtiles) (51 MB) | 2027-01-01 |
| Kara Region (`tg-k`) | [tg-k-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-k-contours.pmtiles) (8 MB) | [tg-k-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-k-contours.gpkg.zip) (20 MB) | [tg-k-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-k-elevation.pmtiles) (46 MB) | 2027-01-01 |
| Maritime Region (`tg-m`) | [tg-m-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-m-contours.pmtiles) (2 MB) | [tg-m-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-m-contours.gpkg.zip) (6 MB) | [tg-m-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-m-elevation.pmtiles) (23 MB) | 2027-01-01 |
| Plateaux Region (`tg-p`) | [tg-p-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-p-contours.pmtiles) (13 MB) | [tg-p-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-p-contours.gpkg.zip) (35 MB) | [tg-p-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-p-elevation.pmtiles) (54 MB) | 2027-01-01 |
| Savanes Region (`tg-s`) | [tg-s-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-s-contours.pmtiles) (3 MB) | [tg-s-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-s-contours.gpkg.zip) (8 MB) | [tg-s-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tg-v1/tg-s-elevation.pmtiles) (33 MB) | 2027-01-01 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
