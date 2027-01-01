# Contour lines: Zambia

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [zm-v1](https://github.com/Contournado/contournado/releases/tag/zm-v1)
- The web page: https://contournado.com/country/zm/
- For programs: [zm.json](https://github.com/Contournado/contournado/releases/download/zm-v1/zm.json), every area and file with its size and SHA-256

9 districts, 2.4 GB in all, updated 2027-01-01, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Central (`zm-02`) | [zm-02-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-02-contours.pmtiles) (58 MB) | [zm-02-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-02-contours.gpkg.zip) (86 MB) | [zm-02-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-02-elevation.pmtiles) (235 MB) | 2027-01-01 |
| Copperbelt (`zm-08`) | [zm-08-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-08-contours.pmtiles) (15 MB) | [zm-08-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-08-contours.gpkg.zip) (22 MB) | [zm-08-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-08-elevation.pmtiles) (84 MB) | 2027-01-01 |
| Eastern (`zm-03`) | [zm-03-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-03-contours.pmtiles) (43 MB) | [zm-03-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-03-contours.gpkg.zip) (63 MB) | [zm-03-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-03-elevation.pmtiles) (151 MB) | 2027-01-01 |
| Luapula (`zm-04`) | [zm-04-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-04-contours.pmtiles) (18 MB) | [zm-04-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-04-contours.gpkg.zip) (26 MB) | [zm-04-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-04-elevation.pmtiles) (116 MB) | 2027-01-01 |
| Muchinga (`zm-10`) | [zm-10-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-10-contours.pmtiles) (52 MB) | [zm-10-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-10-contours.gpkg.zip) (78 MB) | [zm-10-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-10-elevation.pmtiles) (186 MB) | 2027-01-01 |
| North-Western (`zm-06`) | [zm-06-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-06-contours.pmtiles) (57 MB) | [zm-06-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-06-contours.gpkg.zip) (89 MB) | [zm-06-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-06-elevation.pmtiles) (241 MB) | 2027-01-01 |
| Northern (`zm-05`) | [zm-05-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-05-contours.pmtiles) (30 MB) | [zm-05-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-05-contours.gpkg.zip) (43 MB) | [zm-05-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-05-elevation.pmtiles) (143 MB) | 2027-01-01 |
| Southern (`zm-07`) | [zm-07-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-07-contours.pmtiles) (42 MB) | [zm-07-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-07-contours.gpkg.zip) (62 MB) | [zm-07-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-07-elevation.pmtiles) (146 MB) | 2027-01-01 |
| Western (`zm-01`) | [zm-01-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-01-contours.pmtiles) (32 MB) | [zm-01-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-01-contours.gpkg.zip) (50 MB) | [zm-01-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/zm-v1/zm-01-elevation.pmtiles) (182 MB) | 2027-01-01 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
