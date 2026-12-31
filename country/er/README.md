# Contour lines: Eritrea

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [er-v1](https://github.com/Contournado/contournado/releases/tag/er-v1)
- The web page: https://contournado.com/country/er/
- For programs: [er.json](https://github.com/Contournado/contournado/releases/download/er-v1/er.json), every area and file with its size and SHA-256

6 districts, 1.4 GB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Anseba Region (`er-an`) | [er-an-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-an-contours.pmtiles) (59 MB) | [er-an-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/er-v1/er-an-contours.gpkg.zip) (160 MB) | [er-an-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-an-elevation.pmtiles) (103 MB) | 2026-12-31 |
| Debub Region (`er-du`) | [er-du-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-du-contours.pmtiles) (29 MB) | [er-du-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/er-v1/er-du-contours.gpkg.zip) (97 MB) | [er-du-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-du-elevation.pmtiles) (65 MB) | 2026-12-31 |
| Gash-Barka Region (`er-gb`) | [er-gb-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-gb-contours.pmtiles) (46 MB) | [er-gb-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/er-v1/er-gb-contours.gpkg.zip) (131 MB) | [er-gb-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-gb-elevation.pmtiles) (112 MB) | 2026-12-31 |
| Maekel Region (`er-ma`) | [er-ma-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-ma-contours.pmtiles) (4 MB) | [er-ma-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/er-v1/er-ma-contours.gpkg.zip) (25 MB) | [er-ma-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-ma-elevation.pmtiles) (26 MB) | 2026-12-31 |
| Northen Red Sea Region (`er-sk`) | [er-sk-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-sk-contours.pmtiles) (76 MB) | [er-sk-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/er-v1/er-sk-contours.gpkg.zip) (195 MB) | [er-sk-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-sk-elevation.pmtiles) (117 MB) | 2026-12-31 |
| Southern Red Sea Region (`er-dk`) | [er-dk-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-dk-contours.pmtiles) (27 MB) | [er-dk-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/er-v1/er-dk-contours.gpkg.zip) (59 MB) | [er-dk-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/er-v1/er-dk-elevation.pmtiles) (65 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
