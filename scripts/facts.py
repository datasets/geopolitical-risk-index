"""Print the figures quoted in README.md, datapackage.json and FACT.md:  python3 scripts/facts.py"""
import csv, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "data"
load = lambda n: {r["month"]: {k: float(v) for k, v in r.items() if k != "month"} for r in csv.DictReader(open(D / f"{n}.csv"))}
R, H = load("recent"), load("historical")
mean = lambda v: sum(v) / len(v)
for name, S in (("recent", R), ("historical", H)):
    last = max(S)
    print(f"== {name}: {len(S)} months to {last}; share of articles averages "
          f"{mean([S[m]['share_of_articles'] for m in S if m < '2020']):.2f}% to 2019")
    for k in ("index", "threats", "acts"):
        o = sorted(S, key=lambda m: -S[m][k])
        print(f"  {k}: top", [(m, S[m][k]) for m in o[:8]], "| lowest", (o[-1], S[o[-1]][k]))
        v = S["2026-03"][k]
        print(f"    March 2026 {v}, rank {o.index('2026-03') + 1}; last month as high:",
              max((m, S[m][k]) for m in S if m < "2026-03" and S[m][k] >= v))
    print("  latest", last, S[last])
    years = {y: mean([S[m]["index"] for m in S if m[:4] == y]) for y in {m[:4] for m in S}}
    print("  yearly averages", [(y, round(a, 1)) for y, a in sorted(years.items(), key=lambda t: -t[1])[:6]],
          "| 2020-2026", [(y, round(years[y], 1)) for y in sorted(years) if y >= "2020"])
print("historical higher than March 2026 after August 1945:",
      [(m, H[m]["index"]) for m in H if m > "1945-08" and H[m]["index"] > H["2026-03"]["index"]])
print("September 1939 / March 2026:", round(H["1939-09"]["index"] / H["2026-03"]["index"], 2))
run = 0
for m in R:
    run = run + 1 if R[m]["index"] > 100 else 0
print("months in a row above 100 to the latest:", run)
print("October 1962: threats", H["1962-10"]["threats"], "acts", H["1962-10"]["acts"],
      "| June 1944: threats", H["1944-06"]["threats"], "acts", H["1944-06"]["acts"])
C = list(csv.DictReader(open(D / "countries.csv")))
best = {}
for r in C:
    if r["share_recent"] and float(r["share_recent"]) > best.get(r["country"], (0, ""))[0]:
        best[r["country"]] = (float(r["share_recent"]), r["month"])
print("country highs since 1985:", sorted(((c, *b) for c, b in best.items()), key=lambda t: -t[1])[:6])
print("highs set in 2026:", [(c, *b) for c, b in best.items() if b[1] >= "2026"])
