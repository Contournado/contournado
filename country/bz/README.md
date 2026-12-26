# Contour lines: Belize

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [bz-v1](https://github.com/Contournado/contournado/releases/tag/bz-v1)
- The web page: https://contournado.com/country/bz/
- For programs: [bz.json](https://github.com/Contournado/contournado/releases/download/bz-v1/bz.json), every area and file with its size and SHA-256

7 districts, 251 MB in all, updated 2026-12-26, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Belize (`bz-bz`) | [bz-bz-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-bz-contours.pmtiles) (2 MB) | [bz-bz-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-bz-contours.gpkg.zip) (3 MB) | [bz-bz-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-bz-elevation.pmtiles) (20 MB) | 2026-12-26 |
| Cayo (`bz-cy`) | [bz-cy-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-cy-contours.pmtiles) (13 MB) | [bz-cy-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-cy-contours.gpkg.zip) (19 MB) | [bz-cy-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-cy-elevation.pmtiles) (36 MB) | 2026-12-26 |
| Corozal (`bz-czl`) | [bz-czl-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-czl-contours.pmtiles) (1 MB) | [bz-czl-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-czl-contours.gpkg.zip) (1 MB) | [bz-czl-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-czl-elevation.pmtiles) (17 MB) | 2026-12-26 |
| Orange Walk (`bz-ow`) | [bz-ow-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-ow-contours.pmtiles) (3 MB) | [bz-ow-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-ow-contours.gpkg.zip) (5 MB) | [bz-ow-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-ow-elevation.pmtiles) (26 MB) | 2026-12-26 |
| Other parts of Belize (`bz-rest`) | [bz-rest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-rest-contours.pmtiles) (1 MB) | [bz-rest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-rest-contours.gpkg.zip) (1 MB) | [bz-rest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-rest-elevation.pmtiles) (16 MB) | 2026-12-26 |
| Stann Creek (`bz-sc`) | [bz-sc-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-sc-contours.pmtiles) (6 MB) | [bz-sc-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-sc-contours.gpkg.zip) (8 MB) | [bz-sc-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-sc-elevation.pmtiles) (19 MB) | 2026-12-26 |
| Toledo (`bz-tol`) | [bz-tol-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-tol-contours.pmtiles) (9 MB) | [bz-tol-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-tol-contours.gpkg.zip) (13 MB) | [bz-tol-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bz-v1/bz-tol-elevation.pmtiles) (34 MB) | 2026-12-26 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
