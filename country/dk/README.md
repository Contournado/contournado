# Contour lines: Denmark

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [dk-v1](https://github.com/Contournado/contournado/releases/tag/dk-v1)
- The web page: https://contournado.com/country/dk/
- For programs: [dk.json](https://github.com/Contournado/contournado/releases/download/dk-v1/dk.json), every area and file with its size and SHA-256

5 districts, 255 MB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Hovedstaden (`dk-84`) | [dk-84-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-84-contours.pmtiles) (2 MB) | [dk-84-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-84-contours.gpkg.zip) (3 MB) | [dk-84-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-84-elevation.pmtiles) (19 MB) | 2026-12-25 |
| Midtjylland (`dk-82`) | [dk-82-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-82-contours.pmtiles) (9 MB) | [dk-82-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-82-contours.gpkg.zip) (13 MB) | [dk-82-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-82-elevation.pmtiles) (58 MB) | 2026-12-25 |
| Nordjylland (`dk-81`) | [dk-81-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-81-contours.pmtiles) (5 MB) | [dk-81-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-81-contours.gpkg.zip) (8 MB) | [dk-81-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-81-elevation.pmtiles) (37 MB) | 2026-12-25 |
| Sjælland (`dk-85`) | [dk-85-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-85-contours.pmtiles) (4 MB) | [dk-85-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-85-contours.gpkg.zip) (6 MB) | [dk-85-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-85-elevation.pmtiles) (28 MB) | 2026-12-25 |
| Syddanmark (`dk-83`) | [dk-83-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-83-contours.pmtiles) (7 MB) | [dk-83-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-83-contours.gpkg.zip) (10 MB) | [dk-83-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dk-v1/dk-83-elevation.pmtiles) (48 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
