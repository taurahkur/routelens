"""Answers for the 24 Esplanades IFC questions.

Every figure below is produced by ifclib.py / build_inventory.py /
build_geometry.py / compute_facts.py in this folder from the supplied IFC and
the modelling-requirements workbook.
"""
import json

IFC = "SRC_9d189c949620"
WB = "SRC_2b362a842800"
RM = "SRC_465d7f4ecc93"
SG = "SRC_cac67f78bb13"

A = {}

A["01258147-9046-4919-9896-3b7811db652a"] = (
    "The modelled horizontal footprint of corridor 119 is 63.84 m2, the union of the XY-projected Body faces "
    "of the space with holes excluded. At EUR 12 per m2 the estimated charge is 63.840885 x 12 = EUR 766.09, so an "
    "EUR 800 budget is sufficient, with EUR 33.91 left over. This is hypothetical arithmetic under the stated rule, "
    "not a costed resurfacing estimate.",
    [(IFC, "IfcSpace.Name='119' (IfcFacetedBrep Body representation, 7 faces, union of XY-projected faces)",
      "footprint 63.840885 m2 -> EUR 766.09 at EUR 12/m2, leaving EUR 33.91 of an EUR 800 budget")])

A["104a966e-3b7d-4f38-bd2b-4850a6df4ca6"] = (
    "Yes, it would overstate it heavily. The model-world axis-aligned bounding rectangle of corridor 119 spans "
    "21.2734 m by 13.5578 m, giving 288.42 m2, against a modelled horizontal footprint of 63.84 m2. The bounding "
    "rectangle is larger by 224.58 m2, an overstatement of 351.78 per cent relative to the footprint, because the "
    "corridor is L-shaped and the rectangle also encloses floor area the corridor does not occupy.",
    [(IFC, "IfcSpace.Name='119', Body faces projected to world XY",
      "footprint 63.840885 m2 versus axis-aligned bounding rectangle 288.421759 m2 = 351.78% overstatement")])

A["17c8a8c6-6ca6-4f70-8002-b406a74cba4f"] = (
    "No. The export contains 285 IfcSpace entities and 80 distinct non-blank AR_Ruum.722_Eluruumi_number values "
    "once the native '-' placeholder is excluded. Neither number is an apartment count: one dwelling is split "
    "across several spaces such as living-kitchen, hall and WC, and non-residential spaces also carry a flat label "
    "(space 105 is a KORIDOR labelled 1). The flat-label field is an assignment tag, not a certified dwelling register.",
    [(IFC, "IfcSpace entities, all 285", "285 IfcSpace instances"),
     (IFC, "AR_Ruum.722_Eluruumi_number on all IfcSpace instances", "80 distinct non-blank values after excluding '-'"),
     (IFC, "IfcSpace.Name='105', Pset_SpaceCommon.Category='Communication & Access'",
      "a corridor carries flat label 1, so flat labels are not only dwellings")])

A["190c08e7-49a7-4188-b2ea-c1056051e2eb"] = (
    "All 285 spaces are marked heated (AR_Ruum.720_Köetav_pind = .T.) and none is explicitly unheated, since the "
    "field carries no .F. value anywhere in the export. This is not evidence of metered heating use: the field is a "
    "design-time boolean asking whether the floor area is heatable, and the file contains no meter reading, fuel "
    "quantity or delivered-energy record.",
    [(IFC, "AR_Ruum.720_Köetav_pind, all 285 IfcSpace instances", "every value is .T.; no .F. value occurs"),
     (WB, "sheet AR_Ruum, row 720_Köetav-pind, column Data Type", "IfcBoolean, i.e. a yes/no design flag, not a consumption record")])

A["29bf25fc-b81d-4fbc-83c2-fb6a89cc2823"] = (
    "No. The export supplies only two boolean design flags per space (heatable and temperature-controlled floor "
    "area, both .T. everywhere), a free-text floor-area label such as '63,8', and a renovation status. There is no "
    "meter, no delivered-energy quantity in kWh, no fuel or heating system description, no degree-day or weather "
    "normalisation and no efficiency rating, so annual consumption and any rating cannot be derived from it.",
    [(IFC, "AR_Ruum property set and Pset_SpaceCommon, all 285 spaces",
      "only boolean flags, text area labels and textual categories are present; no energy quantity exists"),
     (IFC, "IfcElementQuantity entities relating to IfcSpace", "no space carries a quantity set at all, so no energy or area quantity is typed")])

A["2fba2039-aa20-487b-96c1-971e34125389"] = (
    "No, that alone is not evidence of a unit error. The 14.30 m offset is contributed by exactly one placement: the "
    "IfcSite object placement has its origin at Z = 14300 mm, while the building placement, the 1.korrus storey "
    "placement and the space's own placement all have Z = 0. The declared storey elevation is a floor level in the "
    "building datum, whereas the body geometry inherits the site datum, so the two values legitimately differ by the "
    "site offset. Both are LengthMeasure in millimetres, so no unit conversion is implied.",
    [(IFC, "IfcSite ObjectPlacement #86 axis placement", "site origin at (538451170.0, 6591615320.0, 14300.0) mm, i.e. Z = 14.30 m"),
     (IFC, "IfcLocalPlacement #7339 (1.korrus), #126 (Building) and #10513 (space 3-1)",
      "all three local placements have Z = 0.0, so the whole 14.30 m comes from the site placement"),
     (IFC, "IfcBuildingStorey.Name='1.korrus', Elevation attribute", "declared elevation 0.0 in millimetres")])

A["4b82882b-0564-45c9-9053-d72d7a0fd24c"] = (
    "The residential-room sum for flat label 1 is 36.10 m2, from spaces 1-1 at 25.2 m2, 1-2 at 5.1 m2 and 1-3 at "
    "5.8 m2. The unfiltered flat-label selection would instead return four spaces totalling 114.50 m2, because it "
    "also picks up space 105, a KORIDOR of 78.4 m2 whose Pset_SpaceCommon.Category is 'Communication & Access' "
    "rather than 'Residential and Recreation'.",
    [(IFC, "spaces with AR_Ruum.722_Eluruumi_number = 1: 1-1, 1-2, 1-3 and 105",
      "areas 25.2 + 5.1 + 5.8 + 78.4 m2"),
     (IFC, "space 105, Pset_SpaceCommon.Category", "'Communication & Access', so the category filter removes it"),
     (IFC, "spaces 1-1, 1-2 and 1-3, Pset_SpaceCommon.Category",
      "each is 'Residential and Recreation', giving the filtered sum of 36.10 m2")])

A["67693a5a-f893-4859-a3ce-fe3fae33cb5a"] = (
    "No. The file states the project phase itself: IfcProject.Phase is 'Eelprojekt', which is Estonian for "
    "preliminary design, so the export is a design-stage model rather than an as-built record of the current "
    "layout. The project readme presents it as an example model and the source guide states that neither the IFC "
    "nor the workbook is a current operational certificate.",
    [(IFC, "IfcProject.Phase attribute of IfcProject 'Maleva tanav 18 korterelamu'", "Phase = 'Eelprojekt' (preliminary design)"),
     (SG, "SourceGuide.txt, paragraph on the Esplanades example building project",
      "the IFC is a separate exported model and neither it nor the workbook is a current operational certificate"),
     (RM, "readme.md, top of file", "describes the repository as an example IFC model plus a modelling-requirements sheet")])

A["6e23617a-ea38-4504-aa24-f13f77b73ef9"] = (
    "No, exact name matching would fail on every boolean and flat-label row. The workbook requires the name "
    "'720_Köetav-pind' with a hyphen, but the export stores '720_Köetav_pind' with an underscore; the same holds for "
    "'721_Ruumitemperatuuriga-pind' versus '721_Ruumitemperatuuriga_pind', '722_Eluruumi-number' versus "
    "'722_Eluruumi_number' and '723_Mitteeluruumi-number' versus '723_Mitteeluruumi_number'. I would join on the "
    "numeric property prefix after normalising hyphen to underscore, log every alias applied, and refuse to merge "
    "silently so the mismatch stays visible.",
    [(WB, "sheet AR_Ruum, column Omadus / Atribuut",
      "the required names are 720_Köetav-pind, 721_Ruumitemperatuuriga-pind, 722_Eluruumi-number and 723_Mitteeluruumi-number, all hyphenated"),
     (IFC, "AR_Ruum property set on the IfcSpace instances",
      "the export supplies 720_Köetav_pind, 721_Ruumitemperatuuriga_pind, 722_Eluruumi_number and 723_Mitteeluruumi_number, all underscored")])

A["79c5834d-c34e-49e9-a797-2cf411182019"] = (
    "No, the footprints do not touch. The shortest planar separation between the horizontal Body footprints of "
    "rooms 3-1 and 3-3 is 0.12 m, with zero intersection area. That distance does not establish a usable walking "
    "route: a gap of 12 cm is simply the wall thickness between the two spaces, and the export contains no door, "
    "opening or space-boundary information, so connectivity cannot be inferred from proximity.",
    [(IFC, "IfcSpace.Name='3-1' (footprint 25.25 m2) and IfcSpace.Name='3-3' (footprint 5.8265 m2), world XY",
      "planar separation 0.12 m and zero shared area, so the footprints are disjoint"),
     (IFC, "IfcSpace representation identifiers",
      "each space has only Body (Brep) and FootPrint (GeometricCurveSet) representations, with no second-level space boundary data")])

A["85253c5b-7f85-43e1-ad73-49c3dbb06691"] = (
    "Four spaces carry flat label 1 in AR_Ruum.722_Eluruumi_number: 1-1 (ELUTUBA+KÖÖK), 1-2 (ESIK), 1-3 "
    "(TUALETTRUUM) and 105 (KORIDOR). Space 105 is the entry a room-name-prefix filter such as '1-' would miss, "
    "because its IfcSpace.Name does not start with the flat number even though the flat-label field assigns it to "
    "dwelling 1.",
    [(IFC, "AR_Ruum.722_Eluruumi_number = 1, all IfcSpace instances", "matches IfcSpace.Name 1-1, 1-2, 1-3 and 105"),
     (IFC, "IfcSpace.Name='105', AR_Ruum.100_Nimi='KORIDOR'",
      "the name does not begin with '1-', so a prefix filter would omit it")])

A["94fee40c-16b7-419f-afdc-e8f1713ce410"] = (
    "No, a complete total cannot be produced without repairing source values. For 2.korrus the valid decimal-comma "
    "labels total 840.40 m2 across 59 of the 60 spaces. The remaining space, room 23-2, carries the label '18-5', "
    "which is not a valid decimal-comma number and therefore contributes nothing; its modelled footprint is 18.50 m2, "
    "which is a separate geometric value and not a repair of the source label.",
    [(IFC, "AR_Ruum.120_Pindala for the 60 spaces aggregated under IfcBuildingStorey '2.korrus'",
      "59 valid decimal-comma labels summing to 840.40 m2"),
     (IFC, "AR_Ruum.120_Pindala on IfcSpace.Name='23-2'", "stored as the string '18-5', which is not a valid decimal-comma number")])

A["9a2e8722-f2f3-477d-ac3d-ad207032b261"] = (
    "For space 3-1 the standard field Pset_SpaceCommon.Category says 'Residential and Recreation', while the custom "
    "field AR_Ruum.115_Kategooria says 'elutuba/köök'. They should not be merged as identical values: the standard "
    "field holds a coarse national grouping and the custom field holds a room-type label in Estonian, so the two "
    "describe different levels of a hierarchy. Throughout the export the custom field also uses inconsistent casing, "
    "with both 'Wc' and 'wc', which a merge would have to reconcile first.",
    [(IFC, "IfcSpace.Name='3-1', Pset_SpaceCommon.Category", "'Residential and Recreation'"),
     (IFC, "IfcSpace.Name='3-1', AR_Ruum.115_Kategooria", "'elutuba/köök', a room-type label rather than a category"),
     (IFC, "AR_Ruum.115_Kategooria, distinct values across all 285 spaces",
      "7 distinct values including both 'Wc' (49) and 'wc' (34), so casing is not normalised")])

A["b6131c7d-8c03-4558-97cc-e2a168e07f69"] = (
    "The declared 5.korrus level is 13.40 m above 1.korrus. The storey elevations are stored as LengthMeasure in "
    "millimetres: 1.korrus is 0.0 and 5.korrus is 13400.0, so the difference is 13400 mm, which is 13.40 m. Reading "
    "the raw value 13400 as metres would be wrong by a factor of 1000.",
    [(IFC, "IfcBuildingStorey.Name='1.korrus', Elevation", "0.0 mm"),
     (IFC, "IfcBuildingStorey.Name='5.korrus', Elevation", "13400.0 mm, i.e. 13.40 m above 1.korrus"),
     (IFC, "IfcProject units in use, IfcSIUnit LENGTHUNIT", ".MILLI. .METRE., so elevation values are millimetres")])

A["b9fe0353-11c1-47a9-a134-234665887141"] = (
    "No, that would not authorise replacing the label. The modelled horizontal footprint of room 23-2 is 18.50 m2, "
    "which does agree with an intended 18.5, but agreement with geometry is not a source correction. The reported "
    "label AR_Ruum.120_Pindala is stored as the text '18-5', which stays invalid in the source; any repair must be "
    "published as a separate derived value with a documented change notice and must not be presented as corrected "
    "source data.",
    [(IFC, "IfcSpace.Name='23-2', modelled horizontal footprint", "18.501340 m2, i.e. 18.50 m2 to two decimals"),
     (IFC, "AR_Ruum.120_Pindala on IfcSpace.Name='23-2'", "source label is the text '18-5', retained unchanged")])

A["bd0240c9-3ad6-43ff-9f1a-4c7002ef6984"] = (
    "No. The value 20 is the example figure in the requirements workbook, in the 'Näide' column of the "
    "AR_Ruum row for 120_Pindala, so it is template text and says nothing about this building. The corridor's "
    "recorded area is 63,8 m2, from AR_Ruum.120_Pindala on the space whose IfcSpace.Name is 119. An inventory "
    "question about this building must be answered from the model export, and the workbook should only be used to "
    "define what a field is supposed to contain.",
    [(WB, "sheet AR_Ruum, row 120_Pindala, columns IFC Property Set / IFC reference / Näide",
      "requires Base Quantities NetFloorArea with example value 20, which is a template example and not project data"),
     (IFC, "IfcSpace.Name='119', AR_Ruum.120_Pindala", "the recorded area label is '63,8', i.e. 63.8 m2")])

A["bfd1e592-4607-42fb-8fe7-86e550aea120"] = (
    "Using the context's area-string interpretation, the valid decimal-comma labels of the spaces aggregated under "
    "1.korrus sum to 861.40 m2. That covers 48 of the 50 spaces on the storey; the two excluded entries, rooms 108 "
    "and 109, carry '0.000', which is not a decimal-comma value. This is an indicative worksheet figure only and is "
    "not a certified net floor area.",
    [(IFC, "AR_Ruum.120_Pindala for the 50 spaces aggregated under IfcBuildingStorey '1.korrus'",
      "48 valid decimal-comma labels summing to 861.40 m2"),
     (IFC, "AR_Ruum.120_Pindala on IfcSpace.Name='108' and IfcSpace.Name='109'",
      "both stored as the string '0.000', which is not a valid decimal-comma value and is excluded")])

A["c6ae47a0-ce41-492d-9cbf-1cfb0b135d6d"] = (
    "The modelled horizontal body footprint of room 3-1 is 25.25 m2, while its reported custom-area label "
    "AR_Ruum.120_Pindala is '25,2', i.e. 25.2 m2. The two agree to within the label's single-decimal precision and "
    "stay separate: the geometry is a computed value and the label remains the reported source value, which is not "
    "overwritten by it.",
    [(IFC, "IfcSpace.Name='3-1', Body faces projected to world XY", "geometric footprint 25.25 m2"),
     (IFC, "IfcSpace.Name='3-1', AR_Ruum.120_Pindala", "reported label '25,2', i.e. 25.2 m2")])

A["dbfb57b5-9b07-4db2-a74f-782ef565445e"] = (
    "Room 3-1's body runs from model-world Z = 14.30 m to Z = 17.30 m, giving a vertical span of 3.00 m.",
    [(IFC, "IfcSpace.Name='3-1', Body faces transformed by the full placement chain",
      "minimum Z 14.30 m, maximum Z 17.30 m, span 3.00 m")])

A["e825044e-8888-4044-a92b-b85bb38df4b5"] = (
    "Five of the seven storey entities have IfcSpace children through aggregation: 1.korrus with 50, 2.korrus with "
    "60, 3.korrus with 60, 4.korrus with 60 and 5.korrus with 55, totalling 285. 'Vundament' and 'Katus' have no "
    "space children. An empty space list for Katus would not prove there is no roof: the export contains an IfcRoof "
    "named 'ARKATUS - 002' aggregating building element parts, and space containment is switched off in this "
    "ARCHICAD export, so the absence of spaces is an export artefact rather than a statement about the roof.",
    [(IFC, "IfcRelAggregates #7632, #109557, #172692, #227108, #281934 and their RelatingStructure storeys",
      "storeys with space children: 1.korrus 50, 2.korrus 60, 3.korrus 60, 4.korrus 60, 5.korrus 55"),
     (IFC, "IfcRelContainedInSpatialStructure, all 7 relations", "no IfcSpace appears in any spatial containment relation"),
     (IFC, "IfcRoof 'ARKATUS - 002' (#8279) and IfcRelAggregates #339313",
      "a roof object exists and aggregates 5 building element parts, so the roof is modelled")])

A["f8dc0d2c-c554-4528-9993-e1fc36189b24"] = (
    "No. The workbook requires the room area in Base Quantities as a NetFloorArea quantity of type IfcAreaMeasure, "
    "but no IfcSpace in the export carries any IfcElementQuantity or quantity set at all. What the model actually "
    "supplies is the custom property AR_Ruum.120_Pindala, holding an IfcLabel text string such as '63,8' or '18-5'. "
    "So the area exists only as untyped free text in a custom property set, at a different location and of a "
    "different type than the validator expects, and a NetFloorArea check will not find it.",
    [(WB, "sheet AR_Ruum, row 120_Pindala, column IFC Property Set and IFC reference",
      "the requirement is Base Quantities NetFloorArea of type IfcAreaMeasure"),
     (IFC, "IfcElementQuantity and IfcRelDefinesByProperties targeting IfcSpace", "no quantity set is attached to any IfcSpace"),
     (IFC, "AR_Ruum.120_Pindala, all 285 IfcSpace instances",
      "stored as IFCLABEL text such as '63,8' and '25,2' in a user-defined property set, not as an area measure")])

A["fab66d3f-c69a-4a7c-968c-88f2d79ef392"] = (
    "No. AR_Ruum.125_Turvatsoon on room 3-1 is the string 'Undefined', which records that no security zone was "
    "assigned, and 284 of the 285 spaces carry the same placeholder; only one space anywhere in the model holds a "
    "zone value. The workbook expects a zone name drawn from the building security concept, giving 'Punane' as its "
    "example. An unassigned field is not a statement that a room is publicly accessible, so visitors must not be "
    "told the room has unrestricted public access.",
    [(IFC, "AR_Ruum.125_Turvatsoon on IfcSpace.Name='3-1'", "'Undefined'"),
     (IFC, "AR_Ruum.125_Turvatsoon across all 285 spaces", "284 values are 'Undefined' and only one space holds a zone value"),
     (WB, "sheet AR_Ruum, row 125_Turvatsoon, columns Näide and Selgitus",
      "the field expects a zone name from the building security concept, with 'Punane' as the example")])

A["ff512123-f4eb-4a1b-bd56-6c3a4d001742"] = (
    "The file declares schema IFC2X3. Its project length unit is the metre with the MILLI prefix, i.e. millimetres, "
    "and its area unit is the square metre with no prefix. Areas should not be converted from square millimetres: "
    "the area unit is already square metres, so the values are correct as stored and scaling by 1e-6 would be a "
    "factor-of-a-million error. Only lengths and coordinates carry the millimetre prefix.",
    [(IFC, "FILE_SCHEMA in the header section", "FILE_SCHEMA(('IFC2X3'))"),
     (IFC, "IfcSIUnit with UnitType .LENGTHUNIT.", ".MILLI. .METRE., so coordinates and lengths are millimetres"),
     (IFC, "IfcSIUnit with UnitType .AREAUNIT.", ".SQUARE_METRE. with no prefix, so areas are already in square metres")])

A["ffcb628e-fb8e-4c6b-bde3-06702144b19f"] = (
    "Across the 285 IfcSpace entities the standard Pset_SpaceCommon.Category is distributed as: 'Residential and "
    "Recreation' 260, 'Communication & Access' 13, 'Office' 5, 'Other Usage' 4 and 'Technical Equipment' 3. These "
    "are space counts and must be kept separate from apartment counts, since several spaces belong to one dwelling "
    "and circulation or technical spaces are counted here too.",
    [(IFC, "Pset_SpaceCommon.Category on all 285 IfcSpace instances",
      "Residential and Recreation 260, Communication & Access 13, Office 5, Other Usage 4, Technical Equipment 3")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert len(ev) >= 1, k
        assert all(len(e) == 3 and e[0].startswith("SRC_") for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades\answers_esplanades.json", "w",
                   encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote answers_esplanades.json")
