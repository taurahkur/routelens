"""Answers for the 24 Helsinki graph questions."""
import json

DB = "SRC_022c9f4ad7d0"
GUIDE = "SRC_37c01579003b"
PROJ = "SRC_cf3491f58108"

A = {}

A["19aaa756-f839-4c0a-b5e9-74e3f468d757"] = (
    "No. There are 20,666 records with the exact OsmRoad label, but that is not the number of separate roads, because "
    "one street is split across many OSM records. HÃ¤meentie alone appears in 159 separate OsmRoad records, MÃ¤kelÃ¤nkatu "
    "in 100 and Sturenkatu in 76, so a record count overstates the number of distinct streets.",
    [(DB, "nodes table, labels_json = [\"Entity\", \"OsmFeature\", \"OsmRoad\"]", "20,666 OsmRoad records"),
     (DB, "OsmRoad records grouped by name", "HÃ¤meentie occurs in 159 records, MÃ¤kelÃ¤nkatu in 100 and Sturenkatu in 76"),
     (GUIDE, "SourceGuide.md, paragraph on reading nodes and labels",
      "exact label membership matters, so OsmRoad means records carrying that label rather than distinct roads")])

A["2a8b8787-8241-471b-8632-719c37740344"] = (
    "27.52 is a height above ground rather than an absolute elevation: it is the building-register height "
    "brec_buildingheightnn, and it equals both highestroof and lowestroof because the roof reads as flat in that field. "
    "The height recorded in the model itself is measured_height 24.13 m, which also appears in the description text, "
    "and it is consistent with the envelope, whose top is at Z 27.59 m over a ground level of 3.39 m, a difference of "
    "24.20 m. Use 24.13 m when you mean the recorded building height, and label 27.52 explicitly as the register "
    "height above ground; do not read 27.52 as an absolute Z coordinate.",
    [(DB, "Building BID_d3926519-85df-4b0f-9382-b717628195bb, properties brec_buildingheightnn, highestroof, lowestroof",
      "all three carry 27.52, a height above ground for a flat roof"),
     (DB, "same building, properties measured_height and description",
      "measured_height is 24.13 m and the description says 24.13 m tall"),
     (DB, "same building, properties bbox_max_z, bbox_min_z and ground_z",
      "envelope runs from 3.39 to 27.59, so the envelope height is 24.20 m")])

A["3fb0bfdb-6b77-47a2-a447-648f0f81a17e"] = (
    "There are 2,980 records with the exact Building label, and under the stated normalisation they resolve to 2,919 "
    "distinct original CityGML IDs. The difference of 61 arises because exactly 61 Building records carry a "
    "source_gml_id, and that value is used in place of their own id, so those records collapse onto IDs already present.",
    [(DB, "nodes table, labels_json = [\"Entity\", \"Building\"]", "2,980 Building records"),
     (DB, "Building records, source_gml_id when present otherwise id",
      "2,919 distinct normalised IDs, and 61 records are the ones carrying source_gml_id"),
     (GUIDE, "SourceGuide.md, paragraph on reading nodes and labels", "exact label membership matters, so Building means records with that exact label")])

A["459ba5de-4725-4d39-81fc-162853319778"] = (
    "The 20,666 OsmRoad records split by OSM element type as 5,277 nodes, 15,298 ways and 91 relations.",
    [(DB, "OsmRoad records, property osm_type", "node 5,277, way 15,298 and relation 91, totalling 20,666"),
     (DB, "OsmRoad record osm:relation/1889634, properties osm_type and other_tags",
      "an example relation record with osm_type relation and other_tags carrying type multipolygon"),
     (GUIDE, "SourceGuide.md, paragraph on reading nodes and edges", "the JSON property columns are text and must be parsed before counting")])

A["48fc0042-3f5d-4c6b-9990-6f74fc9ad0b2"] = (
    "2,476 CityGML Building records have at least one OSM enrichment link, which is 83.09 per cent of the 2,980 "
    "Building records. That is a building count, not a link count: the 3,011 ENRICHED_BY edges are collapsed to the "
    "distinct starting Building nodes before counting.",
    [(DB, "edges table, relationship_type = ENRICHED_BY, distinct start_node_id",
      "2,476 distinct Building records have at least one enrichment edge"),
     (DB, "nodes table, labels_json = [\"Entity\", \"Building\"]", "2,980 Building records, so 2,476 of 2,980 is 83.09%"),
     (GUIDE, "SourceGuide.md, paragraph on reading nodes and edges",
      "use distinct endpoints when counting objects, because the schema does not make every join one-to-one")])

A["500b8f3b-c95a-498f-ac8a-94fde998e5f8"] = (
    "The stored centre is x 25498468.916 and y 6675083.217 in the projected EPSG:3879 system, which converts to WGS84 "
    "longitude 24.972404 and latitude 60.188577, quoted as longitude first. The srid 7203 shown in the stored location "
    "object is a Neo4j cartesian spatial reference for the API JSON, not the survey CRS of the coordinates.",
    [(DB, "Building BID_d3926519-85df-4b0f-9382-b717628195bb, properties center_x and center_y",
      "centre at 25498468.916, 6675083.217 in EPSG:3879 metres"),
     (PROJ, "SourceProjection.json, coverage section", "the projection declares the source CRS as EPSG:3879"),
     (DB, "same building, property location", "the location object reports srid 7203, a cartesian API reference rather than the survey CRS")])

A["509b3d77-2779-4b59-acf8-6651158deb64"] = (
    "In that 3,011-row enrichment join the three units are different: there are 3,011 ENRICHED_BY links, they "
    "originate from 2,476 distinct CityGML Building records, and they point at 2,484 distinct OSM objects. Fewer "
    "buildings than links means some buildings carry more than one link, and fewer OSM objects than links means some "
    "OSM objects are matched by more than one building.",
    [(DB, "edges table, relationship_type = ENRICHED_BY", "3,011 links"),
     (DB, "same edges, distinct start_node_id and distinct end_node_id",
      "2,476 distinct Building records and 2,484 distinct OSM objects"),
     (GUIDE, "SourceGuide.md, paragraph on reading nodes and edges",
      "use distinct endpoints when counting objects and do not assume the join is one-to-one")])

A["6644b254-578e-45bc-958b-82afa3a42abb"] = (
    "The two LoD2 roof planes of this building total 148.7 square metres of sloping surface measured from the 3D "
    "coordinates. At 60 per cent usable and 200 Wp per square metre of panel, the panel area is 89.2 square metres and "
    "the peak capacity is 148.7158 x 0.60 x 200 = 17,845.9 Wp, i.e. 17.85 kWp. This is a hypothetical geometric "
    "screen, not a generation forecast.",
    [(DB, "Building BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf, RoofSurface geometry rings",
      "two roof planes with 3D areas 74.3575 and 74.3582 square metres, totalling 148.7158"),
     (DB, "same roof surfaces, properties rooforientation and roofpitch",
      "rooforientation 346.0 and 166.0 with stored roofpitch 50.0, confirming two opposing roof planes"),
     (DB, "hypothetical 60% panel coverage at 200 Wp per square metre",
      "148.7158 x 0.60 = 89.23 square metres of panel, giving 17,845.9 Wp or 17.85 kWp")])

A["6a453029-bb63-428b-99a3-d53c19ba7cd7"] = (
    "The average recorded building height is 13.59 m, taken over the 2,972 Building records that supply a "
    "measured_height. 8 records have no height at all and are excluded rather than counted as zero.",
    [(DB, "Building records, property measured_height", "2,972 records supply a value, and the mean is 13.59 m"),
     (DB, "Building records without a height value", "8 records carry no usable height and are excluded from the mean"),
     (GUIDE, "SourceGuide.md, paragraph on missing properties",
      "missing properties are not zero or negative observations, so they must not be treated as a measured zero")])

A["714cbc1b-8f9f-40ac-bf99-5ec7b136a61f"] = (
    "Relation 76186 carries access=yes together with a maintenance classification hoitoluokitus_viheralue=C1 and "
    "type=multipolygon. That records a general access permission and a upkeep class, which does not establish legal "
    "protection: protective status is a statutory designation, and nothing in this record states one.",
    [(DB, "osm:relation/76186, property other_tags",
      "other_tags carries access yes, hoitoluokitus_viheralue C1 and type multipolygon"),
     (DB, "osm:relation/76186, record properties", "the record has no protection or designation field"),
     (GUIDE, "SourceGuide.md, paragraph on properties",
      "OSM fee and access style tags describe tagging, not legal status, and missing properties are not evidence")])

A["76114296-9a50-4c3f-b5b6-508671a9a4d3"] = (
    "The straight-line planar distance between the stored centres is 539.3 m: the parking object's centre is at "
    "25498657.802, 6674578.071 and the office centre is at 25498468.916, 6675083.217 in EPSG:3879, a displacement of "
    "188.9 m east and 505.1 m south. That cannot be quoted as the walking distance, because a straight line ignores the "
    "street network, barriers and entrances.",
    [(DB, "osm:relation/14189463, property location coordinates", "centre at 25498657.802126344, 6674578.071198568 in EPSG:3879"),
     (DB, "Building BID_d3926519-85df-4b0f-9382-b717628195bb, properties center_x and center_y",
      "office centre at 25498468.916, 6675083.217, giving dx 188.886 m and dy -505.146 m"),
     (GUIDE, "SourceGuide.md, paragraph on geometry", "the projection supplies stored centres and footprint branches, not a routable street network")])

A["84a433c1-06b2-4a0e-ad6b-ef618e766cfd"] = (
    "Both coordinate-derived roof planes tilt at 39.95 degrees above horizontal, the two values being 39.954 and "
    "39.953 degrees. You cannot copy the stored roofpitch: those surfaces carry roofpitch 50.0, which disagrees with "
    "the geometry by about 10 degrees, so the stored attribute and the modelled plane are different quantities and the "
    "computed tilt is the one that matches the definition given for this report.",
    [(DB, "Building BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf, both RoofSurface rings",
      "the ring planes give tilts of 39.9541 and 39.9534 degrees above horizontal"),
     (DB, "same two RoofSurface nodes, property roofpitch", "both store roofpitch 50.0"),
     (DB, "same two RoofSurface nodes, property rooforientation", "rooforientation 346.0 and 166.0, i.e. opposing slopes")])

A["932968c4-46a9-496e-bce8-7f3bf19ccabe"] = (
    "The record meets two parts of the brief and fails the third. It is free of charge, since fee=no, and it has room "
    "for 12 bicycles, since capacity=20 and the bicycle_parking type is stands. It fails the covered requirement, "
    "because covered=no. So it is a usable free rack for 12 cyclists but offers no weather protection.",
    [(DB, "osm:relation/14189463, property other_tags",
      "bicycle_parking stands, capacity 20, covered no, fee no"),
     (DB, "same record, labels_json", "the object is an OsmPOI feature carrying the bicycle parking tags"),
     (GUIDE, "SourceGuide.md, paragraph on properties", "OSM fee=no describes no fee, not live availability")])

A["9a369e5e-aaa3-422c-85a5-5b45d3012909"] = (
    "The roof surface totals 148.7 square metres, computed from the 3D coordinates of the two RoofSurface rings as "
    "74.3575 plus 74.3582 square metres, with no interior rings to subtract. Summing the rounded area fields is not "
    "the same measurement, although here the reported fields total 148.8 and agree with the geometry to 0.1 square "
    "metres.",
    [(DB, "Building BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf, both RoofSurface geometry rings",
      "3D ring areas 74.3575 and 74.3582 square metres, total 148.7158"),
     (DB, "same two RoofSurface nodes, properties area and ring structure",
      "reported area fields 74.4 and 74.4, and each surface has one exterior ring and no interior ring")])

A["a106b266-075d-4e01-a9f0-9565d5c81f99"] = (
    "Measured from above, the two roof planes cover 114.0 square metres of plan area, against 148.7 square metres of "
    "sloping surface, so the plan measurement is 34.7 square metres smaller. That is an understatement of 23.36 per "
    "cent of the sloping surface, equivalently the plan area sits 30.49 per cent below the sloping area.",
    [(DB, "Building BID_ec83e3e5-4449-4167-9ea7-b01faf28d2bf, both RoofSurface rings projected to the XY plane",
      "plan areas 56.9844 and 56.9844 square metres, total 113.9688"),
     (DB, "same roof planes, 3D surface areas", "sloping surface total 148.7158 square metres, so the difference is 34.747 square metres"),
     (DB, "ratio of plan to surface area", "34.747 of 148.7158 is 23.36%, and the plan area is 30.49% below the surface area")])

A["b7a8ef8c-d345-4244-a4ec-52efaa54875c"] = (
    "There are 2,231 OsmRoad node records tagged street_lamp in this extract. All of the street_lamp records in the "
    "road inventory are node records, and this is only the count within this snapshot, not a statement about every "
    "working streetlight in Helsinki.",
    [(DB, "OsmRoad records with street_lamp in properties, grouped by osm_type",
      "2,231 records, all of them osm_type node"),
     (DB, "OsmRoad records as a whole, property osm_type", "5,277 nodes, 15,298 ways and 91 relations in total"),
     (GUIDE, "SourceGuide.md, paragraph on attributes", "attributes are retained in the given projection and absence outside it is not evidence of absence")])

A["bf4885d2-a29b-44d3-841f-c0b69a775fc2"] = (
    "It is a shared match, not an exclusive one. The record itself is flagged osm_shared true with osm_match_type "
    "1:n, the single link points at OSM relation 4126, and 3 CityGML Building records point at that same OSM object.",
    [(DB, "Building BID_d3926519-85df-4b0f-9382-b717628195bb, properties osm_shared and osm_match_type",
      "osm_shared true and osm_match_type 1:n"),
     (DB, "ENRICHED_BY edge from that building", "the building points at osm:relation/4126, an OsmBuilding object"),
     (DB, "ENRICHED_BY edges ending at osm:relation/4126", "3 distinct Building records point at that OSM object")])

A["c86fc038-81d4-468f-8a56-9febb3f4d6fc"] = (
    "No, it should not be deleted. The matched=false flag with unmatched_reason no_containing_building describes the "
    "outcome of the geometry enrichment step, not the existence of the object: OSM relation 14189463 is present with "
    "real parking attributes, a capacity of 20 bicycle stands and a footprint. What the flag establishes is that the "
    "object was not assigned to a containing building, so it should be kept and treated as unassigned rather than "
    "removed.",
    [(DB, "osm:relation/14189463, properties matched and unmatched_reason",
      "matched is false with unmatched_reason no_containing_building"),
     (DB, "same record, property other_tags",
      "the record carries bicycle_parking stands, capacity 20, covered no and fee no, so it is a genuine parking object"),
     (GUIDE, "SourceGuide.md, paragraph on geometry",
      "missing exported geometry outside the declared subset is not evidence of absent real-world geometry")])

A["d04f0ac0-82ea-4bff-9434-c49fe2572435"] = (
    "No. The recorded completion date is valmistunut 2002-05-23. The 2016 dates in the export are record dates rather "
    "than building dates: creation_date is 2016-05-23 and integration_date is 2016-10-28, so 2016 refers to when the "
    "record was created and integrated, not to when the building was finished.",
    [(DB, "Building BID_d3926519-85df-4b0f-9382-b717628195bb, property valmistunut", "completion date 2002-05-23"),
     (DB, "same building, properties creation_date and integration_date",
      "creation_date 2016-05-23 and integration_date 2016-10-28"),
     (GUIDE, "SourceGuide.md, paragraph on source identity",
      "source identity, construction and processing dates remain separate values")])

A["d786546b-73ee-4896-a77c-05cfed583358"] = (
    "The vegetation inventory holds 1,264 records with the exact OsmVegetation label. That is a record count and must "
    "not be presented as the number of individual trees, since a record can be a whole area such as a park or woodland "
    "rather than a single plant.",
    [(DB, "nodes table, labels_json = [\"Entity\", \"OsmFeature\", \"OsmVegetation\"]", "1,264 records"),
     (DB, "osm:relation/64489, properties osm_kind and osm_leisure",
      "an OsmVegetation record that is a park multipolygon, i.e. an area rather than one tree"),
     (GUIDE, "SourceGuide.md, paragraph on reading nodes and edges", "counts mean records unless otherwise requested")])

A["ded0a7ba-148b-419e-92e7-e599850b1da1"] = (
    "It should be described as six storeys. The Helsinki building-register field kerroksia is 6.0, while the separate "
    "OSM tag osm_building_levels records 7; the two come from different sources and the export stores them as distinct "
    "values rather than reconciling them, so the merged appearance of both is a sourced disagreement, not a fact that "
    "the building has seven storeys.",
    [(DB, "Building BID_d3926519-85df-4b0f-9382-b717628195bb, property kerroksia", "6.0 storeys in the building register field"),
     (DB, "same building, property osm_building_levels", "7 levels recorded by the OSM tag"),
     (GUIDE, "SourceGuide.md, paragraph on source identity", "source identity and reported values remain separate values rather than being merged")])

A["eb209d73-d2fa-4fa5-931e-88af42ce631f"] = (
    "No. The Dataset node's bounding box is a tiny box about 6.0 m by 8.5 m, from 25497748.5 to 25497754.549 easting "
    "and 6676278.095 to 6676286.565 northing, whereas the Building records span 25497159.751 to 25500291.207 easting "
    "and 6672444.921 to 6676865.235 northing, roughly 3.1 km by 4.4 km. Using the Dataset box would show almost no "
    "buildings, so the map extent has to be derived from the building records themselves.",
    [(DB, "Dataset node, properties bbox_min_x, bbox_min_y, bbox_max_x, bbox_max_y",
      "dataset box 25497748.5 to 25497754.549 easting and 6676278.095 to 6676286.565 northing"),
     (DB, "all Building records, bbox envelopes combined",
      "buildings span 25497159.751 to 25500291.207 easting and 6672444.921 to 6676865.235 northing"),
     (GUIDE, "SourceGuide.md, paragraph on the projection", "attributes cover all source Building records, so the building envelopes are the available extent")])

A["eedab589-9360-484b-ad87-5480cc248aaf"] = (
    "No. Although the record is tagged as a park, through osm_leisure park, it also names its operator as Korkeasaaren "
    "elÃ¤intarha, the Korkeasaari Zoo, and it carries no access tag at all, its other_tags holding only type "
    "multipolygon. A leisure=park tag with a zoo operator and no access value does not support advertising the area as "
    "an unrestricted public park.",
    [(DB, "osm:relation/64489, property osm_leisure", "tagged park"),
     (DB, "same record, property osm_operator", "operator is Korkeasaaren elÃ¤intarha, the zoo"),
     (DB, "same record, property other_tags", "other_tags holds only type multipolygon, with no access tag")])

A["efd50e33-9875-4550-a8a3-32819f631a73"] = (
    "For layout only, the bounding-rectangle areas are 42.70 hectares for relation 64489 and 7.29 hectares for "
    "relation 76186. These are rectangular envelopes of the EPSG:3879 bounding boxes, not green-space areas, so they "
    "must not be presented as the actual extent of either site.",
    [(DB, "osm:relation/64489, property bbox",
      "box 25498818.287 to 25499640.086 easting by 6673263.412 to 6673782.947 northing, i.e. 42.70 hectares"),
     (DB, "osm:relation/76186, property bbox",
      "box 25497234.277 to 25497482.483 easting by 6676791.849 to 6677085.679 northing, i.e. 7.29 hectares"),
     (GUIDE, "SourceGuide.md, paragraph on geometry", "the supplied branches are bounded envelopes rather than surveyed site areas")])

if __name__ == "__main__":
    print(len(A), "answers")
    for k, (txt, ev) in A.items():
        assert len(k) == 36, k
        assert len(ev) >= 1 and all(len(e) == 3 for e in ev), k
    json.dump({k: {"answer": v[0],
                   "evidence": [{"source_id": s, "locator": l, "claim": c} for s, l, c in v[1]]}
               for k, v in A.items()},
              open(r"C:\Users\TAURAHKUR\Tech4Good_work\helsinki\answers_helsinki.json", "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("wrote answers_helsinki.json")

