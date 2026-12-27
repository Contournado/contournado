# Contour lines: Fiji

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [fj-v1](https://github.com/Contournado/contournado/releases/tag/fj-v1)
- The web page: https://contournado.com/country/fj/
- For programs: [fj.json](https://github.com/Contournado/contournado/releases/download/fj-v1/fj.json), every area and file with its size and SHA-256

5 districts, 223 MB in all, updated 2026-12-27, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Central (`fj-c`) | [fj-c-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-c-contours.pmtiles) (14 MB) | [fj-c-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-c-contours.gpkg.zip) (21 MB) | [fj-c-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-c-elevation.pmtiles) (19 MB) | 2026-12-27 |
| Eastern, part 1 (`fj-e-1`) | [fj-e-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-e-1-contours.pmtiles) (1 MB) | [fj-e-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-e-1-contours.gpkg.zip) (1 MB) | [fj-e-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-e-1-elevation.pmtiles) (1 MB) | 2026-12-27 |
| Eastern, part 2 (`fj-e-2`) | [fj-e-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-e-2-contours.pmtiles) (3 MB) | [fj-e-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-e-2-contours.gpkg.zip) (4 MB) | [fj-e-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-e-2-elevation.pmtiles) (6 MB) | 2026-12-27 |
| Northern, part 1 (`fj-n-1`) | [fj-n-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-n-1-contours.pmtiles) (1 MB) | [fj-n-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-n-1-contours.gpkg.zip) (1 MB) | [fj-n-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-n-1-elevation.pmtiles) (2 MB) | 2026-12-27 |
| Northern, part 2 (`fj-n-2`) | [fj-n-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-n-2-contours.pmtiles) (14 MB) | [fj-n-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-n-2-contours.gpkg.zip) (23 MB) | [fj-n-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-n-2-elevation.pmtiles) (12 MB) | 2026-12-27 |
| Other parts of Fiji, part 1 (`fj-rest-1`) | [fj-rest-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-rest-1-contours.pmtiles) (1 MB) | [fj-rest-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-rest-1-contours.gpkg.zip) (1 MB) | [fj-rest-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-rest-1-elevation.pmtiles) (3 MB) | 2026-12-27 |
| Other parts of Fiji, part 2 (`fj-rest-2`) | [fj-rest-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-rest-2-contours.pmtiles) (1 MB) | [fj-rest-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-rest-2-contours.gpkg.zip) (1 MB) | [fj-rest-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-rest-2-elevation.pmtiles) (30 MB) | 2026-12-27 |
| Western (`fj-w`) | [fj-w-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-w-contours.pmtiles) (17 MB) | [fj-w-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-w-contours.gpkg.zip) (25 MB) | [fj-w-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/fj-v1/fj-w-elevation.pmtiles) (21 MB) | 2026-12-27 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
