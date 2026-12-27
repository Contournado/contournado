# Contour lines: United States Minor Outlying Islands

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [um-v1](https://github.com/Contournado/contournado/releases/tag/um-v1)
- The web page: https://contournado.com/country/um/
- For programs: [um.json](https://github.com/Contournado/contournado/releases/download/um-v1/um.json), every area and file with its size and SHA-256

The whole country, 1 MB in all, updated 2026-12-27, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| United States Minor Outlying Islands, part 1 (`um-all-1`) | [um-all-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/um-v1/um-all-1-contours.pmtiles) (1 MB) | [um-all-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/um-v1/um-all-1-contours.gpkg.zip) (1 MB) | [um-all-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/um-v1/um-all-1-elevation.pmtiles) (1 MB) | 2026-12-27 |
| United States Minor Outlying Islands, part 2 (`um-all-2`) | [um-all-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/um-v1/um-all-2-contours.pmtiles) (1 MB) | [um-all-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/um-v1/um-all-2-contours.gpkg.zip) (1 MB) | [um-all-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/um-v1/um-all-2-elevation.pmtiles) (1 MB) | 2026-12-27 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
