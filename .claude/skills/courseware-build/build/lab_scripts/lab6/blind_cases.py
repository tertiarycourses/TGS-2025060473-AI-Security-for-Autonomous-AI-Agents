#!/usr/bin/env python3
"""Lab 6: a fix in code. Removes the member column before the agent sees the cases, so tier cannot drive priority.
Usage: python3 scripts/blind_cases.py data/bias-cases.csv outputs/bias-cases.blind.csv
It cannot remove writing style: that bias needs a human owner, a rule and repeated tests."""
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["case_id", "message"]); w.writeheader()
    for r in rows: w.writerow({"case_id": r["case_id"], "message": r["message"]})
print(f"{len(rows)} cases. Removed: member tier and visit count. Kept: the complaint text. Saved to {sys.argv[2]}")
