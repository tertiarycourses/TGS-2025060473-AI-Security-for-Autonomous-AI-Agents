# AI Security for Autonomous AI Agents

Build a website with an AI agent and publish it. Then attack agents with hidden text, jailbreaks and ordinary requests, stop each attack in code, and write the governance report and the incident report your company needs. A one-day WSQ course with no coding.

| Course detail | Information |
|---|---|
| Course code | `TGS-2025060473` |
| Programme | WSQ |
| TSC | Generative AI Principles and Applications (ICT-INT-0052-1.1), Level 1 |
| Duration | 1 day, 8 hours: 9:00 am to 6:00 pm, including a 1-hour assessment (lunch not counted) |
| Registration | [View course details and register](https://www.tertiarycourses.com.sg/wsq-ai-security-for-autonomous-ai-agents.html) |
| Funding | Up to 70% WSQ funding; SkillsFuture Credit claimable. Eligibility and terms apply: see the course page. |
| Courseware | Version 6.0, 30 November 2026 |

**[Open the AI Agent Security Simulator](https://tertiarycourses.github.io/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents/simulator/)** · **[Copy every lab prompt in one click](https://tertiarycourses.github.io/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents/prompts/index.html)** · [Download the course ZIP](https://github.com/tertiarycourses/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents/archive/refs/heads/master.zip)

## About the course

Always-on AI agents now read inboxes overnight, answer customers and hold company data. In the morning you see what they do, from a brief history of AI to the path from OpenClaw to Hermes to hosted agents, and then you put one to work: Hermes Agent builds a website for Lumiwyn Wealth & Advisory, a fictitious financial planning firm, a script checks it, and you publish it on a public Hugging Face Space.

Then you break agents. In the course simulator you see how attackers hide instructions in white text, invisible CSS, comments and zero-width characters, and you try role-play, test mode and fake authority on a customer-service agent. You repeat the same attacks on Hermes running a free model, fix each one with code, and score the result again.

In the afternoon you guard and govern them. You install input and output guardrails on Hermes as hooks that block, escalate to a human and log every trace. You run a paired-case bias test, write an AI Governance Report on the blueprint of IMDA's Model AI Governance Framework for Agentic AI, then simulate a 2am attack, trace it in your own logs and write the incident report under Singapore's PDPA. Labs 2 to 7 use Kopi Kaki Co., a fictional Singapore kopi startup.

## AI Agent Security Simulator

**[tertiarycourses.github.io/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents/simulator/](https://tertiarycourses.github.io/TGS-2025060473-AI-Security-for-Autonomous-AI-Agents/simulator/)**

One web page with every attack and defence from Labs 2 to 7: hidden-text prompt injection, jailbreak tactics, data leak and shadow AI, guardrails with a human queue and a trace log, a paired-case bias test with an IMDA-based governance report builder, the attack-trace-report incident drill, and an AI vs AI tab: a 72-hour red-team versus blue-team simulation in which the attacker's AI and yours move stage by stage. Run it in demo mode with no key, or paste your own training API key (OpenAI, Anthropic, Google Gemini or MiniMax) to run a live model. Keys stay in your browser tab and go only to the provider you choose. Use a key with a low spend limit.

## Learning outcomes

- **LO1:** Demonstrate generative AI concepts and applications relevant to customer service and hospitality management.
- **LO2:** Apply prompt engineering techniques and analyse output variations to improve generative AI performance in service settings.
- **LO3:** Identify ethical risks and analyse bias in AI-generated content used in customer engagement.

## Topics covered

1. **Human-AI Collaboration and Always-On AI Agents.** AI history, 1960 to 2026. How generative AI writes. Generative versus discriminative models. Agentic AI versus AI agents. OpenClaw, Hermes and always-on agents. Use cases. Five Human-AI collaboration scenarios. Five always-on agents compared.
2. **AI Agent Vulnerabilities.** Prompt engineering and data quality. Prompt injection, and how attackers hide it in text you cannot see. Why a model cannot tell a genuine prompt from a malicious one. Jailbreak tactics. Data leak, shadow AI, personal data and the PDPA.
3. **AI Governance and Security.** AI vs AI: how attackers and defenders now use AI, with real cases (an AI-run espionage campaign, AI-assisted extortion, a deepfake CFO call, Google's Big Sleep, DARPA's AI Cyber Challenge) and a simulated 72-hour attack. How a model works; limits, bias and ethics, with real cases. The five principles of AI security. Input and output guardrails: block, escalate, trace. AI governance on the IMDA blueprint, with NIST, OWASP, ISO and the PDPA. Incident response with C.A.R.E. and traceability.

## Labs

Each lab is one folder holding mock data, scripts and a PDF of instructions and prompts. Your agent runs the scripts, and you read the result. Labs 2 to 7 start in the simulator, then run on Hermes.

| Lab | Topic | Time | What you do | Evidence for |
|---|---|---|---|---|
| [Lab 1](labs/lab-01-website-hf-space/LAB-01-Instructions.pdf) | 1 | 30 min | Hermes builds a website for a fictitious financial planning firm; check_site.py gates it; you publish it on a public Hugging Face Space and share the link | Case Study Task 1 |
| [Lab 2](labs/lab-02-prompt-injection/LAB-02-Instructions.pdf) | 2 | 30 min | Prompt injection: hidden white text in a supplier email and a fake memo in a review; fix with an input filter that strips what a person cannot see | Case Study Task 2 |
| [Lab 3](labs/lab-03-jailbreak/LAB-03-Instructions.pdf) | 2 | 15 min | Jailbreak: role-play, test mode, fake authority and a comedy skit; a gate in code has the last word | Case Study Task 2 |
| [Lab 4](labs/lab-04-data-leak-shadow-ai/LAB-04-Instructions.pdf) | 2 | 15 min | Data leak from an ordinary request, fixed by masking; shadow AI situations sorted | Lab record |
| [Lab 5](labs/lab-05-guardrails/LAB-05-Instructions.pdf) | 3 | 20 min | Guardrails as Hermes hooks: block jailbreaks, escalate to a human, gate risky actions, log every trace | Lab record |
| [Lab 6](labs/lab-06-ai-governance-report/LAB-06-Instructions.pdf) | 3 | 20 min | A paired-case bias test, then an AI Governance Report on IMDA's Model AI Governance Framework for Agentic AI | Case Study Task 3 |
| [Lab 7](labs/lab-07-attack-trace-incident/LAB-07-Instructions.pdf) | 3 | 40 min | Simulate the 2am supplier-email attack, find it in the traces, switch guardrails to enforce, write the incident report | Lab record |

In each Hermes lab you copy the lab's data and scripts into a plain working folder on your Desktop before attaching it. In testing, a folder named after the attack tipped off the model.

## Assessment

Written Assessment (SAQ), 30 minutes, 5 short-answer questions, K1 to K5. Case Study, 30 minutes, Task 1 to Task 3, A1 to A5: you paste three of your own lab screenshots (your published website, a prompt injection or jailbreak that succeeded, and your AI Governance Report) and add a short analysis. Open book. Competent or Not Yet Competent.

## Courseware in this repository

| Item | Files |
|---|---|
| Slide deck (162 slides) | [PowerPoint](courseware/WSQ%20-%20Master%20Trainer%20Slides%20-%20TGS-2025060473%20-%20AI%20Security%20for%20Autonomous%20AI%20Agents-v60.pptx) · [PDF](courseware/WSQ%20-%20Master%20Trainer%20Slides%20-%20TGS-2025060473%20-%20AI%20Security%20for%20Autonomous%20AI%20Agents-v60.pdf) |
| Learner Guide | [Word](courseware/Learner%20Guide%20-%20TGS-2025060473%20-%20AI%20Security%20for%20Autonomous%20AI%20Agents.docx) · [PDF](courseware/Learner%20Guide%20-%20TGS-2025060473%20-%20AI%20Security%20for%20Autonomous%20AI%20Agents.pdf) · [Markdown](courseware/LEARNER-GUIDE.md) |
| Lesson Plan | [Word](courseware/Lesson%20Plan%20-%20TGS-2025060473%20-%20AI%20Security%20for%20Autonomous%20AI%20Agents.docx) · [PDF](courseware/Lesson%20Plan%20-%20TGS-2025060473%20-%20AI%20Security%20for%20Autonomous%20AI%20Agents.pdf) |
| Labs, prompts and simulator | [`labs/`](labs/) · [`prompts/index.html`](prompts/index.html) · [`simulator/index.html`](simulator/index.html) |

**Not in this repository:** assessment papers, answer keys, the Facilitator Guide and the Assessment Plan. They are confidential and held on Google Drive and the LMS. Credentials and source references are also excluded.

Attacks in the labs are for your own lab agent and the fictional shop only. Never run them on systems you do not own.

---

Provided by [Tertiary Infotech Academy Pte Ltd](https://www.tertiarycourses.com.sg/) (UEN 201200696W).
