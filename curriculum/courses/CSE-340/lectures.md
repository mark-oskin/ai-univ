## CSE-340 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Cloud mental model

**Builds on:** `CSE-220` networking; `CSE-230` distributed intuition.

**Teachable lines (8):**
1. Define **elasticity**: acquire/release capacity quickly vs fixed datacenter provisioning (`CSE-230`).
2. Explain **multi-tenancy**: neighbor noise, noisy neighbors—performance nondeterminism rises (`CSE-090`).
3. Teach **shared fate** awareness: regions/AZ failures normal—design assume outage (`CSE-230`).
4. Compare **CAPEX vs OPEX** framing—cash flow vs agility trade (`CSE-260`).
5. Outline **provider responsibility vs customer responsibility** split—misunderstanding causes breaches (`CSE-240`).
6. Ethics: **vendor lock-in** vs velocity—explicit portability bets (`CSE-260`).
7. Preview global footprint: **latency** to users—physics wins engineering (`CSE-220`).
8. Exercise: map your toy service to regions/AZ mentally—failure isolation narrative.

---

### Lecture 2 — Virtualization and containers (conceptual)

**Builds on:** `CSE-210` processes; OS isolation vocabulary.

**Teachable lines (8):**
1. Contrast **VMs** (hypervisor/hardware virtualization) vs **containers** (shared kernel isolation)—boundary trade-offs (`CSE-210`).
2. Explain **images/layers/immutability**—rebuild/redeploy loop culture (`CSE-230`).
3. Teach **cgroups/namespaces** intuition—what containers actually isolate (`CSE-210`).
4. Discuss **root in container ≠ root on host** confusions—escape classes awareness (`CSE-240`).
5. Cover **images supply chain**: signing, scanning—SBOM pointers (`CSE-230`).
6. Trade-offs: startup time, density, overhead—choose per workload (`CSE-090`).
7. Ethics: **cryptomining via compromised CI**—protect pipelines (`CSE-240`).
8. Bridge orchestration preview **L5**—why Kubernetes exists narrative practical not hype.

---

### Lecture 3 — Networking in the cloud

**Builds on:** `CSE-220`; L1 regions.

**Teachable lines (8):**
1. Teach **VPC concepts**: subnets, routing tables, IGW/NAT—explicit connectivity model (`CSE-220`).
2. Explain **security groups vs NACLs**—statefulness differences practically (`CSE-220`).
3. Introduce **load balancing** tiers: L4 vs L7—health checks necessity (`CSE-230`).
4. Discuss **service discovery**: DNS vs metadata—failure modes (`CSE-230`).
5. Cover **TLS everywhere** defaults—certificate lifecycle automation basics (`CSE-240`).
6. Observability: **VPC flow logs** concept—cost/latency trade (`CSE-230`).
7. Ethics: **open admin ports** epidemic—least exposure discipline (`CSE-240`).
8. Pointer multi-cloud **egress costs**—architecture economics realism (`CSE-260`).

---

### Lecture 4 — Storage in the cloud

**Builds on:** `CSE-330`; `CSE-230` durability patterns.

**Teachable lines (8):**
1. Differentiate **object**, **block**, **file** services—latency/consistency profiles (`CSE-330`).
2. Explain **eventual consistency** S3-class semantics—LIST-after-PUT anomalies awareness (`CSE-230`).
3. Teach **EBS/network disk** variability—benchmark on-instance honesty (`CSE-090`).
4. Discuss **snapshots/replication**—RPO/RTO vocabulary tied to business (`CSE-260`).
5. Introduce **lifecycle policies**: tiering/archive—cost optimization vs retrieval latency (`CSE-330`).
6. Encryption: **KMS-managed keys** concepts—rotation stories (`CSE-240`).
7. Ethics: **misconfigured buckets** exposures—IAM lesson upcoming (`L10`).
8. Exercise: sketch backup/restore drill responsibilities split provider vs team (`CSE-260`).

---

### Lecture 5 — Orchestration (conceptual)

**Builds on:** L2 containers; `CSE-230` desired-state operations.

**Teachable lines (8):**
1. Explain **scheduler** goals: bin-pack vs spread—constraints trade (`CSE-230`).
2. Teach **desired state reconciliation** loops—Kubernetes declarative mindset (`CSE-230`).
3. Discuss **health checks**: liveness vs readiness—probe misuse causes outages (`CSE-230`).
4. Introduce **controllers**: ReplicaSet/Deployment roles—level of abstraction clarity (`CSE-230`).
5. Cover **resources requests/limits**: CPU/memory—OOMKill realities (`CSE-210`).
6. Ethics: **overprivileged RBAC defaults**—least privilege rollout (`CSE-240`).
7. Operational complexity honesty: orchestrators aren’t magic—training debt (`CSE-260`).
8. Pointer GitOps: declarative infra revisioned—traceability wins (`COM-120`).

---

### Lecture 6 — Deployment strategies

**Builds on:** L5 orchestration; reliability practice `CSE-260`.

**Teachable lines (8):**
1. Compare **rolling**, **blue/green**, **canary** deployments—risk vs complexity (`CSE-230`).
2. Teach **feature flags** vs deploy toggles—separate release from visibility (`CSE-230`).
3. Explain **rollback** necessity—immutable artifacts + recorded configs (`CSE-230`).
4. Discuss **database migrations** coordination—expand/contract safe patterns (`CSE-330`).
5. Configuration management: **secrets** separate from images—twelve-factor reinforcement (`CSE-230`).
6. Ethics: **kill switches** for harmful features—operational morality (`CSE-260`).
7. Measurement: **deployment metrics**—lead time, failure rate DORA-style optional pointer (`CSE-260`).
8. Demo mindset: rehearse rollback—confidence improves sleep (`CSE-270B` echo).

---

### Lecture 7 — Reliability engineering in practice

**Builds on:** `CSE-260` SLO themes; `CSE-230` operations.

**Teachable lines (8):**
1. Operationalize **SLIs** (what we measure) → **SLOs** (targets) → error budgets (`CSE-260`).
2. Teach **autoscaling**: metrics-driven vs scheduled—cold start pitfalls (`CSE-230`).
3. Capacity planning: **headroom** for spikes—seasonality awareness (`CSE-260`).
4. Discuss **graceful degradation** patterns: load shed, caching stale—product agreement needed (`CSE-230`).
5. Chaos introduction: **game days** controlled failure injection—safety rails (`CSE-260`).
6. On-call: sustainable rotations—documentation quality matters (`CSE-260`).
7. Ethics: **SLO gaming** harms users—honest measurement culture (`CSE-260`).
8. Bridge observability **L8**—SLOs need telemetry discipline (`CSE-230`).

---

### Lecture 8 — Observability at scale

**Builds on:** `CSE-230` logs/metrics/traces; `COM-120` communication of incidents.

**Teachable lines (8):**
1. Differentiate **logs vs metrics vs traces**—pick per question (`CSE-230`).
2. Structured logging with **correlation IDs** across services—non-negotiable baseline (`CSE-230`).
3. Metrics cardinality explosion caution—cost + performance (`CSE-230`).
4. Sampling strategies for traces—bias awareness honesty (`MTH-210`).
5. Dashboard hygiene: **few actionable charts**—avoid wall of graphs (`COM-120`).
6. Alerting on **symptoms** vs causes—noise kills response quality (`CSE-260`).
7. Ethics: **PII in logs**—scrub defaults (`CSE-240`).
8. Incident response ties: **timeline reconstruction** using traces (`COM-120`).

---

### Lecture 9 — Cost and performance trade-offs

**Builds on:** L1–8 operational reality; `CSE-090` measurement.

**Teachable lines (8):**
1. Read cloud **billing dimensions**: compute, egress, requests—surprises named (`CSE-260`).
2. Teach **rightsizing**: metrics-driven downsizing vs vanity large instances (`CSE-090`).
3. Discuss **caching economics**: hit ratio vs staleness operational policy (`CSE-330`).
4. Address **egress-heavy architectures** pitfalls—multi-region data gravity (`CSE-220`).
5. Autoscaling cost feedback loops: aggressive scale-up bills—guardrails (`CSE-260`).
6. Sustainability note: **energy proportionality** and **unused capacity** guilt realism (`CSE-260`).
7. Ethics: **cost vs safety** fights—document decisions when money wins (`CSE-260`).
8. Exercise: TCO sketch for toy architecture—communication artifact not accounting precision.

---

### Lecture 10 — Secure cloud foundations

**Builds on:** `CSE-240`; IAM topics; entire course assumptions.

**Teachable lines (8):**
1. Teach **IAM** pillars: identities, policies, roles—deny-by-default posture (`CSE-240`).
2. Explain **short-lived credentials** preference over static keys—rotation hygiene (`CSE-240`).
3. Cover **secrets management** services—avoid env var sprawl (`CSE-230`).
4. Discuss **network segmentation** with private subnets, egress control—defense depth (`CSE-220`).
5. Introduce **cloud audit logs**—tamper-evident accountability (`CSE-240`).
6. Supply chain: **artifact signing**, **verified builds**—continuity with `CSE-230`.
7. Ethics: **misconfigurations** dominate breaches—checklist culture beats hero scanning (`CSE-260`).
8. Close: **shared responsibility model** exam—students restate in own words accountability (`COM-120`).

---

### Connections

- Builds on `CSE-220`/`CSE-230`; complements `CSE-330` and professional practice `CSE-260`.
