# Contour lines: Tajikistan

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [tj-v1](https://github.com/Contournado/contournado/releases/tag/tj-v1)
- The web page: https://contournado.com/country/tj/
- For programs: [tj.json](https://github.com/Contournado/contournado/releases/download/tj-v1/tj.json), every area and file with its size and SHA-256

5 districts, 3.2 GB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Districts of Republican Subordination (`tj-ra`) | [tj-ra-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-ra-contours.pmtiles) (176 MB) | [tj-ra-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-ra-contours.gpkg.zip) (424 MB) | [tj-ra-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-ra-elevation.pmtiles) (210 MB) | 2026-12-30 |
| Dushanbe (`tj-du`) | [tj-du-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-du-contours.pmtiles) (1 MB) | [tj-du-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-du-contours.gpkg.zip) (22 MB) | [tj-du-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-du-elevation.pmtiles) (27 MB) | 2026-12-30 |
| Gorno-Badakhshan Autonomous Region (`tj-gb`) | [tj-gb-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-gb-contours.pmtiles) (334 MB) | [tj-gb-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-gb-contours.gpkg.zip) (671 MB) | [tj-gb-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-gb-elevation.pmtiles) (328 MB) | 2026-12-30 |
| Khatlon Region (`tj-kt`) | [tj-kt-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-kt-contours.pmtiles) (77 MB) | [tj-kt-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-kt-contours.gpkg.zip) (189 MB) | [tj-kt-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-kt-elevation.pmtiles) (138 MB) | 2026-12-30 |
| Sughd Region (`tj-su`) | [tj-su-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-su-contours.pmtiles) (125 MB) | [tj-su-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-su-contours.gpkg.zip) (319 MB) | [tj-su-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tj-v1/tj-su-elevation.pmtiles) (192 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
