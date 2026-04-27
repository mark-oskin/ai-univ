## CSE-270B — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Execution plan and milestones

**Builds on:** `CSE-270A` charter, architecture, scope agreements—student-owned docs assumed current.

**Teachable lines (8):**
1. Reconcile **`CSE-270A` artifacts** with execution reality—diff vs wishful bullets honestly.
2. Confirm **success metrics** remain measurable—adjust with advisor if evidence changed (`COM-120`).
3. Build **integration milestone sequence**: smallest vertical slices first—reduce merge thrash (`CSE-230`).
4. Assign **ownership matrix**: modules + backups—bus factor mitigation (`CSE-260`).
5. Establish **weekly demo ritual** artifact—even incremental smoke builds matter psychologically.
6. Risk refresh: escalate **schedule-critical unknowns**—kill/pivot decisions early kindness.
7. Ethics: avoid **death march** signals—communicate overload early (`CSE-260`).
8. Deliverable: **execution punch list** linked from README—living document discipline.

---

### Lecture 2 — Testing and verification at scale

**Builds on:** `CSE-270A` quality plan; integration-heavy term.

**Teachable lines (8):**
1. Expand **integration tests** beyond happy path—failure injection at seams (`CSE-210`).
2. Teach **test data hygiene**: synthetic vs anonymized real—legal/ethical boundaries (`CSE-260`).
3. Pursue **determinism**: hermetic deps, pinned seeds—flake triage playbook (`CSE-110`).
4. Introduce **contract tests** across services/modules—prevent silent drift (`CSE-230`).
5. Performance verification: **load scripts** reproducible—store alongside code (`CSE-090`).
6. Coverage honesty: **meaningful asserts** > percentage theater—mutation testing optional pointer.
7. Accessibility regression: smoke suite—must-not-break list (`CSE-260`).
8. Artifact: **CI dashboard** screenshot weekly—transparency habit for mentors.

---

### Lecture 3 — Performance and capacity planning (intro)

**Builds on:** `CSE-090` profiling; systems performance intuition.

**Teachable lines (8):**
1. Frame **benchmark methodology**: warmups, iterations, reporting variance—honest numbers (`MTH-210`).
2. Separate **CPU vs wall vs I/O** bound diagnoses—profiler workflow recap (`CSE-090`).
3. Teach **capacity estimate**: requests × cost/request—order-of-magnitude sanity (`CSE-340` optional cloud).
4. Discuss **tail latency**: p95/p99 targets from requirements—optimize tails not averages only (`CSE-330`).
5. Scaling paths: vertical vs horizontal—trade-offs named (`CSE-230`).
6. Cost awareness: dollars sometimes constraint—tie to budgets (`CSE-260`).
7. Ethics: **performance vs fairness**—don’t optimize for benchmarks that harm users (`CSE-260`).
8. Deliverable: **performance memo** with graphs + bottleneck narrative—documentation counts.

---

### Lecture 4 — Reliability engineering basics

**Builds on:** `CSE-260` reliability themes; production-like expectations.

**Teachable lines (8):**
1. Enumerate **failure modes** specific to project—network, disk, humans, dependencies (`CSE-230`).
2. Design **graceful degradation**: feature flags, cached stale reads—explicit product consent (`CSE-260`).
3. Backup/restore: **game-day script** executed once—evidence artifact not belief (`CSE-260`).
4. Timeout/retry discipline: exponential backoff + jitter—thundering herd prevention (`CSE-220`).
5. Idempotency keys for critical operations—double-submit safety (`CSE-230`).
6. Monitoring hook: **SLO sketch** even if informal—error budget intuition (`CSE-260`).
7. Ethics: **degraded UX copy** transparent—honesty beats silent failure vibes (`COM-120`).
8. Exit: updated **runbook** section—on-call for demo week imagined seriously.

---

### Lecture 5 — Security review

**Builds on:** `CSE-270A` security appendix; `CSE-240`.

**Teachable lines (8):**
1. Refresh **threat model** against implemented reality—diagram drift happens (`CSE-240`).
2. Secrets audit: grep history risks—rotate if leaked patterns—tooling pointers (`CSE-230`).
3. Validate **authZ** on every sensitive endpoint—automated tests for negative cases (`CSE-240`).
4. Dependency audit: **CVE scan** gate—upgrade path documented (`CSE-230`).
5. Transport security: TLS everywhere applicable—mixed content vigilance (`CSE-240`).
6. Privacy check: logs/traces scrub—PII leakage exercises (`CSE-260`).
7. Responsible disclosure rehearsal: **contact vector** if vuln found—professional habit (`CSE-260`).
8. Deliverable: **security delta doc** since `270A`—CVEs closed, threats mitigated mapping.

---

### Lecture 6 — Observability and debugging production-like systems

**Builds on:** `CSE-230` distributed basics; logging discipline.

**Teachable lines (8):**
1. Triad clarity: **logs vs metrics vs traces**—choose per failure mode (`CSE-230`).
2. Structured logging fields: **request ids** correlation—grep-friendly (`COM-120`).
3. Metrics: RED/USE style framing optional—latency/error/saturation intuition (`CSE-260`).
4. Dashboards: **few meaningful charts** vs wall of graphs—signal discipline (`COM-120`).
5. Alerting: actionable alerts only—symptom-based triggers (`CSE-260`).
6. Debugging workflow: hypothesize → instrument minimally → verify—scientific stance (`CSE-090`).
7. Ethics: **PII in traces** toggle—default safe (`CSE-260`).
8. Artifact: **observability screenshot pack** + explanation—demo readiness proof.

---

### Lecture 7 — UX and human factors (project dependent)

**Builds on:** `COM-120`; inclusive design `CSE-260`.

**Teachable lines (8):**
1. Define **primary user journeys** map—three flows maximum clarity (`COM-120`).
2. Error messaging pass: **what happened / why / next step** template (`CSE-260`).
3. Onboarding walkthrough ≤5 minutes—attention economy realism (`COM-120`).
4. Accessibility sweep: keyboard + screen reader smoke—document gaps honestly (`CSE-260`).
5. Visual hierarchy sanity check—consistent components beat bespoke chaos (`COM-120`).
6. Ethics: avoid **dark patterns** even if metrics tempt—explicit non-goals revisit (`CSE-260`).
7. Gather **targeted feedback** sessions—structured script not open venting (`COM-120`).
8. Deliverable: **UX changelog** since beta—shows iteration discipline for final report.

---

### Lecture 8 — Deployment and release engineering

**Builds on:** `CSE-270A` workflow; infra choices per project.

**Teachable lines (8):**
1. Describe **environments**: dev/stage/prod parity goals—reduce “works on laptop” (`CSE-340` concepts).
2. Teach **configuration**: secrets separate from parameters—twelve-factor baseline (`CSE-230`).
3. Release strategies: **rolling/canary** intuition—rollback button mandatory (`CSE-340`).
4. Database migrations discipline: backwards compatible steps—expand/contract pattern named (`CSE-330`).
5. Artifact signing / checksum where applicable—supply chain seriousness (`CSE-240`).
6. Monitoring tied to releases: **deployment markers** on graphs optional pointer (`CSE-230`).
7. Ethics: **production data** boundaries—never demo real PII inadvertently (`CSE-260`).
8. Deliverable: **release checklist** executed once before final demo—paper trail counts.

---

### Lecture 9 — Final demo rehearsal + documentation freeze

**Builds on:** all prior execution artifacts.

**Teachable lines (8):**
1. Script **demo narrative**: hook → problem → solution → evidence → reflection (`COM-120`).
2. Prepare **failure contingencies**: fallback video, offline dataset—professional resilience (`COM-120`).
3. Freeze **documentation tree**: README install verified on clean machine—reproducibility gate (`COM-120`).
4. Final report outline alignment: figures pulled from real metrics—not fictional (`MTH-210`).
5. Video demo optional: lighting/audio checklist—accessibility captions (`COM-120`).
6. Team roles during Q&A—single spokesperson dangerous—rotate expertise (`COM-120`).
7. Emotional hygiene: rehearse **honest limitations** slide—credibility wins (`CSE-260`).
8. Exit: **demo readiness review** signed off—binary done criterion.

---

### Lecture 10 — Postmortem and reflection

**Builds on:** entire capstone arc.

**Teachable lines (8):**
1. Run blameless **postmortem**: timeline, contributing factors—no individual scapegoats (`CSE-260`).
2. Quantify outcomes vs original success criteria—honest variance analysis (`COM-120`).
3. Capture **learning transfers**: specific skills strengthened—portfolio sentences concrete (`COM-120`).
4. Discuss **technical debt ledger**: what you’d refactor with another month—prioritized realism.
5. Maintenance/handoff plan: archival, licensing, issue tracker state—stewardship (`CSE-260`).
6. Personal reflection: **role growth** evidence—communication, leadership, debugging maturity (`COM-120`).
7. Ethics: **impact truthfulness** in résumé bullets—no metric inflation (`CSE-260`).
8. Close loop: feedback to **`CSE-270A`** instructors—course improvement virtuous cycle optional survey.

---

### Connections

- Consolidates skills from: systems (`CSE-210/220/230`), security (`CSE-240`), communication (`COM-120`), professional practice (`CSE-260`).
