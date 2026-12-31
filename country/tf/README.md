# Contour lines: French Southern and Antarctic Lands

The data files are downloads from this country's GitHub release, not files in this folder: GitHub does not keep files
over 100 MB in a repository.

- All the files: release [tf-v1](https://github.com/Contournado/contournado/releases/tag/tf-v1)
- The web page: https://contournado.com/country/tf/
- For programs: [tf.json](https://github.com/Contournado/contournado/releases/download/tf-v1/tf.json), every area and file with its size and SHA-256

The whole country, 72 MB in all, updated 2026-12-31, in alphabetical order (large ones come in pieces):

| Area | Vector tiles | GeoPackage | Elevation | Made |
|---|---|---|---|---|
| French Southern and Antarctic Lands (`tf-all`) | [tf-all-contours.pmtiles](https://github.com/Contournado/contournado/releases/download/tf-v1/tf-all-contours.pmtiles) (22 MB) | [tf-all-contours.gpkg.zip](https://github.com/Contournado/contournado/releases/download/tf-v1/tf-all-contours.gpkg.zip) (27 MB) | [tf-all-elevation.pmtiles](https://github.com/Contournado/contournado/releases/download/tf-v1/tf-all-elevation.pmtiles) (24 MB) | 2026-12-31 |

Contour lines: CC BY 4.0, with credit: *Contour lines: Contournado (contournado.com), CC BY 4.0, from Mapterhorn elevation data*. The elevation files keep their sources' terms,
listed in each area's description (`.json`) and in [DATA-LICENSE.md](../../DATA-LICENSE.md).

In this folder: `country.json` (where the outlines come from, how large areas are cut, the order they are built in, and
the release) and `released/` (the description of every area in the release). This file is made by `tools/site.py`.
