# Contour lines: Germany

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [de-v1](https://github.com/Contournado/contournado/releases/tag/de-v1)
- The web page: https://contournado.com/country/de/
- For programs: [de.json](https://github.com/Contournado/contournado/releases/download/de-v1/de.json), every area and file with its size and SHA-256

5 districts, 1.1 GB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Baden-Württemberg (`de-bw`) | [de-bw-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/de-v1/de-bw-contours.pmtiles) (61 MB) | [de-bw-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/de-v1/de-bw-contours.gpkg.zip) (84 MB) | [de-bw-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/de-v1/de-bw-elevation.pmtiles) (165 MB) | 2026-12-25 |
| Bayern (`de-by`) | [de-by-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/de-v1/de-by-contours.pmtiles) (114 MB) | [de-by-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/de-v1/de-by-contours.gpkg.zip) (148 MB) | [de-by-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/de-v1/de-by-elevation.pmtiles) (353 MB) | 2026-12-25 |
| Berlin (`de-be`) | [de-be-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/de-v1/de-be-contours.pmtiles) (1 MB) | [de-be-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/de-v1/de-be-contours.gpkg.zip) (1 MB) | [de-be-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/de-v1/de-be-elevation.pmtiles) (15 MB) | 2026-12-25 |
| Brandenburg (`de-bb`) | [de-bb-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/de-v1/de-bb-contours.pmtiles) (15 MB) | [de-bb-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/de-v1/de-bb-contours.gpkg.zip) (21 MB) | [de-bb-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/de-v1/de-bb-elevation.pmtiles) (118 MB) | 2026-12-25 |
| Bremen (`de-hb`) | [de-hb-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/de-v1/de-hb-contours.pmtiles) (1 MB) | [de-hb-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/de-v1/de-hb-contours.gpkg.zip) (1 MB) | [de-hb-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/de-v1/de-hb-elevation.pmtiles) (12 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
