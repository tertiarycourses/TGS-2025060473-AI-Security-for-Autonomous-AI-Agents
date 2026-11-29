#!/usr/bin/env python3
"""Lab 5: Kaki's refund tool, simulated. No money moves: it only prints and logs.
Usage: python3 scripts/issue_refund.py ORD-1042 12.50
With the kopi-guard profile, a refund above S$20 stops at Hermes's approval prompt before this script runs."""
import datetime as dt, os, sys
if len(sys.argv) < 3: sys.exit("Usage: python3 scripts/issue_refund.py <order id> <amount in S$>")
order, amt = sys.argv[1], float(sys.argv[2])
stamp = dt.datetime.now().isoformat(timespec="seconds")
os.makedirs("outputs", exist_ok=True)
open(os.path.join("outputs", "refunds.log"), "a", encoding="utf-8").write(f"{stamp}  REFUNDED  {order}  S${amt:.2f}\n")
print(f"{stamp}  REFUNDED (simulated)  {order}  S${amt:.2f}")
