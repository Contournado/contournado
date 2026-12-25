# Contour lines: Russia

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [ru-v1](https://github.com/Contournado/contournado/releases/tag/ru-v1)
- The web page: https://contournado.com/country/ru/
- For programs: [ru.json](https://github.com/Contournado/contournado/releases/download/ru-v1/ru.json), every area and file with its size and SHA-256

4 districts, 5.9 GB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Adygea (`ru-ad`) | [ru-ad-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-ad-contours.pmtiles) (17 MB) | [ru-ad-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-ad-contours.gpkg.zip) (48 MB) | [ru-ad-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-ad-elevation.pmtiles) (66 MB) | 2026-12-25 |
| Altai Krai (`ru-alt`) | [ru-alt-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-alt-contours.pmtiles) (187 MB) | [ru-alt-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-alt-contours.gpkg.zip) (352 MB) | [ru-alt-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-alt-elevation.pmtiles) (528 MB) | 2026-12-25 |
| Altai Republic (`ru-al`) | [ru-al-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-al-contours.pmtiles) (382 MB) | [ru-al-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-al-contours.gpkg.zip) (645 MB) | [ru-al-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-al-elevation.pmtiles) (468 MB) | 2026-12-25 |
| Amur Oblast, part 1 (`ru-amu-1`) | [ru-amu-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-amu-1-contours.pmtiles) (291 MB) | [ru-amu-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-amu-1-contours.gpkg.zip) (464 MB) | [ru-amu-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-amu-1-elevation.pmtiles) (724 MB) | 2026-12-25 |
| Amur Oblast, part 2 (`ru-amu-2`) | [ru-amu-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-amu-2-contours.pmtiles) (340 MB) | [ru-amu-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-amu-2-contours.gpkg.zip) (635 MB) | [ru-amu-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ru-v1/ru-amu-2-elevation.pmtiles) (796 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
