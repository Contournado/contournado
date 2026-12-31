# Contour lines: Turkmenistan

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [tm-v1](https://github.com/Contournado/contournado/releases/tag/tm-v1)
- The web page: https://contournado.com/country/tm/
- For programs: [tm.json](https://github.com/Contournado/contournado/releases/download/tm-v1/tm.json), every area and file with its size and SHA-256

6 districts, 2.3 GB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Ahal (`tm-a`) | [tm-a-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-a-contours.pmtiles) (69 MB) | [tm-a-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-a-contours.gpkg.zip) (180 MB) | [tm-a-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-a-elevation.pmtiles) (273 MB) | 2026-12-31 |
| Ashgabat (`tm-s`) | [tm-s-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-s-contours.pmtiles) (3 MB) | [tm-s-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-s-contours.gpkg.zip) (18 MB) | [tm-s-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-s-elevation.pmtiles) (25 MB) | 2026-12-31 |
| Balkan (`tm-b`) | [tm-b-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-b-contours.pmtiles) (90 MB) | [tm-b-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-b-contours.gpkg.zip) (171 MB) | [tm-b-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-b-elevation.pmtiles) (247 MB) | 2026-12-31 |
| Daşoguz (`tm-d`) | [tm-d-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-d-contours.pmtiles) (37 MB) | [tm-d-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-d-contours.gpkg.zip) (78 MB) | [tm-d-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-d-elevation.pmtiles) (180 MB) | 2026-12-31 |
| Lebap (`tm-l`) | [tm-l-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-l-contours.pmtiles) (55 MB) | [tm-l-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-l-contours.gpkg.zip) (128 MB) | [tm-l-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-l-elevation.pmtiles) (255 MB) | 2026-12-31 |
| Mary (`tm-m`) | [tm-m-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-m-contours.pmtiles) (73 MB) | [tm-m-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-m-contours.gpkg.zip) (165 MB) | [tm-m-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tm-v1/tm-m-elevation.pmtiles) (246 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
