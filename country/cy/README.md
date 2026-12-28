# Contour lines: Cyprus

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [cy-v1](https://github.com/Contournado/contournado/releases/tag/cy-v1)
- The web page: https://contournado.com/country/cy/
- For programs: [cy.json](https://github.com/Contournado/contournado/releases/download/cy-v1/cy.json), every area and file with its size and SHA-256

6 districts, 194 MB in all, updated 2026-12-28, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Famagusta (`cy-04`) | [cy-04-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-04-contours.pmtiles) (2 MB) | [cy-04-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-04-contours.gpkg.zip) (5 MB) | [cy-04-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-04-elevation.pmtiles) (10 MB) | 2026-12-28 |
| Kyrenia (`cy-06`) | [cy-06-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-06-contours.pmtiles) (2 MB) | [cy-06-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-06-contours.gpkg.zip) (3 MB) | [cy-06-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-06-elevation.pmtiles) (9 MB) | 2026-12-28 |
| Larnaca (`cy-03`) | [cy-03-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-03-contours.pmtiles) (3 MB) | [cy-03-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-03-contours.gpkg.zip) (9 MB) | [cy-03-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-03-elevation.pmtiles) (13 MB) | 2026-12-28 |
| Limassol (`cy-02`) | [cy-02-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-02-contours.pmtiles) (5 MB) | [cy-02-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-02-contours.gpkg.zip) (21 MB) | [cy-02-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-02-elevation.pmtiles) (18 MB) | 2026-12-28 |
| Nicosia (`cy-01`) | [cy-01-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-01-contours.pmtiles) (9 MB) | [cy-01-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-01-contours.gpkg.zip) (25 MB) | [cy-01-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-01-elevation.pmtiles) (20 MB) | 2026-12-28 |
| Paphos (`cy-05`) | [cy-05-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-05-contours.pmtiles) (6 MB) | [cy-05-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-05-contours.gpkg.zip) (20 MB) | [cy-05-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cy-v1/cy-05-elevation.pmtiles) (14 MB) | 2026-12-28 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
