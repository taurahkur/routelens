"""Answers for the 28 WorldCover Cape Town / eThekwini questions."""
import json, csv

R21 = "SRC_1c7414e9a264"
R20 = "SRC_64eab3416b2b"
RETK = "SRC_a062e48f5968"
MUNI = "SRC_5150452c4fae"
GUIDE = "SRC_58d3e1c9a361"
NOTES = "SRC_c0bd49744fb1"
DERIV = "SRC_07b71d116ce1"
META = "SRC_8d80d2687aeb"
A = {}

# ---------- naive-count / description case ----------
A["14703786"] = ("No, roughly 449 km² is not the municipal tree area. Counting tree-class cells and multiplying by a nominal 100 m² gives 4,492,815 x 100 m² = 449.28 km² for the whole rectangular crop, but that counts cells outside the City of Cape Town boundary "
    "and assumes a constant cell size. Selecting native cells by centre inside the supplied boundary and summing WGS84 geodesic cell areas gives 320.0 km².",
    [(R21, "cape_town_2021.tif, class 10 cells", "4,492,815 tree cells, which at a nominal 100 m2 each is 449.28 km2"),
     (MUNI, "municipalities.geojson, feature shapeName City of Cape Town", "the boundary used to select cells; the raster is a rectangular crop, not a pre-masked municipal extent"),
     (GUIDE, "ReadingGuide.md, numerical convention", "use native pixels with all_touched=False, exclude nodata 0, and sum WGS84 geodesic pixel areas rather than a nominal 100 m2 per cell")])

A["4c7b0f6d"] = ("A defensible label is '2021 land-cover map, with reference period 2020, within the City of Cape Town boundary'. The tree class is a mapped land-cover label for that edition, not a current survey, "
    "and the two editions used different classification algorithms, so it should not be described as a present-day canopy inventory.",
    [(NOTES, "ProductNotes.txt, section 1", "the supplied editions represent 2020 (v100) and 2021 (v200), a TIFF creation timestamp records file production rather than the reference year, and different classification algorithms were used for the two editions"),
     (GUIDE, "ReadingGuide.md, first paragraph", "the TIFFs support historical map-based analyses and are not pre-masked municipal totals")])

A["98596035"] = ("No. This case supplies land-cover rasters, boundary geometry and product notes only, with no population figure for Cape Town in that year, so a square-metre-per-resident figure cannot be derived from these files.",
    [(R21, "cape_town_2021.tif and the accompanying metadata", "the supplied items are a land-cover raster, a boundary and notes; no population variable is present"),
     (META, "metadata.json", "the item metadata describes the raster and boundary, not a demographic series")])

A["a672a8a9"] = ("No. 'Measured canopy area' overstates what the class contains: code 10 is a Tree cover land-cover class defined as areas dominated by trees with at least 10 percent cover, other surfaces can occur beneath the canopy, "
    "and the figure is a summed map-label area rather than a measured canopy. A defensible label is 'mapped Tree cover area (2021 map, reference period 2020)'.",
    [(NOTES, "ProductNotes.txt, section 2", "code 10 is Tree cover, defined as areas dominated by trees with cover of at least 10%, and other surface classes can occur beneath the canopy; codes are classes, not individual-object measurements")])

A["c402917d"] = ("It depends on whether cropland counts as green, and that choice should be stated. Using Tree cover, Shrubland, Grassland, Herbaceous wetland, Mangroves and Moss and lichen gives 1,429.8 km², which is 58.46 percent of the 2,445.7 km² "
    "valid mapped area. Adding Cropland raises it to 1,867.9 km², or 76.37 percent.",
    [(R21, "cape_town_2021.tif, classes 10, 20, 30, 90, 95, 100 and 40 within the municipal boundary", "non-crop vegetation 1429.8 km2 = 58.46% and including cropland 1867.9 km2 = 76.37% of 2445.7 km2"),
     (NOTES, "ProductNotes.txt, section 2", "Cropland describes annual cultivated crops, while perennial woody crops can fall in the tree or shrub classes")])

A["d1fcb9ea"] = ("No. Counting every cell in the rectangle gives 3,432.5 km² at a nominal 100 m² per cell, but the City of Cape Town boundary holds only 2,445.7 km² of valid mapped cells by geodesic area. "
    "The rectangular crop extends beyond the municipality, so cells must be selected by their centres inside the supplied boundary and nodata excluded.",
    [(GUIDE, "ReadingGuide.md, first paragraph and numerical convention", "the TIFFs are rectangular native-grid crops, not pre-masked municipal totals; use the separate municipality boundary"),
     (R21, "cape_town_2021.tif, all non-zero cells in the crop", "3432.5 km2 of non-nodata cells in the rectangle against 2445.7 km2 inside the boundary")])

A["e356b57c"] = ("Using that definition, non-crop vegetation covers 1,429.8 km², which is 58.46 percent of the 2,445.7 km² valid mapped area inside the City of Cape Town boundary. "
    "No mangroves or moss/lichen cells occur in this Cape Town window, so the total is Tree cover 320.0 plus Shrubland 405.8 plus Grassland 701.4 plus Herbaceous wetland 2.6 km².",
    [(R21, "cape_town_2021.tif, classes 10, 20, 30, 90, 95 and 100 inside the boundary", "tree 320.000, shrub 405.766, grass 701.436 and wetland 2.611 km2, with no class 95 or 100 cells, totalling 1429.8 km2 = 58.46%")])

A["e49b1535"] = ("The mapped Built-up figure is 526.3 km², or 21.52 percent of the valid mapped area, but it is not the available roof area. The class includes buildings, roads and other constructed surfaces, "
    "and urban parks and sports grounds are excluded from it, so it is an upper bound on the footprint of constructed surfaces rather than a measure of roof area suitable for solar panels.",
    [(R21, "cape_town_2021.tif, class 50 inside the boundary", "526.321 km2 = 21.52% of 2445.678 km2"),
     (NOTES, "ProductNotes.txt, section 2", "Built-up includes buildings, roads and other constructed surfaces; urban parks and sports grounds are not part of that class")])

A["e9b4268e"] = ("Yes, they are different, though only slightly. Counting mapped water in the denominator gives 320.0 / 2,445.7 = 13.08 percent; excluding water gives 320.0 / 2,425.3 = 13.19 percent. "
    "The gap is 0.11 percentage points, so a slide must state which denominator it uses.",
    [(R21, "cape_town_2021.tif, classes 10 and 80 inside the boundary", "tree 320.0 km2 against a total of 2445.7 km2 including water and 2425.3 km2 excluding it, i.e. 13.08% and 13.19%"),
     (GUIDE, "ReadingGuide.md, numerical convention", "include mapped water in the denominator unless the question explicitly excludes it")])

A["f7fd9ad1"] = ("4,492,815 cells are labelled Tree cover in the 2021 map. That is a count of ten-metre-class land-cover cells, not a count of trees: one cell can contain many trees and a single tree can cross several cells, "
    "and the class threshold is 10 percent tree cover rather than an individual trunk.",
    [(R21, "cape_town_2021.tif, class 10 cell count inside the boundary", "4492815 cells"),
     (NOTES, "ProductNotes.txt, section 2", "codes identify classes; they are not probabilities or individual-object counts")])

# ---------- edition comparison case ----------
A["170daeee"] = ("Mapped Tree cover is 320.0 km² in the 2021 edition against 249.6 km² in the 2020 edition, so the newer map is 70.4 km² larger, which is 28.21 percent of the older figure.",
    [(R21, "cape_town_2021.tif, class 10 inside the City of Cape Town boundary", "320.000 km2"),
     (R20, "cape_town_2020.tif, class 10 inside the same boundary", "249.592 km2, so the increase is 70.408 km2 = 28.21% of the older figure")])

A["1f1d2109"] = ("Across the 34,324,760 jointly valid Cape Town cells, 7,803,716 cells carry a different label in the newer map, which is 22.73 percent.",
    [(R21, "cape_town_2021.tif versus cape_town_2020.tif, aligned cell by cell inside the boundary", "7803716 of 34324760 jointly valid cells differ, i.e. 22.73%")])

A["a1058c3d"] = ("It would not be fair. The two editions were produced with different classification algorithms, so a change in map labels can reflect either the landscape or the method, and the difference between them is a difference between two land-cover "
    "classifications rather than evidence that the city gained that much actual tree cover in a year. At most it supports a statement about mapped labels changing between the 2020 and 2021 editions.",
    [(NOTES, "ProductNotes.txt, section 1", "different classification algorithms were used for the two editions, so a change in map labels can reflect either the landscape or the method"),
     (R21, "cape_town_2021.tif versus cape_town_2020.tif", "the 70.4 km2 tree-cover difference is a difference between two map editions")])

A["e634b339"] = ("202,172 Cape Town cells move from Tree cover to Built-up between the two editions, which is 14.39 km² by geodesic cell area. This is a map-label transition count, not evidence that trees were removed and replaced by buildings.",
    [(R21, "cape_town_2021.tif, class 50 cells where cape_town_2020.tif shows class 10", "202172 cells, 14.3937 km2"),
     (NOTES, "ProductNotes.txt, section 1", "label changes between editions can reflect the classification method rather than the landscape")])

A["ec451de6"] = ("They do not need resampling. Both Cape Town crops carry the same grid, with identical width, height, transform and CRS, so the cells align one to one and a cell-by-cell comparison is possible without resampling. "
    "The change of classification algorithm does not prevent alignment; it limits interpretation, because a label change may be methodological rather than physical.",
    [(R21, "cape_town_2021.tif, raster profile", "8379 x 10646 cells in EPSG:4326 with a 1/12000 degree transform matching the 2020 crop"),
     (R20, "cape_town_2020.tif, raster profile", "identical width, height and transform to the 2021 crop"),
     (NOTES, "ProductNotes.txt, section 1", "different classification algorithms were used for the two editions")])

A["fddfb6e4"] = ("1,536,061 cells are newly labelled Tree cover and 548,425 cells stopped being labelled Tree cover. The balance is +987,636 cells, which matches the net change in the number of tree-labelled cells exactly.",
    [(R21, "cape_town_2021.tif versus cape_town_2020.tif, class 10 transitions", "1536061 cells became tree-labelled and 548425 stopped, net +987636"),
     (R20, "cape_town_2020.tif, class 10 cell count", "3505179 tree cells in 2020 against 4492815 in 2021, a net change of 987636")])

# ---------- descriptive / limits case ----------
A["1372f704"] = ("No. The supplied files are land-cover rasters, a municipal boundary and product notes; they contain no population, no park locations, no street network and no travel times, so a ten-minute walk-to-park share cannot be computed from them.",
    [(R21, "cape_town_2021.tif and the accompanying items", "the supplied items are land-cover rasters, a boundary and notes, with no population, park or network data"),
     (GUIDE, "ReadingGuide.md, first paragraph", "the files support historical map-based analyses of land cover")])

A["1e0748e7"] = ("No. There is no confidence layer to filter on: the product notes state that the class codes identify classes and are not confidence probabilities, and the supplied TIFFs carry a single class band with no InputQuality field.",
    [(NOTES, "ProductNotes.txt, sections 1 and 2", "the supplied TIFFs retain values, transform, class legend, reference-period tags and nodata only; codes identify classes and are not probabilities"),
     (R21, "cape_town_2021.tif, band structure", "one band, uint8, containing class codes 10 to 90 and nodata 0")])

A["23183b3d"] = ("No. Built-up is a land-cover class that includes buildings, roads and other constructed surfaces, so its area says nothing about network length. Measuring road length would need a vector road network, "
    "which is not part of this packet.",
    [(NOTES, "ProductNotes.txt, section 2", "Built-up includes buildings, roads and other constructed surfaces"),
     (R21, "cape_town_2021.tif", "a raster of land-cover codes with no linear geometry")])

A["4dfaccaa"] = ("No. Code 50 is the Built-up land-cover class, a category label, not a probability or percentage. The product notes state explicitly that the codes identify classes and are not probabilities or individual-object counts.",
    [(NOTES, "ProductNotes.txt, section 2", "code 50 is Built-up, and codes identify classes rather than probabilities or individual-object counts")])

A["8868f281"] = ("No. The boundary metadata dates the boundary dataset, not the map. The land cover has reference periods 2020 and 2021, and the municipality geometry comes from a separate source, so a 2023 build date on the boundary says nothing "
    "about the reference year of the classification.",
    [(MUNI, "municipalities.geojson, feature properties", "the boundary features carry shapeName, shapeID and shapeGroup ZAF, i.e. administrative geography rather than land cover"),
     (NOTES, "ProductNotes.txt, section 1", "the supplied land-cover editions represent 2020 (v100) and 2021 (v200); a TIFF creation timestamp records file production rather than the reference year")])

A["c2c73306"] = ("The land-cover slide should not say 2022. The TIFF creation timestamp records file production, not the reference year: the supplied editions represent 2020 and 2021, so the slide label follows the reference period of the edition used, "
    "with the file production date kept separate if it needs to be quoted at all.",
    [(NOTES, "ProductNotes.txt, section 1", "a TIFF creation timestamp records file production rather than changing its reference year; the editions represent 2020 (v100) and 2021 (v200)"),
     (DERIV, "DERIVATION.json", "records the crops as derived windows of the native WorldCover tiles rather than as new observations")])

# ---------- eThekwini case ----------
A["02b49f14"] = ("Using vector area, the supplied northern tile covers 79.99 percent of the eThekwini boundary: 2,044.4 km² of the boundary falls inside the tile out of 2,555.9 km² total. "
    "The remainder lies south of the tile's lower edge.",
    [(RETK, "ethekwini_north_2021.tif, raster bounds", "tile bounds 30.5599 to 31.18625 east and -30.0 to -29.50108 north"),
     (MUNI, "municipalities.geojson, feature shapeName eThekwini", "boundary extent reaches -30.26878 south, so 2044.4 km2 of 2555.9 km2 falls inside the tile, i.e. 79.99%")])

A["0c8afc53"] = ("Yes, the mapped part contains Mangroves-class cells, so zero would be wrong. The Mangroves area inside the boundary part covered by the tile is 0.41 km², from 5,469 cells.",
    [(RETK, "ethekwini_north_2021.tif, class 95 inside the eThekwini boundary", "5469 cells totalling 0.4068 km2, i.e. 0.41 km2")])

A["4400acff"] = ("Mapped Tree cover is 13.08 percent of the valid mapped area for Cape Town and 46.46 percent for this eThekwini extract. That does not prove which whole city is greener: the eThekwini figure covers only the northern 79.99 percent of that "
    "municipality inside one tile window, while the Cape Town figure covers the full supplied boundary, so the two shares describe different scopes as well as different places.",
    [(R21, "cape_town_2021.tif, class 10 inside the City of Cape Town boundary", "320.0 km2 of 2445.7 km2 = 13.08%"),
     (RETK, "ethekwini_north_2021.tif, class 10 inside the eThekwini boundary", "949.8 km2 of 2044.2 km2 = 46.46%, covering only the tile-covered northern part"),
     (GUIDE, "ReadingGuide.md, eThekwini paragraph", "the eThekwini case supplies the northern WorldCover tile only, and a source-window edge is not a municipal boundary")])

A["a5cef3fb"] = ("The gap is to the south. The tile covers from -30.0 down to -29.50108 north, while the eThekwini boundary extends to -30.26878, so the missing piece lies below the tile's southern edge and the adjacent tile on the same 3-by-3-degree grid "
    "is S33E030. The eastern and western extents already match the boundary.",
    [(RETK, "ethekwini_north_2021.tif, raster bounds", "the tile spans -30.0 to -29.50108 in latitude"),
     (MUNI, "municipalities.geojson, feature shapeName eThekwini", "the boundary reaches -30.26878 in latitude while its longitudes 30.56 to 31.1862 already fit the tile"),
     (NOTES, "ProductNotes.txt, section 1", "a tile's name identifies its southwest corner and the adjacent tile to the south of S30E030 is S33E030")])

A["cb6085a2"] = ("Within the tile-covered part of eThekwini, 949.8 km² is labelled Tree cover, which is 46.46 percent of the 2,044.2 km² valid mapped area.",
    [(RETK, "ethekwini_north_2021.tif, class 10 inside the eThekwini boundary", "949.788 km2 of 2044.209 km2 valid area, i.e. 46.46%")])

A["d63c8f87"] = ("Built-up is 18.71 percent of the same northern extract, from 382.4 km² of the 2,044.2 km² valid mapped area, with water kept in the total exactly as in the tree-cover calculation.",
    [(RETK, "ethekwini_north_2021.tif, class 50 inside the eThekwini boundary", "382.371 km2 of 2044.209 km2 = 18.71%, with class 80 water included in the denominator")])


def merge():
    src = list(csv.DictReader(open("Test.csv", encoding="utf-8")))
    pref = {}
    for r in src:
        pref.setdefault(r["ID"][:8], []).append(r["ID"])
    out = json.load(open("answers.json", encoding="utf-8"))
    added = 0
    for k, (ans, ev) in A.items():
        ids = pref.get(k, [])
        if len(ids) != 1:
            print("SKIP", k, ids)
            continue
        out[ids[0]] = {"answer": ans, "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in ev]}
        added += 1
    json.dump(out, open("answers.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("added", added, "total", len(out))


if __name__ == "__main__":
    merge()
