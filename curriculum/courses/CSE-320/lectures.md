## CSE-320 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

**Web enrichment standard:** every `lecture-NN.html` pairs concepts with **concrete instruction-level or numeric traces**—usually **RISC-V** mnemonics (consistent with CSE-090) in short listings, **pipeline / hazard timelines**, or **CPI / cache / power** worked arithmetic—so microarchitecture ideas stay grounded in executable stories.

---

### Lecture 1 — Architecture vs microarchitecture

**Builds on:** `CSE-090` ISA + measurement; performance mindset `CSE-090`.

**Teachable lines (8):**
1. Separate **ISA contract** (software-visible) from **microarchitecture** (implementation detail).
2. Restate performance metrics: **IPC**, **CPI**, **throughput**, **latency**—choose contextually (`CSE-090`).
3. Introduce **workload characterization**: kernels vs whole apps—benchmark honesty (`CSE-090`).
4. Explain **Amdahl’s law** intuition—optimize dominant fractions only (`CSE-110` parallel preview).
5. Discuss **ISA stability** vs innovation—software ecosystem inertia (`CSE-255` codegen echo).
6. Ethics: benchmark **gaming**—disclose compiler flags and environments (`CSE-260`).
7. Preview pipeline as core narrative—tie motivation before hazards (`L2`).
8. Exercise: compute CPI from given instruction mix toy—sanity arithmetic practice.

---

### Lecture 2 — Deep pipelines and hazards

**Builds on:** L1 CPI; single-cycle vs pipelined mental model.

**Teachable lines (8):**
1. Draw **5-stage pipeline** classic teaching model—abstract but instructive (`CSE-090`).
2. Classify **structural, data, control hazards**—symptoms and typical fixes named.
3. Explain **forwarding/bypassing** to reduce RAW stalls—cannot fix all distances honesty.
4. Introduce **stall + bubble** insertion when forwarding insufficient—performance tax explicit.
5. Discuss **pipeline depth trade**: clock frequency up vs hazard penalties worse—non-monotonic outcomes.
6. Link to **compiler scheduling** opportunities—instruction order matters (`CSE-255`).
7. Ethics: microarchitectural timing leaks preview—security not separate domain (`L9`).
8. Activity: trace hazard scenario on timeline diagram—shared notation discipline.

---

### Lecture 3 — Branch prediction (conceptual)

**Builds on:** L2 control hazards; probability intuition (`MTH-210` optional).

**Teachable lines (8):**
1. Quantify **branch mispredict penalty** in cycles—why prediction exists (`CSE-090`).
2. Teach **direction predictors**: static, bimodal, correlating schemes intuition—no hardware implementation exam.
3. Explain **BTB** vs **branch predictor** roles—targets vs outcomes distinction.
4. Discuss **indirect branch** prediction difficulties—polymorphic calls hurt (`CSE-110` pointer).
5. Profile-guided **layout**: hot/cold splitting—software cooperation with hardware (`CSE-255`).
6. Honesty: adversarial branch patterns exist—security angle preview (`L9`).
7. Measurement: **branch MPKI** metrics—interpretation practice (`CSE-090`).
8. Misconception: “predict always taken” isn't silly—depends on workload (`CSE-090`).

---

### Lecture 4 — Out-of-order execution (conceptual)

**Builds on:** L2–3 pipeline limits; instruction-level parallelism vocabulary.

**Teachable lines (8):**
1. Motivate **OoO**: execute ready instructions past stalled older ones—rename illusion.
2. Introduce **reservation stations** + **ROB** roles—commit in-order semantics preserved (`CSE-090`).
3. Explain **register renaming** eliminating false dependencies—renaming vs forwarding distinction.
4. Discuss **memory disambiguation** difficulty—loads/stores reorder carefully (`CSE-070` memory model echo).
5. Limits: **window size**, **issue width**, **execution units**—roofline sibling thinking (`L7`).
6. Compiler interaction: **scheduling less critical** sometimes—still matters for SIMD (`CSE-255`).
7. Ethics: **timing channels** emerge from speculation + caches—preview (`L9`, `CSE-360`).
8. Scope: deep microarchitecture optional specialized electives—conceptual literacy goal here.

---

### Lecture 5 — Memory hierarchy deep dive

**Builds on:** `CSE-090` caches intro; locality concepts `CSE-110`.

**Teachable lines (8):**
1. Quantify **latency hierarchy** orders-of-magnitude—motivate cache obsession (`CSE-090`).
2. Teach **cache geometry**: line size, associativity, replacement—eviction behavior intuition (`CSE-090`).
3. Explain **prefetching** hardware/software—timeliness vs pollution trade-offs (`CSE-330`).
4. Discuss **TLB** role—address translation on critical path (`CSE-210`).
5. Introduce **NUMA** basics—locality becomes topology-aware (`CSE-230`).
6. Measurement: **cache miss profiling**—perf counters mental model (`CSE-090`).
7. Ethics: cache timing observable—security implications explicit (`L9`, `CSE-360`).
8. Bridge `CSE-330`: storage + page cache interactions—systems integration pointer.

---

### Lecture 6 — Cache coherence (intro)

**Builds on:** L5 caches; shared-memory programming `CSE-210`.

**Teachable lines (8):**
1. State **coherence problem**: inconsistent views of same address across cores—example narrative (`CSE-210`).
2. Sketch **directory vs snooping** protocols intuition—scalability trade-offs named.
3. Explain **MESI** states story—communication traffic implications (`CSE-210`).
4. Discuss **false sharing**: independent variables same cache line—performance pathology (`CSE-210`).
5. Link to **memory barriers** necessity—compiler/hardware reordering interactions (`CSE-070`/`210`).
6. Honesty: **SC for HLL** vs hardware relaxed models—programming contracts (`CSE-210`).
7. Performance: coherence traffic can dominate—shape data structures accordingly (`CSE-110` parallel structures pointer).
8. Security: coherence traffic side channels—awareness pointer (`CSE-360`).

---

### Lecture 7 — Parallelism models

**Builds on:** L4–6 execution + memory; `CSE-110` algorithms parallel hooks.

**Teachable lines (8):**
1. Catalog **SIMD**, **multicore**, **SMT**—orthogonal axes often confused (`CSE-090`).
2. Teach **vectorization** basics: lanes, masks, alignment—compiler auto-vectorization limits (`CSE-255`).
3. Discuss **thread-level parallelism** vs **data parallelism** trade-offs (`CSE-210`).
4. Introduce **roofline model** intuition: compute vs memory bound—bottleneck diagnosis (`CSE-090`).
5. Acknowledge **Amdahl** again for parallel fraction—diminishing returns realism (`CSE-110`).
6. Power angle preview: dark silicon motivations—tie `L8`.
7. Ethics: **benchmark parallel cheat** via unfair scheduling—report methodology (`CSE-260`).
8. Exercise: classify kernels as compute/memory bound qualitatively—reasoning practice.

---

### Lecture 8 — Power and efficiency

**Builds on:** L4–7 performance concepts; physical limits narrative.

**Teachable lines (8):**
1. Explain **dynamic vs static power** components—voltage squared term intuition (`CSE-090`).
2. Teach **DVFS** behavior: race-to-halt vs long idle—policy interacts with OS (`CSE-210`).
3. Discuss **power walls** ending naive frequency scaling—motivate specialization (`CSE-090`).
4. Introduce **perf/W** metric—datacenter + mobile relevance (`CSE-340` pointer).
5. Thermal constraints: **throttling** visible as perf cliffs—measurement awareness (`CSE-090`).
6. Ethics: **energy proportionality**—idle power matters societally (`CSE-260`).
7. Sustainability framing: **embodied carbon** vs operational—full lifecycle honesty (`CSE-260`).
8. Bridge hardware specialization: accelerators preview—future electives pointer.

---

### Lecture 9 — Architecture and security

**Builds on:** L2–6 timing/speculation/cache; `CSE-240` mindset.

**Teachable lines (8):**
1. Explain **microarchitectural side channels**: timing observable implies leakage (`CSE-360`).
2. Teach **Spectre-class** intuition: speculative execution + covert channel—high level (`CSE-360`).
3. Discuss **cache timing attacks** basics—prime+probe named without lab exploit requirement (`CSE-360`).
4. Cover **mitigations** landscape: barriers, retpoline, safe speculation costs—performance trade honesty (`CSE-240`).
5. Address **constant-time programming** limits: compiler/µarch may interfere (`CSE-255`/`070`).
6. Responsible discourse: **no live exploit workshops** here—defensive posture (`CSE-260`).
7. Supply chain: **CPU microcode** updates—patching lifecycle realism (`CSE-240`).
8. Bridge `CSE-360` for depth—this lecture awareness + vocabulary only unless course extends.

---

### Lecture 10 — Co-design case studies

**Builds on:** full course themes; `CSE-255`/`CSE-210` interfaces.

**Teachable lines (8):**
1. Present **compiler/architecture** synergy: vector ISAs need intrinsics/scheduling (`CSE-255`).
2. Case: **branch + layout + predictor** interplay—end-to-end story (`L3`).
3. Case: **cache blocking** in linear algebra—software shaping hardware strengths (`CSE-110`).
4. OS/architecture: **page faults**, **TLB pressure**, **scheduling quanta** interact (`CSE-210`).
5. Discuss **heterogeneous systems**: CPU+GPU—memory coherence headaches named (`CSE-090`).
6. Ethics: **benchmark wars** drive harmful complexity—professional skepticism (`CSE-260`).
7. Summarize **measurement methodology** lessons—evidence-based claims discipline (`CSE-090`).
8. Close: architecture literacy makes you **better systems programmer**—continuous learning pointer (`CSE-230`).

---

### Connections

- Builds on `CSE-090`; complements `CSE-210`, `CSE-255`, and supports `CSE-360`.
