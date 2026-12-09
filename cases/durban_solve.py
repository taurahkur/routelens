"""Deterministic computations for the 8 Durban (eThekwini) cases."""
import os, openpyxl

SRC = r"C:\Users\TAURAHKUR\Tech4Good_data\sources"
wb = openpyxl.load_workbook(os.path.join(SRC, "SRC_2c00a653a45a__electricity-use-ethekwini.xlsx"), data_only=True)
ws = wb["Sheet1"]
rows = [r for r in ws.iter_rows(values_only=True)]
hdr = rows[0]
data = [r for r in rows[1:] if r[0]]
print("populated periods:", len(data), "first:", repr(data[0][0]), "last:", repr(data[-1][0]))
cols = {h: i for i, h in enumerate(hdr) if h}
print(cols)
D = {r[0]: r for r in data}

fbe = openpyxl.load_workbook(os.path.join(SRC, "SRC_023c01f251ef__annual-free-basic-electricity-claims.xlsx"), data_only=True)["Sheet1"]
frows = [r for r in fbe.iter_rows(values_only=True)][1:]
fbe_d = {r[0]: r[1] for r in frows if r[0]}
print("\nFBE labels:", list(fbe_d), "n=", len(fbe_d))

CUST, SOLD, PURCH, LOSS, KVA, PF, LF, GROW = (cols["Number of customers"], cols["Energy (kWh) sold"],
    cols["Energy (kWh) purchased"], cols["Percent loss (%)"], cols["Maximum kVA"],
    cols["Power factor at system peak (%)"], cols["Average monthly load factor (%)"], cols["Percent growth"])

print("\n--- acd38301 ---")
r78 = D["1978/1979"]
print("1978/1979 PF:", r78[PF], "LF:", r78[LF], "loss:", r78[LOSS], "->", round(r78[LOSS]*100, 2), "%")

print("\n--- 0281d61c ---")
a, b = D["2007/2008"], D["2018/2019"]
dc = 100*(b[CUST]-a[CUST])/a[CUST]
ds = 100*(b[SOLD]-a[SOLD])/a[SOLD]
print("customers", a[CUST], "->", b[CUST], "delta", b[CUST]-a[CUST], "pct", round(dc, 2))
print("sold", a[SOLD], "->", b[SOLD], "delta", round(b[SOLD]-a[SOLD], 2), "pct", round(ds, 2))

print("\n--- 76163b71 ---")
c17 = D["2017/2018"][CUST]
print("FBE 17/18:", fbe_d["17/18"], "customers:", c17, "pct:", round(100*fbe_d["17/18"]/c17, 2))

print("\n--- e626d735 ---")
print("per account kWh:", round(b[SOLD]/b[CUST], 2))

print("\n--- 9c31aaef ---")
top = max(data, key=lambda r: r[SOLD])
print("max sold:", top[0], top[SOLD], "GWh:", round(top[SOLD]/1e6, 2), "| second:", sorted(((r[SOLD], r[0]) for r in data), reverse=True)[1])

print("\n--- ab945b47 ---")
print("stored frac:", D["2018/2019"][4], "-> pct:", round(D["2018/2019"][4]*100, 2))

print("\n--- d808f079 ---")
gap = b[PURCH]-b[SOLD]
print("gap kWh:", round(gap, 2), "GWh:", round(gap/1e6, 2), "pct of purchased:", round(100*gap/b[PURCH], 2))

print("\n--- 8457add5 ---")
r09 = D["2009/2010"]
calc = 100*(r09[PURCH]-r09[SOLD])/r09[PURCH]
print("published:", r09[LOSS], "->", round(r09[LOSS]*100, 2), "| computed:", round(calc, 2))

print("\n--- 7fe12ae7 ---")
r14, r15 = D["2014/2015"], D["2015/2016"]
print("sold pct:", round(100*(r15[SOLD]-r14[SOLD])/r14[SOLD], 2),
      "purch pct:", round(100*(r15[PURCH]-r14[PURCH])/r14[PURCH], 2),
      "loss pp:", round((r15[LOSS]-r14[LOSS])*100, 2))

print("\n--- c667a09c ---")
win = ["2014/2015", "2015/2016", "2016/2017", "2017/2018", "2018/2019"]
ps = sum(D[k][PURCH] for k in win); ss = sum(D[k][SOLD] for k in win)
pool = 100*(ps-ss)/ps
avg = sum(D[k][LOSS] for k in win)/len(win)*100
print("pooled loss pct:", round(pool, 2), "| simple avg:", round(avg, 2))

print("\n--- c57af44e / deb66739 / f6c07c4f ---")
print("1978/79 growth:", r78[GROW], "->", round(r78[GROW]*100, 2), "%")
print("1996/1997 kVA:", D["1996/1997"][KVA], "| 1997/1998:", D["1997/1998"][KVA],
      "delta:", D["1997/1998"][KVA]-D["1996/1997"][KVA], "| growth cell:", D["1997/1998"][GROW])
mx = max(data, key=lambda r: r[KVA])
print("max kVA:", mx[0], mx[KVA], "| runner-up:", sorted(((r[KVA], r[0]) for r in data), reverse=True)[1])

print("\n--- 505ad393 ---")
print("PF 2018/2019:", b[PF], "kVA:", b[KVA], "kW:", round(b[KVA]*b[PF], 2))

print("\n--- 2fa84d08 ---")
q = [r[0] for r in data if r[LOSS]*100 > 7 and r[CUST] >= 700000]
print("qualify:", q)
print("near misses:", [(r[0], round(r[LOSS]*100, 2), r[CUST]) for r in data if r[LOSS]*100 > 7])

print("\n--- FBE ---")
print("285f7282:", fbe_d["17/18"]-fbe_d["16/17"], round(100*(fbe_d["17/18"]-fbe_d["16/17"])/fbe_d["16/17"], 2))
print("34e9567c:", max(fbe_d.items(), key=lambda kv: kv[1]))
print("605fad4c:", repr(fbe_d["10/11"]), round(fbe_d["10/11"], 2))
