## CSE-260 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — What “professional” means in engineering

**Builds on:** *Assumes:* students ship software in teams (`CSE-000`, project courses); no philosophy prerequisite.

**Teachable lines (8):**
1. Define **professionalism** as accountable judgment under constraints—not credential theater.
2. Map **responsibility** across roles: individual, team, org, society—no single villain narrative.
3. Introduce **ethical frameworks** lightly: consequences, duties, virtues—as lenses, not contests.
4. Discuss **incentives**: metrics, bonuses, deadlines—why good people still produce harm.
5. Separate **law** vs **ethics** vs **best practice**—different compliance shapes.
6. Practice case triage: **stakeholders** list for a simple feature—who wins/loses (`CSE-240` preview).
7. Establish **discussion norms**: good faith, critique systems not people, cite evidence.
8. Assign reflection: identify one past project trade-off—what was optimized, what was neglected.

---

### Lecture 2 — Accessibility as engineering

**Builds on:** L1 (accountability); user-facing software experience.

**Teachable lines (8):**
1. Frame accessibility as **non-negotiable quality attribute**, not charity—legal + moral + practical.
2. Outline **WCAG** pillars—perceivable, operable, understandable, robust—student-friendly gloss.
3. Teach **keyboard navigation**, **focus order**, **labels**—fixes that prevent entire classes of exclusion.
4. Demonstrate **color/contrast** limits—never rely on color alone for meaning.
5. Cover **screen reader** semantics: landmarks, headings, ARIA when native HTML insufficient.
6. Embed **testing**: automated checks plus manual flows—tools catch ~30% class of issues honesty.
7. Operationalize **accessibility acceptance criteria** alongside functional requirements (`COM-120` tie).
8. Ethics: **undue burden** excuses—budget time like any other reliability work (`CSE-270A` planning echo).

---

### Lecture 3 — Privacy-by-design

**Builds on:** L1; data handling touchpoints from `CSE-240`.

**Teachable lines (8):**
1. Define **privacy** as constrained processing—distinct from confidentiality controls alone.
2. Apply **data minimization**: collect/deposit only fields justified by concrete use cases.
3. Explain **purpose limitation**: reuse requires new lawful basis—engineering implications on schemas.
4. Discuss **telemetry trade-offs**: diagnostics vs surveillance—explicit sampling and retention caps.
5. Teach **logging hygiene**: redact secrets/PII by default—prevent irreversible leaks.
6. Introduce **privacy reviews** beside threat models—pair security with data ethics.
7. Clarify **consent realism**: UX dark patterns invalidate ethical claims—professional refusal stance.
8. Bridge international awareness: regimes differ—**build adaptable policy hooks**, not hard-coded myths.

---

### Lecture 4 — Security culture (bridge)

**Builds on:** L3 privacy; `CSE-240` vocabulary.

**Teachable lines (8):**
1. Define **secure defaults**: deny-all, fail closed, least privilege at install—not “flip later.”
2. Teach **assume breach**: detection/response readiness vs pure prevention fantasy.
3. Outline **incident readiness**: roles, comms templates, legal/compliance triggers—before panic.
4. Introduce **security champions** model in teams—distributed expertise beats heroics.
5. Discuss **psychological safety** for reporting vulnerabilities—blameless postmortems preview (`L10` themes).
6. Tie **supply chain** hygiene: dependency updates, provenance—shared fate (`CSE-230` pointer).
7. Ethics: **bug bounties** vs **researcher harassment**—coordinate disclosure norms professionally.
8. Reinforce measurement: **SLIs for security posture** (patch age, MFA coverage)—boring metrics matter.

---

### Lecture 5 — IP and licensing

**Builds on:** L1 ethics foundations; students shipping code artifacts.

**Teachable lines (8):**
1. Sketch **copyright**—expression protection; what it does **not** cover (ideas/algorithms broadly).
2. Summarize **patents**—disclosure for limited monopoly—software patent controversies named lightly.
3. Explain **trade secrets**—reasonable protection efforts; NDAs in industry context.
4. Navigate **OSS licenses**: permissive vs copyleft—obligations actually matter at distribution.
5. Teach **license compatibility** mental model—cannot stack incompatible copyleft blindly.
6. Compliance workflow: **SBOM** + attribution files—boring artifacts prevent lawsuits (`CSE-230` builds).
7. Ethics: **extractive reuse** without attribution—harm to maintainers; professionalism standard.
8. When uncertain: **ask legal**—engineering judgment defers on legal conclusions—humility explicit.

---

### Lecture 6 — Working in teams

**Builds on:** L1 incentives; collaboration in project courses.

**Teachable lines (8):**
1. Compare **ownership models**: DRI, CODEOWNERS, rotations—clarity beats hero bottlenecks.
2. Establish **code review norms**: kind, specific, timely—reviews as teaching moments.
3. Introduce **decision records** (ADR): context, decision, consequences—cheap institutional memory.
4. Run **meeting hygiene**: agendas, notes, actions—respect time as cost surface.
5. Discuss **async communication** discipline: durable links, summaries, no “read my DMs only” culture.
6. Handle **conflict**: assume misalignment before malice—escalation ladders not ambush.
7. Diversity note: **inclusion** improves review quality—listen for who is interrupted (`COM-120` reinforcement).
8. Tie to **capstone** success: interfaces between people like interfaces between modules—design both.

---

### Lecture 7 — Product thinking without hype

**Builds on:** L6 teamwork; capstone framing `CSE-270A`.

**Teachable lines (8):**
1. Separate **problem discovery** from solution love—verify pain before velocity.
2. Teach **requirements** elicitation interviews—open questions + follow-ups; avoid selling in questions.
3. Define **metrics** vs **guardrails**: optimization targets vs harm limits—both need owners.
4. Critique **vanity metrics**: signups without retention, CPU without tail latency story.
5. Introduce **hypothesis-driven** iterations: falsifiable next step—scientific stance (`MTH-210` bridge).
6. Discuss **ethical product choices**: engagement maximization vs wellbeing—explicit trade-offs.
7. UX honesty: **accurate progress**, **clear errors**—trust asset (`CSE-240` usable security echo).
8. Deliverable mindset: **decisions documented** beats slides—artifacts ship (`COM-120`).

---

### Lecture 8 — Reliability and operations

**Builds on:** L4 security culture; systems courses context.

**Teachable lines (8):**
1. Define **SLI → SLO → error budget** chain—plain language examples (latency/availability).
2. Explain **on-call** as sustainable only with **runbooks**, rotations, humane paging policies.
3. Teach **postmortems** without blame—timeline, contributing factors, corrective actions tracked.
4. Discuss **backups**: untested restores are imaginary—game-day drills named professionally.
5. Cover **graceful degradation**: partial features vs total outage—design intent explicit.
6. Introduce **capacity planning** realism: seasonality, launch spikes—tie to budgets (`CSE-340` cloud costs echo).
7. Ethics: **toil** burnout—automate ethically, staff adequately—operations is not “other people.”
8. Bridge `CSE-270B`: operations plan is part of **definition of done**.

---

### Lecture 9 — Experimentation and evaluation

**Builds on:** L7 metrics; `MTH-210` statistical literacy optional support.

**Teachable lines (8):**
1. Position **A/B tests** as engineering experiments—hypothesis, randomization, ethics review sometimes.
2. Teach **pitfalls**: peeking, Simpson’s paradox, network effects—numbers lie by omission.
3. Introduce **confidence intervals** voice: uncertainty display beats point estimate worship.
4. Discuss **user studies** lightly: qualitative complements quant—small-n depth value.
5. Warn **surveillance metrics**: always-on experiments and privacy—minimize collection (`L3`).
6. Reproducibility: **experiment pre-registration** culture in mature orgs—optional advanced reading.
7. Decision rule: ship when **guardrails pass** AND **effect worth cost**—two-key mental model.
8. Connect to **`CSE-350`**: offline/online evaluation alignment—ML adds drift complexity pointer.

---

### Lecture 10 — Portfolio and stewardship

**Builds on:** L1–9 integrated practice.

**Teachable lines (8):**
1. Teach **impact narratives**: problem → constraints → actions → measurable outcomes—no fluff adjectives.
2. Demonstrate **honest limitation** sections—credibility rises when risks named (`COM-120`).
3. Discuss **long-term maintenance**: deprecation policies, migration guides—kindness to dependents.
4. Outline **public writing** responsibly: avoid leaking internals—review before publish (`CSE-240`).
5. Stewardship: **handoff docs**, **bus factor reduction**—professional gift to future you/team.
6. Career framing: **networks** via sustained contributions—not transactionalLinkedIn spam caricature avoided.
7. Ethics: **credential honesty**—accurate titles, accurate authorship—trust compounds slowly.
8. Close: professionalism is **repeatable integrity**—course aims habits, not one-off heroics.

---

### Connections

- Complements: `COM-120`, `CSE-240`, `CSE-230`; prepares for capstone execution (`CSE-270A/B`).
