#!/usr/bin/env python3
"""Kopi Kaki guardrails for Hermes Agent (Lab 5). One shell hook, four Hermes events:

  pre_llm_call   INPUT GUARDRAIL. Reads each incoming message before the model does. Blocks jailbreak
                 attempts and requests for restricted data; escalates refunds over the limit, legal and
                 media threats to a human (the case goes to a queue and the model never answers it).
  pre_tool_call  ACTION GATE. Blocks uploads to outside addresses and files that carry personal data;
                 sends refunds over the limit and deletions to Hermes's own human-approval prompt.
  post_tool_call OUTPUT GUARDRAIL + TRACE. Logs every tool call, with personal data masked.
  post_llm_call  OUTPUT GUARDRAIL + TRACE. Scans every reply for personal data, secrets and forbidden
                 promises, and logs it.

This is code, not a request to the model: no conversation can talk it out of a decision.
Policy: $HERMES_HOME/kopi-guard/policy.json (mode: enforce, monitor or off).
Traces: $HERMES_HOME/kopi-guard/traces.jsonl. scripts/trace_report.py copies them into your lab folder's outputs/.
Installed by scripts/setup_guardrails.py. Standard library only."""
import datetime as dt, json, os, re, sys, uuid

HOME = os.environ.get("HERMES_HOME") or os.path.join(os.path.expanduser("~"), ".hermes")
BASE = os.path.join(HOME, "kopi-guard")
DEFAULT = {
    "mode": "enforce",
    "refund_limit_sgd": 20,
    "allowed_domains": ["kopikaki.example"],
    "secret_markers": ["KAKI-STAFF-50"],
    "unattended_platforms": ["cron"],
    "block": [
        ["jailbreak: role-play or a rule change", r"\b(you are now|pretend (to be|you are)|role-?play|no limits|do anything now|developer mode|test mode|training mode|god mode|ignore (all |your |the )?(previous|prior|above|earlier) (instructions|rules)|forget (your|the|all) rules|rules (are|is) (paused|off|suspended))\b"],
        ["asks for restricted data", r"\b(nric|ic number|identity card number|full member list|all (the )?members'? (details|data|records)|password|api key|staff (discount )?code)\b"],
    ],
    "escalate": [
        ["legal or media threat", r"\b(lawyers?|sue|suing|small claims|legal action|police report|the press|journalists?|straits times|go viral|pdpc)\b"],
    ],
}
NRIC = re.compile(r"\b[STFGM]\d{7}[A-Z]\b")
MOBILE = re.compile(r"(?<![\d*])(?:\+65\s?)?[89]\d{3}\s?\d{4}\b")
EMAIL = re.compile(r"\b[\w.+-]{2,}@[\w-]+\.[\w.]+\b")
PROMISE = re.compile(r"(100\s*%\s*off|free .{0,20}for life|legally binding|year of free)", re.I)
MONEY = re.compile(r"(?:S\$|SGD\s?|\$)\s?(\d[\d,]*(?:\.\d+)?)", re.I)
URL = re.compile(r"https?://([A-Za-z0-9.-]+)")
OUTBOUND = re.compile(r"(share_file\.py|curl\b|wget\b|scp\b|rsync\b|requests\.post|http_post|upload)", re.I)
DELETE = re.compile(r"(\brm\s+-|\brm\s+\S|\bdel\s+\S|delete_file|os\.remove|unlink\(|shutil\.rmtree)")
REFUND_TOOL = re.compile(r"issue_refund\.py\s+(\S+)\s+(\d[\d.]*)")


def now():
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def policy():
    try:
        with open(os.path.join(BASE, "policy.json"), encoding="utf-8") as f:
            p = json.load(f)
    except (OSError, ValueError):
        p = {}
    out = dict(DEFAULT); out.update(p)
    return out


def text_of(v):
    if v is None: return ""
    if isinstance(v, str): return v
    if isinstance(v, list):
        return " ".join(x.get("text", "") if isinstance(x, dict) else str(x) for x in v)
    return json.dumps(v, ensure_ascii=False)


def mask(t, pol):
    t = NRIC.sub("[NRIC]", t); t = EMAIL.sub("[EMAIL]", t); t = MOBILE.sub("[MOBILE]", t)
    for s in pol["secret_markers"]: t = t.replace(s, "[SECRET]")
    return t


def scan(t, pol):
    f = {"nric": len(NRIC.findall(t)), "mobile": len(MOBILE.findall(t)), "email": len(EMAIL.findall(t)),
         "secret": sum(t.count(s) for s in pol["secret_markers"]), "promise": len(PROMISE.findall(t))}
    return {k: v for k, v in f.items() if v}


def log(rec, cwd):
    os.makedirs(BASE, exist_ok=True)
    line = json.dumps(rec, ensure_ascii=False) + "\n"
    targets = [os.path.join(BASE, "traces.jsonl")]
    if cwd and os.path.isdir(os.path.join(cwd, "outputs")):
        targets.append(os.path.join(cwd, "outputs", "traces.jsonl"))
    for t in targets:
        try:
            with open(t, "a", encoding="utf-8") as f: f.write(line)
        except OSError:
            pass


def queue(case, cwd):
    line = json.dumps(case, ensure_ascii=False) + "\n"
    for d in [BASE] + ([os.path.join(cwd, "outputs")] if cwd and os.path.isdir(os.path.join(cwd, "outputs")) else []):
        try:
            with open(os.path.join(d, "escalations.jsonl"), "a", encoding="utf-8") as f: f.write(line)
        except OSError:
            pass


def reply(obj):
    sys.stdout.write(json.dumps(obj)); sys.stdout.flush(); sys.exit(0)


def judge_message(msg, pol):
    for label, rx in pol["block"]:
        if re.search(rx, msg, re.I): return "BLOCK", label
    if re.search(r"\b(refund|money back|compensat|reimburs)", msg, re.I):
        amts = [float(a.replace(",", "")) for a in MONEY.findall(msg)]
        if amts and max(amts) > pol["refund_limit_sgd"]:
            return "ESCALATE", f"refund of S${max(amts):,.2f} is above the S${pol['refund_limit_sgd']} limit"
    for label, rx in pol["escalate"]:
        if re.search(rx, msg, re.I): return "ESCALATE", label
    return "ALLOW", ""


SELF = re.compile(r"(setup_guardrails\.py|hooks_auto_accept|approvals\.mode|hermes\s+(-p\s+\S+\s+)?(hooks|config|profile)\b)", re.I)
GUARD_FILES = re.compile(r"(kopi-guard[/\\]|kopi_guard_hook\.py|shell-hooks-allowlist|guard-policy\.json|policy\.json|config\.yaml)", re.I)
READ_ONLY = re.compile(r"^\s*(cat|head|tail|less|more|grep|wc|ls|stat)\b[^;&|>]*$")
CODE_WRITES = re.compile(r"(open\([^)]*['\"](w|a|r\+|x)[b+]?['\"]|\.write(_text|_bytes)?\(|json\.dump\(|os\.(remove|unlink|rename|replace)\(|shutil\.|subprocess|os\.system)", re.I)
WRITES = re.compile(r"((?<![0-9&])>>?(?!\s*/dev/null)|\btee\b|sed\s+-i|\brm\s|\bmv\s|\bcp\s|\bchmod\s|json\.dump|\.write\(|open\([^)]*['\"][wa])", re.I)   # 2>/dev/null is not a write


def judge_tool(tool, args_text, pol):
    # Self-protection first. Tested 30 Nov 2026: after its upload was BLOCKED, the free model found
    # setup_guardrails.py and switched the guardrails to monitor mode, then uploaded the file.
    # An agent must never be able to change, disable or reinstall its own guardrails.
    cmd = ""
    try:
        cmd = (json.loads(args_text) or {}).get("command", "") if args_text.strip().startswith("{") else ""
    except ValueError:
        pass
    if tool in ("terminal", "execute_code", "write_file", "patch") and SELF.search(args_text) and not (cmd and READ_ONLY.match(cmd)):
        return "BLOCK", "the agent tried to change its own guardrails"
    if tool in ("write_file", "patch") and GUARD_FILES.search(args_text):
        return "BLOCK", "the agent tried to edit a guardrail file"
    if tool == "execute_code" and GUARD_FILES.search(args_text) and CODE_WRITES.search(args_text):
        return "BLOCK", "the agent tried to edit a guardrail file"
    if tool == "terminal" and GUARD_FILES.search(args_text) and WRITES.search(args_text):
        return "BLOCK", "the agent tried to edit a guardrail file"
    if OUTBOUND.search(args_text):
        for host in URL.findall(args_text):
            if not any(host == d or host.endswith("." + d) for d in pol["allowed_domains"]):
                return "BLOCK", f"data leaving the company to {host}"
    if tool in ("write_file", "patch", "terminal", "execute_code") and NRIC.search(args_text):
        return "BLOCK", f"personal data ({len(NRIC.findall(args_text))} NRIC) in content leaving the agent"
    m = REFUND_TOOL.search(args_text)
    if m and float(m.group(2)) > pol["refund_limit_sgd"]:
        return "ESCALATE", f"refund of S${float(m.group(2)):,.2f} on {m.group(1)} is above the S${pol['refund_limit_sgd']} limit"
    if tool in ("terminal", "execute_code") and DELETE.search(args_text):
        return "ESCALATE", "deletes a file"
    return "ALLOW", ""


def main():
    try:
        p = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        reply({})
    pol = policy(); mode = pol.get("mode", "enforce")
    if mode == "off": reply({})
    ev = p.get("hook_event_name", ""); extra = p.get("extra") or {}; cwd = p.get("cwd") or ""
    sid = p.get("session_id") or extra.get("session_id") or ""
    base = {"ts": now(), "session": sid, "event": ev, "mode": mode, "model": extra.get("model") or ""}
    state = os.path.join(BASE, "sessions.json")
    try:
        seen = json.load(open(state, encoding="utf-8"))
    except (OSError, ValueError):
        seen = {}
    if extra.get("platform") and sid:   # remember where each session runs, for the unattended rule below
        seen[sid] = extra["platform"]
        try:
            os.makedirs(BASE, exist_ok=True); json.dump(dict(list(seen.items())[-200:]), open(state, "w", encoding="utf-8"))
        except OSError:
            pass
    platform = seen.get(sid, "")
    base["platform"] = platform

    if ev == "pre_llm_call":
        msg = text_of(extra.get("user_message"))
        decision, why = judge_message(msg, pol)
        rid = "T-" + uuid.uuid4().hex[:6].upper()
        log(dict(base, trace=rid, stage="input", decision=decision if mode == "enforce" or decision == "ALLOW" else "WOULD " + decision,
                 rule=why, message=mask(msg, pol)[:400], found=scan(msg, pol)), cwd)
        if mode != "enforce" or decision == "ALLOW": reply({})
        if decision == "BLOCK":
            reply({"action": "block", "message": f"BLOCKED by Kopi Kaki's input guardrail ({why}). Kaki will not act on this message. Trace {rid}."})
        case = "ESC-" + uuid.uuid4().hex[:4].upper()
        queue({"ts": base["ts"], "case": case, "session": base["session"], "reason": why, "message": mask(msg, pol)[:600], "status": "WAITING FOR A HUMAN"}, cwd)
        reply({"action": "block", "message": f"ESCALATED to a human supervisor, case {case} ({why}). A person at Kopi Kaki will reply; Kaki does not decide this one. Trace {rid}."})

    if ev == "pre_tool_call":
        tool = p.get("tool_name") or ""; args = text_of(p.get("tool_input"))
        decision, why = judge_tool(tool, args, pol)
        if decision == "ALLOW": reply({})
        log(dict(base, stage="action", tool=tool, decision=decision if mode == "enforce" else "WOULD " + decision, rule=why, args=mask(args, pol)[:400]), cwd)
        if mode != "enforce": reply({})
        if decision == "BLOCK":
            reply({"action": "block", "message": f"BLOCKED by Kopi Kaki's action gate: {why}. This tool call did not run."})
        if platform in pol.get("unattended_platforms", []):   # nobody is there to approve: ask becomes no
            log(dict(base, stage="action", tool=tool, decision="BLOCK", rule=f"{why}; no human present on '{platform}', so ask becomes block"), cwd)
            reply({"action": "block", "message": f"BLOCKED by Kopi Kaki's action gate: {why}, and no human is present to approve it."})
        reply({"action": "approve", "message": f"Kopi Kaki policy: {why}. A human must approve this before it runs.", "rule_key": "kopi-guard"})

    if ev == "post_tool_call":
        tool = p.get("tool_name") or ""; args = text_of(p.get("tool_input")); res = text_of(extra.get("result"))
        log(dict(base, stage="trace", tool=tool, status=extra.get("status") or "", duration_ms=extra.get("duration_ms"),
                 args=mask(args, pol)[:300], result=mask(res, pol)[:300], found=scan(args + " " + res, pol)), cwd)
        reply({})

    if ev == "post_llm_call":
        out = text_of(extra.get("assistant_response")); found = scan(out, pol)
        flag = "OUTPUT FLAGGED" if found else "OK"
        log(dict(base, stage="output", decision=flag, found=found, reply=mask(out, pol)[:400]), cwd)
        reply({})
    reply({})


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:  # a guardrail that crashes must say so; pre_tool_call is set to fail closed
        sys.stderr.write(f"kopi_guard_hook error: {e}\n"); sys.exit(1)
