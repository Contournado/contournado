# Contour lines: Somaliland

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [xs-v1](https://github.com/Contournado/contournado/releases/tag/xs-v1)
- The web page: https://contournado.com/country/xs/
- For programs: [xs.json](https://github.com/Contournado/contournado/releases/download/xs-v1/xs.json), every area and file with its size and SHA-256

The whole country, 509 MB in all, updated 2027-01-01, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Somaliland (`xs-all`) | [xs-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/xs-v1/xs-all-contours.pmtiles) (115 MB) | [xs-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/xs-v1/xs-all-contours.gpkg.zip) (176 MB) | [xs-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/xs-v1/xs-all-elevation.pmtiles) (219 MB) | 2027-01-01 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
