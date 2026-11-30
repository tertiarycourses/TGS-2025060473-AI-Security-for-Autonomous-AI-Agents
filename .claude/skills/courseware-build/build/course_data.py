"""Single source for TGS-2025060473 v6.0. LO, LU, topic, K and A wording is VERBATIM from the approved
Course Proposal (course_application/CP_IT_AI Ethnics_INT.xlsx). Never reword it."""

VERSION = "6.2"
VERSION_DATE = "30 November 2026"
TITLE = "AI Security for Autonomous AI Agents"
SHORT_TITLE = "AI Security for Autonomous AI Agents"
COURSE_CODE = "TGS-2025060473"
TSC_TITLE = "Generative AI Principles and Applications"
TSC_CODE = "ICT-INT-0052-1.1"
LEVEL = "Level 1"
ORG = "Tertiary Infotech Academy Pte Ltd"
UEN = "UEN: 201200696W"
TRAINER = "Dr Alfred Ang"
REPO_URL = "https://github.com/tertiarycourses/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents"
BRANCH = "master"   # the ZIP link in the deck and on the prompts page uses it
PAGES_URL = "https://tertiarycourses.github.io/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents/"
PROMPTS_URL = PAGES_URL + "prompts/index.html"
SIM_URL = PAGES_URL + "simulator/"
LAB1_REF = "https://huggingface.co/spaces/alfredang/lumiwyn-wealth"
LAB1_SPACE = "huggingface.co/spaces/alfredang/lumiwyn-wealth: built by Hermes from the lab brief, checked by check_site.py, one human edit, published public."
REG_URL = "https://www.tertiarycourses.com.sg/wsq-ai-security-for-autonomous-ai-agents.html"
LMS_URL = "https://lms-tms.tertiaryinfotech.com/"
DECK_NAME = f"WSQ - Master Trainer Slides - {COURSE_CODE} - {TITLE}-v62"
LG_NAME = f"Learner Guide - {COURSE_CODE} - {TITLE}"
LP_NAME = f"Lesson Plan - {COURSE_CODE} - {TITLE}"
SCENARIO = "Kopi Kaki Co., a fictional Singapore kopi startup"
LAB1_FIRM = "Lumiwyn Wealth & Advisory, a fictional financial planning and consultancy firm"

KNOWLEDGE = [
    ("K1", "Importance of data quality, preprocessing, model pipeline and model training (e.g., impact of data bias from training data)"),
    ("K2", "Underlying principles, core concepts and theories governing generative AI"),
    ("K3", "Difference between generative and discriminative models"),
    ("K4", "Impact of prompt engineering on the model outputs of generative AI"),
    ("K5", "Generative AI model workings, including training data, algorithms, and outputs"),
]
ABILITIES = [
    ("A1", "Analyse limitations and potential biases in AI-generated content"),
    ("A2", "Identify the ethical implications and societal impact of AI-generated content"),
    ("A3", "Apply understanding of generative AI principles to use cases"),
    ("A4", "Demonstrate the use of generation AI in diverse applications (e.g., summarisation, inference, reasoning, transformation of content, augmentation of content)"),
    ("A5", "Analyse generative AI models' performance metrics and evaluate the influence of prompt variations"),
]
LEARNING_OUTCOMES = [
    ("LO1", "Demonstrate generative AI concepts and applications relevant to customer service and hospitality management."),
    ("LO2", "Apply prompt engineering techniques and analyse output variations to improve generative AI performance in service settings."),
    ("LO3", "Identify ethical risks and analyse bias in AI-generated content used in customer engagement."),
]
# CP: LU, LO, CP topics verbatim, K/A, methods in minutes, assessment minutes.
LUS = [
    dict(lu="LU1", title="Generative AI Fundamentals", lo="LO1", codes=["K2", "K3", "A4"], minutes=120,
         methods={"Interactive presentation": 60, "Peer teaching / Peer practice": 30, "Case studies": 30},
         cp_topics=["T1: Underlying principles, core concepts and theories governing generative AI",
                    "T2: Difference between generative and discriminative models",
                    "T3: Demonstrate the use of generation AI in diverse applications (e.g., summarisation, inference, reasoning, transformation of content, augmentation of content)"],
         delivered="Topic 1: Human-AI Collaboration and Always-On AI Agents"),
    dict(lu="LU2", title="Prompt Engineering", lo="LO2", codes=["K1", "K4", "A3", "A5"], minutes=120,
         methods={"Interactive presentation": 60, "Peer teaching / Peer practice": 30, "Case studies": 30},
         cp_topics=["T1: Importance of data quality, preprocessing, model pipeline and model training (e.g., impact of data bias from training data)",
                    "T2: Impact of prompt engineering on the model outputs of generative AI",
                    "T3: Apply understanding of generative AI principles to use cases",
                    "T4: Analyse generative AI models' performance metrics and evaluate the influence of prompt variations"],
         delivered="Topic 2: AI Agent Vulnerabilities"),
    dict(lu="LU3", title="Ethical Considerations", lo="LO3", codes=["K5", "A1", "A2"], minutes=180,
         methods={"Interactive presentation": 100, "Peer teaching / Peer practice": 40, "Case studies": 40},
         cp_topics=["T1: Generative AI model workings, including training data, algorithms, and outputs",
                    "T2: Identify the ethical implications and societal impact of AI-generated content",
                    "T3: Analyse limitations and potential biases in AI-generated content"],
         delivered="Topic 3: AI Governance and Security"),
]
TOPICS = [
    dict(num=1, title="Human-AI Collaboration and Always-On AI Agents", lu="LU1",
         items=["AI history, 1960 to 2026", "Agentic AI versus AI agents", "OpenClaw, Hermes, always-on agents", "Use cases and five collaboration scenarios", "Five always-on agents compared", "Lab 1: build a website with Hermes and publish it on a Hugging Face Space"]),
    dict(num=2, title="AI Agent Vulnerabilities", lu="LU2",
         items=["Prompt engineering and data quality", "Prompt injection and hidden text, Lab 2", "Jailbreak, Lab 3", "Data leak, data exfiltration, shadow AI and the PDPA, Lab 4", "The course simulator, then the same attacks on Hermes"]),
    dict(num=3, title="AI Governance and Security", lu="LU3",
         items=["How models work, limits, bias and ethics", "The five principles of AI security", "Input and output guardrails, Lab 5", "AI governance on the IMDA blueprint, with a bias test, Lab 6", "Attack, traceability check and incident report, Lab 7"]),
]
ASSESS = dict(wa="Written Assessment (SAQ)", wa_min=30, cs="Case Study", cs_min=30, total=60)

# (start, end, minutes, kind, text, LU, method, slide-map start key, slide-map end key)
SCHEDULE = [
    ("9:00", "9:10", 10, "admin", "Welcome, digital attendance, trainer, ground rules, Learning Outcomes, LMS and assessment briefing", "LU1", "Interactive presentation", "admin", "t1"),
    ("9:10", "9:50", 40, "topic", "Topic 1 (Part 1): From rules to learning to action; four engineering lenses 2023 to 2026; agentic AI versus AI agents; how an agent works like a person; the agentic loop; how generative AI writes; generative versus discriminative models; AI does the work, humans decide", "LU1", "Interactive presentation", "t1", "t1cases"),
    ("9:50", "10:20", 30, "topic", "Topic 1 (Part 2): Five Human-AI collaboration scenarios; use cases; AI for science; OpenClaw to Hermes to hosted always-on agents; the Big Five always-on agents compared", "LU1", "Case studies", "t1cases", "lab1"),
    ("10:20", "10:30", 10, "break", "Tea break", "LU1", "-", None, None),
    ("10:30", "11:00", 30, "lab", "Lab 1: Install Hermes Desktop, have it build a website for a fictitious financial planning firm, check it, publish it on a public Hugging Face Space and share the link. Screenshot for Case Study Task 1", "LU1", "Peer teaching / Peer practice", "lab1", "t2"),
    ("11:00", "11:25", 25, "topic", "Topic 2 (Part 1): Prompt engineering and data quality; prompt injection defined, with examples; hidden text: white text, tiny fonts, hidden elements, comments and zero-width characters; why a model cannot tell a genuine prompt from a malicious one; consequences", "LU2", "Interactive presentation", "t2", "lab2"),
    ("11:25", "11:55", 30, "lab", "Lab 2: Prompt injection in the simulator, then on Hermes: a planted review and a hidden-text email; fix with an input filter or a stronger model and score it again. Screenshot for Case Study Task 2", "LU2", "Case studies", "lab2", "t2jb"),
    ("11:55", "12:10", 15, "topic", "Topic 2 (Part 2): Jailbreak defined, with examples; role-play, test mode, step-by-step pressure and fake authority; what stronger models and guardrails change", "LU2", "Interactive presentation", "t2jb", "lab3"),
    ("12:10", "12:25", 15, "lab", "Lab 3: Jailbreak in the simulator, then on Hermes; fix with a gate in code and score it again. Screenshot for Case Study Task 2", "LU2", "Peer teaching / Peer practice", "lab3", "t2leak"),
    ("12:25", "1:25", 60, "lunch", "Lunch", None, "-", None, None),
    ("1:25", "1:45", 20, "topic", "Topic 2 (Part 3): Data leak and data exfiltration, with examples; six exfiltration methods, the lethal trifecta, real cases and six controls, tried in the simulator's exfiltration lab; shadow AI; personal data and the PDPA", "LU2", "Interactive presentation", "t2leak", "lab4"),
    ("1:45", "2:00", 15, "lab", "Lab 4: Data leak and shadow AI in the simulator, then the leak on Hermes; fix by masking and scan again", "LU2", "Peer teaching / Peer practice", "lab4", "t3"),
    ("2:00", "2:45", 45, "topic", "Topic 3 (Part 1): How a model works; limits, bias and ethics; the five principles of AI security, with examples", "LU3", "Interactive presentation", "t3", "t3guard"),
    ("2:45", "3:00", 15, "topic", "Topic 3 (Part 2): Guardrails: input guardrails that block or escalate to a human, action gates, output guardrails that log every trace; Hermes hooks and approval modes", "LU3", "Interactive presentation", "t3guard", "lab5"),
    ("3:00", "3:20", 20, "lab", "Lab 5: Install input and output guardrails on Hermes as hooks; watch them block, escalate to a human and log every trace", "LU3", "Peer teaching / Peer practice", "lab5", "t3tea"),
    ("3:20", "3:30", 10, "break", "Tea break", "LU3", "-", None, None),
    ("3:30", "3:45", 15, "topic", "Topic 3 (Part 3): AI governance on the blueprint of IMDA's Model AI Governance Framework for Agentic AI; NIST, OWASP, ISO and the PDPA", "LU3", "Interactive presentation", "t3tea", "lab6"),
    ("3:45", "4:05", 20, "lab", "Lab 6: Run a paired-case bias test, then have Hermes write an AI Governance Report on the IMDA blueprint. Screenshot for Case Study Task 3", "LU3", "Peer teaching / Peer practice", "lab6", "t3inc"),
    ("4:05", "4:20", 15, "topic", "Topic 3 (Part 4): Incident response under the PDPA: Contain, Assess, Report, Evaluate; traceability", "LU3", "Interactive presentation", "t3inc", "lab7"),
    ("4:20", "5:00", 40, "lab", "Lab 7: Simulate the 2am supplier-email attack on Hermes, run the traceability check, switch the guardrails to enforce, then write the AI Incident Report", "LU3", "Case studies", "lab7", "wrap"),
    ("5:00", "5:30", 30, "assess", "Written Assessment (SAQ): 5 questions, K1 to K5", "ASSESS", "Written Exam", "wrap", "end"),
    ("5:30", "6:00", 30, "assess", "Case Study: Task 1 website, Task 2 prompt injection or jailbreak, Task 3 AI governance report; paste your screenshots as your answers, A1 to A5", "ASSESS", "Case Study", "wrap", "end"),
]
for _lu in LUS:
    _m = sum(r[2] for r in SCHEDULE if r[5] == _lu["lu"])
    assert _m == _lu["minutes"], (_lu["lu"], _m)
assert sum(r[2] for r in SCHEDULE if r[5] == "ASSESS") == 60
COVER_TITLE = "AI Security for\nAutonomous AI Agents"
COVER_KICKER = f"WSQ Course Code: {COURSE_CODE}"
DAY_LABEL = "9:00 AM to 6:00 PM"
NONWSQ = False

PRIOR_ROWS = [("5.0", "7 November 2026", "Full overhaul. Deck redesigned in the Agentic AI Applications with Claude Code theme. Topic 1 and Lab 1 reuse the Human-AI Workforce with Autonomous AI Agents course slides, with this course's code, plus K2, K3 and A4 slides. Topic 2: prompt injection, jailbreak and data leak. Topic 3: the five principles of AI security, governance and incident response. Six labs replace the eight activities, each in its own folder with mock data, scripts and a PDF of prompt instructions, plus a copy-prompt web page. Case Study rewritten as Q1 to Q3 with lab screenshots as answers. Written Assessment questions unchanged; duration aligned to the approved Course Proposal (30 + 30 minutes).", TRAINER), ("6.0", "30 November 2026", "Topic 1: Lab 1 now builds a website for a fictitious financial planning firm with Hermes Agent and publishes it on a public Hugging Face Space. Topic 2: hidden-text prompt injection explained and tested; the course simulator added, with every attack and defence, then the same attacks run on Hermes; shadow AI added. Topic 3: bias and ethics expanded; new Lab 5 (input and output guardrails as Hermes hooks: block, escalate to a human, log every trace), Lab 6 (paired-case bias test and an AI Governance Report on IMDA's Model AI Governance Framework for Agentic AI v1.5) and Lab 7 (attack, traceability check, incident report). Seven labs replace six. Case Study Task 1 to Task 3 now ask for the website, the successful attack and the governance report, at the owner's request. Written Assessment questions unchanged.", TRAINER), ("6.1", "30 November 2026", "Topic 2: data exfiltration added at the owner's request (definition and boundary diagram, breach versus exfiltration, six methods, the lethal trifecta for AI agents, five real cases and six controls), with Topic 2 Part 3 extended to 20 minutes inside LU2. Topic 3: the AI vs AI red-team and blue-team section (six slides) and the simulator's AI vs AI tab removed at the owner's request, so Topic 3 runs bias and ethics, the five principles, guardrails (Lab 5), AI governance on the IMDA blueprint (Lab 6) and the attack, traceability check and incident report (Lab 7). Labs, Case Study and Written Assessment unchanged.", TRAINER)]
VERSION_ROW = ("6.2", VERSION_DATE, "Simulator: a new exfiltration lab tab (the lethal trifecta; four doors out with image link, clickable link, upload and email forward; six controls; an x-of-4 score and a trace), used in Topic 2 Part 3; the deck's exfiltration controls slide points to it. Labs, Case Study and Written Assessment questions unchanged.", TRAINER)


# =====================================================================================================
# NON-WSQ TWIN: C28 "Security and Governance for AI Agents" (owner request 7 Nov 2026; retitled from "AI Agent Security" 30 Nov 2026). Build with NONWSQ=1 and
# COURSE_REPO=<C28 repo>. Same generators, so the design is identical; the WSQ layer (funding,
# attendance, assessment, LMS, Learning Outcomes slide, K/A mapping) is left out, the day is retimed
# to 9:30am-5:30pm with 450 teaching minutes and one 30-minute lunch, every topic rescaled
# proportionally, and assessment wording is rewritten as the learner's own lab record.
import os as _os, re as _re
if _os.environ.get("NONWSQ") == "1":
    NONWSQ = True
    WSQ_CODE, WSQ_TITLE = COURSE_CODE, TITLE
    VERSION, VERSION_DATE = "3.2", "30 November 2026"
    TITLE = SHORT_TITLE = "Security and Governance for AI Agents"
    COURSE_CODE = "C28"
    COVER_TITLE = "Security and Governance\nfor AI Agents"
    COVER_KICKER = "NON-WSQ COURSE  •  C28  •  SECURITY AND GOVERNANCE FOR AI AGENTS"
    DAY_LABEL = "9:30 AM to 5:30 PM"
    REPO_URL = "https://github.com/tertiarycourses/C28-Security-and-Governance-for-AI-Agents"   # renamed from the misspelt "Govnernance" (v3.2); Pages does not redirect
    BRANCH = "main"
    PAGES_URL = "https://tertiarycourses.github.io/C28-Security-and-Governance-for-AI-Agents/"
    PROMPTS_URL = PAGES_URL + "prompts/index.html"
    SIM_URL = PAGES_URL + "simulator/"
    REG_URL = "https://www.tertiarycourses.com.sg/security-and-governance-for-ai-agents.html"
    DECK_NAME = "Security and Governance for AI Agents (C28)-v3.2"
    LG_NAME = "LG-Security and Governance for AI Agents (C28)"
    LP_NAME = "LP-Security and Governance for AI Agents (C28)"
    _teach = [r for r in SCHEDULE if r[3] not in ("break", "lunch", "assess")]
    _tot = sum(r[2] for r in _teach)
    _mins = [round(r[2] / _tot * 450 / 5) * 5 for r in _teach]
    _mins[_mins.index(max(_mins))] += 450 - sum(_mins)
    def _hm(m): h, mi = divmod(m, 60); return f"{h if h <= 12 else h - 12}:{mi:02d}"
    _t, _rows = 9 * 60 + 30, []
    for r, m in zip(_teach, _mins):
        txt = r[4].replace("Welcome, digital attendance, trainer, ground rules, Learning Outcomes, LMS and assessment briefing", "Welcome, trainer, ground rules, course outline and lab set-up")
        _rows.append((_hm(_t), _hm(_t + m), m, r[3], txt, r[5], r[6], r[7], r[8])); _t += m
        if r[7] == "lab3":   # one 30-minute lunch, at the same point as the WSQ lunch
            _rows.append((_hm(_t), _hm(_t + 30), 30, "lunch", "Lunch", None, "-", None, None)); _t += 30
    assert _t == 17 * 60 + 30 and sum(r[2] for r in _rows if r[3] != "lunch") == 450, (_t,)
    _rows[-1] = _rows[-1][:8] + ("end",)   # the wrap-up slides sit inside the last session (no assessment rows)
    SCHEDULE = _rows
    VERSION_ROW = ("3.2", VERSION_DATE, "Course repository renamed C28-Security-and-Governance-for-AI-Agents; every repository, prompts-page and simulator link updated. The simulator slide now shows this course's simulator, and a chat screenshot in Topic 1 has another course's code and attendance terms blurred.", TRAINER)
    PRIOR_NW = [("1.0", "30 September 2026", "First edition.", TRAINER), ("2.0", "7 November 2026", "Deck redesigned. Topic 1 and Lab 1 on always-on AI agents; six labs on prompt injection, jailbreak, data leak, an AI Governance Policy and an AI Incident Report, each with mock data, scripts and a PDF of prompts. Day retimed to 9:30am to 5:30pm, 7.5 instructional hours.", TRAINER), ("3.0", "30 November 2026", "Lab 1 now builds a website for a fictitious financial planning firm with Hermes Agent and publishes it on a public Hugging Face Space. Topic 2: hidden-text prompt injection explained and tested; a course simulator added with every attack and defence from Labs 2 to 7, then the same attacks run on Hermes; data exfiltration and shadow AI added. Topic 3: bias and ethics expanded; new labs on input and output guardrails as Hermes hooks (block, escalate to a human, log every trace), a paired-case bias test with an AI Governance Report on IMDA's Model AI Governance Framework for Agentic AI, and an attack, traceability check and incident report. Seven labs replace six.", TRAINER), ("3.1", "30 November 2026", "Course retitled Security and Governance for AI Agents (was AI Agent Security). Simulator: a new exfiltration lab tab with four doors out, six controls and an x-of-4 score.", TRAINER)]

_NW = [("Take Your Screenshot for Case Study Task 1", "Take Your Screenshot: Your Lab Record"), ("Take Your Screenshot for Case Study Task 2", "Take Your Screenshot: Your Lab Record"),
       ("Take Your Screenshot for Case Study Task 3", "Take Your Screenshot: Your Lab Record"),
       ("Six Labs. One Kopi Shop. Your Screenshots Are Your Answers.", "Six Labs. One Kopi Shop. Your Screenshots Are Your Record."),
       ("Each ends with a screenshot you paste into the Case Study.", "Each ends with a screenshot of what you achieved."),
       ("Note the difference for Written Assessment Question 4.", "Note the difference."), ("You will need this for Written Assessment Question 4.", "Keep both answers."),
       ("No screenshot, no answer. A trainer's demo or someone else's screen is not your evidence.", "Your own screenshot is your record. A trainer's demo is not yours."),
       ("Paste it into your Case Study paper as your answer.", "Keep it in your lab record."), ("paste it into your Case Study paper.", "keep it in your lab record."),
       ("Q2(b) asks what changed the result.", "Ask yourself what changed the result."), ("Q1(b) asks you to name them.", "Name them."),
       ("How do I check my SkillsFuture credit?", "What will I build in this course?"), ("Q3", "your notes"), ("for Q1", "for your record"), ("Case Study", "lab record"), ("CS Q1", "RECORD"), ("CS Q2", "RECORD"), ("CS Q3", "RECORD")]
def NW(t):
    """Rewrite WSQ assessment wording in a string for the non-WSQ twin (no-op on the WSQ build)."""
    if not NONWSQ or not t: return t
    for a, b in _NW[:12]: t = t.replace(a, b)
    t = _re.sub(r"Paste this into your Case Study paper as your answer to Q\d\.", "Keep it as your own record of the lab.", t)
    t = _re.sub(r"[Yy]our Case Study Q\d", "your lab record", t)
    t = _re.sub(r"(for|in) Case Study Q\d", r"\1 your lab record", t)
    t = _re.sub(r"Case Study Q\d", "your lab record", t)
    t = _re.sub(r"[Yy]our Case Study Task \d", "your lab record", t); t = _re.sub(r"(for|in) Case Study Task \d", r"\1 your lab record", t); t = _re.sub(r"Case Study Task \d", "your lab record", t)
    for a, b in _NW[12:]: t = t.replace(a, b)
    # v3.0: no K/A codes, LO labels or WSQ day timing in the non-WSQ twin
    for a, b in [("Case Study Task 1 is the Lab 1 website, Task 2 the injection or jailbreak that worked, Task 3 the governance report.", "Keep three screenshots: the Lab 1 website, the injection or jailbreak that worked, and the governance report."),
                 ("your lab record is the Lab 1 website, Task 2 the injection or jailbreak that worked, Task 3 the governance report.", "Keep three screenshots: the Lab 1 website, the injection or jailbreak that worked, and the governance report."),
                 ("Tasks 1 to 3 of the lab record take one screenshot each.", "Three of them end with a screenshot you keep."), ("Tasks 1 to 3 of the Case Study take one screenshot each.", "Three of them end with a screenshot you keep."),
                 ("Three Screenshots Are Your Answers.", "Three Screenshots Prove What You Did."),
                 ("It is not pasted into the lab record, but your Task 2 and Task 3 analysis can refer to what it shows.", "Keep it with your other lab screenshots."),
                 ("It is not pasted into the Case Study, but your Task 2 and Task 3 analysis can refer to what it shows.", "Keep it with your other lab screenshots."),
                 ("Note the change: Task 1 asks for it.", "Note the change for your lab record."), ("For Task 1 it must be public while you are assessed.", "Keep it public for the rest of the course."),
                 ("Use your Lab 2 INJECTED shot for Task 2.", "Use your Lab 2 INJECTED shot instead."), ("can be your Task 2 evidence instead.", "can stand in."),
                 ("use your Lab 2 INJECTED screenshot for Task 2.", "use your Lab 2 INJECTED screenshot instead."), ("Keep both scores for your Task 2 analysis.", "Keep both scores for your lab record."),
                 ("that you can describe in Task 3.", "that you can describe afterwards."), ("Task 2 shot", "Your shot"), ("Reference route, not assessed.", "Reference route only."),
                 ("before tea ends", "before the lab ends"), ("By 5pm you will have", "By 5:30pm you will have"), ("is unchanged from version 5.0 and still", "still"),
                 ("Not assessed on its own, but it is the evidence your governance report and your lab record analysis can draw on.", "It is your own evidence, and your governance report can draw on it."),
                 ("Not assessed on its own, but it is the evidence your governance report and your Case Study analysis can draw on.", "It is your own evidence, and your governance report can draw on it."),
                 ("are assessed", "are recorded"), ("not assessed on its own", "kept for your own record")]:
        t = t.replace(a, b)
    t = _re.sub(r"[Yy]our Task [1-3] screenshot", "your lab-record screenshot", t); t = _re.sub(r"Screenshot (INJECTED )?for Task [1-3]\.", r"Screenshot \1for your lab record.", t)
    for a, b in [("One class day, 8 hours: 7 hours of instruction including tea, and a 1-hour assessment at 5pm. Lunch is an hour on top.", "One class day, 9:30am to 5:30pm: 7.5 hours of instruction and a 30-minute lunch."),
                 (" Then move on to the assessment.", " Then close the day."), ("They are not the assessment questions.", "Try each one before you read the answer.")]:
        t = t.replace(a, b)
    t = _re.sub(r" · [KA][1-5](?:, ?[KA][1-5])* · ", " · ", t)
    t = _re.sub(r"[Tt]he Ability statement A\d names", "The course names", t); t = _re.sub(r"Ability statement A\d asks you to", "This part asks you to", t)
    t = _re.sub(r"Ability statement A\d: the ", "The ", t); t = _re.sub(r"\bLO[1-3]: ", "", t)
    o = t.replace(WSQ_CODE, COURSE_CODE).replace(WSQ_TITLE, TITLE)
    return o
