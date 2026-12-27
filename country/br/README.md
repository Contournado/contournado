# Contour lines: Brazil

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [br-v1](https://github.com/Contournado/contournado/releases/tag/br-v1)
- The web page: https://contournado.com/country/br/
- For programs: [br.json](https://github.com/Contournado/contournado/releases/download/br-v1/br.json), every area and file with its size and SHA-256

4 districts, 8.6 GB in all, updated 2026-12-27, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Acre (`br-ac`) | [br-ac-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-ac-contours.pmtiles) (207 MB) | [br-ac-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/br-v1/br-ac-contours.gpkg.zip) (346 MB) | [br-ac-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-ac-elevation.pmtiles) (420 MB) | 2026-12-27 |
| Alagoas (`br-al`) | [br-al-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-al-contours.pmtiles) (30 MB) | [br-al-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/br-v1/br-al-contours.gpkg.zip) (44 MB) | [br-al-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-al-elevation.pmtiles) (75 MB) | 2026-12-27 |
| Amapa (`br-ap`) | [br-ap-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-ap-contours.pmtiles) (197 MB) | [br-ap-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/br-v1/br-ap-contours.gpkg.zip) (345 MB) | [br-ap-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-ap-elevation.pmtiles) (319 MB) | 2026-12-27 |
| Amazonas, part 1 (`br-am-1`) | [br-am-1-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-1-contours.pmtiles) (267 MB) | [br-am-1-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-1-contours.gpkg.zip) (466 MB) | [br-am-1-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-1-elevation.pmtiles) (707 MB) | 2026-12-27 |
| Amazonas, part 2 (`br-am-2`) | [br-am-2-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-2-contours.pmtiles) (390 MB) | [br-am-2-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-2-contours.gpkg.zip) (683 MB) | [br-am-2-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-2-elevation.pmtiles) (819 MB) | 2026-12-27 |
| Amazonas, part 3 (`br-am-3`) | [br-am-3-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-3-contours.pmtiles) (324 MB) | [br-am-3-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-3-contours.gpkg.zip) (548 MB) | [br-am-3-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-3-elevation.pmtiles) (765 MB) | 2026-12-27 |
| Amazonas, part 4 (`br-am-4`) | [br-am-4-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-4-contours.pmtiles) (312 MB) | [br-am-4-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-4-contours.gpkg.zip) (545 MB) | [br-am-4-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/br-v1/br-am-4-elevation.pmtiles) (785 MB) | 2026-12-27 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
