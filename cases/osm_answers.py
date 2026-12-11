"""Answers for the 32 Zürich tree-register questions."""
import json, csv

INV = "SRC_2af3e1e5670c"
REG = "SRC_6d18ee871a91"
CROWN = "SRC_abecc73b3d4f"
POS = "SRC_277c7db645d0"
PART = "SRC_3f651df50a11"
CNT = "SRC_48dbc4d94819"
IMETA = "SRC_9695810b87c3"
RMETA = "SRC_a906ac21f742"
GUIDE = "SRC_d4e2d2d292c6"
A = {}

# ---- coverage-and-time ----
A["05ac854c"] = ("The register holds 81,142 point records and the inventory 150,129, a difference of 68,987 records. That difference cannot be described as trees planted since the older dataset: the two are different products "
    "with different scopes, the inventory combines the GSZ tree cadastre with swisstopo's TLM3D landscape model while the register is the cadastre alone, and the supplied dates do not establish that one precedes the other as a planting history.",
    [(REG, "register.geojson, feature count", "81142 point records"),
     (INV, "inventory.geojson, feature count", "150129 point records, a difference of 68987"),
     (IMETA, "inventory-metadata.json, result.notes", "the inventory is based on the GSZ tree cadastre and the swisstopo TLM3D landscape model, so it is a derived composite rather than a later planting list")])

A["4aae90b2"] = ("No. The register is the city tree cadastre, classified as Parkbaum 57,878 and Strassenbaum 23,264 records, and the inventory adds TLM3D single trees; neither is a census of every tree in Zürich, "
    "and private gardens and woodland are not covered by these records. The supplied files document municipal and model-derived trees, not all vegetation in the city.",
    [(REG, "register.geojson, column kategorie", "57878 Parkbaum and 23264 Strassenbaum records"),
     (IMETA, "inventory-metadata.json, result.notes", "the inventory is a city-wide tree inventory based on the GSZ tree cadastre and the swisstopo TLM3D landscape model"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "the point files are complete frozen responses to their own products, which is not the same as covering every tree in the city")])

A["5a7896d5"] = ("No. Downloading the files today does not make their content a 2026 observation: the datenstand field in both the register and the inventory is 202212151503, i.e. 15 December 2022, and the inventory metadata records dateLastUpdated 15.12.2022. "
    "The years to mention are the 2022 data stand for the tree records, with the swisstopo TLM3D landscape model as an upstream input.",
    [(INV, "inventory.geojson, property datenstand", "202212151503 on every record"),
     (PART, "tree-parts-view.geojson, property datenstand", "202212151503 on every record"),
     (IMETA, "inventory-metadata.json, result.dateLastUpdated", "15.12.2022")])

A["e6b7d302"] = ("Start with the current register. It is the cadastre product and carries a pflanzjahr on 72,834 of its 81,142 records, so planting years are recorded there, whereas assuming the derived inventory is newer because it is larger "
    "inverts the logic: the inventory is larger because it merges the cadastre with TLM3D model trees, not because it is a later survey.",
    [(REG, "register.geojson, column pflanzjahr", "8308 of 81142 records have no planting year, so 72834 carry one"),
     (INV, "inventory.geojson, column pflanzjahr", "87139 of 150129 records have no planting year"),
     (IMETA, "inventory-metadata.json, result.notes", "the inventory is a derived composite of the cadastre and the TLM3D landscape model")])

# ---- cross-source-record-linking ----
A["3347be93"] = ("Stripping the leading BK_ from the 77,229 inventory BK_ identifiers gives 77,229 keys of which 70,908 also occur as register baumnummer values. 6,321 keys occur only in the inventory and 10,234 occur only in the register, "
    "so the two keyspaces overlap substantially but are not identical.",
    [(INV, "inventory.geojson, column baumnummer, entries starting BK_", "77229 identifiers, stripped to 77229 distinct keys"),
     (REG, "register.geojson, column baumnummer", "70908 of those keys also appear, leaving 10234 register-only keys"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "German field values and identifiers are unchanged, so the strings must be compared as recorded")])

A["35914c48"] = ("No, objectid 1 is not a valid match. In the crown drawing objectid 1 is baumnummer SE-5521 with objid 100001, while in the register objectid 1 is baumnummer nn-1851, a Juglans regia walnut outside the city area. "
    "The field to inspect instead is baumnummer, which both products carry as the tree identifier.",
    [(CROWN, "crown-drawing-view.geojson, feature with objectid 1", "baumnummer SE-5521 and objid 100001"),
     (REG, "register.geojson, feature with objectid 1", "baumnummer nn-1851, a Juglans regia record in quartier ausserhalb Stadtgebiet"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "identifiers are unchanged, so baumnummer is the shared tree key rather than a per-file row counter")])

A["4561842e"] = ("The inventory splits into 77,229 identifiers with the BK_ namespace and 72,900 with the TLM3D_ namespace. They are not interchangeable labels for one input source: BK_ identifiers carry the tree cadastre numbers and "
    "also carry a uuid_tlm3d that is exactly the field left empty on those rows, while TLM3D_ identifiers carry the swisstopo landscape-model UUID instead.",
    [(INV, "inventory.geojson, column baumnummer, prefix counts", "77229 records prefixed BK_ and 72900 prefixed TLM3D_"),
     (INV, "inventory.geojson, columns baumnummer and uuid_tlm3d", "the uuid_tlm3d field is empty on exactly the 77229 BK_ records"),
     (IMETA, "inventory-metadata.json, result.notes", "the inventory merges the GSZ cadastre and the swisstopo TLM3D landscape model, two distinct inputs")])

A["842e0d30"] = ("Stripping only the leading BK_ from the inventory identifiers leaves 70,908 keys that also occur as register baumnummer values.",
    [(INV, "inventory.geojson, column baumnummer with the leading BK_ removed", "70908 distinct keys match"),
     (REG, "register.geojson, column baumnummer", "those 70908 values exist as register tree numbers")])

# ---- drawing-analysis ----
A["69b883f7"] = ("One polygon fails validation: WD-13735, a ring self-intersection at approximately easting 2680698.55 and northing 1247600.92 in EPSG:2056. It should not be silently dropped, because a dropped row changes the denominator "
    "and hides a source defect; the row should be reported and the geometry repaired explicitly, if repairs are permitted at all.",
    [(CROWN, "crown-drawing-view.geojson, geometry of baumnummer WD-13735", "invalid polygon, ring self-intersection near 2680698.55, 1247600.92 in EPSG:2056"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "do not silently repair geometric defects or drop them")])

A["a2173b58"] = ("WD-6294 has the largest crown footprint of the three, at 139.83 square metres in EPSG:2056. WO-5718 is 73.93 square metres and SE-5521 is 41.64 square metres.",
    [(CROWN, "crown-drawing-view.geojson, planar areas in EPSG:2056", "SE-5521 41.64196197, WO-5718 73.93310698 and WD-6294 139.83174095 square metres, so WD-6294 is the largest")])

A["ae2a9995"] = ("WD-6294's supplied crown footprint is 98.19 square metres larger than SE-5521's, computed from the unrounded planar areas of 139.83174095 and 41.64196197 square metres.",
    [(CROWN, "crown-drawing-view.geojson, planar areas in EPSG:2056", "139.83174095 minus 41.64196197 gives 98.18977898 square metres")])

A["e6e3b713"] = ("No. The drawing contains 200 features, a bounded native subset rather than the whole city, and their summed planar area is 18,277.81 square metres. Reporting that as the city's total canopy cover would extrapolate a bounded view to the full service, "
    "which the reading guide explicitly forbids, and it would also count drawn crown footprints rather than measured canopy.",
    [(CROWN, "crown-drawing-view.geojson, feature count and summed area in EPSG:2056", "200 features totalling 18277.81 square metres"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "the crown, position-symbol and 3D part collections are bounded native requests, not complete or random samples, and a service-wide bbox does not override that scope")])

# ---- geometry-and-source-meaning ----
A["af51e25c"] = ("No locations have been lost. The geometrie_gdo field is null on all 81,142 register records, but the coordinates are carried in the GeoJSON point geometry of each feature, so the field being empty describes a not-populated attribute column "
    "rather than missing positions.",
    [(REG, "register.geojson, column geometrie_gdo", "null on all 81142 records"),
     (REG, "register.geojson, feature geometry", "every record carries a Point geometry with longitude and latitude"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "use native nulls without filling them")])

A["e55bfe8f"] = ("4,162 register records are marked Unbekannte Qualität. That label does not justify treating them as accurately surveyed points: it explicitly states the quality is unknown, and it sits in a field whose other values distinguish Bildschirmeingabe (46,654), "
    "Eingemessen (29,510), Digitalisierung oder ELTA2 (677) and Luftbild (128), so the categories are grades of provenance that must be reported as recorded.",
    [(REG, "register.geojson, column genauigkeit", "4162 records marked Unbekannte Qualitat, against 46654 Bildschirmeingabe, 29510 Eingemessen, 677 Digitalisierung oder ELTA2 and 128 Luftbild")])

A["eaa5b884"] = ("The circles are position symbols, not trunks. Measuring the drawn rings in EPSG:2056 gives radii of roughly 0.07 to 0.19 metres, with a median maximum radius of 0.17 metres, which is a cartographic marker size rather than a measured trunk radius, "
    "and the position drawing is a bounded 200-feature view in any case.",
    [(POS, "position-symbol-view.geojson, rings of the 200 features in EPSG:2056", "radii between about 0.07 and 0.19 m with a median maximum around 0.17 m"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "the position-symbol collection is a bounded native request, and model or drawing results are not verified physical measurements")])

A["f317182a"] = ("No. An eight-metre crown diameter in the supplied data is the recorded or modelled kronendurchmesser attribute, not evidence that someone measured that crown. The register records kronendurchmesser for all 81,142 rows, which is a populated attribute column, "
    "and the guide states that model and drawing results are not verified present-day physical measurements.",
    [(REG, "register.geojson, column kronendurchmesser", "populated on all 81142 records, so the value is a recorded attribute rather than a one-off field measurement"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "model/drawing results are not verified present-day physical measurements")])

# ---- hypothetical-neighbourhood ----
A["19c14448"] = ("No, the two must not be mixed. The inventory x and y fields are already projected coordinates in metres, around 2,683,783.95 and 1,252,015.69, while the GeoJSON coordinates are longitude and latitude around 8.55 and 47.41 degrees. "
    "A 75-metre Euclidean calculation requires both points transformed to EPSG:2056 first, not a mixture of the two spaces.",
    [(INV, "inventory.geojson, properties x and y", "x 2683783.95 and y 1252015.69, i.e. projected metres"),
     (INV, "inventory.geojson, feature geometry", "longitude 8.548822 and latitude 47.413622 in EPSG:4326"),
     (GUIDE, "ReadingGuide.txt, planar measure convention", "transform native GeoJSON longitude/latitude from EPSG:4326 to EPSG:2056 with x/y order and use Euclidean metres")])

A["1d1103b2"] = ("12 register records fall within 75 metres of WD-10651, including the anchor record itself. All 12 carry status Grünanlage.",
    [(REG, "register.geojson, all records within 75 m of WD-10651 in EPSG:2056", "12 records including the anchor, all with status Grunanalage")])

A["538aff5b"] = ("4 of the 12 records in that circle have a planting year of 2000 or later, which is 33.33 percent of the selected entries.",
    [(REG, "register.geojson, records within 75 m of WD-10651 with pflanzjahr >= 2000", "4 of 12 records, i.e. 33.33%")])

A["dab8e25e"] = ("The nearest other register entry is WD-10650, at 4.93 metres in the EPSG:2056 plane.",
    [(REG, "register.geojson, planar distances from WD-10651 in EPSG:2056", "WD-10650 at 4.93 m is the minimum excluding the anchor itself")])

# ---- irchel-cohort ----
A["10441392"] = ("Among the 2,045 register records with strasse exactly Uni Irchel, Winterthurerstr. 190, the most common native genus is Quercus with 323 entries, ahead of Acer with 299 and Betula with 292.",
    [(REG, "register.geojson, column baumgattunglat filtered to strasse = 'Uni Irchel, Winterthurerstr. 190'", "Quercus 323, Acer 299, Betula 292 of 2045 records")])

A["b3951964"] = ("Of the 2,032 Irchel records with a known planting year, 629 were planted in 2000 or later, which is 30.95 percent.",
    [(REG, "register.geojson, Irchel records with pflanzjahr present", "2032 records, of which 629 have pflanzjahr >= 2000, i.e. 30.95%")])

A["c63a9596"] = ("No. pflanzjahr records the planting year of the individual tree, so it cannot be turned into a biological age without knowing whether the record refers to the planted specimen or a grafted cultivar, and filling missing years with zero would assert "
    "a planting year of year zero. 13 of the 2,045 Irchel records have no planting year and must stay null.",
    [(REG, "register.geojson, Irchel records, column pflanzjahr", "13 of 2045 records have no planting year"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "use native nulls without filling them and do not invent missing field values")])

A["e92d0290"] = ("Uni Irchel, Winterthurerstr. 190 has 2,045 register records, of which 13 have no planting year.",
    [(REG, "register.geojson, strasse = 'Uni Irchel, Winterthurerstr. 190'", "2045 records, 13 with pflanzjahr null")])

# ---- native-coding-and-denominators ----
A["0296d851"] = ("No. The 77,229 inventory rows with an empty uuid_tlm3d are exactly the rows whose baumnummer starts with BK_, i.e. the cadastre-derived trees that have no swisstopo landscape-model counterpart. The empty field is a provenance marker, not a validity flag, "
    "and those rows are still valid inventory entries.",
    [(INV, "inventory.geojson, column uuid_tlm3d", "empty on 77229 of 150129 records"),
     (INV, "inventory.geojson, columns baumnummer and uuid_tlm3d", "the 77229 BK_ records are exactly the ones with an empty uuid_tlm3d")])

A["5fe569fc"] = ("Excluding rows labelled ausserhalb Stadtgebiet removes 1,568 register records and leaves 79,574. That is not a substitute for a boundary overlay: the label is a recorded quartier value from the source, not a geometric clip, "
    "so records inside the municipality with a different quartier label are retained and any record whose label is wrong would be mishandled.",
    [(REG, "register.geojson, column quartier", "1568 records carry ausserhalb Stadtgebiet, leaving 79574 of 81142"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "German field values are unchanged and are recorded attributes rather than geometric operations")])

A["be0c72a6"] = ("The two fields give different counts because they are different classifications. kategorie yields 23,264 Strassenbaum records, while status yields 23,257 with the value Strassenbaum plus 7 with the value Strassenbaum (A). "
    "The 7 extra records are street trees recorded under a variant status label rather than missing from kategorie.",
    [(REG, "register.geojson, column kategorie", "23264 Strassenbaum records"),
     (REG, "register.geojson, column status", "23257 Strassenbaum plus 7 Strassenbaum (A), and 57878 Parkbaum records carry other status values such as Grunanlage")])

A["fed2222d"] = ("87,139 of the 150,129 inventory entries have no planting year. An unknown planting year does not mean the tree was newly planted: the null records the absence of a recorded year, and the inventory explicitly mixes cadastre records with TLM3D model trees "
    "that never carried a planting year.",
    [(INV, "inventory.geojson, column pflanzjahr", "87139 of 150129 records are null"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "use native nulls without filling them; a null is not a zero or a planting event")])

# ---- three-dimensional-representation ----
A["0b24a2ac"] = ("All 200 features of the supplied 3D view carry baumteil = Stamm, which shows only that this bounded extract contains stem parts. It does not show that the full service has no crown models, because the view is a bounded native request rather than the whole service.",
    [(PART, "tree-parts-view.geojson, column baumteil", "Stamm on all 200 features"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "the 3D part collection preserves a bounded native request and must not be extrapolated to the full service")])

A["52e3a554"] = ("No. A width taken from a 3D crown model is a modelled representation, not a measured canopy width, so it cannot support a clearance decision. The reading guide also warns that the 3D parts are drawing and model results rather than verified present-day physical measurements, "
    "and the supplied view contains only stems in any case.",
    [(PART, "tree-parts-view.geojson, column baumteil", "all 200 features are Stamm, with no crown part in the extract"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "model/drawing results are not verified present-day physical measurements")])

A["6a3f0926"] = ("For BK_WD-10651 the supplied Stamm geometry spans 4.5 metres vertically, from z 426.9168 to 431.4168 in the native coordinates, against a whole-tree height attribute hoehe_baum_total of 20.0 metres. "
    "The two measure different things: the 4.5 m is the vertical extent of the supplied stem part only, not the whole-tree height nor a datum-corrected height.",
    [(PART, "tree-parts-view.geojson, BK_WD-10651, z values of the Stamm geometry", "z from 426.9168 to 431.4168, an extent of 4.5 m"),
     (PART, "tree-parts-view.geojson, BK_WD-10651, property hoehe_baum_total", "20.0"),
     (GUIDE, "ReadingGuide.txt, height extent convention", "height extents are max(Z) minus min(Z) within the specified native 3D part and are not automatically whole-tree height")])

A["d2df0ea3"] = ("No. The 300,258 figure is the publisher's feature count for the 3D tree-parts service, and one tree can be represented by more than one part feature, so comparing it with the 150,129 inventory points does not show twice as many trees. "
    "The count is also a publisher hits response rather than a computed census.",
    [(CNT, "tree-parts-count.xml, numberOfFeatures", "300258, a publisher WFS response count"),
     (INV, "inventory.geojson, feature count", "150129 inventory points"),
     (PART, "tree-parts-view.geojson, column baumteil", "features represent parts such as Stamm, so a tree can appear as several features"),
     (GUIDE, "ReadingGuide.txt, scope and provenance", "tree-parts-count.xml is an unchanged publisher hits response, not a computed tree census")])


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
