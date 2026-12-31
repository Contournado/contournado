# Contour lines: Djibouti

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [dj-v1](https://github.com/Contournado/contournado/releases/tag/dj-v1)
- The web page: https://contournado.com/country/dj/
- For programs: [dj.json](https://github.com/Contournado/contournado/releases/download/dj-v1/dj.json), every area and file with its size and SHA-256

7 districts, 231 MB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Ali Sabieh (`dj-as`) | [dj-as-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-as-contours.pmtiles) (3 MB) | [dj-as-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-as-contours.gpkg.zip) (4 MB) | [dj-as-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-as-elevation.pmtiles) (16 MB) | 2026-12-31 |
| Arta (`dj-ar`) | [dj-ar-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-ar-contours.pmtiles) (3 MB) | [dj-ar-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-ar-contours.gpkg.zip) (3 MB) | [dj-ar-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-ar-elevation.pmtiles) (24 MB) | 2026-12-31 |
| Dikhil (`dj-di`) | [dj-di-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-di-contours.pmtiles) (7 MB) | [dj-di-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-di-contours.gpkg.zip) (9 MB) | [dj-di-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-di-elevation.pmtiles) (39 MB) | 2026-12-31 |
| Djibouti (`dj-dj`) | [dj-dj-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-dj-contours.pmtiles) (1 MB) | [dj-dj-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-dj-contours.gpkg.zip) (1 MB) | [dj-dj-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-dj-elevation.pmtiles) (11 MB) | 2026-12-31 |
| Obock (`dj-ob`) | [dj-ob-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-ob-contours.pmtiles) (7 MB) | [dj-ob-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-ob-contours.gpkg.zip) (11 MB) | [dj-ob-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-ob-elevation.pmtiles) (22 MB) | 2026-12-31 |
| Other parts of Djibouti (`dj-rest`) | [dj-rest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-rest-contours.pmtiles) (1 MB) | [dj-rest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-rest-contours.gpkg.zip) (1 MB) | [dj-rest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-rest-elevation.pmtiles) (10 MB) | 2026-12-31 |
| Tadjourah (`dj-ta`) | [dj-ta-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-ta-contours.pmtiles) (12 MB) | [dj-ta-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-ta-contours.gpkg.zip) (16 MB) | [dj-ta-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/dj-v1/dj-ta-elevation.pmtiles) (33 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
