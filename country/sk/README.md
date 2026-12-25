# Contour lines: Slovakia

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [sk-v1](https://github.com/Contournado/contournado/releases/tag/sk-v1)
- The web page: https://contournado.com/country/sk/
- For programs: [sk.json](https://github.com/Contournado/contournado/releases/download/sk-v1/sk.json), every area and file with its size and SHA-256

8 districts, 1.0 GB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Region of Banská Bystrica (`sk-bc`) | [sk-bc-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-bc-contours.pmtiles) (32 MB) | [sk-bc-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-bc-contours.gpkg.zip) (73 MB) | [sk-bc-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-bc-elevation.pmtiles) (85 MB) | 2026-12-25 |
| Region of Bratislava (`sk-bl`) | [sk-bl-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-bl-contours.pmtiles) (2 MB) | [sk-bl-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-bl-contours.gpkg.zip) (6 MB) | [sk-bl-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-bl-elevation.pmtiles) (23 MB) | 2026-12-25 |
| Region of Košice (`sk-ki`) | [sk-ki-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-ki-contours.pmtiles) (16 MB) | [sk-ki-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-ki-contours.gpkg.zip) (43 MB) | [sk-ki-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-ki-elevation.pmtiles) (71 MB) | 2026-12-25 |
| Region of Nitra (`sk-ni`) | [sk-ni-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-ni-contours.pmtiles) (7 MB) | [sk-ni-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-ni-contours.gpkg.zip) (22 MB) | [sk-ni-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-ni-elevation.pmtiles) (55 MB) | 2026-12-25 |
| Region of Prešov (`sk-pv`) | [sk-pv-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-pv-contours.pmtiles) (30 MB) | [sk-pv-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-pv-contours.gpkg.zip) (86 MB) | [sk-pv-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-pv-elevation.pmtiles) (101 MB) | 2026-12-25 |
| Region of Trenčín (`sk-tc`) | [sk-tc-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-tc-contours.pmtiles) (15 MB) | [sk-tc-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-tc-contours.gpkg.zip) (41 MB) | [sk-tc-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-tc-elevation.pmtiles) (56 MB) | 2026-12-25 |
| Region of Trnava (`sk-ta`) | [sk-ta-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-ta-contours.pmtiles) (4 MB) | [sk-ta-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-ta-contours.gpkg.zip) (10 MB) | [sk-ta-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-ta-elevation.pmtiles) (36 MB) | 2026-12-25 |
| Region of Žilina (`sk-zi`) | [sk-zi-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-zi-contours.pmtiles) (30 MB) | [sk-zi-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-zi-contours.gpkg.zip) (77 MB) | [sk-zi-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sk-v1/sk-zi-elevation.pmtiles) (81 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
