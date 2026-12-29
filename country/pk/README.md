# Contour lines: Pakistan

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [pk-v1](https://github.com/Contournado/contournado/releases/tag/pk-v1)
- The web page: https://contournado.com/country/pk/
- For programs: [pk.json](https://github.com/Contournado/contournado/releases/download/pk-v1/pk.json), every area and file with its size and SHA-256

8 districts, 6.7 GB in all, updated 2026-12-29, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Azad Kashmir (`pk-jk`) | [pk-jk-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-jk-contours.pmtiles) (74 MB) | [pk-jk-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-jk-contours.gpkg.zip) (95 MB) | [pk-jk-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-jk-elevation.pmtiles) (130 MB) | 2026-12-29 |
| Balochistan (`pk-ba`) | [pk-ba-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-ba-contours.pmtiles) (614 MB) | [pk-ba-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-ba-contours.gpkg.zip) (981 MB) | [pk-ba-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-ba-elevation.pmtiles) (765 MB) | 2026-12-29 |
| Gilgit-Baltistan (`pk-gb`) | [pk-gb-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-gb-contours.pmtiles) (467 MB) | [pk-gb-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-gb-contours.gpkg.zip) (653 MB) | [pk-gb-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-gb-elevation.pmtiles) (359 MB) | 2026-12-29 |
| Islamabad Capital Territory (`pk-is`) | [pk-is-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-is-contours.pmtiles) (2 MB) | [pk-is-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-is-contours.gpkg.zip) (2 MB) | [pk-is-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-is-elevation.pmtiles) (23 MB) | 2026-12-29 |
| Khyber Pakhtunkhwa (`pk-kp`) | [pk-kp-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-kp-contours.pmtiles) (440 MB) | [pk-kp-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-kp-contours.gpkg.zip) (635 MB) | [pk-kp-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-kp-elevation.pmtiles) (456 MB) | 2026-12-29 |
| Other parts of Pakistan (`pk-rest`) | [pk-rest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-rest-contours.pmtiles) (1 MB) | [pk-rest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-rest-contours.gpkg.zip) (1 MB) | [pk-rest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-rest-elevation.pmtiles) (4 MB) | 2026-12-29 |
| Punjab (`pk-pb`) | [pk-pb-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-pb-contours.pmtiles) (97 MB) | [pk-pb-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-pb-contours.gpkg.zip) (144 MB) | [pk-pb-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-pb-elevation.pmtiles) (364 MB) | 2026-12-29 |
| Sindh (`pk-sd`) | [pk-sd-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-sd-contours.pmtiles) (58 MB) | [pk-sd-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-sd-contours.gpkg.zip) (87 MB) | [pk-sd-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/pk-v1/pk-sd-elevation.pmtiles) (208 MB) | 2026-12-29 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
