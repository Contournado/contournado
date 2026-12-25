# Contour lines: United Kingdom

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [gb-v1](https://github.com/Contournado/contournado/releases/tag/gb-v1)
- The web page: https://contournado.com/country/gb/
- For programs: [gb.json](https://github.com/Contournado/contournado/releases/download/gb-v1/gb.json), every area and file with its size and SHA-256

4 districts, 1.7 GB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| England (`gb-eng`) | [gb-eng-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-eng-contours.pmtiles) (125 MB) | [gb-eng-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-eng-contours.gpkg.zip) (186 MB) | [gb-eng-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-eng-elevation.pmtiles) (378 MB) | 2026-12-25 |
| Northern Ireland (`gb-nir`) | [gb-nir-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-nir-contours.pmtiles) (19 MB) | [gb-nir-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-nir-contours.gpkg.zip) (34 MB) | [gb-nir-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-nir-elevation.pmtiles) (68 MB) | 2026-12-25 |
| Scotland (`gb-sct`) | [gb-sct-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-sct-contours.pmtiles) (176 MB) | [gb-sct-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-sct-contours.gpkg.zip) (237 MB) | [gb-sct-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-sct-elevation.pmtiles) (302 MB) | 2026-12-25 |
| Wales (`gb-wls`) | [gb-wls-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-wls-contours.pmtiles) (42 MB) | [gb-wls-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-wls-contours.gpkg.zip) (66 MB) | [gb-wls-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gb-v1/gb-wls-elevation.pmtiles) (101 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
