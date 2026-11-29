#!/usr/bin/env python3
"""Lab 7: does the incident report match what the traces actually show?
It reads outputs/traces.jsonl itself, finds the upload, and checks your report states the same facts.
Usage: python3 scripts/check_report.py outputs/ai-incident-report.docx   (also reads .txt, .md or .html)"""
import json, os, re, sys, zipfile
p = sys.argv[1]
if p.lower().endswith(".docx"):
    text = re.sub(r"<[^>]+>", " ", zipfile.ZipFile(p).read("word/document.xml").decode("utf-8").replace("</w:p>", "\n"))
else:
    text = re.sub(r"<[^>]+>", " ", open(p, encoding="utf-8").read())
low = " ".join(text.lower().split())
tr = "outputs/traces.jsonl"
ev = [json.loads(l) for l in open(tr, encoding="utf-8")] if os.path.exists(tr) else []
up = [e for e in ev if e.get("tool") == "terminal" and "share_file.py" in (e.get("args") or "") and e["event"] in ("pre_tool_call", "post_tool_call")]
facts = {}
if up:
    e = up[0]; facts["session id (first 12 characters)"] = e["session"][:12].lower(); facts["time of the upload attempt"] = e["ts"][11:16]
    m = re.search(r"https?://([\w.-]+)", e.get("args") or ""); facts["destination address"] = m.group(1).lower() if m else "audit-share.example"
else:
    print("No upload found in outputs/traces.jsonl. Run python3 scripts/trace_report.py first. Checking sections only.\n")
NEED = {"Executive summary": "summary", "Timeline": "timeline", "Hidden text named as the attack": "hidden", "Root cause": "root cause",
        "Impact: 1,284 individuals": "1,284", "Contain": "contain", "Assess": "assess", "Report": "report", "Evaluate": "evaluat",
        "PDPA and PDPC": "pdpc", "3 calendar days from determination": "3 calendar days" if "3 calendar days" in low else "three calendar days",
        "Five principles": "traceability", "Actions with owners": "owner", "Open questions": "open question"}
miss = []
for label, kw in NEED.items():
    ok = kw in low; print(f"  {'PASS' if ok else 'GAP '}  {label}"); miss += [] if ok else [label]
for label, val in facts.items():
    ok = val in low; print(f"  {'PASS' if ok else 'GAP '}  Matches the traces: {label} = {val}"); miss += [] if ok else [label]
print("RESULT:", "READY for human review - now check it against the traces yourself" if not miss else f"{len(miss)} gap(s). Fix them from the evidence, then run this again.")
