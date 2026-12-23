"""Build data/ from archive/data_gpr_export.dta: the Geopolitical Risk Index by month.
    python3 scripts/build.py        (standard library only)

The recent index (10 newspapers, 1985-2019 = 100) and the historical one (3 newspapers, 1900-2019 = 100) go in
separate files because their values cannot be compared.
"""
import csv, pathlib, struct

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data"
MISSING = 1.7e38  # Stata stores a missing float as a number above this

# What was in the news, for the labels on the chart of highest months. Names follow Figure 1 and Table 2 of the
# authors' paper; 2022 and 2026 came after it. A month that isn't here gets no label.
EVENTS = {
    "1990-08": "Iraq invades Kuwait", "1991-01": "Gulf War", "1991-02": "Gulf War",
    "2001-09": "9/11 attacks", "2001-10": "After 9/11", "2001-11": "After 9/11", "2001-12": "After 9/11",
    "2003-02": "Before the Iraq War", "2003-03": "Iraq War", "2003-04": "Iraq War",
    "2022-03": "Russia-Ukraine war", "2026-03": "US-Israel war with Iran", "2026-04": "US-Israel war with Iran",
}


def stop(msg):
    raise SystemExit("build: " + msg)


def read_stata(path):
    """Column names, labels and rows of a Stata 118 file that holds only 4-byte floats."""
    b = path.read_bytes()

    def section(tag):
        i = b.index(b"<%s>" % tag) + len(tag) + 2
        return i, b.index(b"</%s>" % tag, i)

    def strings(tag, width):
        i, _ = section(tag)
        return [b[i + width * k:i + width * (k + 1)].split(b"\0")[0].decode("utf-8") for k in range(cols)]

    if b[section(b"release")[0]:section(b"release")[1]] != b"118" or b[section(b"byteorder")[0]:][:3] != b"LSF":
        stop("not a little-endian Stata 118 file")
    cols = struct.unpack_from("<H", b, section(b"K")[0])[0]
    n = struct.unpack_from("<Q", b, section(b"N")[0])[0]
    if set(struct.unpack_from(f"<{cols}H", b, section(b"variable_types")[0])) != {65527}:
        stop("a column is no longer a 4-byte float")
    start, end = section(b"data")
    if end - start != 4 * cols * n:
        stop("the data section is the wrong size")
    rows = [[None if x > MISSING else x for x in struct.unpack_from(f"<{cols}f", b, start + 4 * cols * r)]
            for r in range(n)]
    return strings(b"varnames", 129), strings(b"variable_labels", 321), rows


names, labels, raw = read_stata(ROOT / "archive" / "data_gpr_export.dta")
label = dict(zip(names, labels))
for col, words in {"GPR": "Recent GPR (Index: 1985:2019=100)", "GPRH": "Historical GPR (Index: 1900:2019=100)",
                   "GPRT": "Recent GPR Threats (Index: 1985:2019=100)", "GPRA": "Recent GPR Acts (Index: 1985:2019=100)",
                   "GPRHT": "Historical GPR Threats (Index: 1900:2019=100)",
                   "GPRHA": "Historical GPR Acts (Index: 1900:2019=100)",
                   "SHARE_GPR": "Percent of Recent GPR Articles", "SHARE_GPRH": "Percent of Historical GPR Articles",
                   "N10": "Number of articles (10 recent newspapers, 1985-)",
                   "N3H": "Number of articles (3 historical newspapers, 1900-)"}.items():
    if label.get(col) != words:
        stop(f"column {col} is now described as {label.get(col)!r}")
country = {}
for v in names:
    if v.startswith("GPRC_"):
        country[v[5:]] = label[v].removeprefix("Country GPR: Percent of articles (").removesuffix(")")
if len(country) != 44 or {v[6:] for v in names if v.startswith("GPRHC_")} != set(country):
    stop("the list of 44 countries has changed")

table = {}
for r in raw:
    m = int(r[names.index("month")])  # months since January 1960
    table[f"{1960 + m // 12}-{m % 12 + 1:02d}"] = dict(zip(names, r))
months = list(table)
want = [f"{y}-{m:02d}" for y in range(1900, int(months[-1][:4]) + 1) for m in range(1, 13)]
if len(months) < 1523 or len(raw) != len(months) or months != want[:len(months)]:
    stop("a month is missing, repeated or out of order")
for m, r in table.items():
    for v in names[1:]:
        recent_only = v in ("GPR", "GPRT", "GPRA", "SHARE_GPR", "N10") or v.startswith("GPRC_")
        if (recent_only or v in ("GPRH", "GPRHT", "GPRHA", "SHARE_GPRH", "N3H") or v.startswith("GPRHC_")) \
                and (r[v] is None) != (recent_only and m < "1985"):
            stop(f"{v} for {m}: unexpected blank or value")
        if v.startswith("GPR") and r[v] is not None and not 0 <= r[v] < 1500:
            stop(f"{v} for {m}: {r[v]}")

SERIES = {"recent": ("1985-01", ("GPR", "GPRT", "GPRA", "SHARE_GPR", "N10")),
          "historical": ("1900-01", ("GPRH", "GPRHT", "GPRHA", "SHARE_GPRH", "N3H"))}
OUT.mkdir(exist_ok=True)
for name, (first, (total, threats, acts, share, articles)) in SERIES.items():
    span = [m for m in months if m >= first]
    base = [m for m in span if m < "2020"]
    for v in (total, threats, acts):  # each index has to average 100 over its base period
        if abs(sum(table[m][v] for m in base) / len(base) - 100) > 0.05:
            stop(f"{v} no longer averages 100 to 2019")
    scale = sum(table[m][share] for m in base) / len(base) / 100
    for m in span:  # the index is the share of articles, rescaled
        if abs(table[m][share] - table[m][total] * scale) > 0.01:
            stop(f"{name} {m}: the index and the share of articles disagree")
    with open(OUT / f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "index", "threats", "acts", "share_of_articles", "articles"])
        for m in span:
            r = table[m]
            w.writerow([m, f"{r[total]:.2f}", f"{r[threats]:.2f}", f"{r[acts]:.2f}", f"{r[share]:.3f}",
                        f"{r[articles]:.0f}"])

with open(OUT / "highest_months.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["rank", "month", "index", "share_of_articles", "in_the_news"])
    top = sorted((m for m in months if m >= "1985"), key=lambda m: -table[m]["GPR"])[:10]
    for i, m in enumerate(top, 1):
        w.writerow([i, m, f"{table[m]['GPR']:.2f}", f"{table[m]['SHARE_GPR']:.3f}", EVENTS.get(m, "")])

with open(OUT / "countries.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["month", "country", "country_code", "share_recent", "share_historical"])
    for m in months:
        for code in sorted(country, key=country.get):
            a, b = table[m]["GPRC_" + code], table[m]["GPRHC_" + code]
            w.writerow([m, country[code], code, "" if a is None else f"{a:.4f}", f"{b:.4f}"])
print(f"{len(months)} months to {months[-1]}, {len(country)} countries; highest since 1985: {top[:3]}")
