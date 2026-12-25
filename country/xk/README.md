# Contour lines: Kosovo

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [xk-v1](https://github.com/Contournado/contournado/releases/tag/xk-v1)
- The web page: https://contournado.com/country/xk/
- For programs: [xk.json](https://github.com/Contournado/contournado/releases/download/xk-v1/xk.json), every area and file with its size and SHA-256

7 districts, 442 MB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| District of Ferizaj (`xk-ferizaj`) | [xk-ferizaj-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-ferizaj-contours.pmtiles) (4 MB) | [xk-ferizaj-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-ferizaj-contours.gpkg.zip) (14 MB) | [xk-ferizaj-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-ferizaj-elevation.pmtiles) (22 MB) | 2026-12-25 |
| District of Gjakova (`xk-gjakova`) | [xk-gjakova-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-gjakova-contours.pmtiles) (4 MB) | [xk-gjakova-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-gjakova-contours.gpkg.zip) (16 MB) | [xk-gjakova-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-gjakova-elevation.pmtiles) (27 MB) | 2026-12-25 |
| District of Gjilan (`xk-gjilan`) | [xk-gjilan-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-gjilan-contours.pmtiles) (5 MB) | [xk-gjilan-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-gjilan-contours.gpkg.zip) (20 MB) | [xk-gjilan-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-gjilan-elevation.pmtiles) (28 MB) | 2026-12-25 |
| District of Mitrovica (`xk-mitrovica`) | [xk-mitrovica-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-mitrovica-contours.pmtiles) (9 MB) | [xk-mitrovica-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-mitrovica-contours.gpkg.zip) (30 MB) | [xk-mitrovica-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-mitrovica-elevation.pmtiles) (36 MB) | 2026-12-25 |
| District of Peja (`xk-peja`) | [xk-peja-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-peja-contours.pmtiles) (5 MB) | [xk-peja-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-peja-contours.gpkg.zip) (29 MB) | [xk-peja-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-peja-elevation.pmtiles) (39 MB) | 2026-12-25 |
| District of Prishtina (`xk-prishtina`) | [xk-prishtina-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-prishtina-contours.pmtiles) (7 MB) | [xk-prishtina-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-prishtina-contours.gpkg.zip) (35 MB) | [xk-prishtina-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-prishtina-elevation.pmtiles) (42 MB) | 2026-12-25 |
| District of Prizren (`xk-prizren`) | [xk-prizren-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-prizren-contours.pmtiles) (7 MB) | [xk-prizren-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-prizren-contours.gpkg.zip) (26 MB) | [xk-prizren-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/xk-v1/xk-prizren-elevation.pmtiles) (35 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
