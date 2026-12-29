# Contour lines: Myanmar

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [mm-v1](https://github.com/Contournado/contournado/releases/tag/mm-v1)
- The web page: https://contournado.com/country/mm/
- For programs: [mm.json](https://github.com/Contournado/contournado/releases/download/mm-v1/mm.json), every area and file with its size and SHA-256

7 districts, 2.9 GB in all, updated 2026-12-29, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Ayeyarwady (`mm-07`) | [mm-07-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-07-contours.pmtiles) (20 MB) | [mm-07-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-07-contours.gpkg.zip) (31 MB) | [mm-07-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-07-elevation.pmtiles) (62 MB) | 2026-12-29 |
| Bago (`mm-02`) | [mm-02-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-02-contours.pmtiles) (191 MB) | [mm-02-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-02-contours.gpkg.zip) (298 MB) | [mm-02-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-02-elevation.pmtiles) (287 MB) | 2026-12-29 |
| Kachin (`mm-11`) | [mm-11-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-11-contours.pmtiles) (362 MB) | [mm-11-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-11-contours.gpkg.zip) (549 MB) | [mm-11-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-11-elevation.pmtiles) (357 MB) | 2026-12-29 |
| Kayin (`mm-13`) | [mm-13-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-13-contours.pmtiles) (2 MB) | [mm-13-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-13-contours.gpkg.zip) (1 MB) | [mm-13-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-13-elevation.pmtiles) (45 MB) | 2026-12-29 |
| Magway (`mm-03`) | [mm-03-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-03-contours.pmtiles) (68 MB) | [mm-03-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-03-contours.gpkg.zip) (98 MB) | [mm-03-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-03-elevation.pmtiles) (178 MB) | 2026-12-29 |
| Mandalay (`mm-04`) | [mm-04-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-04-contours.pmtiles) (64 MB) | [mm-04-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-04-contours.gpkg.zip) (90 MB) | [mm-04-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-04-elevation.pmtiles) (167 MB) | 2026-12-29 |
| Mon (`mm-15`) | [mm-15-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-15-contours.pmtiles) (11 MB) | [mm-15-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-15-contours.gpkg.zip) (15 MB) | [mm-15-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mm-v1/mm-15-elevation.pmtiles) (41 MB) | 2026-12-29 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
