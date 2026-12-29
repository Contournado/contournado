# Contour lines: Kyrgyzstan

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [kg-v1](https://github.com/Contournado/contournado/releases/tag/kg-v1)
- The web page: https://contournado.com/country/kg/
- For programs: [kg.json](https://github.com/Contournado/contournado/releases/download/kg-v1/kg.json), every area and file with its size and SHA-256

7 districts, 4.2 GB in all, updated 2026-12-29, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Batken Region (`kg-b`) | [kg-b-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-b-contours.pmtiles) (99 MB) | [kg-b-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-b-contours.gpkg.zip) (212 MB) | [kg-b-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-b-elevation.pmtiles) (121 MB) | 2026-12-29 |
| Chuy Region (`kg-c`) | [kg-c-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-c-contours.pmtiles) (80 MB) | [kg-c-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-c-contours.gpkg.zip) (199 MB) | [kg-c-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-c-elevation.pmtiles) (136 MB) | 2026-12-29 |
| Issyk-Kul Region (`kg-y`) | [kg-y-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-y-contours.pmtiles) (170 MB) | [kg-y-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-y-contours.gpkg.zip) (362 MB) | [kg-y-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-y-elevation.pmtiles) (212 MB) | 2026-12-29 |
| Jalal-Abad Region (`kg-j`) | [kg-j-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-j-contours.pmtiles) (160 MB) | [kg-j-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-j-contours.gpkg.zip) (342 MB) | [kg-j-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-j-elevation.pmtiles) (185 MB) | 2026-12-29 |
| Naryn Region (`kg-n`) | [kg-n-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-n-contours.pmtiles) (209 MB) | [kg-n-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-n-contours.gpkg.zip) (451 MB) | [kg-n-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-n-elevation.pmtiles) (260 MB) | 2026-12-29 |
| Osh Region (`kg-o`) | [kg-o-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-o-contours.pmtiles) (148 MB) | [kg-o-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-o-contours.gpkg.zip) (343 MB) | [kg-o-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-o-elevation.pmtiles) (187 MB) | 2026-12-29 |
| Talas Region (`kg-t`) | [kg-t-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-t-contours.pmtiles) (53 MB) | [kg-t-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-t-contours.gpkg.zip) (130 MB) | [kg-t-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/kg-v1/kg-t-elevation.pmtiles) (90 MB) | 2026-12-29 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
