"""Minimal IFC2X3 STEP reader for the Esplan example model (1807_EP_AR_v18.ifc).

No third-party IFC library is used: the file is a plain ISO-10303-21 text export,
so the entity table is parsed directly and geometry is reconstructed from
IfcExtrudedAreaSolid / IfcFacetedBrep with the standard placement chain.
"""
import math
import re

_SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources\SRC_9d189c949620__1807_EP_AR_v18.ifc"


def load_entities(path=_SRC):
    with open(path, encoding="utf-8", errors="replace") as f:
        txt = f.read()
    body = txt[txt.find("DATA;") + 5:]
    ents = {}
    pos, n = 0, len(body)
    while pos < n:
        if body[pos] != "#":
            pos += 1
            continue
        j = body.find("=", pos)
        if j < 0:
            break
        try:
            eid = int(body[pos + 1:j])
        except ValueError:
            pos += 1
            continue
        k, d, q = j + 1, 0, False
        while k < n:
            ch = body[k]
            if q:
                if ch == "'":
                    if k + 1 < n and body[k + 1] == "'":
                        k += 2
                        continue
                    q = False
                k += 1
                continue
            if ch == "'":
                q = True
                k += 1
                continue
            if ch == "(":
                d += 1
            elif ch == ")":
                d -= 1
            elif ch == ";" and d == 0:
                break
            k += 1
        ents[eid] = body[j + 1:k].strip()
        pos = k + 1
    return ents


def split_type(ent):
    m = re.match(r"\s*([A-Z0-9]+)\s*\(", ent)
    return m.group(1), ent[m.end():-1]


def split_args(s):
    out, d, q, cur, i, n = [], 0, False, "", 0, len(s)
    while i < n:
        c = s[i]
        if q:
            if c == "'":
                if i + 1 < n and s[i + 1] == "'":
                    cur += "''"
                    i += 2
                    continue
                q = False
                cur += c
                i += 1
                continue
            cur += c
            i += 1
            continue
        if c == "'":
            q = True
            cur += c
            i += 1
            continue
        if c == "(":
            d += 1
            cur += c
            i += 1
            continue
        if c == ")":
            d -= 1
            cur += c
            i += 1
            continue
        if c == "," and d == 0:
            out.append(cur.strip())
            cur = ""
            i += 1
            continue
        cur += c
        i += 1
    if cur.strip():
        out.append(cur.strip())
    return out


def decode_ifc(s):
    s = s.replace("''", "\x00")
    s = re.sub(r"\\X2\\([0-9A-Fa-f]+)\\X0\\", _x2, s)
    s = re.sub(r"\\X4\\([0-9A-Fa-f]+)\\X0\\", _x4, s)
    s = re.sub(r"\\S\\(.)", lambda m: chr(ord(m.group(1)) + 128), s)
    return s.replace("\x00", "'")


def _x2(m):
    h = m.group(1)
    return "".join(chr(int(h[i:i + 4], 16)) for i in range(0, len(h) - len(h) % 4, 4))


def _x4(m):
    h = m.group(1)
    return "".join(chr(int(h[i:i + 8], 16)) for i in range(0, len(h) - len(h) % 8, 8))


def unq(a):
    a = a.strip()
    if len(a) >= 2 and a[0] == "'" and a[-1] == "'":
        return decode_ifc(a[1:-1])
    return a


def is_entity(a):
    return isinstance(a, str) and a.startswith("#")


def ref(a):
    return int(a[1:]) if is_entity(a) else None


def refs(a):
    """Expand a list argument like (#1,#2) into entity ids."""
    a = a.strip()
    if a.startswith("(") and a.endswith(")"):
        a = a[1:-1]
    return [int(x.strip()[1:]) for x in split_args(a) if is_entity(x)]


class Model:
    def __init__(self, path=_SRC):
        self.ents = load_entities(path)
        self._cache = {}

    def args(self, eid):
        if eid not in self._cache:
            self._cache[eid] = split_args(split_type(self.ents[eid])[1])
        return self._cache[eid]

    def type(self, eid):
        return split_type(self.ents[eid])[0]

    # ---- placement chain -> 4x4 matrix (row-major, mm) ----
    def coords(self, eid):
        """Coordinates of an IfcCartesianPoint; the list may or may not be parenthesised."""
        if self.type(eid) == "IFCCARTESIANPOINT":
            a = self.args(eid)
        else:
            a = self.args(eid)
        raw = a[0] if len(a) == 1 else "(" + ",".join(a) + ")"
        return tuple(float(x) for x in split_args(raw.strip().strip("()")))

    def placement_matrix(self, eid):
        ty = self.type(eid)
        a = self.args(eid)
        if ty == "IFCLOCALPLACEMENT":
            parent = ref(a[0])
            m = self.axis_matrix(ref(a[1]))
            if parent:
                m = mat_mul(self.placement_matrix(parent), m)
            return m
        if ty == "IFCAXIS2PLACEMENT3D":
            return self.axis_matrix(eid)
        return identity()

    def axis_matrix(self, eid):
        a = self.args(eid)
        loc = self.coords(ref(a[0]))
        z = self._dir(a[1], (0.0, 0.0, 1.0))
        x = self._dir(a[2], None)
        return frame_matrix(loc, z, x)

    def _dir(self, arg, default):
        if arg is None:
            return default
        arg = arg.strip()
        if not is_entity(arg):
            return default
        return self.coords(ref(arg))

    # ---- representation geometry -> list of world-space triangles (mm) ----
    def solid_mesh(self, shape_rep_id, world):
        a = self.args(shape_rep_id)
        out = []
        for item in refs(a[3]):
            out.extend(self.item_mesh(item, world))
        return out

    def item_mesh(self, eid, world):
        ty = self.type(eid)
        a = self.args(eid)
        if ty == "IFCEXTRUDEDAREASOLID":
            prof = ref(a[0])
            pos = mat_mul(world, self.axis_matrix(ref(a[1])))
            direction = self._dir(a[2], (0.0, 0.0, 1.0))
            depth = float(a[3])
            pts = self.profile_polygon(prof)
            if not pts:
                return []
            n = len(pts)
            bottom = [apply(pos, (p[0], p[1], 0.0)) for p in pts]
            top = [add3(p, mul3(direction, depth)) for p in bottom]
            tris = []
            for i in range(1, n - 1):
                tris.append((bottom[0], bottom[i], bottom[i + 1]))
                tris.append((top[0], top[i + 1], top[i]))
            for i in range(n):
                j = (i + 1) % n
                tris.append((bottom[i], bottom[j], top[j]))
                tris.append((bottom[i], top[j], top[i]))
            return tris
        if ty == "IFCFACETEDBREP":
            return self.brep_mesh(eid, world)
        if ty == "IFCBOOLEANCLIPPINGRESULT" or ty == "IFCBOOLEANRESULT":
            out = self.item_mesh(ref(a[1]), world)
            return out
        if ty == "IFCMAPPEDITEM":
            return []
        return []

    def brep_mesh(self, eid, world):
        a = self.args(eid)
        shell = ref(a[1])
        tris = []
        for face in refs(self.args(shell)[1]):
            fa = self.args(face)
            bound = ref(fa[0])
            loop = ref(self.args(bound)[0])
            loopa = self.args(loop)
            pts = [self.coords(ref(p)) for p in refs(loopa[0])]
            if len(pts) < 3:
                continue
            pts = [apply(world, p) for p in pts]
            for i in range(1, len(pts) - 1):
                tris.append((pts[0], pts[i], pts[i + 1]))
        return tris

    def profile_polygon(self, prof):
        ty = self.type(prof)
        a = self.args(prof)
        if ty == "IFCARBITRARYCLOSEDPROFILEDEF":
            return self.polyline_points(ref(a[1]))
        if ty == "IFCARBITRARYPROFILEDEFWITHVOIDS":
            return self.polyline_points(ref(a[1]))
        if ty == "IFCRECTANGLEPROFILEDEF":
            x, y = float(a[3]), float(a[4])
            return [(-x / 2, -y / 2), (x / 2, -y / 2), (x / 2, y / 2), (-x / 2, y / 2)]
        if ty == "IFCCIRCLEPROFILEDEF":
            r = float(a[3])
            return [(r * math.cos(t * math.pi / 16), r * math.sin(t * math.pi / 16)) for t in range(32)]
        return []

    def polyline_points(self, polyline):
        a = self.args(polyline)
        pts = []
        for p in refs(a[0]):
            c = self.coords(ref(p))
            pts.append((c[0], c[1]))
        return pts


# ---- small matrix helpers ----
def identity():
    return [[1.0 if i == j else 0.0 for j in range(4)] for i in range(4)]


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def apply(M, p):
    return tuple(M[i][0] * p[0] + M[i][1] * p[1] + M[i][2] * p[2] + M[i][3] for i in range(3))


def add3(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def mul3(a, s):
    return (a[0] * s, a[1] * s, a[2] * s)


def norm(v):
    l = math.sqrt(sum(x * x for x in v))
    return tuple(x / l for x in v) if l else v


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def frame_matrix(loc, z, x):
    z = norm(z)
    if x is None:
        x = (1.0, 0.0, 0.0) if abs(z[0]) < 0.9 else (0.0, 1.0, 0.0)
    x = norm(x)
    y = norm(cross(z, x))
    x = norm(cross(y, z))
    return [[x[0], y[0], z[0], loc[0]],
            [x[1], y[1], z[1], loc[1]],
            [x[2], y[2], z[2], loc[2]],
            [0.0, 0.0, 0.0, 1.0]]



