# Contour lines: Azerbaijan

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [az-v1](https://github.com/Contournado/contournado/releases/tag/az-v1)
- The web page: https://contournado.com/country/az/
- For programs: [az.json](https://github.com/Contournado/contournado/releases/download/az-v1/az.json), every area and file with its size and SHA-256

2 districts, 898 MB in all, updated 2026-12-28, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Contiguous Azerbaijan (`az-contiguousazerbaijan`) | [az-contiguousazerbaijan-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/az-v1/az-contiguousazerbaijan-contours.pmtiles) (161 MB) | [az-contiguousazerbaijan-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/az-v1/az-contiguousazerbaijan-contours.gpkg.zip) (347 MB) | [az-contiguousazerbaijan-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/az-v1/az-contiguousazerbaijan-elevation.pmtiles) (268 MB) | 2026-12-28 |
| Nakhchivan Autonomous Republic (`az-nakhchivanrepublic`) | [az-nakhchivanrepublic-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/az-v1/az-nakhchivanrepublic-contours.pmtiles) (18 MB) | [az-nakhchivanrepublic-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/az-v1/az-nakhchivanrepublic-contours.gpkg.zip) (51 MB) | [az-nakhchivanrepublic-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/az-v1/az-nakhchivanrepublic-elevation.pmtiles) (53 MB) | 2026-12-28 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
