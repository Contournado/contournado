# Contour lines: Rwanda

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [rw-v1](https://github.com/Contournado/contournado/releases/tag/rw-v1)
- The web page: https://contournado.com/country/rw/
- For programs: [rw.json](https://github.com/Contournado/contournado/releases/download/rw-v1/rw.json), every area and file with its size and SHA-256

5 districts, 387 MB in all, updated 2027-01-01, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| City of Kigali (`rw-01`) | [rw-01-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-01-contours.pmtiles) (2 MB) | [rw-01-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-01-contours.gpkg.zip) (2 MB) | [rw-01-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-01-elevation.pmtiles) (17 MB) | 2027-01-01 |
| Eastern Province (`rw-02`) | [rw-02-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-02-contours.pmtiles) (13 MB) | [rw-02-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-02-contours.gpkg.zip) (16 MB) | [rw-02-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-02-elevation.pmtiles) (52 MB) | 2027-01-01 |
| Northern Province (`rw-03`) | [rw-03-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-03-contours.pmtiles) (13 MB) | [rw-03-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-03-contours.gpkg.zip) (17 MB) | [rw-03-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-03-elevation.pmtiles) (45 MB) | 2027-01-01 |
| Southern Province (`rw-05`) | [rw-05-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-05-contours.pmtiles) (20 MB) | [rw-05-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-05-contours.gpkg.zip) (28 MB) | [rw-05-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-05-elevation.pmtiles) (56 MB) | 2027-01-01 |
| Western Province (`rw-04`) | [rw-04-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-04-contours.pmtiles) (22 MB) | [rw-04-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-04-contours.gpkg.zip) (31 MB) | [rw-04-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/rw-v1/rw-04-elevation.pmtiles) (52 MB) | 2027-01-01 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
