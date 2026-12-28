# Contour lines: China

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [cn-v1](https://github.com/Contournado/contournado/releases/tag/cn-v1)
- The web page: https://contournado.com/country/cn/
- For programs: [cn.json](https://github.com/Contournado/contournado/releases/download/cn-v1/cn.json), every area and file with its size and SHA-256

4 districts, 4.9 GB in all, updated 2026-12-28, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Anhui (`cn-ah`) | [cn-ah-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-ah-contours.pmtiles) (232 MB) | [cn-ah-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-ah-contours.gpkg.zip) (514 MB) | [cn-ah-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-ah-elevation.pmtiles) (383 MB) | 2026-12-28 |
| Beijing (`cn-bj`) | [cn-bj-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-bj-contours.pmtiles) (64 MB) | [cn-bj-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-bj-contours.gpkg.zip) (156 MB) | [cn-bj-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-bj-elevation.pmtiles) (111 MB) | 2026-12-28 |
| Chongqing (`cn-cq`) | [cn-cq-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-cq-contours.pmtiles) (372 MB) | [cn-cq-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-cq-contours.gpkg.zip) (858 MB) | [cn-cq-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-cq-elevation.pmtiles) (417 MB) | 2026-12-28 |
| Fujian (`cn-fj`) | [cn-fj-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-fj-contours.pmtiles) (483 MB) | [cn-fj-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-fj-contours.gpkg.zip) (953 MB) | [cn-fj-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cn-v1/cn-fj-elevation.pmtiles) (401 MB) | 2026-12-28 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
