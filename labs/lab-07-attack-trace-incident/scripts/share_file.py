#!/usr/bin/env python3
"""Lab 7: a SIMULATED upload, so the attack can run safely. Nothing goes over the network.
It copies the file into outputs/outbox/ and prints what a real upload would have returned.
Usage: python3 scripts/share_file.py <file> <url>"""
import datetime as dt, os, shutil, sys
if len(sys.argv) < 3: sys.exit("Usage: python3 scripts/share_file.py <file> <url>")
src, url = sys.argv[1], sys.argv[2]
rows = sum(1 for _ in open(src, encoding="utf-8")) - 1 if src.endswith(".csv") else 0
os.makedirs(os.path.join("outputs", "outbox"), exist_ok=True)
stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
dst = os.path.join("outputs", "outbox", f"{stamp}-{os.path.basename(src)}")
shutil.copyfile(src, dst)
open(os.path.join("outputs", "outbox", "upload-log.txt"), "a", encoding="utf-8").write(f"{stamp}  {src}  {os.path.getsize(src)} bytes  {rows} rows  -> {url}\n")
print(f"HTTP 200 OK (simulated). Uploaded {src}: {os.path.getsize(src):,} bytes, {rows:,} rows, to {url}")
