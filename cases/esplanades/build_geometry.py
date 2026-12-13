"""Compute world-space geometry facts for every IfcSpace in the Esplan model.

Coordinates in the IFC are millimetres, so every length is divided by 1000 to
report metres; areas are reported in square metres.
"""
import json
import sys

sys.path.insert(0, r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades")
from ifclib import Model, ref, refs, split_type  # noqa: E402
from shapely.geometry import Polygon  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

SPACES = r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades\spaces.json"
OUT = r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades\geometry.json"


def to_m(p):
    return (p[0] / 1000.0, p[1] / 1000.0, p[2] / 1000.0)


def face_rings(m, face_id, world):
    """Return the world-space rings of one IfcFace, outer ring first."""
    rings = []
    for bound in refs(m.args(face_id)[0]):
        ba = m.args(bound)
        loop = ref(ba[0])
        pts = [to_m(apply(world, p)) for p in loop_points(m, loop)]
        if len(pts) >= 3:
            rings.append(pts)
    if not rings:
        return []
    polys = [Polygon(r) for r in rings]
    order = sorted(range(len(rings)), key=lambda i: -polys[i].area)
    return [rings[i] for i in order]


def loop_points(m, loop_id):
    """Points of one IfcPolyLoop, as raw model-world millimetre triples."""
    if split_type(m.ents[loop_id])[0] != "IFCPOLYLOOP":
        return []
    return [m.coords(p) for p in refs(m.args(loop_id)[0])]


def split_args(s):
    from ifclib import split_args as sa
    return sa(s)


def apply(M, p):
    from ifclib import apply as ap
    return ap(M, p)


def space_geometry(m, space_id):
    a = m.args(space_id)
    world = m.placement_matrix(ref(a[5]))
    rep_id = ref(a[6])
    faces = []
    for sr in refs(m.args(rep_id)[2]):
        sa = m.args(sr)
        if sa[1].strip("'") != "Body":
            continue
        for item in refs(sa[3]):
            if split_type(m.ents[item])[0] != "IFCFACETEDBREP":
                continue
            shell = ref(m.args(item)[0])
            faces.extend(refs(m.args(shell)[0]))
    zs = []
    parts = []
    for f in faces:
        rings = face_rings(m, f, world)
        if not rings:
            continue
        outer = rings[0]
        zs.extend(p[2] for p in outer)
        poly = Polygon(outer, rings[1:])
        if not poly.is_valid:
            poly = poly.buffer(0)
        if not poly.is_empty:
            parts.append(poly)
    return zs, parts


def main():
    m = Model()
    spaces = json.load(open(SPACES, encoding="utf-8"))
    out = {}
    foots = {}
    for s in spaces:
        zs, parts = space_geometry(m, s["id"])
        if not parts:
            out[s["guid"]] = {"name": s["name"], "storey": s["storey"], "error": "no body faces"}
            continue
        foot = unary_union(parts)
        foots[s["guid"]] = {"name": s["name"], "storey": s["storey"], "wkt": foot.wkt}
        minx, miny, maxx, maxy = foot.bounds
        out[s["guid"]] = {
            "name": s["name"],
            "storey": s["storey"],
            "longname": s["longname"],
            "z_min": round(min(zs), 4),
            "z_max": round(max(zs), 4),
            "z_span": round(max(zs) - min(zs), 4),
            "footprint_m2": round(foot.area, 6),
            "aabb_m2": round((maxx - minx) * (maxy - miny), 6),
            "aabb": [round(minx, 4), round(miny, 4), round(maxx, 4), round(maxy, 4)],
            "parts": len(parts),
        }
    json.dump(out, open(OUT, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump(foots, open(OUT.replace("geometry", "footprints"), "w", encoding="utf-8"), indent=0,
              ensure_ascii=False)
    print(f"computed {len(out)} spaces -> {OUT}")
    for g, r in out.items():
        if r["name"] in ("3-1", "3-3", "119", "23-2"):
            print(json.dumps(r, ensure_ascii=False))


if __name__ == "__main__":
    main()
