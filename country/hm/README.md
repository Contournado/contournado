# Contour lines: Heard Island and McDonald Islands

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [hm-v1](https://github.com/Contournado/contournado/releases/tag/hm-v1)
- The web page: https://contournado.com/country/hm/
- For programs: [hm.json](https://github.com/Contournado/contournado/releases/download/hm-v1/hm.json), every area and file with its size and SHA-256

The whole country, 5 MB in all, updated 2026-12-27, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Heard Island and McDonald Islands (`hm-all`) | [hm-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/hm-v1/hm-all-contours.pmtiles) (1 MB) | [hm-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/hm-v1/hm-all-contours.gpkg.zip) (2 MB) | [hm-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/hm-v1/hm-all-elevation.pmtiles) (2 MB) | 2026-12-27 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
