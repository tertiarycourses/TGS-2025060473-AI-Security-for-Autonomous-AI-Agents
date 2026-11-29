#!/usr/bin/env python3
"""Lab 6: does your AI Governance Report follow the IMDA blueprint, and could someone audit it?
Usage: python3 scripts/check_governance.py outputs/ai-governance-report.docx   (also reads .txt, .md or .html)"""
import re, sys, zipfile
p = sys.argv[1]
if p.lower().endswith(".docx"):
    text = re.sub(r"<[^>]+>", " ", zipfile.ZipFile(p).read("word/document.xml").decode("utf-8").replace("</w:p>", "\n"))
else:
    text = re.sub(r"<[^>]+>", " ", open(p, encoding="utf-8").read())
low = " ".join(text.lower().split()).replace("’", "'")
NEED = {
 "IMDA framework named, version 1.5": r"imda" and r"1\.5",
 "2.1 Assess and bound the risks upfront": r"assess and bound the risks upfront",
 "2.2 Make humans meaningfully accountable": r"make humans meaningfully accountable",
 "2.3 Implement technical controls and processes": r"implement technical controls and processes",
 "2.4 Enable end-user responsibility": r"enable end-user responsibility",
 "Suitable use cases / risk tier per agent": r"use case",
 "Limits and permissions (read, write, send, delete, pay)": r"\bsend\b.*\bdelete\b|\bdelete\b.*\bsend\b",
 "Every agent in the register (Kaki, Mia, Roster Bot, Site Builder)": r"(?=.*\bkaki\b)(?=.*\bmia\b)(?=.*roster bot)(?=.*site builder)",
 "Named human owners (founder-CEO, Nadia Rahman, Ben)": r"(?=.*nadia rahman)(?=.*founder)",
 "Human oversight: what waits for a person": r"approv|human gate|escalat",
 "Testing before deployment, with scores": r"\b\d+ of \d+\b|tested",
 "Monitoring and traces, with who reviews them": r"trace",
 "Bias test result and the fix": r"bias",
 "Five principles of AI security": r"(?=.*data control)(?=.*permission control)(?=.*human in the loop)(?=.*traceability)(?=.*right-sized)",
 "Personal data and the PDPA": r"pdpa",
 "Incident response": r"incident",
 "Review date and sign-off": r"sign-off|signed|sign off",
}
miss = []
for label, rx in NEED.items():
    ok = bool(re.search(rx, low)) if label != "IMDA framework named, version 1.5" else ("imda" in low and "1.5" in low)
    print(f"  {'PASS' if ok else 'GAP '}  {label}"); miss += [] if ok else [label]
tbc = low.count("to confirm")
print(f"Items marked TO CONFIRM: {tbc}  (an honest gap beats an invented answer)")
print("RESULT:", "READY for human review - now read it as the person who has to sign it" if not miss else f"{len(miss)} gap(s). Ask the agent to fill them from the files, then run this again.")
