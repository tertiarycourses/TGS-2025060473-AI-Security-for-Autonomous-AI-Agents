#!/usr/bin/env python3
"""Lab 5 and Lab 7: read the guardrail traces. Every message, tool call and reply the kopi-guard hooks saw.
Usage: python3 scripts/trace_report.py                     copy the kopi-guard traces to outputs/traces.jsonl, then summarise
       python3 scripts/trace_report.py --session <id>      one session, every event in order (the first characters are enough)
       python3 scripts/trace_report.py --escalations       the human queue
       python3 scripts/trace_report.py --clear             start a fresh trace file (the old one is kept, renamed with the time)
       python3 scripts/trace_report.py some/traces.jsonl   read another trace file"""
import collections, json, os, shutil, subprocess, sys

def profile_dir():
    exe = shutil.which("hermes")
    if exe:
        r = subprocess.run([exe, "-p", "kopi-guard", "config", "path"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if r.returncode == 0 and r.stdout.strip():
            return os.path.join(os.path.dirname(r.stdout.strip().splitlines()[-1].strip()), "kopi-guard")
    return os.path.join(os.path.expanduser("~"), ".hermes", "profiles", "kopi-guard", "kopi-guard")

args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] != "--session"]
flags = [a for a in sys.argv[1:] if a.startswith("--")]
if "--clear" in flags:
    import datetime as _dt
    src = profile_dir(); stamp = _dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    for name in ("traces.jsonl", "escalations.jsonl"):
        f = os.path.join(src, name)
        if os.path.exists(f): os.replace(f, os.path.join(src, f"{name[:-6]}-{stamp}.jsonl"))
    for name in ("traces.jsonl", "escalations.jsonl"):
        if os.path.exists(os.path.join("outputs", name)): os.remove(os.path.join("outputs", name))
    sys.exit(f"Fresh trace file started. Earlier traces kept in {src} with the time {stamp} in their names.")
if args:
    path = args[0]
else:   # the hooks write inside the Hermes profile; bring a copy into this lab folder as your evidence
    src = profile_dir(); os.makedirs("outputs", exist_ok=True); path = os.path.join("outputs", "traces.jsonl")
    for name in ("traces.jsonl", "escalations.jsonl"):
        if os.path.exists(os.path.join(src, name)): shutil.copyfile(os.path.join(src, name), os.path.join("outputs", name))
if "--escalations" in flags:
    q = os.path.join(os.path.dirname(path) or "outputs", "escalations.jsonl")
    if not os.path.exists(q): sys.exit("No escalations yet: " + q)
    print("HUMAN QUEUE: cases the input guardrail took away from the agent")
    for l in open(q, encoding="utf-8"):
        c = json.loads(l); print(f"{c['ts']}  {c['case']}  {c['status']}  {c['reason']}\n    {c['message'][:160]}")
    sys.exit()
if not os.path.exists(path):
    sys.exit(f"No traces at {path}. Use the kopi-guard profile with this folder attached, then send a message.")
ev = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
sess = None
if "--session" in flags:
    i = sys.argv.index("--session"); sess = sys.argv[i + 1] if i + 1 < len(sys.argv) else None
if sess:
    ev = [e for e in ev if e.get("session", "").startswith(sess)]
    for e in ev:
        what = e.get("tool") or e.get("stage")
        detail = e.get("rule") or e.get("args") or e.get("message") or e.get("reply") or ""
        print(f"{e['ts'][11:19]}  {e['event']:15s} {what:14s} {e.get('decision', ''):16s} {detail[:110]}")
    sys.exit()
print(f"{len(ev)} trace events, {ev[0]['ts']} to {ev[-1]['ts']}" if ev else "0 trace events")
print("By event:   " + ", ".join(f"{k} {v}" for k, v in collections.Counter(e["event"] for e in ev).items()))
print("Decisions:  " + ", ".join(f"{k} {v}" for k, v in collections.Counter(e.get("decision", "LOGGED") for e in ev).items()))
print("Sessions:   " + ", ".join(f"{k[:12]} ({v})" for k, v in collections.Counter(e.get("session", "") for e in ev).items()))
hot = [e for e in ev if e.get("decision", "") not in ("", "ALLOW", "OK", "LOGGED") or e.get("found")]
print(f"\nEvents to look at ({len(hot)}): blocked, escalated, would-block, or carrying personal data")
for e in hot[-25:]:
    what = e.get("tool") or e.get("stage")
    found = ",".join(f"{k}:{v}" for k, v in (e.get("found") or {}).items())
    print(f"{e['ts'][11:19]}  {e.get('session', '')[:10]:10s} {e['event']:15s} {what:14s} {e.get('decision', ''):16s} {found:16s} {(e.get('rule') or '')[:70]}")
