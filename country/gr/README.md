# Contour lines: Greece

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [gr-v1](https://github.com/Contournado/contournado/releases/tag/gr-v1)
- The web page: https://contournado.com/country/gr/
- For programs: [gr.json](https://github.com/Contournado/contournado/releases/download/gr-v1/gr.json), every area and file with its size and SHA-256

9 districts, 1.6 GB in all, updated 2026-12-25, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Agion Oros (`gr-ma`) | [gr-ma-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-ma-contours.pmtiles) (2 MB) | [gr-ma-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-ma-contours.gpkg.zip) (2 MB) | [gr-ma-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-ma-elevation.pmtiles) (6 MB) | 2026-12-25 |
| Attica (`gr-at`) | [gr-at-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-at-contours.pmtiles) (10 MB) | [gr-at-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-at-contours.gpkg.zip) (13 MB) | [gr-at-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-at-elevation.pmtiles) (30 MB) | 2026-12-25 |
| Crete (`gr-cr`) | [gr-cr-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-cr-contours.pmtiles) (27 MB) | [gr-cr-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-cr-contours.gpkg.zip) (40 MB) | [gr-cr-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-cr-elevation.pmtiles) (20 MB) | 2026-12-25 |
| Egean (`gr-ai`) | [gr-ai-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-ai-contours.pmtiles) (28 MB) | [gr-ai-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-ai-contours.gpkg.zip) (41 MB) | [gr-ai-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-ai-elevation.pmtiles) (49 MB) | 2026-12-25 |
| Epirus-Western Macedonia (`gr-em`) | [gr-em-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-em-contours.pmtiles) (66 MB) | [gr-em-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-em-contours.gpkg.zip) (91 MB) | [gr-em-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-em-elevation.pmtiles) (107 MB) | 2026-12-25 |
| Macedonia-Thrace (`gr-mh`) | [gr-mh-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-mh-contours.pmtiles) (82 MB) | [gr-mh-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-mh-contours.gpkg.zip) (115 MB) | [gr-mh-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-mh-elevation.pmtiles) (147 MB) | 2026-12-25 |
| Other parts of Greece (`gr-rest`) | [gr-rest-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-rest-contours.pmtiles) (1 MB) | [gr-rest-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-rest-contours.gpkg.zip) (1 MB) | [gr-rest-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-rest-elevation.pmtiles) (12 MB) | 2026-12-25 |
| Peloponisos-W. Greece & Ionian (`gr-pw`) | [gr-pw-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-pw-contours.pmtiles) (90 MB) | [gr-pw-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-pw-contours.gpkg.zip) (132 MB) | [gr-pw-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-pw-elevation.pmtiles) (104 MB) | 2026-12-25 |
| Thessalia-Central Greece (`gr-tc`) | [gr-tc-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-tc-contours.pmtiles) (93 MB) | [gr-tc-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-tc-contours.gpkg.zip) (132 MB) | [gr-tc-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/gr-v1/gr-tc-elevation.pmtiles) (117 MB) | 2026-12-25 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
