# Contour lines: New Caledonia

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [nc-v1](https://github.com/Contournado/contournado/releases/tag/nc-v1)
- The web page: https://contournado.com/country/nc/
- For programs: [nc.json](https://github.com/Contournado/contournado/releases/download/nc-v1/nc.json), every area and file with its size and SHA-256

The whole country, 174 MB in all, updated 2026-12-27, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| New Caledonia (`nc-all`) | [nc-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/nc-v1/nc-all-contours.pmtiles) (52 MB) | [nc-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/nc-v1/nc-all-contours.gpkg.zip) (85 MB) | [nc-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/nc-v1/nc-all-elevation.pmtiles) (36 MB) | 2026-12-27 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
