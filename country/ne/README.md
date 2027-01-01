# Contour lines: Niger

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [ne-v1](https://github.com/Contournado/contournado/releases/tag/ne-v1)
- The web page: https://contournado.com/country/ne/
- For programs: [ne.json](https://github.com/Contournado/contournado/releases/download/ne-v1/ne.json), every area and file with its size and SHA-256

6 districts, 2.7 GB in all, updated 2027-01-01, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Dossa (`ne-3`) | [ne-3-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-3-contours.pmtiles) (7 MB) | [ne-3-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-3-contours.gpkg.zip) (15 MB) | [ne-3-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-3-elevation.pmtiles) (68 MB) | 2027-01-01 |
| Maradi (`ne-4`) | [ne-4-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-4-contours.pmtiles) (10 MB) | [ne-4-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-4-contours.gpkg.zip) (20 MB) | [ne-4-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-4-elevation.pmtiles) (74 MB) | 2027-01-01 |
| Niamey (`ne-6`) | [ne-6-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-6-contours.pmtiles) (1 MB) | [ne-6-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-6-contours.gpkg.zip) (2 MB) | [ne-6-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-6-elevation.pmtiles) (13 MB) | 2027-01-01 |
| Tahoua/Agadez, part 1 (`ne-1-1`) | [ne-1-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-1-1-contours.pmtiles) (123 MB) | [ne-1-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-1-1-contours.gpkg.zip) (212 MB) | [ne-1-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-1-1-elevation.pmtiles) (407 MB) | 2027-01-01 |
| Tahoua/Agadez, part 2 (`ne-1-2`) | [ne-1-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-1-2-contours.pmtiles) (126 MB) | [ne-1-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-1-2-contours.gpkg.zip) (239 MB) | [ne-1-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-1-2-elevation.pmtiles) (481 MB) | 2027-01-01 |
| Tillaberi (`ne-5`) | [ne-5-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-5-contours.pmtiles) (22 MB) | [ne-5-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-5-contours.gpkg.zip) (42 MB) | [ne-5-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-5-elevation.pmtiles) (145 MB) | 2027-01-01 |
| Zinder/Diffa (`ne-2`) | [ne-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-2-contours.pmtiles) (98 MB) | [ne-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-2-contours.gpkg.zip) (177 MB) | [ne-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ne-v1/ne-2-elevation.pmtiles) (394 MB) | 2027-01-01 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
