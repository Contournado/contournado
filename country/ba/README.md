# Contour lines: Bosnia and Herzegovina

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [ba-v1](https://github.com/Contournado/contournado/releases/tag/ba-v1)
- The web page: https://contournado.com/country/ba/
- For programs: [ba.json](https://github.com/Contournado/contournado/releases/download/ba-v1/ba.json), every area and file with its size and SHA-256

3 districts, 829 MB in all, updated 2026-12-24, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Brčko District (`ba-brcko`) | [ba-brcko-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ba-v1/ba-brcko-contours.pmtiles) (1 MB) | [ba-brcko-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ba-v1/ba-brcko-contours.gpkg.zip) (1 MB) | [ba-brcko-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ba-v1/ba-brcko-elevation.pmtiles) (24 MB) | 2026-12-24 |
| Federation of Bosnia and Herzegovina (`ba-federationbosniaherzegovina`) | [ba-federationbosniaherzegovina-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ba-v1/ba-federationbosniaherzegovina-contours.pmtiles) (92 MB) | [ba-federationbosniaherzegovina-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ba-v1/ba-federationbosniaherzegovina-contours.gpkg.zip) (121 MB) | [ba-federationbosniaherzegovina-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ba-v1/ba-federationbosniaherzegovina-elevation.pmtiles) (197 MB) | 2026-12-24 |
| Republika Srpska (`ba-republikasrpska`) | [ba-republikasrpska-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/ba-v1/ba-republikasrpska-contours.pmtiles) (85 MB) | [ba-republikasrpska-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/ba-v1/ba-republikasrpska-contours.gpkg.zip) (111 MB) | [ba-republikasrpska-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/ba-v1/ba-republikasrpska-elevation.pmtiles) (197 MB) | 2026-12-24 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
