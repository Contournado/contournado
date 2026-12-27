# Contour lines: Trinidad and Tobago

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [tt-v1](https://github.com/Contournado/contournado/releases/tag/tt-v1)
- The web page: https://contournado.com/country/tt/
- For programs: [tt.json](https://github.com/Contournado/contournado/releases/download/tt-v1/tt.json), every area and file with its size and SHA-256

The whole country, 36 MB in all, updated 2026-12-27, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Trinidad and Tobago (`tt-all`) | [tt-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tt-v1/tt-all-contours.pmtiles) (8 MB) | [tt-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tt-v1/tt-all-contours.gpkg.zip) (14 MB) | [tt-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tt-v1/tt-all-elevation.pmtiles) (14 MB) | 2026-12-27 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
