"""Build a flat per-space inventory from the Esplan example IFC model."""
import json
import sys

sys.path.insert(0, r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades")
from ifclib import Model, unq, ref, refs, split_args, split_type  # noqa: E402

OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades\spaces.json"


def main():
    m = Model()
    print(f"entities: {len(m.ents)}")

    # property definitions
    psets = {}
    for eid, ent in m.ents.items():
        if split_type(ent)[0] != "IFCPROPERTYSET":
            continue
        a = m.args(eid)
        name = unq(a[2])
        props = {}
        for pid in refs(a[4]):
            pa = m.args(pid)
            pname = unq(pa[0])
            raw = pa[2]
            props[pname] = parse_value(m, raw)
        psets[eid] = {"name": name, "props": props}

    space_props = {}
    space_qty = {}
    for eid, ent in m.ents.items():
        ty = split_type(ent)[0]
        if ty not in ("IFCRELDEFINESBYPROPERTIES",):
            continue
        a = m.args(eid)
        related = refs(a[4])
        target = ref(a[5])
        if target is None:
            continue
        tty = split_type(m.ents[target])[0]
        if tty == "IFCPROPERTYSET":
            ps = psets[target]
            for r in related:
                space_props.setdefault(r, {})[ps["name"]] = ps["props"]
        elif tty == "IFCELEMENTQUANTITY":
            qa = m.args(target)
            qname = unq(qa[2])
            q = {}
            for qid in refs(qa[4]):
                qq = m.args(qid)
                q[unq(qq[0])] = float(qq[3])
            for r in related:
                space_qty.setdefault(r, {})[qname] = q

    # storey assignment: this export has "Space containment: Off", so IfcSpace
    # instances are linked to storeys through IfcRelAggregates, not
    # IfcRelContainedInSpatialStructure.
    storey_of = {}
    storey_names = {}
    for eid, ent in m.ents.items():
        if split_type(ent)[0] != "IFCBUILDINGSTOREY":
            continue
        a = m.args(eid)
        storey_names[eid] = unq(a[2])
    for eid, ent in m.ents.items():
        if split_type(ent)[0] != "IFCRELAGGREGATES":
            continue
        a = m.args(eid)
        relating = ref(a[4])
        if relating in storey_names:
            for r in refs(a[5]):
                storey_of[r] = relating
    contained = {}
    for eid, ent in m.ents.items():
        if split_type(ent)[0] != "IFCRELCONTAINEDINSPATIALSTRUCTURE":
            continue
        a = m.args(eid)
        structure = ref(a[5])
        for r in refs(a[4]):
            contained[r] = structure

    spaces = []
    by_name = {}
    for eid, ent in m.ents.items():
        if split_type(ent)[0] != "IFCSPACE":
            continue
        a = m.args(eid)
        rec = {
            "id": eid,
            "guid": unq(a[0]),
            "name": unq(a[2]),
            "longname": unq(a[7]),
            "objecttype": unq(a[4]),
            "composition": a[8].strip("."),
            "interior_exterior": a[9].strip("."),
            "placement": ref(a[5]),
            "rep": ref(a[6]),
            "storey": storey_names.get(storey_of.get(eid)),
            "storey_id": storey_of.get(eid),
            "contained_in": storey_names.get(contained.get(eid)),
            "psets": space_props.get(eid, {}),
            "quantities": space_qty.get(eid, {}),
        }
        spaces.append(rec)
        by_name.setdefault(rec["name"], []).append(rec)

    print(f"spaces: {len(spaces)}")
    print("storey counts:")
    tally = {}
    for s in spaces:
        tally[s["storey"]] = tally.get(s["storey"], 0) + 1
    for k, v in tally.items():
        print(f"  {k}: {v}")

    pset_names = sorted({p for s in spaces for p in s["psets"]})
    print("psets on spaces:", pset_names)
    for pn in pset_names:
        keys = sorted({k for s in spaces for k in s["psets"].get(pn, {})})
        print(f"  {pn}: {keys}")

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(spaces, f, indent=1, ensure_ascii=False)
    print("wrote", OUT)


def parse_value(m, raw):
    raw = raw.strip()
    if raw in ("$", "*"):
        return None
    import re
    mm = re.match(r"(IFC[A-Z]+)\s*\((.*)\)$", raw, re.S)
    if mm:
        inner = mm.group(2)
        args = split_args(inner)
        if not args:
            return None
        v = unq(args[0])
        try:
            return float(v)
        except ValueError:
            return v
    if raw.startswith("("):
        return [parse_value(m, x) for x in split_args(raw[1:-1])]
    if raw.startswith("#"):
        ent = m.ents[ref(raw)]
        ty, rest = split_type(ent)
        if ty in ("IFCPROPERTYENUMERATION", "IFCPROPERTYLISTVALUE", "IFCPROPERTYBOUNDEDVALUE"):
            args = split_args(rest)
            return {"__type__": ty, "args": [unq(x) for x in args]}
        return {"__ref__": ty}
    return unq(raw)


if __name__ == "__main__":
    main()
