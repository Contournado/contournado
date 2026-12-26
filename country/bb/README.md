# Contour lines: Barbados

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [bb-v1](https://github.com/Contournado/contournado/releases/tag/bb-v1)
- The web page: https://contournado.com/country/bb/
- For programs: [bb.json](https://github.com/Contournado/contournado/releases/download/bb-v1/bb.json), every area and file with its size and SHA-256

The whole country, 2 MB in all, updated 2026-12-26, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Barbados (`bb-all`) | [bb-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/bb-v1/bb-all-contours.pmtiles) (1 MB) | [bb-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/bb-v1/bb-all-contours.gpkg.zip) (1 MB) | [bb-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/bb-v1/bb-all-elevation.pmtiles) (1 MB) | 2026-12-26 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
