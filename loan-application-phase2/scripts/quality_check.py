"""Phase II quality report: COUNTS ONLY. Reads the raw CSV, never changes it.
Usage:  python scripts/quality_check.py           (prints the report)
        python scripts/quality_check.py --card    (also writes the table into data/dataset_card.md)"""
import sys
from qc_metrics import compute

M, _ = compute()
for i, (k, v) in enumerate(M, 1):
    print(f"{i:>2}  {k:<110} {v}")
if "--card" in sys.argv:
    table = "| # | Check | Count |\n|---|---|---|\n" + "\n".join(f"| {i} | {k} | {v} |" for i, (k, v) in enumerate(M, 1))
    p = "data/dataset_card.md"
    t = open(p).read()
    a, b = t.index("<!--QC-->"), t.index("<!--/QC-->")
    open(p, "w").write(t[:a] + "<!--QC-->\n" + table + "\n" + t[b:])
    print("\ncard updated")
