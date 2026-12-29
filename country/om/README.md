# Contour lines: Oman

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [om-v1](https://github.com/Contournado/contournado/releases/tag/om-v1)
- The web page: https://contournado.com/country/om/
- For programs: [om.json](https://github.com/Contournado/contournado/releases/download/om-v1/om.json), every area and file with its size and SHA-256

7 districts, 1.5 GB in all, updated 2026-12-29, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Ad Dakhiliyah (`om-addakhiliyah`) | [om-addakhiliyah-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-addakhiliyah-contours.pmtiles) (30 MB) | [om-addakhiliyah-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/om-v1/om-addakhiliyah-contours.gpkg.zip) (72 MB) | [om-addakhiliyah-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-addakhiliyah-elevation.pmtiles) (79 MB) | 2026-12-29 |
| Al Batinah (`om-albatinah`) | [om-albatinah-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-albatinah-contours.pmtiles) (36 MB) | [om-albatinah-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/om-v1/om-albatinah-contours.gpkg.zip) (116 MB) | [om-albatinah-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-albatinah-elevation.pmtiles) (71 MB) | 2026-12-29 |
| Al Wusta (`om-alwusta`) | [om-alwusta-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-alwusta-contours.pmtiles) (18 MB) | [om-alwusta-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/om-v1/om-alwusta-contours.gpkg.zip) (36 MB) | [om-alwusta-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-alwusta-elevation.pmtiles) (88 MB) | 2026-12-29 |
| Ash Sharqiyah (`om-ashsharqiyah`) | [om-ashsharqiyah-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-ashsharqiyah-contours.pmtiles) (37 MB) | [om-ashsharqiyah-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/om-v1/om-ashsharqiyah-contours.gpkg.zip) (91 MB) | [om-ashsharqiyah-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-ashsharqiyah-elevation.pmtiles) (76 MB) | 2026-12-29 |
| Az Zahirah (`om-azzahirah`) | [om-azzahirah-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-azzahirah-contours.pmtiles) (50 MB) | [om-azzahirah-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/om-v1/om-azzahirah-contours.gpkg.zip) (139 MB) | [om-azzahirah-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-azzahirah-elevation.pmtiles) (123 MB) | 2026-12-29 |
| Dhofar (`om-dhofar`) | [om-dhofar-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-dhofar-contours.pmtiles) (75 MB) | [om-dhofar-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/om-v1/om-dhofar-contours.gpkg.zip) (147 MB) | [om-dhofar-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-dhofar-elevation.pmtiles) (165 MB) | 2026-12-29 |
| Muscat (`om-muscat`) | [om-muscat-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-muscat-contours.pmtiles) (15 MB) | [om-muscat-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/om-v1/om-muscat-contours.gpkg.zip) (46 MB) | [om-muscat-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/om-v1/om-muscat-elevation.pmtiles) (30 MB) | 2026-12-29 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
