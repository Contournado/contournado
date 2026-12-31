# Contour lines: Equatorial Guinea

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [gq-v1](https://github.com/Contournado/contournado/releases/tag/gq-v1)
- The web page: https://contournado.com/country/gq/
- For programs: [gq.json](https://github.com/Contournado/contournado/releases/download/gq-v1/gq.json), every area and file with its size and SHA-256

7 districts, 507 MB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Annobón (`gq-an`) | [gq-an-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-an-contours.pmtiles) (1 MB) | [gq-an-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-an-contours.gpkg.zip) (1 MB) | [gq-an-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-an-elevation.pmtiles) (1 MB) | 2026-12-31 |
| Bioko Norte (`gq-bn`) | [gq-bn-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-bn-contours.pmtiles) (1 MB) | [gq-bn-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-bn-contours.gpkg.zip) (3 MB) | [gq-bn-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-bn-elevation.pmtiles) (5 MB) | 2026-12-31 |
| Bioko Sur (`gq-bs`) | [gq-bs-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-bs-contours.pmtiles) (3 MB) | [gq-bs-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-bs-contours.gpkg.zip) (6 MB) | [gq-bs-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-bs-elevation.pmtiles) (5 MB) | 2026-12-31 |
| Centro Sur Province (`gq-cs`) | [gq-cs-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-cs-contours.pmtiles) (22 MB) | [gq-cs-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-cs-contours.gpkg.zip) (88 MB) | [gq-cs-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-cs-elevation.pmtiles) (70 MB) | 2026-12-31 |
| Kié-Ntem Province (`gq-kn`) | [gq-kn-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-kn-contours.pmtiles) (7 MB) | [gq-kn-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-kn-contours.gpkg.zip) (39 MB) | [gq-kn-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-kn-elevation.pmtiles) (48 MB) | 2026-12-31 |
| Litoral Province (`gq-li`) | [gq-li-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-li-contours.pmtiles) (13 MB) | [gq-li-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-li-contours.gpkg.zip) (43 MB) | [gq-li-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-li-elevation.pmtiles) (39 MB) | 2026-12-31 |
| Wele-Nzas Province (`gq-wn`) | [gq-wn-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-wn-contours.pmtiles) (12 MB) | [gq-wn-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-wn-contours.gpkg.zip) (48 MB) | [gq-wn-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gq-v1/gq-wn-elevation.pmtiles) (55 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
