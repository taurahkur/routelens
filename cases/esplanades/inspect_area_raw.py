"""Inspect the raw AR_Ruum.120_Pindala value representations in the IFC."""
import json
import sys

sys.path.insert(0, r"C:\Users\TAURAHKUR\Tech4Good_work\esplanades")
from ifclib import Model, ref, refs, split_args, split_type, unq  # noqa: E402


def main():
    m = Model()
    spaces = {}
    for eid, ent in m.ents.items():
        if split_type(ent)[0] == "IFCSPACE":
            spaces[eid] = unq(m.args(eid)[2])

    rows = []
    for eid, ent in m.ents.items():
        if split_type(ent)[0] != "IFCPROPERTYSET":
            continue
        a = m.args(eid)
        if unq(a[2]) != "AR_Ruum":
            continue
        for pid in refs(a[4]):
            pa = m.args(pid)
            if not unq(pa[0]).startswith("120_"):
                continue
            raw = pa[2].strip()
            typ = raw.split("(")[0]
            inner = split_args(raw[len(typ) + 1:-1])
            val = unq(inner[0]) if inner else None
            rows.append((val, typ))
    import collections
    c = collections.Counter(rows)
    print(f"distinct raw (value, type) pairs: {len(c)}")
    for (val, typ), n in sorted(c.items(), key=lambda x: -x[1]):
        print(f"  {n:4d}  {typ:16s} {val!r}")

    # which values are not purely digits + comma
    import re
    odd = collections.Counter()
    for (val, typ), n in c.items():
        if not re.fullmatch(r"\d+(,\d+)?", val or ""):
            odd[(val, typ)] += n
    print("\nnon decimal-comma:", sum(odd.values()))
    for k, n in odd.items():
        print("   ", k, n)


if __name__ == "__main__":
    main()
