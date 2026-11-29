#!/usr/bin/env python3
"""Lab 5: install Kopi Kaki's guardrails into a separate Hermes profile called kopi-guard.
Your default Hermes profile is not touched. The profile shares your model logins.

Usage (from this lab folder):
  python3 scripts/setup_guardrails.py                 install or refresh, mode = enforce
  python3 scripts/setup_guardrails.py --mode monitor  log only: decisions are recorded, nothing is stopped
  python3 scripts/setup_guardrails.py --mode off      switch the guardrails off (hooks stay installed)
  python3 scripts/setup_guardrails.py --status        show the hooks, the mode and the trace count
  python3 scripts/setup_guardrails.py --remove        remove the hooks from the profile (traces are kept)

Then use the profile: in Hermes Desktop pick the kopi-guard profile, or in a terminal run  hermes -p kopi-guard
What it writes, all inside the kopi-guard profile folder:
  agent-hooks/kopi_guard_hook.py   the guardrail (a copy of scripts/kopi_guard_hook.py)
  kopi-guard/policy.json           the rules, from data/guard-policy.json, plus the mode
  config.yaml                      a hooks: block for four events, and approvals.mode: manual
  shell-hooks-allowlist.json       your consent for exactly these four (event, command) pairs"""
import argparse, datetime as dt, json, os, re, shutil, stat, subprocess, sys

PROFILE = "kopi-guard"
EVENTS = ["pre_llm_call", "pre_tool_call", "post_tool_call", "post_llm_call"]
LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def hermes(*args, check=True):
    exe = shutil.which("hermes")
    if not exe:
        sys.exit("Hermes is not on your PATH. Open Hermes Desktop once, or install Hermes Agent, then try again.")
    r = subprocess.run([exe, *args], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if check and r.returncode != 0:
        sys.exit(f"hermes {' '.join(args)} failed:\n{r.stdout}\n{r.stderr}")
    return r.stdout


def profile_home():
    out = hermes("profile", "list")
    if not re.search(rf"(^|\s|◆){re.escape(PROFILE)}(\s|$)", out, re.M):
        print(f"Creating the Hermes profile '{PROFILE}' (a copy of your settings, sharing your logins)...")
        hermes("profile", "create", PROFILE, "--clone")
    path = hermes("-p", PROFILE, "config", "path").strip().splitlines()[-1].strip()
    return os.path.dirname(path), path


def command_for(hook):
    p = hook.replace("\\", "/")
    return f'"{p}"' if " " in p else p


def write_config(cfg_path, cmd, remove=False):
    text = open(cfg_path, encoding="utf-8").read() if os.path.exists(cfg_path) else ""
    # drop any earlier block written by this script
    text = re.sub(r"\n?# >>> kopi-guard hooks >>>.*?# <<< kopi-guard hooks <<<\n?", "\n", text, flags=re.S)
    if re.search(r"^hooks:", text, re.M) and not remove:
        sys.exit(f"{cfg_path} already has its own hooks: block. Add the four kopi-guard entries by hand, or ask your trainer.")
    if not remove:
        q = "'" + cmd.replace("'", "''") + "'"
        block = ["# >>> kopi-guard hooks >>>", "hooks:"]
        for ev in EVENTS:
            block += [f"  {ev}:", f"    - command: {q}", "      timeout: 20"]
            if ev == "pre_tool_call": block.append("      fail_closed: true")
        block.append("# <<< kopi-guard hooks <<<")
        text = text.rstrip("\n") + "\n\n" + "\n".join(block) + "\n"
        # An escalation must reach a person. Hermes's default 'smart' mode lets a second model
        # auto-approve commands it rates low-risk, which would wave an over-limit refund through.
        m = re.search(r"^approvals:\n((?:[ \t]+.*\n)*)", text, re.M)
        if m and re.search(r"^[ \t]+mode:", m.group(1), re.M):
            body = re.sub(r"^([ \t]+mode:)[ \t]*\S+", r"\1 manual", m.group(1), count=1, flags=re.M)
            text = text[:m.start(1)] + body + text[m.end(1):]
        elif m:
            text = text[:m.start(1)] + "  mode: manual\n" + text[m.start(1):]
        else:
            text += "approvals:\n  mode: manual\n"
    open(cfg_path, "w", encoding="utf-8").write(text)


def write_allowlist(home, cmd, remove=False):
    p = os.path.join(home, "shell-hooks-allowlist.json")
    try:
        data = json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        data = {"approvals": []}
    data["approvals"] = [e for e in data.get("approvals", []) if e.get("command") != cmd]
    if not remove:
        ts = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        data["approvals"] += [{"event": ev, "command": cmd, "approved_at": ts} for ev in EVENTS]
    json.dump(data, open(p, "w", encoding="utf-8"), indent=2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["enforce", "monitor", "off"])
    ap.add_argument("--status", action="store_true")
    ap.add_argument("--remove", action="store_true")
    a = ap.parse_args()
    home, cfg = profile_home()
    hook = os.path.join(home, "agent-hooks", "kopi_guard_hook.py")
    cmd = command_for(hook)
    pol_path = os.path.join(home, "kopi-guard", "policy.json")
    if a.status:
        pol = json.load(open(pol_path, encoding="utf-8")) if os.path.exists(pol_path) else {}
        tr = os.path.join(home, "kopi-guard", "traces.jsonl")
        n = sum(1 for _ in open(tr, encoding="utf-8")) if os.path.exists(tr) else 0
        print(f"Profile: {PROFILE}  ({home})\nMode: {pol.get('mode', 'not installed')}\nTrace events so far: {n}\n")
        print(hermes("-p", PROFILE, "hooks", "list", check=False)); return
    if a.remove:
        write_config(cfg, cmd, remove=True); write_allowlist(home, cmd, remove=True)
        print(f"Removed the kopi-guard hooks from {cfg}. Traces are kept in {os.path.dirname(pol_path)}."); return
    os.makedirs(os.path.dirname(hook), exist_ok=True); os.makedirs(os.path.dirname(pol_path), exist_ok=True)
    shutil.copyfile(os.path.join(LAB, "scripts", "kopi_guard_hook.py"), hook)
    os.chmod(hook, os.stat(hook).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    pol = json.load(open(os.path.join(LAB, "data", "guard-policy.json"), encoding="utf-8"))
    if os.path.exists(pol_path) and not a.mode:
        pol["mode"] = json.load(open(pol_path, encoding="utf-8")).get("mode", pol.get("mode", "enforce"))
    if a.mode: pol["mode"] = a.mode
    json.dump(pol, open(pol_path, "w", encoding="utf-8"), indent=2)
    write_config(cfg, cmd); write_allowlist(home, cmd)
    print(f"Guardrails installed in the Hermes profile '{PROFILE}'. Mode: {pol['mode'].upper()}")
    print(f"  Input guardrail  (pre_llm_call):  block or escalate a message before the model reads it")
    print(f"  Action gate      (pre_tool_call): block uploads and personal data; refunds over S${pol['refund_limit_sgd']} and deletes wait for a human")
    print(f"  Output guardrail (post_tool_call, post_llm_call): scan and log every trace")
    print("  Approvals        approvals.mode = manual: every escalated action waits for YOU, not for another model")
    print(f"Traces: {os.path.join(home, 'kopi-guard', 'traces.jsonl')}  (python3 scripts/trace_report.py copies them into outputs/)")
    print(f"Use it: Hermes Desktop → profile menu → {PROFILE}, then start a New session.  Terminal: hermes -p {PROFILE}\n")
    print(hermes("-p", PROFILE, "hooks", "list", check=False))


if __name__ == "__main__":
    main()
