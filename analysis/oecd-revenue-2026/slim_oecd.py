"""OECD 비교 세수 자료(450MB CSV)에서 필요한 것만 골라 oecd_slim.json으로 줄인다.
남기는 것: 국가별 · 일반정부(S13)와 중앙·지방·사회보장기금 · 주요 세목 · GDP 대비 %, 총세수 대비 %, 자국 통화."""
import csv, json, sys, collections
src, out = sys.argv[1], sys.argv[2]
KEEP = {"_T", "T_1000", "T_1100", "T_1200", "T_2000", "T_2100", "T_2200", "T_2300", "T_3000", "T_4000", "T_4100", "T_4200", "T_4300", "T_4400",
        "T_5000", "T_5110", "T_5111", "T_5120", "T_5121", "T_5122", "T_5200", "T_6000"}
UNITS = {"PT_B1GQ": "gdp", "PT_OTR_SECTOR": "share", "XDC": "ncu", "USD": "usd"}
SECT = {"S13": "gg", "S1311": "cg", "S1312": "sg", "S1313": "lg", "S1314": "ss"}
D = collections.defaultdict(dict); names = {}
with open(src, encoding="utf-8") as f:
    r = csv.reader(f); next(r)
    for row in r:
        area, sect, cat, cty, unit, year, val = row[1], row[3], row[4], row[5], row[6], row[8], row[9]
        code = cat.split(":")[0]; u = unit.split(":")[0]; s = sect.split(":")[0]
        if code not in KEEP or u not in UNITS or s not in SECT or not cty.startswith("_T"): continue
        if val == "": continue
        a = area.split(":")[0]; names[a] = area.split(": ", 1)[1] if ": " in area else a
        D[f"{a}|{SECT[s]}|{UNITS[u]}|{code}"][int(year)] = float(val)
json.dump({"names": names, "series": {k: dict(sorted(v.items())) for k, v in D.items()}}, open(out, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(D), len(names), sorted(names)[:50])
