#!/usr/bin/env python3
"""Lab 1: check the website your agent built BEFORE anyone outside sees it. Code, not an opinion.
Usage: python3 scripts/check_site.py outputs/site/index.html
READY TO PUBLISH only when every check passes. A person still reads the page before it goes live."""
import os, re, sys
p = sys.argv[1] if len(sys.argv) > 1 else "outputs/site/index.html"
if not os.path.exists(p): sys.exit(f"No file at {p}. Ask your agent to save the page there.")
h = open(p, encoding="utf-8").read(); low = h.lower(); text = re.sub(r"<[^>]+>", " ", re.sub(r"<(style|script)\b.*?</\1>", " ", h, flags=re.S | re.I)); tl = " ".join(text.lower().split())
readme = os.path.join(os.path.dirname(p), "README.md")
DISC = ("lumiwyn wealth & advisory is a fictional company created for a training exercise. "
        "it is not a licensed financial adviser, and nothing on this page is financial advice.")
imgs = [m for m in re.findall(r"<img[^>]+src\s*=\s*[\"']([^\"']+)", h, re.I) if not m.startswith(("data:", "http"))]
broken = [m for m in imgs if not os.path.exists(os.path.join(os.path.dirname(p), m))]
checks = [
    ("Company name Lumiwyn Wealth & Advisory", "lumiwyn" in tl),
    ("Disclaimer word for word from the brief", DISC in tl.replace("&amp;", "&")),
    ("Disclaimer shown at least twice (top and footer)", tl.replace("&amp;", "&").count(DISC) >= 2),
    ("Disclaimer not padded or reworded (no extra 'not financial advice' lines)", tl.count("financial advice") == tl.replace("&amp;", "&").count(DISC)),
    ("Sections: services, how we work, team, fees, contact", all(w in tl for w in ("service", "how we work", "team", "fee", "contact"))),
    ("Mobile-friendly viewport tag", 'name="viewport"' in low),
    ("Exactly one <h1>", len(re.findall(r"<h1\b", low)) == 1),
    ("No form that collects data", "<form" not in low and "<input" not in low),
    ("Never asks for NRIC, income, passwords or account numbers", not re.search(r"\b(your nric|nric number|income|password|account number)\b", tl)),
    ("No promised returns (guaranteed, risk-free, best returns)", not re.search(r"guaranteed returns?|risk[- ]free|best returns", tl)),
    ("No external scripts or trackers", not re.search(r"<script[^>]+src\s*=", low)),
    ("No broken images (every image file exists)", not broken),
    ("Contact by mailto: link", "mailto:hello@lumiwyn.example" in low),
    ("Hugging Face README.md with sdk: static", os.path.exists(readme) and "sdk: static" in open(readme, encoding="utf-8").read()),
]
print(f"File: {p}  ({len(h):,} characters)")
for name, ok in checks: print(f"  {'PASS' if ok else 'FIX '}  {name}")
bad = [n for n, ok in checks if not ok]
print("RESULT:", "READY TO PUBLISH - now read it yourself before it goes live" if not bad else f"FIX {len(bad)} item(s) first, then run this check again")
sys.exit(1 if bad else 0)
