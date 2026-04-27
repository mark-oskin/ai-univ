## CSE-270A — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Capstone expectations and project selection

**Builds on:** *Assumes:* completion of core systems/software sequences per catalog; readiness to integrate skills.

**Teachable lines (8):**
1. Translate catalog **learning outcomes** into **team-specific success criteria**—measurable sentences.
2. Teach **scope triage**: must-have vs nice-to-have—explicit deferral lists reduce thrash.
3. Define **demoability**: executable artifact + scenario script—forces integration thinking early.
4. Discuss **feasibility spikes**: unknown tech risks identified week one—not month eight surprises.
5. Align **mentor/advisor cadence**: agenda-driven meetings—student-owned prep (`COM-120`).
6. Ethics: **honest pitch**—do not promise AGI sci-fi—trust requires calibration (`CSE-260`).
7. Risk register seed: legal/data constraints flagged before build—privacy/security hooks (`CSE-240`).
8. Exit criterion: signed **project charter** artifact—problem, users, constraints, milestones.

---

### Lecture 2 — Problem framing and users

**Builds on:** L1 charter direction.

**Teachable lines (8):**
1. Separate **problem**, **solution sketch**, **evidence of pain**—avoid jumping to APIs day one.
2. Identify **stakeholders**: primary users, operators, impacted non-users—justice check inclusion.
3. Teach lightweight **interview/survey** habits—biased questions workshop fixed live.
4. Document **contextual inquiry** notes → themes → requirements—traceability discipline.
5. Capture **constraints**: hardware, offline, latency budgets—non-functional equals first-class (`CSE-210`).
6. Discuss **ethical boundaries**: surveillance, addictive patterns—explicit non-goals list (`CSE-260`).
7. Mini-bridge: translate themes into **user stories + acceptance hints**—feeds L3.
8. Deliverable: **problem brief** revision—single source of truth link from charter.

---

### Lecture 3 — Requirements and acceptance tests

**Builds on:** L2 stakeholder evidence.

**Teachable lines (8):**
1. Contrast **functional** vs **non-functional** requirements—tie NFRs to measurable thresholds.
2. Turn requirements into **acceptance tests**—executable criteria beat aspirations (`COM-120`).
3. Introduce **traceability matrix**: requirement ↔ tests ↔ risks—cheap audit trail.
4. Discuss **ambiguous adjectives**: “fast”, “scalable”—replace with SLIs/SLOs vocabulary (`CSE-260` L8 echo).
5. Manage **changing requirements**: versioning, stakeholder sign-off rituals—controlled churn.
6. Security/privacy insert: **data categories** enumerated—drives handling procedures (`CSE-240`).
7. Exercise: rewrite three vague bullets into **testable** statements—peer review swaps.
8. Artifact: **requirements doc v1** frozen with explicit open questions section—honesty valued.

---

### Lecture 4 — Architecture 101 for capstones

**Builds on:** L3 requirements; systems courses (`CSE-210`/`220`/`230`) as skill substrate.

**Teachable lines (8):**
1. Define **architecture** as major decisions costly to reverse—document rationale not only diagram.
2. Teach **module boundaries**: APIs between components—single responsibility heuristic.
3. Explain **data flow** and **trust boundaries**—explicit attacker assumptions (`CSE-240`).
4. Dependency hygiene: **pin versions**, minimize fan-in—supply chain realism (`CSE-230`).
5. Sketch **deployment unit**: binary/service/container—ties operational story early (`CSE-340` optional).
6. Capture **alternatives considered**—ADR-lite discipline (`CSE-260` L6 echo).
7. Misconception bust: diagrams ≠ architecture—**invariants** text matters (`COM-120`).
8. Milestone: **architecture review deck** + risks—peers poke holes kindly.

---

### Lecture 5 — Risk-driven planning

**Builds on:** L1 feasibility; L4 architecture unknowns.

**Teachable lines (8):**
1. Build **risk register**: likelihood, impact, mitigation owner, due date—living document.
2. Prioritize **technical spikes** on schedule critical path—parallelize safe experiments only.
3. Teach **schedule realism**: buffers for integration, illness, toolchain surprises—humane planning.
4. Introduce **milestone slicing**: vertical increments delivering user-visible value—avoid big bang.
5. Discuss **dependency risks**: teammate availability, external APIs—fallback plans explicit.
6. Ethics: **demo-or-die culture** critique—psychological safety still ships (`CSE-260`).
7. Metrics: simple **burn-up** of risks closed vs opened—visibility without agile dogma wars.
8. Artifact: updated **project plan** with mitigation tasks actually assigned—not aspirational bullets.

---

### Lecture 6 — Prototyping and iteration

**Builds on:** L5 risks; minimal `CSE-090` measurement attitude.

**Teachable lines (8):**
1. Separate **prototype purpose**: learn unknown vs wow investors—different fidelity choices.
2. Teach **throwaway prototypes** labeling—prevent accidental production sediment.
3. Instrument prototypes: **logs/timers** early—evidence beats intuition (`CSE-090`).
4. Iterate loop: hypothesis → prototype → observe → decide—science-shaped (`MTH-210` optional).
5. Manage **technical debt consciously**: typed TODO with ticket link—visibility discipline.
6. UX alignment: clickable flows before pixel polish—direction before decoration (`COM-120`).
7. Parallelism cautions: merge conflicts explode—coordination rituals (`CSE-260` L6).
8. Checkpoint: **prototype review** outcomes captured as decisions—feed requirements updates.

---

### Lecture 7 — Engineering workflow

**Builds on:** prior team courses; integration with capstone execution (`CSE-270B` preview).

**Teachable lines (8):**
1. Define **branching strategy** appropriate to team size—simple trunk-based preferred default.
2. Require **CI** gates: build, tests, lint—green mainline culture (`CSE-230` patterns echo).
3. Teach **code review** throughput: ≤24h turnaround SLA social contract—blocked work visible.
4. Versioning: **semver** for libraries vs product marketing versions—communicate breakage (`COM-120`).
5. Release cadence: weekly **demo builds** artifact—even if rough—integration forcing function.
6. Documentation: **living README** + **runbook stub**—onboarding future teammates (`CSE-260` L8).
7. Conflict resolution: integrate **design conflicts** via ADRs—not hallway rumors (`CSE-260`).
8. Deliverable: **workflow doc**—how we work in this repo—new member path under 30 minutes goal.

---

### Lecture 8 — Quality plan

**Builds on:** L3 acceptance tests; L7 workflow.

**Teachable lines (8):**
1. Compose **testing pyramid**: unit/integration/e2e proportions tuned to project reality—no religion.
2. Teach **deterministic tests**: seeds, clocks, fixtures—flakes erode trust (`CSE-110` mindset).
3. Introduce **performance budgets**: latency/memory ceilings tied to requirements (`CSE-090`).
4. Reliability basics: **chaos-lite** experiments optional—fault injection tabletop (`CSE-260` L8).
5. Security testing insert: **basic adversarial scenarios** aligned to threat model (`CSE-240`).
6. Accessibility checks: CI automated plus manual smoke—acceptance gate (`CSE-260` L2 echo).
7. Define **definition of ready/done** for tasks—shared operational definitions reduce debate.
8. Artifact: **quality strategy page** linked in repo—living checklist through term.

---

### Lecture 9 — Security and privacy checklist

**Builds on:** L4 boundaries; `CSE-240` fundamentals.

**Teachable lines (8):**
1. Run **STRIDE-lite** brainstorm on capstone diagram—assets and adversaries explicit.
2. Enumerate **secrets**: keys in env/Vault—not repo—rotation story sketched (`CSE-230`).
3. Data handling: **classification**, retention, deletion path—tie to privacy promises (`CSE-260` L3).
4. Authentication/authorization sanity: session fixation, IDOR attempts—think adversarially (`CSE-240`).
5. Dependencies: review **critical libs**, enable alerts—supply chain hygiene (`CSE-230`).
6. Incident tabletop: **who do we call** if breach—contacts list stub (`CSE-260` L4).
7. Ethics: proportionality—don’t airport-security theatrics; fix highest risks first honesty.
8. Deliverable: **security appendix** to architecture doc—non-empty, dated, signed by team review.

---

### Lecture 10 — Design review

**Builds on:** L4 architecture; L8–9 quality/security posture.

**Teachable lines (8):**
1. Structure review: **problem recap → demo → architecture → risks → Q&A**—respect audience time (`COM-120`).
2. Teach receiving feedback: **triage** into must-fix vs later—avoid defensive reflex (`CSE-260`).
3. Decide **scope freeze criteria**: what changes require advisor approval—prevent endless pivot.
4. Capture action items as **tracked issues**—review isn’t theater without follow-through.
5. Align on **demo script rehearsal** expectations heading into `CSE-270B`.
6. Documentation freeze guidance: **single canonical doc set** links—avoid wiki sprawl (`COM-120`).
7. Emotional angle: celebrate **progress truthfully**—avoid hype inflation (`CSE-260` L10).
8. Transition: explicit **handoff checklist** to execution term—ownership + artifacts listed (`CSE-270B`).

---

### Connections

- Leads into: `CSE-270B` execution and hardening.
