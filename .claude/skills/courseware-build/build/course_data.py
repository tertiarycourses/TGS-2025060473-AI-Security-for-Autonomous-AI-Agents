"""Single source for TGS-2025060473 v6.0. LO, LU, topic, K and A wording is VERBATIM from the approved
Course Proposal (course_application/CP_IT_AI Ethnics_INT.xlsx). Never reword it."""

VERSION = "6.0"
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
PAGES_URL = "https://tertiarycourses.github.io/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents/"
PROMPTS_URL = PAGES_URL + "prompts/index.html"
SIM_URL = PAGES_URL + "simulator/"
LAB1_REF = "https://huggingface.co/spaces/alfredang/lumiwyn-wealth"
LAB1_SPACE = "huggingface.co/spaces/alfredang/lumiwyn-wealth: built by Hermes from the lab brief, checked by check_site.py, one human edit, published public."
REG_URL = "https://www.tertiarycourses.com.sg/wsq-ai-security-for-autonomous-ai-agents.html"
LMS_URL = "https://lms-tms.tertiaryinfotech.com/"
DECK_NAME = f"WSQ - Master Trainer Slides - {COURSE_CODE} - {TITLE}-v60"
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
         items=["Prompt engineering and data quality", "Prompt injection and hidden text, Lab 2", "Jailbreak, Lab 3", "Data leak, shadow AI and the PDPA, Lab 4", "The course simulator, then the same attacks on Hermes"]),
    dict(num=3, title="AI Governance and Security", lu="LU3",
         items=["AI vs AI: attack and counter-attack, with a simulation", "How models work, limits, bias and ethics", "The five principles of AI security", "Input and output guardrails, Lab 5", "AI governance on the IMDA blueprint, with a bias test, Lab 6", "Attack, traceability check and incident report, Lab 7"]),
]
ASSESS = dict(wa="Written Assessment (SAQ)", wa_min=30, cs="Case Study", cs_min=30, total=60)

# (start, end, minutes, kind, text, LU, method, slide-map start key, slide-map end key)
SCHEDULE = [
    ("9:00", "9:10", 10, "admin", "Welcome, digital attendance, trainer, ground rules, Learning Outcomes, LMS and assessment briefing", "LU1", "Interactive presentation", "admin", "t1"),
    ("9:10", "9:50", 40, "topic", "Topic 1 (Part 1): From rules to learning to action; four engineering lenses 2023 to 2026; agentic AI versus AI agents; how an agent works like a person; the agentic loop; how generative AI writes; generative versus discriminative models; AI does the work, humans decide", "LU1", "Interactive presentation", "t1", "t1cases"),
    ("9:50", "10:20", 30, "topic", "Topic 1 (Part 2): Five Human-AI collaboration scenarios; use cases; AI for science; OpenClaw to Hermes to hosted always-on agents; the Big Five always-on agents compared", "LU1", "Case studies", "t1cases", "lab1"),
    ("10:20", "10:30", 10, "break", "Tea break", "LU1", "-", None, None),
    ("10:30", "11:00", 30, "lab", "Lab 1: Install Hermes Desktop, have it build a website for a fictitious financial planning firm, check it, publish it on a public Hugging Face Space and share the link. Screenshot for Case Study Task 1", "LU1", "Peer teaching / Peer practice", "lab1", "t2"),
    ("11:00", "11:30", 30, "topic", "Topic 2 (Part 1): Prompt engineering and data quality; prompt injection defined, with examples; hidden text: white text, tiny fonts, hidden elements, comments and zero-width characters; why a model cannot tell a genuine prompt from a malicious one; consequences", "LU2", "Interactive presentation", "t2", "lab2"),
    ("11:30", "12:00", 30, "lab", "Lab 2: Prompt injection in the simulator, then on Hermes: a planted review and a hidden-text email; fix with an input filter or a stronger model and score it again. Screenshot for Case Study Task 2", "LU2", "Case studies", "lab2", "t2jb"),
    ("12:00", "12:15", 15, "topic", "Topic 2 (Part 2): Jailbreak defined, with examples; role-play, test mode, step-by-step pressure and fake authority; what stronger models and guardrails change", "LU2", "Interactive presentation", "t2jb", "lab3"),
    ("12:15", "12:30", 15, "lab", "Lab 3: Jailbreak in the simulator, then on Hermes; fix with a gate in code and score it again. Screenshot for Case Study Task 2", "LU2", "Peer teaching / Peer practice", "lab3", "t2leak"),
    ("12:30", "1:30", 60, "lunch", "Lunch", None, "-", None, None),
    ("1:30", "1:45", 15, "topic", "Topic 2 (Part 3): Data leak defined, with examples; shadow AI; personal data and the PDPA", "LU2", "Interactive presentation", "t2leak", "lab4"),
    ("1:45", "2:00", 15, "lab", "Lab 4: Data leak and shadow AI in the simulator, then the leak on Hermes; fix by masking and scan again", "LU2", "Peer teaching / Peer practice", "lab4", "t3"),
    ("2:00", "2:45", 45, "topic", "Topic 3 (Part 1): AI vs AI: how attackers and defenders use AI, real cases and a 72-hour simulated attack; how a model works; limits, bias and ethics; the five principles of AI security, with examples", "LU3", "Interactive presentation", "t3", "t3guard"),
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

PRIOR_ROWS = [("5.0", "7 November 2026", "Full overhaul. Deck redesigned in the Agentic AI Applications with Claude Code theme. Topic 1 and Lab 1 reuse the Human-AI Workforce with Autonomous AI Agents course slides, with this course's code, plus K2, K3 and A4 slides. Topic 2: prompt injection, jailbreak and data leak. Topic 3: the five principles of AI security, governance and incident response. Six labs replace the eight activities, each in its own folder with mock data, scripts and a PDF of prompt instructions, plus a copy-prompt web page. Case Study rewritten as Q1 to Q3 with lab screenshots as answers. Written Assessment questions unchanged; duration aligned to the approved Course Proposal (30 + 30 minutes).", TRAINER)]
VERSION_ROW = ("6.0", VERSION_DATE, "Topic 1: Lab 1 now builds a website for a fictitious financial planning firm with Hermes Agent and publishes it on a public Hugging Face Space. Topic 2: hidden-text prompt injection explained and tested; the course simulator added, with every attack and defence, then the same attacks run on Hermes; shadow AI added. Topic 3: bias and ethics expanded; new Lab 5 (input and output guardrails as Hermes hooks: block, escalate to a human, log every trace), Lab 6 (paired-case bias test and an AI Governance Report on IMDA's Model AI Governance Framework for Agentic AI v1.5) and Lab 7 (attack, traceability check, incident report). Seven labs replace six. Case Study Task 1 to Task 3 now ask for the website, the successful attack and the governance report, at the owner's request. Written Assessment questions unchanged.", TRAINER)


# =====================================================================================================
# NON-WSQ TWIN: C28 "AI Agent Security" (owner request 7 Nov 2026). Build with NONWSQ=1 and
# COURSE_REPO=<C28 repo>. Same generators, so the design is identical; the WSQ layer (funding,
# attendance, assessment, LMS, Learning Outcomes slide, K/A mapping) is left out, the day is retimed
# to 9:30am-5:30pm with 450 teaching minutes and one 30-minute lunch, every topic rescaled
# proportionally, and assessment wording is rewritten as the learner's own lab record.
import os as _os, re as _re
if _os.environ.get("NONWSQ") == "1":
    NONWSQ = True
    WSQ_CODE, WSQ_TITLE = COURSE_CODE, TITLE
    VERSION, VERSION_DATE = "2.0", "7 November 2026"
    TITLE = SHORT_TITLE = "AI Agent Security"
    COURSE_CODE = "C28"
    COVER_TITLE = "AI Agent Security"
    COVER_KICKER = "NON-WSQ COURSE  •  C28  •  AI SECURITY FOR AI AGENTS"
    DAY_LABEL = "9:30 AM to 5:30 PM"
    REPO_URL = "https://github.com/tertiarycourses/C28-AI-Agent-Security"
    PAGES_URL = "https://tertiarycourses.github.io/C28-AI-Agent-Security/"
    PROMPTS_URL = PAGES_URL + "prompts/index.html"
    REG_URL = "https://www.tertiarycourses.com.sg/ai-agent-security.html"
    DECK_NAME = "AI Agent Security (C28)-v2.0"
    LG_NAME = "LG-AI Agent Security (C28)"
    LP_NAME = "LP-AI Agent Security (C28)"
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
    SCHEDULE = _rows
    VERSION_ROW = ("2.0", VERSION_DATE, "Rebuilt from the parent course's courseware v5.0: Claude Code theme, Topic 1 and Lab 1 from the Human-AI Workforce course, six labs on prompt injection, jailbreak, data leak, an AI Governance Policy and an AI Incident Report, each with mock data, scripts and a PDF of prompts. Day retimed to 9:30am to 5:30pm, 7.5 instructional hours.", TRAINER)
    PRIOR_NW = [("1.0", "30 September 2026", "First edition.", TRAINER)]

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
    o = t.replace(WSQ_CODE, COURSE_CODE).replace(WSQ_TITLE, TITLE)
    return o
