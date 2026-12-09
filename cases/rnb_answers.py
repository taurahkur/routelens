"""Answers for the 8 RNB cases (32 questions), keyed by question-ID prefix."""
import json, os, csv, glob

REC, DET, GEO, COL, GUIDE = "SRC_c49f7085fa41", "SRC_73c107c36dd2", "SRC_19befa46a111", "SRC_4d411f4ccabb", "SRC_e0d7a21e2e5b"

A = {}

A["0bdc7a8d"] = (
    "CG81TDJ17AXG carries 8 address links in total: 5 are sourced from BAN and 3 from bdnb. "
    "Three of those 8 links have no ban_id at all (they are the bdnb-sourced rows), so exactly 5 links carry a BAN identifier.",
    [(REC, "Records.json, object rnb_id=CG81TDJ17AXG, array addresses (8 elements), field source", "5 rows source=BAN and 3 rows source=bdnb"),
     (REC, "Records.json, object rnb_id=CG81TDJ17AXG, array addresses, field ban_id", "3 of 8 address links have ban_id null")])

A["108e75f2"] = (
    "Yes. Both address records point to the same RNB building, 46JPDFD7KW3E. The two address IDs are 59350_3312_00281 "
    "(street_number 281, no repetition) and 59350_3312_00281_bis (street_number 281, street_rep BIS), both on Rue du Faubourg des Postes.",
    [(REC, "Records.json, object rnb_id=46JPDFD7KW3E, array addresses, fields id/street_number/street_rep/street", "ids 59350_3312_00281 and 59350_3312_00281_bis on the same building and street")])

A["8037ac50"] = (
    "The two queues are disjoint: 19 buildings have no address link at all, and 17 buildings have at least one address but are "
    "missing at least one ban_id. Total records are 100; the remaining 64 buildings have at least one address and a ban_id on every link.",
    [(REC, "Records.json, array addresses, all 100 objects", "19 objects have an empty addresses array; 17 objects have addresses with at least one null ban_id")])

A["bfdf71bf"] = (
    "Two RNB IDs are linked to 59 Rue de la Drève: SDDFJ7GK1S2X and 9WPKDNWAN51G, and they share the single address ID 59350_9427_00059. "
    "That shared address is not enough to merge them: a shared address link only says both buildings are associated with that street address, "
    "not that they are one building. The two RNB identifiers are distinct and their footprints do not overlap.",
    [(REC, "Records.json, objects rnb_id=SDDFJ7GK1S2X and rnb_id=9WPKDNWAN51G, array addresses", "both list address id 59350_9427_00059 with street_number 59"),
     (GUIDE, "SourceGuide.txt, paragraph on addresses and ext_ids", "addresses contains known links; they are links, not proof of a single building"),
     (GEO, "Buildings.geojson, features rnb_id=SDDFJ7GK1S2X and rnb_id=9WPKDNWAN51G, geometry", "the two supplied shapes do not intersect")])

A["1c7bc3e3"] = (
    "CG81TDJ17AXG is the largest measurable footprint in the extract, at 4,002.48 square metres in EPSG:2154. "
    "The next largest is F4MYKX9KMHRT at 2,637.97 square metres.",
    [(GEO, "Buildings.geojson, feature rnb_id=CG81TDJ17AXG, geometry (MultiPolygon)", "layer area in EPSG:2154 = 4002.48 m2, the maximum of all features"),
     (GEO, "Buildings.geojson, feature rnb_id=F4MYKX9KMHRT, geometry", "second largest at 2637.97 m2")])

A["47cc824c"] = (
    "Among the buildings that actually have a polygon, the mean footprint is 174.34 square metres. "
    "The denominator is 98: 98 of the 100 records carry a MultiPolygon, while 2 records (AFNXDGS3A76N and RPJ52H7SWNR2) carry only a Point "
    "and are excluded rather than counted as zero.",
    [(GEO, "Buildings.geojson, all 100 features, geometry type", "98 MultiPolygon features and 2 Point-only features"),
     (GEO, "Buildings.geojson, polygon features, area in EPSG:2154", "sum 17085.10 m2 over 98 polygons gives a mean of 174.34 m2")])

A["6590af32"] = (
    "Filling the interior ring of 2NFE43TWFY9K would overstate its footprint by 37.49 square metres: the shape with the hole measures "
    "325.40 square metres and the hole-filled version measures 362.89 square metres.",
    [(GEO, "Buildings.geojson, feature rnb_id=2NFE43TWFY9K, geometry rings", "outer ring plus one interior ring; hole area = 362.89 - 325.40 = 37.49 m2 in EPSG:2154")])

A["e3e2463b"] = (
    "The measurable total is 17,085.10 square metres, which is 1.70851 hectares with holes excluded. "
    "Only the 98 polygon records contribute; the 2 point-only records cannot be measured and are not treated as zero area.",
    [(GEO, "Buildings.geojson, polygon features, area in EPSG:2154 (holes excluded)", "sum = 17085.10 m2 = 1.70851 ha over 98 features")])

A["12899bc7"] = (
    "The best pair under the 6,000 square metre cap is CG81TDJ17AXG (4,002.48 square metres) together with 46JPDFD7KW3E (987.18 square metres), "
    "for a combined 4,989.66 square metres. Adding F4MYKX9KMHRT instead would exceed the cap, because CG81TDJ17AXG plus F4MYKX9KMHRT is 6,640.45 square metres.",
    [(GEO, "Buildings.geojson, features rnb_id=CG81TDJ17AXG and rnb_id=46JPDFD7KW3E, area in EPSG:2154", "4002.48 + 987.18 = 4989.66 m2, the largest pair total not exceeding 6000 m2"),
     (GEO, "Buildings.geojson, feature rnb_id=F4MYKX9KMHRT, area in EPSG:2154", "adding 2637.97 m2 to CG81TDJ17AXG would total 6640.45 m2, above the cap")])

A["770b31bf"] = (
    "17 buildings carry more than one address link, so that is 17 visits. At 120 euro per building plus 40 euro for each of its supplied address links "
    "the total is 3,680 euro (17 x 120 = 2,040 for the base charge plus 105 - 17 = 88 extra links x 40 = 3,520 for the links).",
    [(REC, "Records.json, array addresses, all 100 objects", "17 objects have more than one address link; 105 address rows in total, so 88 links beyond the first per building")])

A["8532ae9f"] = (
    "At 60 percent of the 4,002.48 square metre projected footprint, 2,401.49 square metres are usable. At 0.20 kWp per usable square metre that is "
    "480.30 kWp, and at 900 kWh per kWp per year the rule gives 432,268.38 kWh per year.",
    [(GEO, "Buildings.geojson, feature rnb_id=CG81TDJ17AXG, footprint area in EPSG:2154", "footprint = 4002.48 m2; 60% = 2401.49 m2; x 0.20 = 480.30 kWp; x 900 = 432268.38 kWh/yr")])

A["f9e5f375"] = (
    "There are 105 address rows but only 104 distinct address IDs, so posting one letter per row costs 252.00 euro while posting one per distinct address ID costs "
    "249.60 euro. Deduplication therefore saves 2.40 euro, i.e. the cost of the single duplicated address link.",
    [(REC, "Records.json, array addresses, all 100 objects, field id", "105 address rows and 104 distinct address ids; 105 x 2.40 = 252.00 and 104 x 2.40 = 249.60, saving 2.40")])

A["30da4003"] = (
    "Measured marker to marker in EPSG:2154 from CG81TDJ17AXG, three other supplied markers fall inside or on the 400 metre limit: "
    "1ZCBVGT8J9B2 at 244.70 m, 9P9Q7A1KN78Z at 321.98 m and F4MYKX9KMHRT at 360.38 m. All remaining markers are beyond 400 m.",
    [(REC, "Records.json, all 100 objects, field point (WGS84) projected to EPSG:2154", "straight-line distances from CG81TDJ17AXG marker: 1ZCBVGT8J9B2 244.70 m, 9P9Q7A1KN78Z 321.98 m, F4MYKX9KMHRT 360.38 m; next marker is over 400 m")])

A["afeeafa0"] = (
    "The closest other marker is 1ZCBVGT8J9B2, at 244.70 metres straight-line in EPSG:2154. "
    "This is a planar distance between the recorded markers, not a walking or network distance.",
    [(REC, "Records.json, objects rnb_id=CG81TDJ17AXG and rnb_id=1ZCBVGT8J9B2, field point", "EPSG:2154 distance 244.70 m, the minimum over all other markers")])

A["be1abd2b"] = (
    "The two markers are 360.38 metres apart in EPSG:2154. The shortest gap between the two supplied building geometries is 242.06 metres, "
    "so the footprints do not touch or intersect; the marker distance and the footprint gap are different quantities.",
    [(REC, "Records.json, field point for CG81TDJ17AXG and F4MYKX9KMHRT", "marker-to-marker distance 360.38 m in EPSG:2154"),
     (GEO, "Buildings.geojson, geometry of rnb_id=CG81TDJ17AXG and rnb_id=F4MYKX9KMHRT", "minimum geometry-to-geometry distance 242.06 m; geometries do not intersect")])

A["cefa5fad"] = (
    "The two buildings linked to 59 Rue de la Drève are SDDFJ7GK1S2X and 9WPKDNWAN51G. Their markers are 23.79 metres apart in EPSG:2154, and their supplied "
    "footprints do not overlap at all: the intersection area is 0.00 square metres and the closest approach between the two polygons is 16.64 metres. "
    "So they are two separate footprints that happen to share one address link.",
    [(REC, "Records.json, objects rnb_id=SDDFJ7GK1S2X and rnb_id=9WPKDNWAN51G, field point", "marker distance 23.79 m in EPSG:2154"),
     (GEO, "Buildings.geojson, geometry of rnb_id=SDDFJ7GK1S2X and rnb_id=9WPKDNWAN51G", "intersection area 0.00 m2 and minimum polygon distance 16.64 m")])

A["033363ff"] = (
    "X1MQXNXA5C4P has 3 address links and 2 external-reference links, so flattening both lists and joining them on the RNB ID produces 3 x 2 = 6 output rows. "
    "Those 6 rows still represent a single building.",
    [(REC, "Records.json, object rnb_id=X1MQXNXA5C4P, arrays addresses and ext_ids", "3 address links and 2 ext_id links, so the cross join yields 6 rows for 1 RNB ID")])

A["380d7c9a"] = (
    "In the supplied WGS84 record the marker is longitude 3.106101287774778 and latitude 50.628715222462205. "
    "For the outline use the shape field of the record (in Buildings.geojson the feature geometry), which for this building is a MultiPolygon; "
    "do not draw the outline from point, which is only a single marker.",
    [(REC, "Records.json, object rnb_id=S9A8TZSDNXME, fields point and shape", "point coordinates [3.106101287774778, 50.628715222462205] and shape type MultiPolygon"),
     (COL, "Collection.json, key geojson_view", "Buildings.geojson is geometry=shape with featureid=rnb_id")])

A["aece4244"] = (
    "Three supplied buildings satisfy all three conditions: CG81TDJ17AXG (4,002.48 square metres, 8 address links, 4 parcel links), "
    "46JPDFD7KW3E (987.18 square metres, 2 address links, 2 parcel links) and X1MQXNXA5C4P (585.45 square metres, 3 address links, 2 parcel links).",
    [(GEO, "Buildings.geojson, feature areas in EPSG:2154", "footprints of 4002.48, 987.18 and 585.45 m2, all above 500 m2"),
     (DET, "BuildingDetails.json, arrays addresses and plots", "the same three rnb_ids have at least 2 address links and at least 2 plot links")])

A["fc83f7cb"] = (
    "Four nonblank postal codes appear: 59000, 59160, 59260 and 59800. Every one of those addresses records the same commune INSEE code, 59350, "
    "which is Lille.",
    [(REC, "Records.json, array addresses, fields city_zipcode and city_insee_code", "distinct nonblank zipcodes 59000, 59160, 59260, 59800; all rows carry city_insee_code 59350"),
     (COL, "Collection.json, key city_filter", "acquisition filtered on insee_code 59350, city_name Lille")])

A["1b8082c9"] = (
    "No. In these records is_active concerns the RNB identifier itself, not occupancy, and status describes the physical state of the building. "
    "In this extract all 100 records are is_active true and status constructed, so neither field says whether a building is currently occupied, "
    "and neither provides occupancy data.",
    [(GUIDE, "SourceGuide.txt, paragraph on field meanings", "is_active concerns the RNB identifier; status describes physical state; no occupancy is added"),
     (REC, "Records.json, all 100 objects, fields is_active and status", "100 records with is_active true and status constructed")])

A["289b4695"] = (
    "Ten supplied buildings have a bdnb external reference and no bdtopo external reference: 9P9Q7A1KN78Z, SBSZGGYHDNFJ, AFNXDGS3A76N, CZ5GSPZNRB2T, "
    "WNP8P15PAA4H, V4EHWNB6TMTE, 6EPSJNF96AH7, 5VZKNY7G7FFG, GF5NDPT3BSQ3 and RPJ52H7SWNR2.",
    [(REC, "Records.json, array ext_ids, field source, all 100 objects", "all 100 records have a bdnb link; 90 also have a bdtopo link, leaving 10 with bdnb only")])

A["30262197"] = (
    "That timestamp dates when the external-reference link was created, not when the building was constructed. On CG81TDJ17AXG the bdtopo link shows "
    "created_at 2024-02-08, which is the moment the BDTOPO 2023-09 reference was attached to the RNB record. Nothing in this package provides a construction date.",
    [(REC, "Records.json, object rnb_id=CG81TDJ17AXG, array ext_ids, fields source, created_at, source_version", "bdtopo link created_at 2024-02-08T09:57:45 with source_version bdtopo_2023_09"),
     (GUIDE, "SourceGuide.txt, paragraph on ext_ids", "ext_ids provides external reference identifiers with the timestamp when each link was created")])

A["3e02362a"] = (
    "The supplied BD Topo link for CG81TDJ17AXG records external ID BATIMENT0000000289807053 with source bdtopo and source_version bdtopo_2023_09.",
    [(REC, "Records.json, object rnb_id=CG81TDJ17AXG, array ext_ids, entry with source=bdtopo", "id BATIMENT0000000289807053 and source_version bdtopo_2023_09")])

A["05464cf6"] = (
    "No. The plots array only names the intersecting parcel and the share of the building geometry that falls on it (bdg_cover_ratio). "
    "It carries no owner, holder or fiscal information, and the guide states these links are not ownership or fiscal assignments, so ownership cannot be identified here.",
    [(DET, "BuildingDetails.json, object rnb_id=S9A8TZSDNXME, array plots", "each plot entry contains only id and bdg_cover_ratio; no owner field"),
     (GUIDE, "SourceGuide.txt, paragraph on plots and bdg_cover_ratio", "these are not ownership or fiscal assignments")])

A["2ce7e6d7"] = (
    "Fourteen parcel links were returned for S9A8TZSDNXME. The largest share belongs to parcel 59350298AD0274, which covers 92.09 percent of the building geometry. "
    "The remaining 13 parcels cover small slivers of between roughly 0.03 and 0.88 percent each.",
    [(DET, "BuildingDetails.json, object rnb_id=S9A8TZSDNXME, array plots (14 entries), field bdg_cover_ratio", "maximum ratio 0.9208863839138648 on parcel 59350298AD0274 = 92.09%")])

A["e65bfa59"] = (
    "Parcel 59350000MP0409 carries a bdg_cover_ratio of 0.9771725492677168, so roughly 97.72 percent of CG81TDJ17AXG lies on that parcel. "
    "That number does not say what percentage of the parcel is built on: bdg_cover_ratio is the share of the building covered by the parcel, not the share of parcel area built over.",
    [(DET, "BuildingDetails.json, object rnb_id=CG81TDJ17AXG, plot entry id=59350000MP0409", "bdg_cover_ratio 0.9771725492677168 = 97.72%"),
     (GUIDE, "SourceGuide.txt, sentence defining bdg_cover_ratio", "share of the building covered by that parcel, not the share of parcel area built on")])

A["f6c2f79b"] = (
    "Taking the four returned parcel ratios as given and non-overlapping, they sum to 99.83 percent of CG81TDJ17AXG "
    "(97.72 + 1.44 + 0.52 + 0.15 rounded components). Applied to the projected footprint of 4,002.48 square metres that leaves 6.93 square metres outside all returned parcels.",
    [(DET, "BuildingDetails.json, object rnb_id=CG81TDJ17AXG, array plots (4 entries), field bdg_cover_ratio", "ratios sum to 0.998268377600062 = 99.83%"),
     (GEO, "Buildings.geojson, feature rnb_id=CG81TDJ17AXG, footprint area in EPSG:2154", "4002.48 m2 x (1 - 0.9982683776) = 6.93 m2 outside the returned parcels")])

A["17ec9b34"] = (
    "Two records still need an outline: AFNXDGS3A76N and RPJ52H7SWNR2. Both have shape type Point, so only a marker is supplied and no footprint can be measured for them. "
    "The other 98 records already carry a MultiPolygon.",
    [(GEO, "Buildings.geojson, features rnb_id=AFNXDGS3A76N and rnb_id=RPJ52H7SWNR2, geometry.type", "both are Point geometries, unlike the 98 MultiPolygon features"),
     (GUIDE, "SourceGuide.txt, paragraph on shape", "shape can be a Point, Polygon or MultiPolygon")])

A["4278567c"] = (
    "The extract holds 100 building records and no RNB ID repeats: all 100 rnb_id values are distinct, and the ID sets in Records.json, BuildingDetails.json "
    "and Buildings.geojson are identical.",
    [(REC, "Records.json, array of 100 objects, field rnb_id", "100 objects with 100 distinct rnb_id values"),
     (GEO, "Buildings.geojson, features properties.rnb_id", "the 100 feature ids equal the 100 record ids")])

A["5d428a4f"] = (
    "98 of the 100 supplied buildings, i.e. 98.00 percent, can go into a polygon-footprint total because they have a MultiPolygon outline. "
    "The 2 left out are the point-only records AFNXDGS3A76N and RPJ52H7SWNR2.",
    [(GEO, "Buildings.geojson, all features, geometry.type", "98 MultiPolygon and 2 Point features out of 100, so 98.00% measurable and 2 excluded")])

A["76b2cf40"] = (
    "No. The collection record states city_complete false with continuation_available true and random_sample false, and records that acquisition was a consecutive cursor prefix of "
    "20 pages of 5 objects that was deliberately stopped before completing the city. The extract is 100 records of Lille, not all buildings in Lille.",
    [(COL, "Collection.json, keys selection_method, city_complete, continuation_available, random_sample", "city_complete false, continuation_available true, consecutive 20-page prefix of 5 objects stopped early")])


def merge():
    src = list(csv.DictReader(open("Test.csv", encoding="utf-8")))
    full = {r["ID"]: r for r in src}
    pref = {}
    for r in src:
        pref.setdefault(r["ID"][:8], []).append(r["ID"])
    out = json.load(open("answers.json", encoding="utf-8"))
    added = 0
    for k, (ans, ev) in A.items():
        ids = pref.get(k, [])
        if len(ids) != 1:
            print("SKIP ambiguous/unknown", k, ids)
            continue
        qid = ids[0]
        out[qid] = {"answer": ans,
                    "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in ev]}
        added += 1
    json.dump(out, open("answers.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("added", added, "total answers", len(out))


if __name__ == "__main__":
    merge()
