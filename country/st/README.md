# Contour lines: Sao Tome and Principe

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [st-v1](https://github.com/Contournado/contournado/releases/tag/st-v1)
- The web page: https://contournado.com/country/st/
- For programs: [st.json](https://github.com/Contournado/contournado/releases/download/st-v1/st.json), every area and file with its size and SHA-256

The whole country, 11 MB in all, updated 2027-01-01, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| Sao Tome and Principe (`st-all`) | [st-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/st-v1/st-all-contours.pmtiles) (3 MB) | [st-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/st-v1/st-all-contours.gpkg.zip) (5 MB) | [st-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/st-v1/st-all-elevation.pmtiles) (3 MB) | 2027-01-01 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
