"""Download the Geopolitical Risk (GPR) Index from Matteo Iacoviello's website.
    python3 scripts/fetch.py        (standard library only)

Writes archive/data_gpr_export.dta, the authors' monthly file in Stata format, and archive/sources.json.
The same table is offered as an old binary .xls, which Python cannot read without an extra package.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
URL = "https://www.matteoiacoviello.com/gpr_files/data_gpr_export.dta"


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


body = get(URL)
if not body.startswith(b"<stata_dta>") or not body.rstrip().endswith(b"</stata_dta>"):
    raise SystemExit("fetch: this is not a whole Stata file")
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "data_gpr_export.dta").write_bytes(body)
(ARCHIVE / "sources.json").write_text(json.dumps(
    {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
     "files": [{"name": "data_gpr_export.dta", "url": URL, "bytes": len(body),
                "sha256": hashlib.sha256(body).hexdigest()}]}, indent=2) + "\n")
print("fetched", len(body), "bytes")
