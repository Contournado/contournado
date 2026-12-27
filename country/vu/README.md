# Contour lines: Vanuatu

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [vu-v1](https://github.com/Contournado/contournado/releases/tag/vu-v1)
- The web page: https://contournado.com/country/vu/
- For programs: [vu.json](https://github.com/Contournado/contournado/releases/download/vu-v1/vu.json), every area and file with its size and SHA-256

6 districts, 123 MB in all, updated 2026-12-27, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Malampa (`vu-map`) | [vu-map-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-map-contours.pmtiles) (7 MB) | [vu-map-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-map-contours.gpkg.zip) (13 MB) | [vu-map-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-map-elevation.pmtiles) (9 MB) | 2026-12-27 |
| Penama (`vu-pam`) | [vu-pam-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-pam-contours.pmtiles) (3 MB) | [vu-pam-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-pam-contours.gpkg.zip) (7 MB) | [vu-pam-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-pam-elevation.pmtiles) (5 MB) | 2026-12-27 |
| Sanma (`vu-sam`) | [vu-sam-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-sam-contours.pmtiles) (12 MB) | [vu-sam-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-sam-contours.gpkg.zip) (20 MB) | [vu-sam-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-sam-elevation.pmtiles) (10 MB) | 2026-12-27 |
| Shefa Province (`vu-see`) | [vu-see-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-see-contours.pmtiles) (3 MB) | [vu-see-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-see-contours.gpkg.zip) (6 MB) | [vu-see-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-see-elevation.pmtiles) (5 MB) | 2026-12-27 |
| Tafea (`vu-tae`) | [vu-tae-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-tae-contours.pmtiles) (4 MB) | [vu-tae-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-tae-contours.gpkg.zip) (7 MB) | [vu-tae-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-tae-elevation.pmtiles) (4 MB) | 2026-12-27 |
| Torba (`vu-tob`) | [vu-tob-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-tob-contours.pmtiles) (2 MB) | [vu-tob-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-tob-contours.gpkg.zip) (3 MB) | [vu-tob-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/vu-v1/vu-tob-elevation.pmtiles) (2 MB) | 2026-12-27 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
