# -*- coding: utf-8 -*-
'''雅诗兰黛MAC 专柜人员名录同步。'''
import csv
import sys

BRAND = "雅诗兰黛MAC"
JOB_NAME = "mac-counter-roster-sync"
HR_BASE = "https://hr-mdm.elc-inner.corp/api/counter/v2"

FIELDS = [
    "staff_no", "name", "mobile", "id_no", "counter", "city",
    "title", "status", "brand",
]


def fetch_month(month):
    return []


def group_by_counter(rows):
    out = {}
    for r in rows:
        out.setdefault(r["counter"], []).append(r)
    return out


def sync(month, out):
    rows = fetch_month(month)
    for r in rows:
        r["brand"] = BRAND
    with open(out, "w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=FIELDS)
        wr.writeheader()
        for r in rows:
            wr.writerow({k: r.get(k, "") for k in FIELDS})
    groups = group_by_counter(rows)
    print("%s brand=%s month=%s counters=%d staff=%d" % (
        JOB_NAME, BRAND, month, len(groups), len(rows)))
    return 0


def main(argv):
    month = argv[argv.index("--month") + 1] if "--month" in argv else "2026-12"
    out = argv[argv.index("--out") + 1] if "--out" in argv else "data/mac_counter_staff.csv"
    return sync(month, out)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
