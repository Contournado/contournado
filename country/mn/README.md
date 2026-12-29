# Contour lines: Mongolia

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [mn-v1](https://github.com/Contournado/contournado/releases/tag/mn-v1)
- The web page: https://contournado.com/country/mn/
- For programs: [mn.json](https://github.com/Contournado/contournado/releases/download/mn-v1/mn.json), every area and file with its size and SHA-256

9 districts, 4.7 GB in all, updated 2026-12-29, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Arkhangai (`mn-073`) | [mn-073-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-073-contours.pmtiles) (115 MB) | [mn-073-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-073-contours.gpkg.zip) (215 MB) | [mn-073-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-073-elevation.pmtiles) (239 MB) | 2026-12-29 |
| Bayan-Ölgii (`mn-071`) | [mn-071-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-071-contours.pmtiles) (133 MB) | [mn-071-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-071-contours.gpkg.zip) (267 MB) | [mn-071-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-071-elevation.pmtiles) (249 MB) | 2026-12-29 |
| Bayankhongor (`mn-069`) | [mn-069-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-069-contours.pmtiles) (149 MB) | [mn-069-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-069-contours.gpkg.zip) (270 MB) | [mn-069-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-069-elevation.pmtiles) (347 MB) | 2026-12-29 |
| Bulgan (`mn-067`) | [mn-067-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-067-contours.pmtiles) (114 MB) | [mn-067-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-067-contours.gpkg.zip) (210 MB) | [mn-067-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-067-elevation.pmtiles) (218 MB) | 2026-12-29 |
| Darkhan-Uul (`mn-037`) | [mn-037-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-037-contours.pmtiles) (8 MB) | [mn-037-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-037-contours.gpkg.zip) (24 MB) | [mn-037-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-037-elevation.pmtiles) (45 MB) | 2026-12-29 |
| Dornod (`mn-061`) | [mn-061-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-061-contours.pmtiles) (65 MB) | [mn-061-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-061-contours.gpkg.zip) (115 MB) | [mn-061-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-061-elevation.pmtiles) (316 MB) | 2026-12-29 |
| Dornogovi (`mn-063`) | [mn-063-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-063-contours.pmtiles) (47 MB) | [mn-063-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-063-contours.gpkg.zip) (82 MB) | [mn-063-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-063-elevation.pmtiles) (242 MB) | 2026-12-29 |
| Dundgovi (`mn-059`) | [mn-059-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-059-contours.pmtiles) (37 MB) | [mn-059-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-059-contours.gpkg.zip) (62 MB) | [mn-059-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-059-elevation.pmtiles) (185 MB) | 2026-12-29 |
| Govi-Altai (`mn-065`) | [mn-065-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-065-contours.pmtiles) (200 MB) | [mn-065-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-065-contours.gpkg.zip) (346 MB) | [mn-065-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/mn-v1/mn-065-elevation.pmtiles) (404 MB) | 2026-12-29 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
