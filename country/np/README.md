# Contour lines: Nepal

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [np-v1](https://github.com/Contournado/contournado/releases/tag/np-v1)
- The web page: https://contournado.com/country/np/
- For programs: [np.json](https://github.com/Contournado/contournado/releases/download/np-v1/np.json), every area and file with its size and SHA-256

8 districts, 2.7 GB in all, updated 2026-12-29, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Bagmati (`np-bagmati`) | [np-bagmati-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-bagmati-contours.pmtiles) (109 MB) | [np-bagmati-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/np-v1/np-bagmati-contours.gpkg.zip) (149 MB) | [np-bagmati-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-bagmati-elevation.pmtiles) (130 MB) | 2026-12-29 |
| Biratnagar (`np-biratnagar`) | [np-biratnagar-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-biratnagar-contours.pmtiles) (122 MB) | [np-biratnagar-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/np-v1/np-biratnagar-contours.gpkg.zip) (170 MB) | [np-biratnagar-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-biratnagar-elevation.pmtiles) (118 MB) | 2026-12-29 |
| Gandaki (`np-gandaki`) | [np-gandaki-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-gandaki-contours.pmtiles) (132 MB) | [np-gandaki-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/np-v1/np-gandaki-contours.gpkg.zip) (174 MB) | [np-gandaki-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-gandaki-elevation.pmtiles) (143 MB) | 2026-12-29 |
| Janakpur (`np-janakpur`) | [np-janakpur-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-janakpur-contours.pmtiles) (11 MB) | [np-janakpur-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/np-v1/np-janakpur-contours.gpkg.zip) (12 MB) | [np-janakpur-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-janakpur-elevation.pmtiles) (73 MB) | 2026-12-29 |
| Karnali (`np-karnali`) | [np-karnali-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-karnali-contours.pmtiles) (189 MB) | [np-karnali-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/np-v1/np-karnali-contours.gpkg.zip) (260 MB) | [np-karnali-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-karnali-elevation.pmtiles) (172 MB) | 2026-12-29 |
| Lumbini (`np-lumbini`) | [np-lumbini-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-lumbini-contours.pmtiles) (77 MB) | [np-lumbini-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/np-v1/np-lumbini-contours.gpkg.zip) (104 MB) | [np-lumbini-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-lumbini-elevation.pmtiles) (122 MB) | 2026-12-29 |
| Other parts of Nepal (`np-rest`) | [np-rest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-rest-contours.pmtiles) (2 MB) | [np-rest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/np-v1/np-rest-contours.gpkg.zip) (1 MB) | [np-rest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-rest-elevation.pmtiles) (20 MB) | 2026-12-29 |
| Sudurpaschim (`np-sudurpaschim`) | [np-sudurpaschim-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-sudurpaschim-contours.pmtiles) (108 MB) | [np-sudurpaschim-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/np-v1/np-sudurpaschim-contours.gpkg.zip) (148 MB) | [np-sudurpaschim-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/np-v1/np-sudurpaschim-elevation.pmtiles) (120 MB) | 2026-12-29 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
