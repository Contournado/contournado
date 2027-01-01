# Contour lines: Sierra Leone

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [sl-v1](https://github.com/Contournado/contournado/releases/tag/sl-v1)
- The web page: https://contournado.com/country/sl/
- For programs: [sl.json](https://github.com/Contournado/contournado/releases/download/sl-v1/sl.json), every area and file with its size and SHA-256

4 districts, 488 MB in all, updated 2027-01-01, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Eastern (`sl-e`) | [sl-e-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-e-contours.pmtiles) (29 MB) | [sl-e-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-e-contours.gpkg.zip) (43 MB) | [sl-e-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-e-elevation.pmtiles) (75 MB) | 2027-01-01 |
| Northern (`sl-n`) | [sl-n-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-n-contours.pmtiles) (46 MB) | [sl-n-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-n-contours.gpkg.zip) (72 MB) | [sl-n-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-n-elevation.pmtiles) (109 MB) | 2027-01-01 |
| Southern (`sl-s`) | [sl-s-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-s-contours.pmtiles) (17 MB) | [sl-s-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-s-contours.gpkg.zip) (26 MB) | [sl-s-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-s-elevation.pmtiles) (60 MB) | 2027-01-01 |
| Western Area (`sl-w`) | [sl-w-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-w-contours.pmtiles) (1 MB) | [sl-w-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-w-contours.gpkg.zip) (2 MB) | [sl-w-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/sl-v1/sl-w-elevation.pmtiles) (10 MB) | 2027-01-01 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
