# Contour lines: Ethiopia

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [et-v1](https://github.com/Contournado/contournado/releases/tag/et-v1)
- The web page: https://contournado.com/country/et/
- For programs: [et.json](https://github.com/Contournado/contournado/releases/download/et-v1/et.json), every area and file with its size and SHA-256

6 districts, 6.0 GB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Addis Ababa (`et-aa`) | [et-aa-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-aa-contours.pmtiles) (1 MB) | [et-aa-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/et-v1/et-aa-contours.gpkg.zip) (1 MB) | [et-aa-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-aa-elevation.pmtiles) (13 MB) | 2026-12-31 |
| Amhara (`et-am`) | [et-am-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-am-contours.pmtiles) (371 MB) | [et-am-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/et-v1/et-am-contours.gpkg.zip) (572 MB) | [et-am-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-am-elevation.pmtiles) (403 MB) | 2026-12-31 |
| Beneshangul Gumu (`et-be`) | [et-be-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-be-contours.pmtiles) (82 MB) | [et-be-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/et-v1/et-be-contours.gpkg.zip) (122 MB) | [et-be-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-be-elevation.pmtiles) (172 MB) | 2026-12-31 |
| Oromia, part 1 (`et-or-1`) | [et-or-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-or-1-contours.pmtiles) (511 MB) | [et-or-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/et-v1/et-or-1-contours.gpkg.zip) (793 MB) | [et-or-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-or-1-elevation.pmtiles) (659 MB) | 2026-12-31 |
| Oromia, part 2 (`et-or-2`) | [et-or-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-or-2-contours.pmtiles) (292 MB) | [et-or-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/et-v1/et-or-2-contours.gpkg.zip) (449 MB) | [et-or-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-or-2-elevation.pmtiles) (556 MB) | 2026-12-31 |
| Somali (`et-so`) | [et-so-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-so-contours.pmtiles) (95 MB) | [et-so-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/et-v1/et-so-contours.gpkg.zip) (136 MB) | [et-so-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-so-elevation.pmtiles) (244 MB) | 2026-12-31 |
| Tigray (`et-ti`) | [et-ti-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-ti-contours.pmtiles) (129 MB) | [et-ti-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/et-v1/et-ti-contours.gpkg.zip) (190 MB) | [et-ti-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/et-v1/et-ti-elevation.pmtiles) (193 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
