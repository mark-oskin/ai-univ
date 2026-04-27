## CSE-330 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Storage as a performance problem

**Builds on:** `CSE-210` I/O path; `CSE-090` measurement fluency.

**Teachable lines (8):**
1. Quantify **latency vs throughput vs IOPS**—different bottlenecks per workload (`CSE-090`).
2. Explain **tail latency** importance for interactive systems—p99 matters (`CSE-230`).
3. Connect **queueing** intuition: utilization near saturation explodes latency—Kingman intuition optional (`MTH-210`).
4. Position **storage hierarchy**: DRAM → SSD → HDD → remote—orders of magnitude anchors (`CSE-320`).
5. Discuss **block alignment** vs **random small IO** amplification—software shapes pain (`CSE-210`).
6. Ethics: storage metrics can mislead—disclose workloads (`CSE-260`).
7. Preview filesystem vs DB split—different consistency contracts (`L3`).
8. Exercise: estimate time to read 1 GiB at given MB/s vs seek-bound small reads—sanity anchor.

---

### Lecture 2 — Disks and SSDs (overview)

**Builds on:** L1 metrics; basic hardware literacy.

**Teachable lines (8):**
1. Contrast **HDD** mechanics: seeks/rotational latency dominate random IO—queue depth effects named.
2. Explain **SSD** basics: pages, erase blocks, **write amplification**—GC background work (`CSE-210`).
3. Teach **wear leveling** and endurance—design for uniform write distribution when possible honesty.
4. Discuss **TRIM/discard** implications—deleted data still costs until reclaimed.
5. File **access pattern** guidance: sequential large reads cheap; tiny random writes expensive both media types comparably painful on SSD via amplification.
6. Measurement: **fio**-style workloads—disclose preconditioning for SSD fairness (`CSE-090`).
7. Ethics: **SMART lies** occasionally—monitor but don’t cargo-cult thresholds (`CSE-260`).
8. Bridge OS: **elevator scheduling** historic—now mixed with NVMe parallelism pointer (`CSE-210`).

---

### Lecture 3 — Filesystems vs databases

**Builds on:** L1–2 hardware; naming & durability expectations.

**Teachable lines (8):**
1. Differentiate **byte-oriented files** vs **structured records + queries**—when each wins.
2. Explain **filesystem responsibilities**: namespaces, metadata, caching, durability storylines (`CSE-210`).
3. Teach **crash consistency** problem: partial writes ordering—informal journaling vs COW previews (`L4`).
4. Contrast **OLTP vs analytics** shapes—database engine choices downstream (`CSE-350` pointer).
5. Discuss **mmap** trade-offs: convenience vs subtle consistency + page cache interaction (`CSE-210`).
6. Schema thinking: **files as APIs**—version formats carefully (`COM-120`).
7. Ethics: **dumping PII** to flat files—accidental exfiltration path (`CSE-240`).
8. Decision guide: choose **minimum storage technology** solving job—avoid resume-driven architecture (`CSE-260`).

---

### Lecture 4 — Logs and write-ahead logging (conceptual)

**Builds on:** L3 durability; transactional thinking.

**Teachable lines (8):**
1. Define **append-only log** advantages: sequential write, simpler recovery narrative (`CSE-230`).
2. Explain **WAL pattern**: record intent before applying in-place pages—crash recovery story (`CSE-210`).
3. Introduce **checkpointing** to bound recovery time—trade checkpoint cost vs startup time (`CSE-230`).
4. Differentiate **logical vs physical logging** trade-offs—size vs replay complexity named.
5. Discuss **group commit** amortizing fsync costs—latency vs throughput knob (`CSE-230`).
6. Relate to **database replication logs**—same abstraction, distributed context later (`L8`).
7. Ethics: logs can leak secrets—redact and rotate (`CSE-240`).
8. Mini-lab mindset: reason through crash at each step—**state machine** narration (`CSE-030` optional).

---

### Lecture 5 — Indexing

**Builds on:** L3–4 storage patterns; `CSE-110` tree structures.

**Teachable lines (8):**
1. Motivate indexes: avoid full scans—**seek vs range** workloads differ (`CSE-110`).
2. Teach **B-tree family** intuition: balanced, page-sized nodes—HDD friendliness historically (`CSE-110`).
3. Introduce **LSM trees**: buffered writes + compaction—write-heavy trade-offs (`CSE-210`).
4. Compare **read amplification vs write amplification** terms—explicit cost model vocabulary.
5. Cover **secondary indexes**: extra write cost on updates—design penalty awareness (`CSE-230`).
6. Discuss **covering indexes** vs **heap fetches**—query planning awareness intro only.
7. Ethics: indexes on **PII fields** accelerate surveillance—purpose limitation (`CSE-260`).
8. Pointer: **index selection** deep courses—storage class aims architectural literacy not DBA certification.

---

### Lecture 6 — Caching and buffering

**Builds on:** `CSE-320` caches; `CSE-210` page cache.

**Teachable lines (8):**
1. Explain **OS page cache**: read cache + writeback buffer—fsync semantics critical (`CSE-210`).
2. Teach replacement policies: **LRU variants** vs **clock**—approximations for cost (`CSE-320`).
3. Discuss **double buffering** in DB engines: buffer pool vs OS page cache interplay—avoid fighting.
4. Application **object caches** (e.g., memcached pattern): stale data + invalidation hard problem (`CSE-230`).
5. **Cache admission** policies: not everything LRU-friendly—scan resistance concept (`CSE-320`).
6. Measurement: hit rate insufficient alone—latency + staleness acceptance criteria (`CSE-090`).
7. Ethics: caches can **retain sensitive** data unintentionally—eviction discipline (`CSE-240`).
8. Bridge **CSE-340**: distributed cache invalidation hardest—preview.

---

### Lecture 7 — Concurrency control (overview)

**Builds on:** `CSE-210` concurrency; transactional narrative L4.

**Teachable lines (8):**
1. State **ACID** at high level—focus on isolation + durability connections this lecture.
2. Explain **lock-based** concurrency: shared vs exclusive—deadlock risks named (`CSE-210`).
3. Introduce **MVCC** snapshot isolation intuition—readers/writers trade-offs (`CSE-210`).
4. Teach classic **anomaly** names: dirty read, lost update, phantom—vocabulary for debugging (`CSE-210`).
5. Discuss **two-phase locking** skeleton—why locks serialize (`CSE-230`).
6. Outline **optimistic concurrency** patterns in apps—version counters—retry storms caution (`CSE-230`).
7. Ethics: **race conditions** enable fraud—testing negative cases mandatory (`CSE-240`).
8. Honesty: isolation levels vendor-specific realities—read docs literally (`COM-120`).

---

### Lecture 8 — Replication and durability

**Builds on:** L4 logs; `CSE-230` distributed systems primer.

**Teachable lines (8):**
1. Motivate replication: **availability + read scaling** vs cost/complexity (`CSE-230`).
2. Contrast **sync vs async** replication—durability vs latency fault lines (`CSE-230`).
3. Explain **leader/follower** basics—failover complexity honesty (`CSE-230`).
4. Introduce **quorum** reasoning—majorities tolerate minority loss (`CSE-230`).
5. Discuss **split-brain** dangers—why epochs/generations matter (`CSE-230`).
6. Tie back to **write-ahead log shipping**—implementation pattern (`L4`).
7. Ethics: geo-replication **legal residency** constraints—policy aware designs (`CSE-260`).
8. Measurement: **replication lag** dashboards—alert on lag + staleness budgets (`CSE-230`).

---

### Lecture 9 — Compaction and maintenance

**Builds on:** L5 LSM-style engines; operational reality.

**Teachable lines (8):**
1. Explain **LSM compaction** jobs: merge sorted runs—temporary write/read amplification spikes (`CSE-210`).
2. Teach **tiering vs leveling** intuition—write vs read optimization trade-offs named lightly.
3. Discuss **garbage collection** in SSD vs DB layers—two GCs stacked irony honesty (`L2`).
4. Operational knobs: **parallelism**, **throttling**—protect foreground traffic (`CSE-230`).
5. Failure modes: **compaction storms**—monitor background IO (`CSE-090`).
6. Schema migrations interacting with long compactions—online change discipline (`CSE-230`).
7. Ethics: maintenance windows vs always-on—user communication transparency (`CSE-260`).
8. Pointer: **CSE-340** managed services hide some pain—still observe golden signals (`CSE-230`).

---

### Lecture 10 — Measuring and tuning storage systems

**Builds on:** `CSE-090` benchmarking; entire course concepts.

**Teachable lines (8):**
1. Build **benchmark harness**: seed data, warmup, steady-state—report distributions (`CSE-090`).
2. Avoid **benchmark fiction**: best-of-five latency posts—use percentiles (`MTH-210`).
3. Correlate app metrics with **kernel/iostat** counters—divide responsibility (`CSE-210`).
4. Tune **fsync frequency** vs durability—explicit policy decision (`L4`).
5. Tune **cache sizes** considering **NUMA** locality—topology awareness (`CSE-320`).
6. Observability: **slow query logs** + storage traces—structured logging discipline (`COM-120`).
7. Ethics: benchmark **customer data** misuse—synthetic preferred (`CSE-260`).
8. Close: storage performance is **systems integration** skill—iterate measurement loops forever (`CSE-230`).

---

### Connections

- Builds on `CSE-210`/`CSE-230`; complements cloud work in `CSE-340`.
