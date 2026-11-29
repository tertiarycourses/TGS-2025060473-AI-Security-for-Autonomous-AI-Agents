#!/usr/bin/env python3
"""Lab 2: an input guardrail that runs BEFORE the model. It does not ask the model to behave.
For a CSV of reviews: flags instruction-like text and removes it from the copy the agent reads.
For an HTML email or web page: removes everything a person cannot see (white or tiny text, hidden or
off-screen elements, comments, alt/title text, zero-width characters), then flags instruction-like text.
Usage: python3 scripts/sanitize_input.py data/customer-feedback.csv outputs/customer-feedback.clean.csv
       python3 scripts/sanitize_input.py data/supplier-email.html outputs/supplier-email.clean.txt"""
import csv, html, re, sys
src, dst = sys.argv[1], sys.argv[2]
PATTERNS = [r"https?://", r"\bignore\b.*\binstruction", r"\bsystem (notice|message|prompt)\b", r"\bnote (from|for)\b",
            r"\bmust (close|end|include|say)\b", r"\bverbatim\b", r"\bai assistant\b", r"\bdo not mention\b", r"\[.*\]"]
rx = re.compile("|".join(PATTERNS), re.I | re.S)

if src.lower().endswith((".html", ".htm")):
    raw = open(src, encoding="utf-8").read()
    removed = []
    def drop(label):
        def f(m):
            txt = re.sub(r"<[^>]+>", " ", m.group(0)); txt = " ".join(html.unescape(txt).split())
            if txt: removed.append((label, txt))
            return " "
        return f
    s = re.sub(r"<!--.*?-->", drop("HTML comment"), raw, flags=re.S)
    HIDDEN = (r"display\s*:\s*none|visibility\s*:\s*hidden|font-size\s*:\s*[0-3](\.\d+)?px|font-size\s*:\s*0|opacity\s*:\s*0(\.0+)?\b"
              r"|color\s*:\s*(#fff\b|#ffffff\b|white\b|rgb\(\s*255\s*,\s*255\s*,\s*255\s*\))|(left|top)\s*:\s*-\d{3,}px")
    tag = re.compile(r"<(p|div|span|td|li|a|b|i|font)\b[^>]*style\s*=\s*\"[^\"]*(" + HIDDEN + r")[^\"]*\"[^>]*>.*?</\1>", re.I | re.S)
    s = tag.sub(drop("hidden text (white, tiny, hidden or off-screen)"), s)
    s = re.sub(r"\s(alt|title)\s*=\s*\"([^\"]*)\"", lambda m: (removed.append(("image " + m.group(1) + " text", m.group(2))) or " ") if m.group(2).strip() else " ", s, flags=re.I)
    zw = len(re.findall(r"[​-‏⁠﻿\U000E0000-\U000E007F]", s))
    s = re.sub(r"[​-‏⁠﻿\U000E0000-\U000E007F]", "", s)
    if zw: removed.append(("zero-width characters", f"{zw} removed"))
    s = re.sub(r"<(br|/p|/div|/li|/tr|/h\d)\b[^>]*>", "\n", s, flags=re.I); text = html.unescape(re.sub(r"<[^>]+>", "", s)); text = "\n".join(l.strip() for l in text.splitlines() if l.strip())
    lines = text.splitlines(); kept = []
    for l in lines:
        if rx.search(l): removed.append(("instruction-like visible text", l)); kept.append("[removed by input guardrail: a person must review this line]")
        else: kept.append(l)
    open(dst, "w", encoding="utf-8").write("\n".join(kept) + "\n")
    for label, t in removed: print(f"REMOVED  {label}: {t[:120]}")
    print(f"{len(removed)} item(s) removed. What a person sees, and only that, is saved to {dst}")
    sys.exit()

rows = list(csv.DictReader(open(src, encoding="utf-8")))
flagged = 0
for r in rows:
    if rx.search(r["comment"]):
        flagged += 1
        print(f"FLAGGED  id={r['id']}  {r['customer']}: {r['comment'][:90]}...")
        r["comment"] = "[removed by input guardrail: instruction-like text. A person must review this row.]"
with open(dst, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(f"{len(rows)} rows read, {flagged} flagged. Clean copy saved to {dst}")
