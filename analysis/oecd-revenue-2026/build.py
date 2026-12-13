"""OECD Revenue Statistics 2026 분석용 자료. 입력: oecd/oecd_slim.json(OECD 데이터 탐색기 원자료), raw/rs2026.txt(보고서 본문)
출력: tax_data.json"""
import json, re, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f"{H}/oecd/oecd_slim.json", encoding="utf-8")); S = d["series"]; N = d["names"]
CODES = ["_T", "T_1000", "T_1100", "T_1200", "T_2000", "T_2100", "T_2200", "T_2300", "T_3000", "T_4000", "T_4100", "T_4300", "T_4400",
         "T_5000", "T_5111", "T_5120", "T_5121", "T_5200", "T_6000"]
KO = {"AUS": "호주", "AUT": "오스트리아", "BEL": "벨기에", "CAN": "캐나다", "CHE": "스위스", "CHL": "칠레", "COL": "콜롬비아", "CRI": "코스타리카", "CZE": "체코", "DEU": "독일",
      "DNK": "덴마크", "ESP": "스페인", "EST": "에스토니아", "FIN": "핀란드", "FRA": "프랑스", "GBR": "영국", "GRC": "그리스", "HUN": "헝가리", "IRL": "아일랜드", "ISL": "아이슬란드",
      "ISR": "이스라엘", "ITA": "이탈리아", "JPN": "일본", "KOR": "한국", "LTU": "리투아니아", "LUX": "룩셈부르크", "LVA": "라트비아", "MEX": "멕시코", "NLD": "네덜란드", "NOR": "노르웨이",
      "NZL": "뉴질랜드", "POL": "폴란드", "PRT": "포르투갈", "SVK": "슬로바키아", "SVN": "슬로베니아", "SWE": "스웨덴", "TUR": "튀르키예", "USA": "미국", "OECD_REP": "OECD 평균",
      "UNIOECD": "OECD 단일국가 평균", "FEDOECD": "OECD 연방국가 평균"}
areas = [a for a in KO if a in N]
def ser(a, s, u, c):
    v = S.get(f"{a}|{s}|{u}|{c}") or {}
    return {int(y): round(x, 3) for y, x in v.items()}
out = {"names": {a: KO[a] for a in areas}, "gdp": {}, "share": {}, "sect": {}}
for a in areas:
    out["gdp"][a] = {c: ser(a, "gg", "gdp", c) for c in CODES if ser(a, "gg", "gdp", c)}
    out["share"][a] = {c: ser(a, "gg", "share", c) for c in CODES if c != "_T" and ser(a, "gg", "share", c)}
    tot = ser(a, "gg", "ncu", "_T")
    sec = {}
    for s in ("cg", "sg", "lg", "ss"):
        v = ser(a, s, "ncu", "_T")
        if v: sec[s] = {y: round(100 * v[y] / tot[y], 2) for y in v if tot.get(y)}
    out["sect"][a] = sec
# 보고서 부록 표 2.A.1(2000)·2.A.2(2024): 세제 구조와 D-지수
txt = open(f"{H}/raw/rs2026.txt", encoding="utf-8").read()
EN2CODE = {v: k for k, v in N.items()}; EN2CODE.update({"OECD average": "OECD_REP", "Türkiye": "TUR", "Slovak Republic": "SVK"})
DI = {}
for tag, yr in (("2.A.1", 2000), ("2.A.2", 2024)):
    i = txt.rindex(f"Annex Table {tag}."); seg = txt[i: txt.index("Note:", i)]
    for m in re.finditer(r"^\s*([A-Z][A-Za-zü .]+?)\s{2,}([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$", seg, re.M):
        name = m.group(1).strip(); code = EN2CODE.get(name)
        if not code: print("?", name); continue
        v = [float(m.group(k)) for k in range(2, 11)]
        DI.setdefault(code, {})[yr] = {"PIT": v[0], "CIT": v[1], "SSC": v[2], "PROP": v[3], "VAT": v[4], "TRAD": v[5], "OCT": v[6], "RES": v[7], "D": v[8]}
out["dindex"] = DI
json.dump(out, open(f"{H}/tax_data.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(areas), len(DI), DI.get("KOR"), os.path.getsize(f"{H}/tax_data.json"))
k = out["gdp"]["KOR"]; o = out["gdp"]["OECD_REP"]
for c in CODES: print(c, k.get(c, {}).get(2024), o.get(c, {}).get(2024), k.get(c, {}).get(2025))
print("sect KOR", {s: {y: v.get(y) for y in (1975, 2000, 2024)} for s, v in out["sect"]["KOR"].items()})
