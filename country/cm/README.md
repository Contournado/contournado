# Contour lines: Cameroon

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [cm-v1](https://github.com/Contournado/contournado/releases/tag/cm-v1)
- The web page: https://contournado.com/country/cm/
- For programs: [cm.json](https://github.com/Contournado/contournado/releases/download/cm-v1/cm.json), every area and file with its size and SHA-256

9 districts, 2.6 GB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Adamaoua (`cm-ad`) | [cm-ad-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-ad-contours.pmtiles) (71 MB) | [cm-ad-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-ad-contours.gpkg.zip) (106 MB) | [cm-ad-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-ad-elevation.pmtiles) (176 MB) | 2026-12-31 |
| Centre (`cm-ce`) | [cm-ce-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-ce-contours.pmtiles) (92 MB) | [cm-ce-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-ce-contours.gpkg.zip) (148 MB) | [cm-ce-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-ce-elevation.pmtiles) (212 MB) | 2026-12-31 |
| East (`cm-es`) | [cm-es-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-es-contours.pmtiles) (126 MB) | [cm-es-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-es-contours.gpkg.zip) (208 MB) | [cm-es-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-es-elevation.pmtiles) (292 MB) | 2026-12-31 |
| Far North (`cm-en`) | [cm-en-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-en-contours.pmtiles) (12 MB) | [cm-en-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-en-contours.gpkg.zip) (17 MB) | [cm-en-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-en-elevation.pmtiles) (64 MB) | 2026-12-31 |
| Littoral (`cm-lt`) | [cm-lt-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-lt-contours.pmtiles) (39 MB) | [cm-lt-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-lt-contours.gpkg.zip) (58 MB) | [cm-lt-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-lt-elevation.pmtiles) (97 MB) | 2026-12-31 |
| North-West (`cm-nw`) | [cm-nw-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-nw-contours.pmtiles) (47 MB) | [cm-nw-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-nw-contours.gpkg.zip) (69 MB) | [cm-nw-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-nw-elevation.pmtiles) (85 MB) | 2026-12-31 |
| South (`cm-su`) | [cm-su-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-su-contours.pmtiles) (72 MB) | [cm-su-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-su-contours.gpkg.zip) (119 MB) | [cm-su-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-su-elevation.pmtiles) (147 MB) | 2026-12-31 |
| South-West (`cm-sw`) | [cm-sw-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-sw-contours.pmtiles) (54 MB) | [cm-sw-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-sw-contours.gpkg.zip) (81 MB) | [cm-sw-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-sw-elevation.pmtiles) (96 MB) | 2026-12-31 |
| West (`cm-ou`) | [cm-ou-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-ou-contours.pmtiles) (25 MB) | [cm-ou-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-ou-contours.gpkg.zip) (35 MB) | [cm-ou-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/cm-v1/cm-ou-elevation.pmtiles) (76 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
