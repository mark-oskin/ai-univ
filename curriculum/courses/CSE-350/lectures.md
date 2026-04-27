## CSE-350 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — What makes ML “systems-y”

**Builds on:** `CSE-230` distributed services; `CSE-090` measurement; stats literacy `MTH-210` helpful.

**Teachable lines (8):**
1. Contrast **research notebook** vs **production service** requirements—reliability, versioning, rollback (`CSE-230`).
2. Explain **data + model + code** coupling—change in one shifts behavior silently (`CSE-230`).
3. Teach **train/serve skew**: features computed differently offline vs online—classic outage source (`CSE-230`).
4. Highlight **non-determinism**: sampling, GPUs, races—tests must tolerate bounded variance (`MTH-210`).
5. Position **feedback loops**: model changes user behavior—monitoring mandatory (`CSE-260`).
6. Ethics: **optimization targets** embed values—explicit objective functions (`CSE-260`).
7. Preview course pillars: **data**, **training**, **serving**, **ops**, **governance** (`L2–10`).
8. Scope honesty: deep learning theory elsewhere—systems lens here (`CSE-180` optional bridge signals).

---

### Lecture 2 — Data pipelines

**Builds on:** L1 lifecycle; `CSE-230` batch/stream basics.

**Teachable lines (8):**
1. Map pipeline stages: **ingest → validate → clean → featurize → label**—contracts per hop (`CSE-230`).
2. Teach **schema evolution** discipline—backward compatible transforms (`CSE-230`).
3. Explain **lineage**: raw → derived artifacts—reproducibility backbone (`CSE-230`).
4. Introduce **dataset versioning** concepts—checksums + metadata manifests (`CSE-230`).
5. Discuss **label quality**: noise floor bounds performance—measure label inter-rater stats (`MTH-210`).
6. Ethics: **consent + sensitive attributes** handling—privacy engineering (`CSE-240`/`260`).
7. Operational concern: **late data**, **skewed partitions**—timely completeness SLAs (`CSE-230`).
8. Failure modes: silent **schema drift**—monitor counts/uniques distributions (`MTH-210`).

---

### Lecture 3 — Training infrastructure

**Builds on:** `CSE-090` profiling; `CSE-230` clusters.

**Teachable lines (8):**
1. Outline **single-node training** bottlenecks: GPU util, dataloader stalls, disk (`CSE-090`).
2. Introduce **mixed precision** motivation—numerical stability caveats (`CSE-090`).
3. Teach **distributed training** basics: data parallel vs model parallel mental model (`CSE-230`).
4. Discuss **checkpointing**: frequency vs cost—resume story after preemption (`CSE-230`).
5. Address **determinism knobs**: seeds, cudnn benchmarks—trade reproducibility vs speed (`MTH-210`).
6. Cost awareness: **GPU idle time** burn—job scheduling hygiene (`CSE-340` pointer).
7. Ethics: **energy use** transparency—report approximate compute budgets (`CSE-260`).
8. Bridge experiment tracking **L4**—metadata without discipline is landfill (`COM-120`).

---

### Lecture 4 — Experiment tracking and iteration

**Builds on:** L2–3 artifacts; scientific method habits `MTH-210`.

**Teachable lines (8):**
1. Require **experiment IDs** linking code revision, data snapshot, hyperparameters—non-negotiable metadata (`CSE-230`).
2. Teach **metric hygiene**: log train/val/test distinctly—avoid leakage optimism (`MTH-210`).
3. Introduce **hyperparameter search** pragmatics: budgets, early stopping—avoid infinite fishing (`MTH-210`).
4. Discuss **leaderboard culture** pitfalls—overfitting multiple comparisons (`MTH-210`).
5. Visualization discipline: **plot uncertainty**—error bars or repeated seeds (`MTH-210`).
6. Ethics: **p-hacking with extra trials**—pre-register primary metrics when feasible (`CSE-260`).
7. Collaboration: **readable notes** per experiment—future you thanks (`COM-120`).
8. Integrate CI: **smoke train** on tiny data—catch breaks early (`CSE-230`).

---

### Lecture 5 — Evaluation methodology

**Builds on:** `MTH-210` estimation; L4 metrics discipline.

**Teachable lines (8):**
1. Separate **offline vs online** evaluation purposes—different failure modes (`MTH-210`).
2. Teach **confidence intervals / bootstrap** intuition—report uncertainty (`MTH-210`).
3. Discuss **slice evaluation**: demographic/geographic slices—aggregate hides harm (`CSE-260`).
4. Introduce **calibration** concept for probabilistic outputs—trust hinges on it (`MTH-210`).
5. Highlight **distribution shift**: train vs deploy drift—monitoring connects (`L7`).
6. Discuss adversarial-ish **stress tests**: worst-case subsets—robustness mindset (`CSE-240`).
7. Ethics: **evaluation sets** reflecting stakeholders—bias mitigation begins here (`CSE-260`).
8. Operational tie: evaluation harness versioned alongside model artifacts (`CSE-230`).

---

### Lecture 6 — Deployment and serving

**Builds on:** `CSE-230` serving patterns; L5 evaluation acceptance.

**Teachable lines (8):**
1. Contrast **throughput vs latency** objectives—different scaling shapes (`CSE-230`).
2. Teach **batching/dynamic batching** trade-offs—tail latency vs efficiency (`CSE-090`).
3. Explain **model packaging**: formats, signatures, dependencies pinned—reproducible containers (`CSE-230`).
4. Discuss **rollout strategies**: shadow, canary, progressive delivery—tie feature flags (`CSE-340`).
5. Address **hardware acceleration** ops: GPU batching vs CPU quantization paths (`CSE-090`).
6. SLAs: **timeouts** upstream/downstream—graceful fallback policy (`CSE-230`).
7. Ethics: **silent model swaps**—notify dependent teams/users when appropriate (`CSE-260`).
8. Observability hook: **version label** on every prediction log line (`CSE-230`).

---

### Lecture 7 — Monitoring and drift

**Builds on:** L5–6; `MTH-210` statistical tests light touch.

**Teachable lines (8):**
1. Define **data drift** vs **concept drift**—different responses (`MTH-210`).
2. Teach **input distribution monitoring**: histograms, PSI-like intuition—threshold tuning honesty (`MTH-210`).
3. Monitor **label delay** effects—evaluation lag deceives dashboards (`CSE-230`).
4. Explain **model staleness**: scheduled retrain triggers—business cadence alignment (`CSE-260`).
5. Alerting: **symptom-based** (error spikes) vs **cause-based**—noise trade (`CSE-260`).
6. Ethics: **surveillance-feeling monitoring**—minimize raw PII in telemetry (`CSE-240`).
7. Human loop: **escalation when uncertain**—fallback policies transparent (`CSE-260`).
8. Tie **A/B** testing cautiously—ethical review when user-facing (`MTH-210`/`CSE-260`).

---

### Lecture 8 — Reliability and failure modes

**Builds on:** `CSE-230` resilience; L6–7 serving/monitoring.

**Teachable lines (8):**
1. Catalog failures: **bad deploy**, **dependency outage**, **data backlog**, **GPU OOM**—playbooks (`CSE-230`).
2. Teach **fallbacks**: simpler model, cached answer, graceful degrade—explicit product consent (`CSE-230`).
3. Introduce **circuit breakers** on downstream calls—stop cascading pain (`CSE-230`).
4. Discuss **retry storms**—idempotency keys for side effects (`CSE-230`).
5. Backpressure: shed load vs queue growth—latency budgets (`CSE-210`).
6. Testing: **load tests** include model inference tail—profiling realistic (`CSE-090`).
7. Ethics: **silent wrong answers** worse than errors—monitor confidence thresholds (`CSE-260`).
8. Postmortem culture: **blameless** with ML specifics—data + code + ops (`COM-120`).

---

### Lecture 9 — Safety, privacy, and security (overview)

**Builds on:** `CSE-240`; fairness ethics `CSE-260`.

**Teachable lines (8):**
1. Threat model **ML-specific** attacks: **poisoning**, **evasion**, **model stealing**—high level (`CSE-240`).
2. Data minimization for training—**PII** reduction techniques overview (`CSE-240`).
3. Discuss **access controls** on datasets/models—IP + privacy (`CSE-240`).
4. Introduce **adversarial examples** intuition—limits of robustness claims (`CSE-240`).
5. Explain **explainability** promises vs reality—decision support not jurisprudence (`CSE-260`).
6. Regulatory awareness light: **impact assessments** when deploying sensitive domains (`CSE-260`).
7. Vendor/third-party models: **license + telemetry** pitfalls (`CSE-260`).
8. Operational security: **artifact signing**, **tamper-evident logs** (`CSE-230`).

---

### Lecture 10 — Operating ML systems responsibly

**Builds on:** entire course; `CSE-260` stewardship.

**Teachable lines (8):**
1. Institutionalize **model cards / data sheets** lite—documentation artifacts (`COM-120`).
2. Define **governance gates**: who approves deploy in risky domains—accountability (`CSE-260`).
3. Continuous improvement: **periodic audits** of slices + drift—scheduled discipline (`MTH-210`).
4. Education: ML operators need **stats literacy**—invest in training (`MTH-210`).
5. Sunsetting: **deprecation policy** for models—user communication (`COM-120`).
6. Ethics: **automation bias**—humans over-trust scores—UX mitigations (`CSE-260`).
7. Sustainability revisit: **carbon-aware scheduling** optional pointer (`CSE-260`).
8. Close: reliable ML is **systems engineering with uncertainty**—humility as method (`CSE-230`).

---

### Connections

- Complements `CSE-230`, `MTH-210`, `CSE-260`; pairs with security ideas from `CSE-240`.
