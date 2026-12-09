"""Answers for the 10 3DBAG questions."""
import json, csv

PA, PB, GUIDE = "SRC_535ab8cab643", "SRC_a3f4365c0e45", "SRC_fba9b1d4b960"
FOCUS = "NL.IMBAG.Pand.0503100000004563"
A = {}

A["6c65faf4"] = ("No. These are partial API extracts, not a complete inventory. The first page reports numberMatched 60 and numberReturned 3 while its feature array holds only 2 buildings, "
    "and it carries a next link for offset 4; the second page reports numberMatched 58 and numberReturned 6 with 3 buildings and a next link for offset 7. "
    "The two pages even answer different bounding boxes (85000,446700-85100,446800 and 85000,446800-85100,446900), so the download stops well short of the queried area.",
    [(PA, "3dbag_page_a.json, top-level numberMatched/numberReturned and links[1] rel=next", "numberMatched 60, numberReturned 3, 2 features, next link offset=4"),
     (PB, "3dbag_page_b.json, top-level numberMatched/numberReturned and links[1] rel=next", "numberMatched 58, numberReturned 6, 3 features, next link offset=7"),
     (GUIDE, "SourceGuide.md, paragraph beginning 3DBAG", "pages are partial extracts and page counters are not a substitute for inspecting the feature array")])

A["812a8e8e"] = ("Neither. Building 0503100000004561 has b3_h_nok null and b3_n_nok 0, which means no ridge point was detected, so the ridge height is unknown and must stay missing - not zero, "
    "because zero would place the ridge at ground level. Nor should the roof be dropped: the building still has 5 roof faces (b3_n_vlakken 5) with b3_opp_dak_plat 74.8 and "
    "b3_opp_dak_schuin 13.44 square metres, and usable roof elevations in b3_h_dak_min 8.05, b3_h_dak_50p 9.47, b3_h_dak_70p 9.51 and b3_h_dak_max 9.79 metres.",
    [(PB, "3dbag_page_b.json, CityObject NL.IMBAG.Pand.0503100000004561, attributes b3_h_nok and b3_n_nok", "b3_h_nok is null and b3_n_nok is 0"),
     (PB, "3dbag_page_b.json, same CityObject, attributes b3_n_vlakken, b3_opp_dak_plat, b3_opp_dak_schuin, b3_h_dak_max", "5 roof faces, 74.8 plus 13.44 square metres of roof, maximum roof height 9.794 m")])

A["ab52bffb"] = ("Across the two pages we downloaded 4 different buildings: NL.IMBAG.Pand.0503100000004562 and NL.IMBAG.Pand.0503100000004563 from the first page, and "
    "NL.IMBAG.Pand.0503100000004561, NL.IMBAG.Pand.0503100000004563 and NL.IMBAG.Pand.0503100000004567 from the second, so 4563 is returned twice. "
    "The counters do not agree because numberMatched is the match count for that page's bounding-box query while numberReturned describes the requested page size, "
    "and neither equals the number of features actually present in the response.",
    [(PA, "3dbag_page_a.json, features[].id", "two features: ...4562 and ...4563"),
     (PB, "3dbag_page_b.json, features[].id", "three features: ...4561, ...4563 and ...4567"),
     (PA, "3dbag_page_a.json, numberMatched and numberReturned", "60 matched versus 3 returned, against 2 features present")])

A["fe1de9b3"] = ("The January 2024 date is not a construction date. On building 0503100000004563, tijdstipregistratie is 2024-01-03T09:07:50Z and tijdstipregistratielv is 2024-01-03T09:13:19Z, "
    "which are the timestamps of the BAG record version (voorkomenidentificatie 2, documentdatum 2023-12-29, begingeldigheid 2023-12-29). The construction year to use is "
    "oorspronkelijkbouwjaar, which is 1928.",
    [(PA, "3dbag_page_a.json, CityObject NL.IMBAG.Pand.0503100000004563, attributes tijdstipregistratie, documentdatum, begingeldigheid, voorkomenidentificatie", "registration 2024-01-03, document date and validity start 2023-12-29, version 2"),
     (PA, "3dbag_page_a.json, same CityObject, attribute oorspronkelijkbouwjaar", "oorspronkelijkbouwjaar = 1928")])

A["c885caff"] = ("Decoding the LoD 2.2 solid of NL.IMBAG.Pand.0503100000004563 with the response transform and summing the closed shell gives an enclosed volume of 582.1 cubic metres "
    "(582.1159 before rounding). The precomputed b3_volume_lod22 field states 582.2177, so the coordinate-derived value is 0.1 cubic metres lower.",
    [(PA, "3dbag_page_a.json, CityObject NL.IMBAG.Pand.0503100000004563-0, geometry lod 2.2, boundaries shell", "closed shell of 25 surfaces; divergence-theorem volume 582.1159 m3 after applying scale 0.001 and the translate offsets"),
     (PA, "3dbag_page_a.json, same CityObject, attribute b3_volume_lod22", "precomputed field 582.2177124023438 m3")])

A["129b49fc"] = ("The decoded LoD 1.2 solid encloses 674.98 cubic metres and the LoD 2.2 solid 582.12 cubic metres, so the detailed solid is 13.8 percent smaller relative to LoD 1.2.",
    [(PA, "3dbag_page_a.json, CityObject NL.IMBAG.Pand.0503100000004563-0, geometry lod 1.2 and lod 2.2, boundaries shells", "volumes 674.9807 and 582.1159 m3; (674.9807-582.1159)/674.9807 = 13.7581%"),
     (PA, "3dbag_page_a.json, same CityObject, attributes b3_volume_lod12 and b3_volume_lod22", "precomputed 675.0866 and 582.2177 m3 give 13.7566%, the same 13.8% after rounding")])

A["adb69e30"] = ("The supplied detailed mesh has 4 LoD 2.2 roof faces totalling 85.1 square metres of 3D surface (85.1267 before rounding). Simply adding the published attributes gives "
    "b3_opp_dak_plat 0.3 + b3_opp_dak_schuin 90.54 = 90.8 square metres, so the two do not agree: the mesh is 5.7 square metres smaller than the published attribute sum.",
    [(PA, "3dbag_page_a.json, CityObject NL.IMBAG.Pand.0503100000004563-0, geometry lod 2.2, surfaces with semantics type RoofSurface", "4 roof faces with vector areas summing to 85.1267 m2"),
     (PA, "3dbag_page_a.json, CityObject NL.IMBAG.Pand.0503100000004563, attributes b3_opp_dak_plat and b3_opp_dak_schuin", "0.3 + 90.54 = 90.84 m2, which is 5.71 m2 more than the mesh")])

A["62f14f1c"] = ("Using the roof's top-down projected area instead of its true 3D surface would lose 18.9 percent of the roof surface. The 4 LoD 2.2 roof faces measure 85.1 square metres "
    "in 3D but only 69.1 square metres when flattened onto the horizontal plane.",
    [(PA, "3dbag_page_a.json, CityObject NL.IMBAG.Pand.0503100000004563-0, geometry lod 2.2, RoofSurface faces", "3D vector area 85.1267 m2 versus projected area 69.0591 m2, a 18.8749% shortfall"),
     (PA, "3dbag_page_a.json, CityObject NL.IMBAG.Pand.0503100000004563, attribute b3_opp_grond", "footprint 69.06 m2, matching the projected roof area")])

A["0658934a"] = ("Across the 4 distinct downloaded buildings, the roof faces that pass the recorded tilt 15 to 50 degrees and azimuth 90 to 180 degrees screen total 107.63 square metres. "
    "At 55 percent panel coverage that is 59.20 square metres of panel, and at 200 Wp per square metre the nameplate capacity is 11.84 kWp. "
    "The qualifying faces are one on 0503100000004562 (44.74 square metres), one on 0503100000004563 (26.15 square metres) and one on 0503100000004567 (36.74 square metres); "
    "0503100000004561 contributes nothing because its recorded tilts are 1.24 and 50.48 degrees and its azimuths 28.90 and 133.78 degrees.",
    [(PA, "3dbag_page_a.json, CityObjects ...4562 and ...4563, geometry lod 2.2 semantics surfaces b3_hellingshoek and b3_azimut", "qualifying roof faces of 44.7364 and 26.1534 m2"),
     (PB, "3dbag_page_b.json, CityObjects ...4561 and ...4567, geometry lod 2.2 semantics surfaces b3_hellingshoek and b3_azimut", "4561 has no qualifying face; 4567 contributes 36.7390 m2"),
     (PA, "3dbag_page_a.json, CityObject NL.IMBAG.Pand.0503100000004563-0, geometry lod 2.2, boundaries", "surface areas are computed as exterior-ring vector area minus interior-ring areas from the decoded coordinates")])

A["080a2f5a"] = ("No. The packet contains no annual yield input: there is no solar irradiance or irradiation series, no module efficiency curve, no inverter or system loss factor, "
    "no shading analysis and no tariff, and the tilt/azimuth values are the only orientation information. All that can be derived is the 11.84 kWp nameplate capacity; "
    "converting it to annual kWh would require an externally supplied yield figure.",
    [(PA, "3dbag_page_a.json, CityObject attributes and semantics surfaces", "the only energy-related fields are geometric: roof areas, heights, tilt and azimuth; no irradiance or yield field"),
     (GUIDE, "SourceGuide.md, paragraph beginning 3DBAG", "the supplied snapshots are original API responses with geometry and BAG attributes only")])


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
