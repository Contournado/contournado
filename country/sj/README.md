# Contour lines: Svalbard and Jan Mayen

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [sj-v1](https://github.com/Contournado/contournado/releases/tag/sj-v1)
- The web page: https://contournado.com/country/sj/
- For programs: [sj.json](https://github.com/Contournado/contournado/releases/download/sj-v1/sj.json), every area and file with its size and SHA-256

The whole country, 1.7 GB in all, updated 2026-12-26, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Svalbard and Jan Mayen, part 1 (`sj-all-1`) | [sj-all-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-1-contours.pmtiles) (129 MB) | [sj-all-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-1-contours.gpkg.zip) (125 MB) | [sj-all-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-1-elevation.pmtiles) (315 MB) | 2026-12-26 |
| Svalbard and Jan Mayen, part 2 (`sj-all-2`) | [sj-all-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-2-contours.pmtiles) (129 MB) | [sj-all-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-2-contours.gpkg.zip) (127 MB) | [sj-all-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-2-elevation.pmtiles) (323 MB) | 2026-12-26 |
| Svalbard and Jan Mayen, part 3 (`sj-all-3`) | [sj-all-3-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-3-contours.pmtiles) (37 MB) | [sj-all-3-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-3-contours.gpkg.zip) (32 MB) | [sj-all-3-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-3-elevation.pmtiles) (171 MB) | 2026-12-26 |
| Svalbard and Jan Mayen, part 4 (`sj-all-4`) | [sj-all-4-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-4-contours.pmtiles) (58 MB) | [sj-all-4-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-4-contours.gpkg.zip) (54 MB) | [sj-all-4-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sj-v1/sj-all-4-elevation.pmtiles) (240 MB) | 2026-12-26 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
