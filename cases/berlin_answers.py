"""Answers for the 8 Berlin tree-register clusters (32 questions)."""
import json, csv

PARK = "SRC_05a9394d05c7"
STR = "SRC_3b4b65dd8e3d"
PARKGJ = "SRC_532eef0afda1"
STRGJ = "SRC_ec49599c7cc8"
PARKGP = "SRC_9f709e2c940e"
STRGP = "SRC_9ca54b6f58c8"
PXS = "SRC_bcdbe3f3adae"
SXS = "SRC_795fa0ae56f1"
CSW = "SRC_154de5e9512c"
CAP = "SRC_50064e431b16"
GS = "SRC_19438b79f2d9"
A = {}

A["00805c1a"] = ("Tilia is the most common Latin genus across both layers, with 438 records, which is 35.52 percent of all 1,233 returned trees "
    "(838 park records plus 395 street records). The next most common are Acer with 214 and Aesculus with 165.",
    [(PARK, "anlagenbaeume.gml, field gattung, all 838 records", "Tilia appears 264 times in the park layer"),
     (STR, "strassenbaeume.gml, field gattung, all 395 records", "Tilia appears 174 times in the street layer, giving 438 of 1233 records = 35.52%")])

A["0df244bf"] = ("No, Tilia is not equally common in the two layers. It accounts for 264 of the 838 park records, i.e. 31.50 percent of that layer, "
    "but 174 of the 395 street records, i.e. 44.05 percent of the street layer.",
    [(PARK, "anlagenbaeume.gml, field gattung, all 838 records", "264 Tilia records out of 838 = 31.50%"),
     (STR, "strassenbaeume.gml, field gattung, all 395 records", "174 Tilia records out of 395 = 44.05%")])

A["2e6b0310"] = ("Across the two layers there are 94 distinct art_bot labels and 36 distinct gattung labels. The art_bot label count cannot be presented as a count of biological species: "
    "the field is a botanical name string whose granularity varies - several labels are cultivar or aggregate forms of the same species, and the label set depends on how the register's editors recorded each entry - "
    "so 94 labels are 94 recorded names, not 94 species.",
    [(PARK, "anlagenbaeume.gml and strassenbaeume.gml, field art_bot, distinct non-null values", "94 distinct art_bot labels across both layers"),
     (STR, "strassenbaeume.gml, field gattung, distinct non-null values", "36 distinct gattung labels across both layers"),
     (PXS, "anlagenbaeume.schema.xsd, annotation for art_bot", "the field is documented only as Baumart (Botanisch), a recorded name label")])

A["4440035f"] = ("No, that average is not the correct overall share. Pooling both layers gives 438 of 1,233 records, i.e. 35.52 percent. Averaging the two layer percentages gives 37.78 percent, "
    "which is wrong because it weights the 395 street records equally with the 838 park records; the pooled figure weights each tree once and the park layer carries more than twice as many records.",
    [(PARK, "anlagenbaeume.gml, 838 records with 264 Tilia", "park share 31.50%"),
     (STR, "strassenbaeume.gml, 395 records with 174 Tilia", "street share 44.05%; pooled 438/1233 = 35.52% versus the unweighted mean of 37.78%")])

A["4b3ce667"] = ("One record falls outside the box: street tree gisid 00008100_00150580 at easting 391270.01759996 and northing 5820500.38479967. "
    "It crosses the northern edge, northing 5820500, by 0.38 metres; its easting is well inside the 391000 to 392000 range.",
    [(STR, "strassenbaeume.gml, gml:pos of gisid 00008100_00150580", "easting 391270.01759996 and northing 5820500.38479967, i.e. 0.38479967 m above 5820500"),
     (PARK, "anlagenbaeume.gml, all gml:pos values", "all 838 park records lie inside the box"),
     (GS, "SourceGuide.txt, WFS query sentence", "the frozen query requested bbox 391000,5819500,392000,5820500 in EPSG:25833")])

A[["92a82540"][0]] = ("Applying the inclusive box 391000 <= easting <= 392000 and 5819500 <= northing <= 5820500 leaves 838 park records and 394 street records, so 1,232 records remain "
    "and exactly 1 record is removed, because every park point and all but one street point are already inside the box.",
    [(PARK, "anlagenbaeume.gml, all gml:pos values tested against the box", "838 of 838 park records inside, 0 removed"),
     (STR, "strassenbaeume.gml, all gml:pos values tested against the box", "394 of 395 street records inside, 1 removed (gisid 00008100_00150580)"),
     (GS, "SourceGuide.txt, strict point-in-rectangle sentence", "a strict point-in-rectangle calculation must apply its stated coordinate bounds rather than treating a response count as geometric proof")])

A["b32503dd"] = ("No. The declared service scope covers street trees and only part of the park-tree inventory, and this extract is a single frozen WFS window of bbox 391000,5819500 to 392000,5820500 "
    "in EPSG:25833 with count 5000, which returned 838 park and 395 street records. Forests and the remainder of the parks are not in scope, so the extract supports statements about these 1,233 returned records "
    "inside that window, not a complete count of every tree in Berlin.",
    [(GS, "SourceGuide.txt, service scope sentence", "the declared service scope is street trees and part of the park-tree inventory, and the selected window is not city-wide coverage"),
     (PARK, "anlagenbaeume.gml, all returned records", "838 park records returned"),
     (STR, "strassenbaeume.gml, all returned records", "395 street records returned")])

A["df8a0d48"] = ("There are 1,233 distinct registered trees: 838 in the park layer and 395 in the street layer, and all 1,233 gisid values are distinct across the two layers. "
    "The GML, GeoJSON and GeoPackage downloads are three representations of those same records, so counting each format would triple the total without adding a single tree.",
    [(PARK, "anlagenbaeume.gml, field gisid", "838 records, all with distinct gisid values"),
     (STR, "strassenbaeume.gml, field gisid", "395 records, distinct from the park gisid values, giving 1233 distinct ids"),
     (PARKGJ, "anlagenbaeume.geojson, totalFeatures and numberReturned", "same records re-expressed as GeoJSON, not additional sampled trees"),
     (GS, "SourceGuide.txt, multiple representations sentence", "native GML, GeoJSON and GeoPackage responses are multiple representations, not additional sampled trees")])

A["1ae0ebbd"] = ("Both crowns have a recorded diameter of 22.0 metres, so each circle has an area of 380.13 square metres and their centres are 8.92 metres apart. "
    "The two circles overlap over 189.39 square metres.",
    [(PARK, "anlagenbaeume.gml, gisid 00008100_0029b9f2 and 00008100_0029b9f6, fields kronedurch and gml:pos", "both kronedurch 22.0 m with centres 8.921071 m apart; circle intersection area 189.388985 m2"),
     (PXS, "anlagenbaeume.schema.xsd, annotation for kronedurch", "Krone Durchmesser in m, so the recorded value is a diameter in metres")])

A["7ebfcde9"] = ("Treating the crown of park tree 00008100_0014f10e as a circle with its recorded diameter of 7.0 metres gives a disc area of 38.48 square metres.",
    [(PARK, "anlagenbaeume.gml, gisid 00008100_0014f10e, field kronedurch", "kronedurch 7.0 m, so pi x 3.5^2 = 38.484510 m2"),
     (PXS, "anlagenbaeume.schema.xsd, annotation for kronedurch", "Krone Durchmesser in m")])

A["d91eaaf6"] = ("The two 22.0 metre circles together cover 570.88 square metres of ground: 380.13 square metres each minus the 189.39 square metres they share, so the shared area is counted once.",
    [(PARK, "anlagenbaeume.gml, gisid 00008100_0029b9f2 and 00008100_0029b9f6, fields kronedurch and gml:pos", "two circles of 380.132711 m2 each with 189.388985 m2 of overlap, union 570.876437 m2")])

A["f27784c0"] = ("No. The supplied geometries are point locations for each registered tree, and kronedurch is a recorded crown diameter in metres, not a mapped canopy polygon. "
    "A circle built from that diameter is an explicit hypothetical approximation, so it cannot be presented as measured shaded ground area at noon, which would require sun angle, canopy shape and actual crown geometry.",
    [(PARK, "anlagenbaeume.gml, geometry of every record", "each record carries a single gml:pos point, with no polygon geometry"),
     (PXS, "anlagenbaeume.schema.xsd, annotation for kronedurch", "the field is a crown diameter in metres, a measurement, not a canopy outline"),
     (GS, "SourceGuide.txt, final sentence", "question-defined circles are explicit hypothetical calculations, not actual canopy polygons or measured shade")])

A["4e909e0b"] = ("Approximating the trunk of park tree 00008100_0014f10e as a perfect circle, a recorded circumference of 100 cm gives a diameter of 31.83 cm, since 100 / pi = 31.831.",
    [(PARK, "anlagenbaeume.gml, gisid 00008100_0014f10e, field stammumfg", "stammumfg 100, documented as trunk circumference in centimetres, so diameter = 100/pi = 31.83 cm"),
     (PXS, "anlagenbaeume.schema.xsd, annotation for stammumfg", "Stamm Umfang in cm")])

A["b087f245"] = ("stammumfg is the trunk circumference, documented in the native schema as Stamm Umfang in cm, so 100 means a circumference of 100 centimetres. That is 1.00 metre of circumference, "
    "not a diameter in metres; the corresponding diameter would be 0.32 metres.",
    [(PXS, "anlagenbaeume.schema.xsd, annotation for stammumfg", "Stamm Umfang in cm, i.e. trunk circumference in centimetres"),
     (PARK, "anlagenbaeume.gml, gisid 00008100_0014f10e, field stammumfg", "stored value 100, which is 100 cm or 1.00 m of circumference")])

A["d27370df"] = ("None disagree: across the 1,200 records that carry both fields, 2026 minus pflanzjahr equals the stored standalter in every case, so there are 0 disagreements. "
    "That agreement does not tell us when each tree was measured - standalter is documented as a standing age value in years, and the export carries no per-record measurement date, "
    "so agreement only shows the age and planting-year fields are internally consistent.",
    [(PARK, "anlagenbaeume.gml and strassenbaeume.gml, fields standalter and pflanzjahr", "1200 records carry both fields and 0 disagree when standalter is compared with 2026 - pflanzjahr"),
     (PXS, "anlagenbaeume.schema.xsd, annotation for standalter", "the field is documented as Standalter, a standing age, with no measurement date")])

A["fe8da8d5"] = ("Of the 1,200 records with a known planting year, 57 fall in 2020 through 2025 inclusive, which is 4.75 percent.",
    [(PARK, "anlagenbaeume.gml and strassenbaeume.gml, field pflanzjahr", "1200 records have a non-null pflanzjahr and 57 of them are between 2020 and 2025, i.e. 4.75%")])

A["0193ab0c"] = ("Nine streets meet the screen of at least ten returned street-tree records and a Tilia share no higher than 50 percent. The highest Tilia share among them belongs to Am Zwirngraben, "
    "with 7 Tilia out of 16 records, i.e. 43.75 percent. It has no tie: the next highest are Hinter der Katholischen Kirche with 7 of 19, 36.84 percent, and Oranienburger Strasse with 4 of 12, 33.33 percent.",
    [(STR, "strassenbaeume.gml, fields strname and gattung, records grouped by street", "14 streets have at least 10 records; 9 of them have a Tilia share at or below 50%; Am Zwirngraben has 7 of 16 = 43.75%"),
     (GS, "SourceGuide.txt, hypothetical-rules sentence", "question-defined selection rules are hypothetical calculations")])

A["38845aa6"] = ("The publisher metadata attaches the Datenlizenz Deutschland - Zero - Version 2.0 (Data Licence Germany - Zero - Version 2.0) to this tree-register service, "
    "with the licence link https://www.govdata.de/dl-de/zero-2-0. It is stated as a service-level constraint, not a licence of any map background or software package.",
    [(CSW, "publisher_csw.xml, gmd:otherConstraints gco:CharacterString", "Fur die Nutzung der Daten ist die Datenlizenz Deutschland - Zero - Version 2.0 anzuwenden, abrufbar uber https://www.govdata.de/dl-de/zero-2-0"),
     (CAP, "capabilities.xml, ows:Fees element", "the same Datenlizenz Deutschland - Zero - Version 2.0 statement with the govdata licence link")])

A["41f0526b"] = ("Spandauer Strasse has the most street-tree records in this extract, with 55. It is not a whole-street Berlin inventory total: the extract is a single frozen WFS window of bbox "
    "391000,5819500 to 392000,5820500, so only the part of the street inside that box is represented, and 30 street names appear in total.",
    [(STR, "strassenbaeume.gml, field strname, record counts", "Spandauer Strasse 55 records, Breite Strasse 46, Monbijouplatz 31; 30 distinct street names"),
     (GS, "SourceGuide.txt, WFS query and scope sentences", "the extract is one frozen bbox query and the selected window is not city-wide coverage")])

A["90267fa9"] = ("Yes, the native record still identifies the Latin genus: for gisid 00008100_0022a4bf the German genus field gattung_deutsch is null, but the gattung field holds Prunus. "
    "The German species name art_dtsch is Pflaume and the botanical name art_bot is Prunus domestica, so the Latin genus is Prunus.",
    [(PARK, "anlagenbaeume.gml, gisid 00008100_0022a4bf, fields gattung_deutsch, gattung, art_dtsch and art_bot", "gattung_deutsch null, gattung Prunus, art_dtsch Pflaume, art_bot Prunus domestica")])

A["3f951fa1"] = ("The register records the owner label 'Land Berlin' for all 1,233 returned trees, i.e. every park and street record carries that value in the eigentuemer field. "
    "This is the register field as recorded and not a separate legal ownership determination.",
    [(PARK, "anlagenbaeume.gml, field eigentuemer, all 838 records", "eigentuemer Land Berlin for every record"),
     (STR, "strassenbaeume.gml, field eigentuemer, all 395 records", "eigentuemer Land Berlin for every record"),
     (PXS, "anlagenbaeume.schema.xsd, annotation for eigentuemer", "the field is documented as Eigentuemer, the register's owner label")])

A["4283d79d"] = ("They are not an hour apart; they are the same instant expressed in two zones. The GML timestamp 2026-11-04T13:02:07.609+01:00 equals 12:02:07.609Z, and the GeoJSON timestamp is 12:02:07.655Z, "
    "so their actual separation is 0.046 seconds, which is a serialisation difference rather than a clock offset.",
    [(PARK, "anlagenbaeume.gml, root attribute timeStamp", "2026-11-04T13:02:07.609+01:00"),
     (PARKGJ, "anlagenbaeume.geojson, top-level timeStamp", "2026-11-04T12:02:07.655Z, i.e. 0.046 s later than the GML instant")])

A["d649ef35"] = ("395 fid values occur in both GeoPackage layers, because each table numbers its rows from 1 and the park table has 838 rows while the street table has 395. "
    "Those matches do not identify the same trees: fid is a per-table row counter, and the same fid carries a different gisid in each layer, so the technical key gisid is the field that identifies a tree.",
    [(PARKGP, "anlagenbaeume.gpkg, table anlagenbaeume, column fid", "838 rows numbered from 1"),
     (STRGP, "strassenbaeume.gpkg, table strassenbaeume, column fid", "395 rows numbered from 1, so all 395 values are shared with the park table"),
     (PXS, "anlagenbaeume.schema.xsd, annotation for gisid", "gisid is documented as Technischer Schlussel, the technical key")])

A["e84cd432"] = ("No, standortnr is not sufficient to identify a record. Nine park records carry the exact value '7' in standortnr, so that value cannot serve as a key. "
    "The documented technical key is gisid, annotated in the native schema as Technischer Schlussel.",
    [(PARK, "anlagenbaeume.gml, field standortnr, value '7'", "9 park records share the value 7, for example gisid 00008100_0014f134 and 00008100_0014fcec"),
     (PXS, "anlagenbaeume.schema.xsd, annotations for standortnr and gisid", "standortnr is Baum Nr. (tree number) while gisid is Technischer Schlussel, the technical key")])

A["43f6db7e"] = ("18 records have a null German genus label gattung_deutsch, and 0 records have a null Latin genus field gattung. So the dashboard would be flagging 18 records as unknown genus "
    "even though every one of them still carries a Latin genus value.",
    [(PARK, "anlagenbaeume.gml and strassenbaeume.gml, field gattung_deutsch", "18 null values across the 1233 records"),
     (STR, "strassenbaeume.gml, field gattung", "0 null values across the 1233 records, so the Latin genus is always populated")])

A["585a7a0d"] = ("The record is park tree gisid 00008100_00229f65, which stores both kronedurch and baumhoehe as 0.0. Those two fields alone do not establish that the tree was removed: "
    "the reading guide states that zero measurements must not be reinterpreted as a removal event, and the export has no removal or status field to support that conclusion.",
    [(PARK, "anlagenbaeume.gml, gisid 00008100_00229f65, fields kronedurch and baumhoehe", "both stored as 0.0"),
     (GS, "SourceGuide.txt, final sentence", "do not silently fill nulls or reinterpret zero measurements as a removal event")])

A["ae027518"] = ("33 records have no planting year and 29 have no stored age, counted as null fields across the complete returned records rather than by how they look in a viewer.",
    [(PARK, "anlagenbaeume.gml and strassenbaeume.gml, field pflanzjahr", "33 null values across 1233 records"),
     (STR, "strassenbaeume.gml, field standalter", "29 null values across 1233 records")])

A["e6c6b765"] = ("Four records have no planting year but do carry a stored age: gisid 00008100_002a3fce, 00008100_003847e0, 00008100_003847e2 and 00008100_003847e3, all with standalter 0.0. "
    "The presence of a stored age does not make their native planting-year field known - pflanzjahr stays null, and an age of 0.0 is not a usable substitute for a planting year.",
    [(PARK, "anlagenbaeume.gml, records with pflanzjahr null and standalter present", "4 records, all with standalter 0.0 and pflanzjahr null"),
     (GS, "SourceGuide.txt, final sentence", "do not silently fill nulls")])

A["2d756935"] = ("Eight returned tree points lie within 20 metres of park tree 00008100_0014f10e, including the centre tree itself. All eight are park records and none is a street record; "
    "the nearest neighbours are 00008100_0014f134 at 5.67 m and 00008100_0014fbed at 5.81 m.",
    [(PARK, "anlagenbaeume.gml, all gml:pos values, planar distance to gisid 00008100_0014f10e", "8 records at or within 20 m, 0 of them in the street layer"),
     (STR, "strassenbaeume.gml, all gml:pos values", "no street record falls within 20 m of that point")])

A["a964c39a"] = ("The circles do not overlap. Park tree 00008100_00229d31 has a recorded crown diameter of 3.5 metres and street tree 00008100_0015058f one of 6.0 metres, and their centres are 6.72 metres apart, "
    "which is more than the 4.75 metre sum of the radii, so there is a gap of 1.97 metres between the nearest edges.",
    [(PARK, "anlagenbaeume.gml, gisid 00008100_00229d31, fields kronedurch and gml:pos", "kronedurch 3.5 m, radius 1.75 m"),
     (STR, "strassenbaeume.gml, gisid 00008100_0015058f, fields kronedurch and gml:pos", "kronedurch 6.0 m, radius 3.0 m; centre distance 6.718538 m, so the circles are disjoint with a 1.968538 m gap")])

A["c13d0d1b"] = ("Among records with a positive crown diameter the closest park-street pair is park tree 00008100_00229d31 and street tree 00008100_0015058f, whose centres are 6.72 metres apart. "
    "837 park records and 395 street records carry a positive crown diameter.",
    [(PARK, "anlagenbaeume.gml, records with kronedurch > 0", "837 records qualify"),
     (STR, "strassenbaeume.gml, records with kronedurch > 0", "395 records qualify; the minimum planar centre-to-centre distance over the cross-layer pairs is 6.718538 m")])

A["cf900a74"] = ("The native GeoJSON declares the CRS urn:ogc:def:crs:EPSG::25833, i.e. EPSG:25833 ETRS89 / UTM zone 33N, and its coordinates are stored in metres. "
    "Converting the recorded point of park tree 00008100_0014f10e (391969.38079996, 5820205.05289967) to geographic coordinates gives longitude 13.407758 and latitude 52.521232 to six decimals.",
    [(PARKGJ, "anlagenbaeume.geojson, top-level crs object and feature gisid 00008100_0014f10e geometry", "crs urn:ogc:def:crs:EPSG::25833 with coordinates [391969.38079996, 5820205.05289967]"),
     (GS, "SourceGuide.txt, CRS sentence", "read native CRS declarations for coordinates; planar calculations use the declared projected CRS")])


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
