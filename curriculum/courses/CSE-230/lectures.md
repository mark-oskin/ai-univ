## CSE-230 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Why distributed is different

**Builds on:** `CSE-210` (processes, kernel); `CSE-220` (messages, latency).

**Teachable lines (8):**
1. Contrast **fail-stop single machine** intuition with **partial failure** in distributed systems.
2. Explain why **latency has a floor**: speed of light, serialization, queueing—cannot “optimize away” naively.
3. Introduce **network partitions** as a real outcome, not only total crashes.
4. Present **timeouts** as explicit policy choices trading detection speed vs false positives.
5. Position **retries with idempotency** as the basic reliability loop—pitfalls preview L7–9.
6. Map **end-to-end argument** to responsibility boundaries (services vs network).
7. Ethics: **blameless postmortems** culture pointer (`COM-120`, `CSE-260`).
8. Exercise: sketch a failure timeline where one dependency stalls everything without timeouts.

---

### Lecture 2 — Time and ordering

**Builds on:** L1 (partial failure, async messaging).

**Teachable lines (8):**
1. Explain why **wall clocks lie** across machines—clock skew and leap seconds at high level.
2. Introduce **happens-before** as the workable partial order for causality stories.
3. Present **logical clocks** (Lamport) as counting causality hints—not wall time.
4. Compare **total order vs causal order** requirements for different features.
5. Discuss **vector clocks** intuition for detecting concurrency—proof depth optional.
6. Tie to **event sourcing** logs ordering consumer views (`CSE-330` bridge).
7. Warn **“latest write wins”** conflict resolution dangers in databases L3-style.
8. Exercise: order events from three processes given partial logs—find concurrent pairs.

---

### Lecture 3 — Consistency models

**Builds on:** L2 (ordering); students need basic DB usage literacy.

**Teachable lines (8):**
1. Define **linearizability** as strong single-copy register behavior across replicas—client-observable contract.
2. Contrast **serializability** (transactions) vs **linearizability** (single ops)—don’t conflate casually.
3. Explain **eventual consistency** as a family—not one behavior; needs invariants stated explicitly.
4. Give **client anomaly** examples: stale reads, lost updates, split brain UI symptoms.
5. Present **read-your-writes / monotonic reads** session guarantees vocabulary.
6. Discuss **CRDT** direction as “math-tamed eventual” preview optional enrichment.
7. Ethics: marketing “strong consistency” claims—verify definitions (`CSE-260`).
8. Bridge **DB isolation levels** vs distributed consistency (`CSE-330`).

---

### Lecture 4 — Replication basics

**Builds on:** L3 (what clients should observe).

**Teachable lines (8):**
1. Compare **primary/backup** vs **multi-primary** replication fault models honestly.
2. Explain **quorum** read/write sets **N, R, W** trade durability vs availability vs staleness.
3. Walk a **simple quorum write** scenario—what happens when a node is missing.
4. Discuss **hinted handoff / read repair** as mechanisms healing divergence—names only at intro depth.
5. Introduce **leader election** need—pointer L6 deeper.
6. Exercise: pick **R,W** for a scenario (low read latency vs durability) and justify.
7. Security: **Byzantine** vs crash-stop assumptions—scope carefully (`CSE-240` advanced).
8. Preview **consensus** as making replication behave like one logical log L5.

---

### Lecture 5 — Consensus (conceptual core)

**Builds on:** L4 (replication needs agreed ordering).

**Teachable lines (8):**
1. State the **consensus problem**: agree on a value despite failures—why not trivial.
2. Present **FLP** impossibility headline—limits asynchronous models—avoid proof rabbit hole unless course demands.
3. Explain **Paxos roles** (proposer/acceptor/learner) as vocabulary—full run optional animation.
4. Teach **Raft** as pedagogically smoother: leader election + log replication narrative.
5. Discuss **commit safety** vs **availability** during partitions—ties L1 CAP lens responsibly.
6. Exercise: step through a small Raft scenario with one follower slow—what client observes.
7. Bridge **etcd/Zookeeper** use cases configuration coordination practically.
8. Ethics: **operational complexity** of consensus systems—humility in adoption (`CSE-260`).

---

### Lecture 6 — Fault tolerance patterns

**Builds on:** L5 (leaders, leases).

**Teachable lines (8):**
1. Explain **leases** as time-bounded ownership reducing split-brain if clocks disciplined enough—still imperfect.
2. Present **failure detectors** imperfect accuracy/completeness tradeoffs—eventually φ-accrual pointer optional.
3. Discuss **membership changes** why joint consensus tricky—leave as advanced reading.
4. Introduce **gossip** protocols for scalable membership/health dissemination high level.
5. Tie **backpressure** as fault containment—don’t overload peers (`CSE-220` congestion echo).
6. Exercise: identify single points of failure in a toy architecture diagram.
7. Preview **chaos engineering** discipline injecting faults intentionally mature orgs (`CSE-340`).
8. Safety: **split brain writes** data corruption stories—why monitors matter operations reality.

---

### Lecture 7 — Distributed transactions (overview)

**Builds on:** L3–5 (consistency + replication context).

**Teachable lines (8):**
1. Present **2PC** coordinator failure blocking classic problem—why operators fear it.
2. Compare **per-partition serializability** vs **global transactions** costs realistically.
3. Introduce **Sagas** compensating workflows—eventual business invariants not ACID all-the-things.
4. Discuss **outbox pattern** reliable messaging vs dual-write hazards (`CSE-330` bridge).
5. Outline **Spanner-like** TrueTime external clock assumptions scope honesty advanced optional.
6. Exercise: design a saga for a trip booking story with compensation steps enumerated.
7. Ethics: **financial correctness** claims—legal/compliance reality beyond CS courses (`CSE-260`).
8. Preview **exactly-once** semantics marketing vs engineering truthfulness (`COM-120` precision).

---

### Lecture 8 — Storage systems preview

**Builds on:** L4–7 (logs, ordering); `CSE-210` FS preview helpful.

**Teachable lines (8):**
1. Motivate **log-structured storage** append-only advantages recovery replay narrative.
2. Explain **compaction** necessity read amplification tradeoffs pointer `CSE-330` deep dive.
3. Introduce **LSM vs B-tree** headline trade-offs write amplification vs read latency qualitative charts.
4. Discuss **distributed file/object** naming consistency briefly using L3 vocabulary (not one global model fits all).
5. Explain **write-ahead logging** as crash-recovery backbone—shared pattern across DB/FS-like systems (`CSE-330`).
6. Outline **secondary indexes** maintenance costs in replicated logs—async projection story.
7. Tie **checkpointing snapshots** balancing replay length vs restore time operational knob.
8. Ethics: **durability claims** (“fsync”)—verify semantics per system (`COM-120` honesty).

---

### Lecture 9 — Observability and debugging

**Builds on:** `CSE-220` telemetry preview; systems debugging maturity.

**Teachable lines (8):**
1. Separate **logs vs metrics vs traces** by the questions each answers best.
2. Use **correlation IDs** to stitch requests across services—propagation discipline.
3. Discuss **trace sampling** as an overhead/fidelity trade-off—never “free.”
4. Read **distributed traces** cautiously: async gaps, missing instrumentation, clock skew.
5. Outline **incident response**: detect → triage → mitigate → communicate → postmortem (`COM-120`).
6. Exercise: propose a minimal observability plan for a toy multi-service diagram.
7. Warn about **metric cardinality** explosions from unbounded labels.
8. Tie observability to **SLOs** language introduced in cloud/reliability courses (`CSE-340`).

---

### Lecture 10 — Security and trust boundaries

**Builds on:** full course; `CSE-240` vocabulary.

**Teachable lines (8):**
1. Draw explicit **trust boundaries** among users, services, clouds, vendors, hardware.
2. Explain **service authentication** patterns (mTLS sketch) vs perimeter-only thinking.
3. Teach **secrets management**: rotation, short-lived credentials, avoiding env-leaks.
4. Apply **least privilege IAM** without boiling the ocean—scope realistic policies.
5. Threat-model a simple microservice deployment: assets, adversaries, entry points.
6. Map **`CSE-240`** primitives (TLS, certs, PKI intuition) onto distributed trust.
7. Mention **supply-chain** risks in dependencies—SBOM as emerging hygiene (concept).
8. Close with pathways: **`CSE-340`**, **`CSE-240`**, and reliability/security electives—choose depth by role.

---

### Connections
- Builds on: `CSE-210`, `CSE-220`
- Complements: security work in `CSE-240` and capstone in `CSE-270A/B`.