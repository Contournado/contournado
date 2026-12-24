# Contour lines: Belgium

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [be-v1](https://github.com/Contournado/contournado/releases/tag/be-v1)
- The web page: https://contournado.com/country/be/
- For programs: [be.json](https://github.com/Contournado/contournado/releases/download/be-v1/be.json), every area and file with its size and SHA-256

3 districts, 238 MB in all, updated 2026-12-24, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Brussels Hoofdstedelijk (`be-brusselshoofdstedelijk`) | [be-brusselshoofdstedelijk-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/be-v1/be-brusselshoofdstedelijk-contours.pmtiles) (1 MB) | [be-brusselshoofdstedelijk-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/be-v1/be-brusselshoofdstedelijk-contours.gpkg.zip) (1 MB) | [be-brusselshoofdstedelijk-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/be-v1/be-brusselshoofdstedelijk-elevation.pmtiles) (8 MB) | 2026-12-24 |
| Vlaams Gewest (`be-vlaamsgewest`) | [be-vlaamsgewest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/be-v1/be-vlaamsgewest-contours.pmtiles) (5 MB) | [be-vlaamsgewest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/be-v1/be-vlaamsgewest-contours.gpkg.zip) (7 MB) | [be-vlaamsgewest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/be-v1/be-vlaamsgewest-elevation.pmtiles) (65 MB) | 2026-12-24 |
| Wallonne Gewest (`be-wallonnegewest`) | [be-wallonnegewest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/be-v1/be-wallonnegewest-contours.pmtiles) (21 MB) | [be-wallonnegewest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/be-v1/be-wallonnegewest-contours.gpkg.zip) (26 MB) | [be-wallonnegewest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/be-v1/be-wallonnegewest-elevation.pmtiles) (107 MB) | 2026-12-24 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
