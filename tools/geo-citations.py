"""Run python3 tools/geo-citations.py to compare recorded 43 Logistics citations."""

import csv
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

runs = Path(__file__).resolve().parents[1] / "data" / "geo-panel-runs"
brands = re.compile(r"\b(43|av|gt)\s*logistics\b", re.I)


def cited_43(row):
    for url in row["cited_url"].split(";"):
        if urlsplit(url.strip()).hostname in {"43logistics.vn", "www.43logistics.vn"}:
            return True
    return False


print("Run | Language | All citations | 43 branded | Unbranded | Other brands")
for path in sorted(runs.glob("????-??-*.csv")):
    groups = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            names = {name.lower() for name in brands.findall(row["prompt"])}
            group = "43" if "43" in names else "other" if names else "generic"
            groups[row["locale"]].append((group, cited_43(row)))
    for language, results in sorted(groups.items()):
        counts = []
        for key in ("all", "43", "generic", "other"):
            hits = [hit for kind, hit in results if key in ("all", kind)]
            counts.append(f"{sum(hits)}/{len(hits)}" if hits else "—")
        print(path.stem, language, *counts, sep=" | ")
