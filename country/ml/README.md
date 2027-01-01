# Contour lines: Mali

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [ml-v1](https://github.com/Contournado/contournado/releases/tag/ml-v1)
- The web page: https://contournado.com/country/ml/
- For programs: [ml.json](https://github.com/Contournado/contournado/releases/download/ml-v1/ml.json), every area and file with its size and SHA-256

9 districts, 2.5 GB in all, updated 2027-01-01, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Bamako (`ml-bko`) | [ml-bko-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-bko-contours.pmtiles) (1 MB) | [ml-bko-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-bko-contours.gpkg.zip) (1 MB) | [ml-bko-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-bko-elevation.pmtiles) (10 MB) | 2027-01-01 |
| Gao (`ml-7`) | [ml-7-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-7-contours.pmtiles) (35 MB) | [ml-7-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-7-contours.gpkg.zip) (51 MB) | [ml-7-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-7-elevation.pmtiles) (216 MB) | 2027-01-01 |
| Kayes (`ml-1`) | [ml-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-1-contours.pmtiles) (63 MB) | [ml-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-1-contours.gpkg.zip) (92 MB) | [ml-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-1-elevation.pmtiles) (209 MB) | 2027-01-01 |
| Kidal (`ml-8`) | [ml-8-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-8-contours.pmtiles) (33 MB) | [ml-8-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-8-contours.gpkg.zip) (47 MB) | [ml-8-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-8-elevation.pmtiles) (194 MB) | 2027-01-01 |
| Koulikouro (`ml-2`) | [ml-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-2-contours.pmtiles) (27 MB) | [ml-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-2-contours.gpkg.zip) (37 MB) | [ml-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-2-elevation.pmtiles) (157 MB) | 2027-01-01 |
| Mopti (`ml-5`) | [ml-5-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-5-contours.pmtiles) (16 MB) | [ml-5-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-5-contours.gpkg.zip) (23 MB) | [ml-5-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-5-elevation.pmtiles) (110 MB) | 2027-01-01 |
| Segou (`ml-4`) | [ml-4-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-4-contours.pmtiles) (8 MB) | [ml-4-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-4-contours.gpkg.zip) (11 MB) | [ml-4-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-4-elevation.pmtiles) (94 MB) | 2027-01-01 |
| Sikasso (`ml-3`) | [ml-3-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-3-contours.pmtiles) (26 MB) | [ml-3-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-3-contours.gpkg.zip) (37 MB) | [ml-3-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-3-elevation.pmtiles) (150 MB) | 2027-01-01 |
| Tombouctou (`ml-6`) | [ml-6-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-6-contours.pmtiles) (126 MB) | [ml-6-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-6-contours.gpkg.zip) (193 MB) | [ml-6-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ml-v1/ml-6-elevation.pmtiles) (572 MB) | 2027-01-01 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
