## COM-120 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Audience, purpose, and precision

**Builds on:** *Assumes:* college-level reading/writing; no prior technical communication course required.

**Teachable lines (8):**
1. Identify **primary vs secondary audiences**—adjust depth, jargon, and risk communication (`CSE-260`).
2. State **purpose** explicitly: inform, persuade, decide, instruct—mixing blurs documents.
3. Teach **precision**: define terms first use—avoid ambiguous pronouns crossing sections (`CSE-270A`).
4. Contrast **clarity vs completeness**—choose depth by reader decision needs not author pride.
5. Introduce **reader constraints**: time, expertise, regulatory—shape structure upfront (`CSE-260`).
6. Ethics: **honest uncertainty** beats false confidence—label unknowns (`CSE-260`).
7. Workshop: rewrite vague paragraph into testable statements—peer swap (`CSE-270A`).
8. Deliverable habit: **one-sentence thesis** per doc section—navigation aid forever.

---

### Lecture 2 — Requirements and specs

**Builds on:** L1 purpose; project settings `CSE-270A` alignment.

**Teachable lines (8):**
1. Separate **functional** vs **non-functional** requirements—tie NFRs to measurable thresholds (`CSE-270A`).
2. Convert wishes into **acceptance criteria**—future tests implied (`CSE-270A`).
3. Use **given/when/then** or equivalent structure—reduce interpretation drift (`CSE-270A`).
4. Manage scope: **explicit non-goals** prevent endless churn (`CSE-270A`).
5. Traceability: requirement IDs referenced in design/tests—cheap professionalism (`CSE-270A`).
6. Ethics: **stakeholder fairness**—who wasn’t interviewed (`CSE-260`).
7. Revise loop: requirements **versioned**—diff narrative matters in disputes (`CSE-270A`).
8. Anti-pattern callout: **“world-class”** adjectives—banned without metrics (`CSE-260`).

---

### Lecture 3 — Design docs

**Builds on:** L2 requirements linkage; engineering decision habits `CSE-260`.

**Teachable lines (8):**
1. Outline standard **design doc skeleton**: context, goals, non-goals, proposal, alternatives (`CSE-270A`).
2. Teach **trade-off tables**: criteria weighted — disagreements become explicit (`CSE-260`).
3. Document **alternatives considered**—future readers understand rejection reasons (`CSE-270A`).
4. Capture **risks + mitigations**—probability/impact lightweight (`CSE-270A`).
5. Embed **open questions** visibly—honesty reduces silent debt (`CSE-270A`).
6. Ethics: **credit** contributors—intellectual generosity (`CSE-260`).
7. Revision hygiene: **decision log** snippet at top—what changed since v1 (`CSE-270A`).
8. Critique workshop: tear down vague doc excerpt—specific fixes enumerated (`COM-120` peer).

---

### Lecture 4 — Diagrams and notation

**Builds on:** L3 architecture communication; clarity from L1.

**Teachable lines (8):**
1. Choose diagram **intent** first—context vs sequence vs deployment—not diagram theater (`CSE-270A`).
2. Teach **box-and-arrow** discipline: legend, directional consistency, labeled trust boundaries (`CSE-240`).
3. Introduce **sequence diagrams** for protocols—happy + failure paths (`CSE-220`).
4. Warn **misleading visuals**: uniform boxes imply uniform risk—annotate criticality (`CSE-270A`).
5. Tooling agnostic: **readable exports**—vector PDF, accessible alt text basics (`CSE-260`).
6. Color caution: accessible palettes—don’t encode meaning by color alone (`CSE-260`).
7. Ethics: diagrams **oversimplify security**—pair with threat notes (`CSE-240`).
8. Exercise: redraw cluttered diagram—reduce nodes 30% storytelling discipline (`CSE-270A`).

---

### Lecture 5 — Experimental reports

**Builds on:** `MTH-210` statistical literacy optional support.

**Teachable lines (8):**
1. Structure experiments: **hypothesis, setup, protocol, results, limitations**—repeatable narrative (`MTH-210`).
2. Teach controls and **confounds** identification—intellectual honesty (`MTH-210`).
3. Display **variability**: error bars, CI mention—point estimates insufficient (`MTH-210`).
4. Separate **results vs interpretation** sections—avoid narrative contamination (`MTH-210`).
5. Document **environment**: hardware, seeds, versions—reproducibility backbone (`CSE-090`).
6. Ethics: **cherry-picking charts** unethical—show full sweep (`CSE-260`).
7. Peer review rubric: clarity, reproducibility, limitation candor (`MTH-210`).
8. Bridge `CSE-350`: ML experiments inherit same skeleton—systems measurement culture (`CSE-350`).

---

### Lecture 6 — Code readability as communication

**Builds on:** coding experience across CS core; style varies by language.

**Teachable lines (8):**
1. Argue APIs are **documentation**—names carry contract promises (`CSE-070`).
2. Teach **intent comments** vs narration—why not what (`CSE-070`).
3. Structure modules for **reader navigation**: shallow dependency trees (`CSE-230`).
4. Error messages as UX writing—actionable guidance (`CSE-260`).
5. Examples in docs tested—**stale snippets** erode trust (`CSE-270B`).
6. Ethics: **TODO(FIXME)** without owner/issue link—cowboy culture critique (`CSE-260`).
7. Review readability checklist—apply to teammate PR excerpt live (`CSE-270A`).
8. Bridge international teams: **simple English** baseline—respect accessibility (`CSE-260`).

---

### Lecture 7 — Peer review and feedback

**Builds on:** team collaboration `CSE-260`; psychological safety framing.

**Teachable lines (8):**
1. Establish review goals: **improve artifact**, not score author—tone norms (`CSE-260`).
2. Teach **actionable comments**: suggest replacement text when possible (`CSE-270A`).
3. Separate **must-fix vs consider**—prioritization reduces overwhelm (`CSE-270A`).
4. Handle disagreement: escalate to **decision record**—document resolution (`CSE-260`).
5. Timeliness: reviews block progress—SLA social contract (`CSE-270B`).
6. Ethics: **identity-aware feedback**—avoid harshness disproportionate to stakes (`CSE-260`).
7. Role-play: harsh comment rewrite—empathy exercise (`COM-120`).
8. Meta: reviewing improves **your** writing—bidirectional skill (`COM-120`).

---

### Lecture 8 — Presentations and demos

**Builds on:** all prior structure skills; `CSE-270B` demo execution.

**Teachable lines (8):**
1. Story arc: **problem → insight → demo → evidence → ask**—compressed narrative (`CSE-270B`).
2. Slides support speaker—**not transcript walls**—one idea/slide heuristic (`CSE-270B`).
3. Demo risk management: **canned video backup**, offline datasets (`CSE-270B`).
4. Live debugging forbidden as plan A—rehearse failure paths (`CSE-270B`).
5. Accessibility: live captions, readable fonts, color contrast (`CSE-260`).
6. Q&A discipline: **repeat question**, admit unknowns—trust rises (`CSE-260`).
7. Ethics: **honest limitations slide**—confidence without hype (`CSE-260`).
8. Timing drills: **reverse pyramid**—key result early for busy exec audience variant (`CSE-270B`).

---

### Lecture 9 — Postmortems and incident narratives

**Builds on:** `CSE-260` reliability culture; `CSE-230` ops context.

**Teachable lines (8):**
1. Template: **impact, timeline, root causes, contributing factors, action items**—blameless tone (`CSE-260`).
2. Teach **five whys** cautiously—avoid stopping at human error cheaply (`CSE-260`).
3. Quantify impact honestly—users affected, duration, data—no minimization (`CSE-260`).
4. Separate **trigger vs root cause**—clarity prevents shallow fixes (`CSE-260`).
5. Action items: **owners + verification**—closing loop mandatory (`CSE-270B`).
6. Ethics: **customer communication** sensitivity—legal/comms coordination (`CSE-260`).
7. Redact **PII/secrets** in shared narratives—security hygiene (`CSE-240`).
8. Practice: rewrite blameful excerpt blameless—group editing (`COM-120`).

---

### Lecture 10 — Portfolio-grade writing

**Builds on:** entire course; career framing `CSE-260`.

**Teachable lines (8):**
1. Turn projects into **case studies**: situation, task, action, result—quantify (`CSE-260`).
2. Show **trade-offs you navigated**—sophistication signal (`CSE-270A`).
3. Curate **public artifacts**: README, design doc excerpts—permission-respecting (`CSE-260`).
4. Avoid **hype adjectives**—replace with metrics (`CSE-260`).
5. Online presence ethics: **accurate titles**, **real authorship** (`CSE-260`).
6. Long-form: blog-quality structure—headings scannable (`COM-120`).
7. Peer portfolio review—rubric clarity/fairness (`COM-120`).
8. Close: communication is **a engineering deliverable**—maintain like code (`CSE-270B`).

---

### Connections

- Prepares students for capstone documentation in `CSE-270A/B` and professional artifacts across the curriculum.
