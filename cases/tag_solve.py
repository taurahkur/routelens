"""3DBAG CityJSON: LoD volumes, roof areas, and hypothetical PV screen."""
import json, os, math

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
PAGES = ["SRC_535ab8cab643__3dbag_page_a.json", "SRC_a3f4365c0e45__3dbag_page_b.json"]
pages = []
for n in PAGES:
    j = json.load(open(os.path.join(SRC, n), encoding="utf-8"))
    tr = j["metadata"]["transform"]
    pages.append((n, j, tr["scale"], tr["translate"]))

def real(v, s, t):
    return (v[0] * s[0] + t[0], v[1] * s[1] + t[1], v[2] * s[2] + t[2])

def ring_pts(f, ring, s, t):
    return [real(f["vertices"][i], s, t) for i in ring]

def newell(pts):
    ax = ay = az = 0.0
    n = len(pts)
    for i in range(n):
        x1, y1, z1 = pts[i]
        x2, y2, z2 = pts[(i + 1) % n]
        ax += (y1 - y2) * (z1 + z2)
        ay += (z1 - z2) * (x1 + x2)
        az += (x1 - x2) * (y1 + y2)
    return (ax / 2.0, ay / 2.0, az / 2.0)

nrm = lambda v: math.sqrt(v[0] ** 2 + v[1] ** 2 + v[2] ** 2)

def solid_volume(shell, f, s, t):
    vol = 0.0
    for surf in shell:
        rings = [ring_pts(f, r, s, t) for r in surf]
        for sign, ring in [(1.0, rings[0])] + [(-1.0, h) for h in rings[1:]]:
            for i in range(1, len(ring) - 1):
                p, q, r2 = ring[0], ring[i], ring[i + 1]
                vol += sign * (p[0] * (q[1] * r2[2] - q[2] * r2[1])
                               - p[1] * (q[0] * r2[2] - q[2] * r2[0])
                               + p[2] * (q[0] * r2[1] - q[1] * r2[0])) / 6.0
    return vol

def surf_area(surf, f, s, t):
    rings = [ring_pts(f, r, s, t) for r in surf]
    return nrm(newell(rings[0])) - sum(nrm(newell(h)) for h in rings[1:])

def surf_proj(surf, f, s, t):
    return abs(newell(ring_pts(f, surf[0], s, t))[2])

def find(bid):
    for page in pages:
        _, j, s, t = page
        for f in j["features"]:
            if f["id"] == bid:
                return f, s, t
    return None, None, None

def types_of(g):
    sem = g.get("semantics")
    shell = g["boundaries"][0]
    if not sem:
        return [None] * len(shell)
    d = sem["surfaces"]
    vals = sem["values"]
    while vals and isinstance(vals[0], list):
        vals = vals[0]
    out = []
    for idx in vals:
        out.append(d[idx] if isinstance(d[idx], dict) else {"type": d[idx]})
    return out

FOCUS = "NL.IMBAG.Pand.0503100000004563"
f, s, t = find(FOCUS)
bp = f["CityObjects"][FOCUS + "-0"]
vol = {}
for g in bp["geometry"]:
    if g["type"] != "Solid":
        continue
    vol[g["lod"]] = solid_volume(g["boundaries"][0], f, s, t)
print("volumes:", {k: round(v, 4) for k, v in vol.items()})
print("reduction 2.2 vs 1.2 (pct): %.4f" % (100 * (vol["1.2"] - vol["2.2"]) / vol["1.2"]))
print("published 1.2:", 675.0866088867188, "2.2:", 582.2177124023438)

g22 = [g for g in bp["geometry"] if g["lod"] == "2.2"][0]
shell = g22["boundaries"][0]
ty = types_of(g22)
print("\nLoD2.2 surface types:", ty)
roof = [i for i, x in enumerate(ty) if x and x.get("type") == "RoofSurface"]
ra = sum(surf_area(shell[i], f, s, t) for i in roof)
rp = sum(surf_proj(shell[i], f, s, t) for i in roof)
print("roof faces:", len(roof), "3D area: %.4f" % ra, "projected: %.4f" % rp)
print("missed pct: %.4f" % (100 * (ra - rp) / ra))
print("published plat+schuin: %.4f" % (0.3 + 90.54), "mesh-published: %.6f" % (ra - 90.84))

print("\n=== recorded tilt/azimuth availability ===")
allkeys, seen = set(), {}
for page in pages:
    _, j, s2, t2 = page
    for ft in j["features"]:
        for cid, co in ft["CityObjects"].items():
            if co["type"] == "Building":
                allkeys |= set((co.get("attributes") or {}).keys())
                seen.setdefault(cid, (ft, co, s2, t2))
print("distinct buildings:", len(seen), sorted(seen))
print("has b3_hellingshoek:", "b3_hellingshoek" in allkeys, "| has b3_azimut:", "b3_azimut" in allkeys)

def derived(pt):
    """per-roof-surface recorded tilt/azimuth and 3D area"""
    ft = pt[0]
    s2, t2 = pt[2], pt[3]
    out = []
    co = pt[1]
    for ch in co.get("children") or []:
        part = ft["CityObjects"][ch]
        for g in part["geometry"]:
            if g["lod"] != "2.2":
                continue
            sh = g["boundaries"][0]
            for i, tp in enumerate(types_of(g)):
                if not tp or tp.get("type") != "RoofSurface":
                    continue
                out.append((tp.get("b3_hellingshoek"), tp.get("b3_azimut"), surf_area(sh[i], ft, s2, t2)))
    return out

tot_g = tot_all = 0.0
for cid, pt in seen.items():
    faces = derived(pt)
    keep = [x for x in faces if x[0] is not None and x[1] is not None and 15 <= x[0] <= 50 and 90 <= x[1] <= 180]
    tot_g += sum(x[2] for x in keep)
    ft, co, s2, t2 = pt
    for ch in co.get("children") or []:
        for g in ft["CityObjects"][ch]["geometry"]:
            if g["lod"] != "2.2":
                continue
            sh = g["boundaries"][0]
            for i, tp in enumerate(types_of(g)):
                if tp and tp.get("type") == "RoofSurface":
                    tot_all += surf_area(sh[i], ft, s2, t2)
    print(" %s faces=%d kept=%d keptarea=%.2f" % (cid, len(faces), len(keep), sum(x[2] for x in keep)))
    for x in faces:
        print("     tilt=%s az=%s area=%.4f" % (None if x[0] is None else round(x[0], 4),
                                                None if x[1] is None else round(x[1], 4), x[2]))
print("\nrecorded-attribute qualifying area: %.4f -> 55%% = %.4f m2 -> %.4f kWp" % (tot_g, tot_g * 0.55, tot_g * 0.55 * 200 / 1000))
print("total LoD2.2 roof area, all 4 distinct buildings: %.4f" % tot_all)
