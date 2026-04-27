## CSE-110 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Algorithmic thinking and proof patterns

**Builds on:** `CSE-030` proof exposure; `CSE-040` cost awareness.

**Teachable lines (8):**
1. Parse **problem statements** into precise inputs/outputs + constraints.
2. Reason about **correctness** vs **efficiency** as separate claims.
3. Introduce **loop invariant** proof skeleton mirroring induction (`CSE-030`).
4. Present **contradiction** proof pattern when negation easier to explore.
5. Demonstrate **reduction**: transform problem A into known problem B.
6. Discuss **proof obligations** matching recursive structures (`CSE-040`).
7. Stress **counterexample** discipline before attempting general proof.
8. Preview **algorithm design** patterns upcoming weeks.

---

### Lecture 2 — Asymptotics and recurrences

**Builds on:** L1 (structured reasoning); `CSE-040` Big-O intro.

**Teachable lines (8):**
1. Formalize **O, Ω, Θ** definitions with suppress-constants discipline.
2. Combine asymptotic classes via **sum/max** rules carefully.
3. Analyze **nested loops** depth vs independence pitfalls.
4. Present **recurrence** T(n)=aT(n/b)+f(n) storytelling—interpret parameters.
5. Sketch **Master theorem** cases—recognize when log factors appear.
6. Discuss **substitution method** verifying guessed bounds.
7. Warn **asymptotic traps**: hidden input size terms (string concatenation etc.).
8. Tie recurrences to **divide-and-conquer** templates (L3).

---

### Lecture 3 — Divide and conquer

**Builds on:** L2 (recurrences); sorting familiarity from programming.

**Teachable lines (8):**
1. Present **merge sort** recursion tree—stable O(n log n) guarantee when??
2. Analyze **quicksort** expectation vs worst-case pivot dependence.
3. Teach **partition** invariants maintaining bound structure.
4. Introduce **selection** O(n) randomized algorithm skeleton—proof outline only.
5. Discuss **threshold** to insertion sort on small subarrays—engineering tweak.
6. Exercise: inversion counting divide/conquer narrative.
7. Compare **cache behavior** mergesort vs quicksort practically—constants matter.
8. Bridge **parallel divide/conquer** fork-join conceptual (`CSE-230` distant).

---

### Lecture 4 — Greedy algorithms

**Builds on:** L3 (correctness reasoning patterns).

**Teachable lines (8):**
1. Define **greedy choice property** vs **optimal substructure**—both needed for correctness proof.
2. Teach **exchange argument** template proving greedy optimality.
3. Present **interval scheduling** classic proof walkthrough.
4. Sketch **MST** Kruskal/Prim differences—proofs defer graph lectures or cite.
5. Warn greedy fails—give **counterexample** construction habit.
6. Discuss **matroids** framework optional enrichment.
7. Exercise: coin change greedy correctness depends on denomination sets—explore failure.
8. Tie **latency minimization heuristics** OS scheduling analogy (`CSE-210`).

---

### Lecture 5 — Dynamic programming I

**Builds on:** L4 (optimal substructure similarities).

**Teachable lines (8):**
1. Contrast **DP** overlapping subproblems vs divide/conquer disjoint.
2. Present **Fibonacci memoization** exposing overlapping structure transparently.
3. Define **DP state** tuple capturing subproblem identity clearly.
4. Solve **unbounded/knapsack variants** recurrence derivation carefully.
5. Teach **bottom-up table** filling order respecting dependencies.
6. Analyze **space optimization** rolling arrays when dependencies limited window.
7. Exercise: **LCS** DP solution reconstruction pointers.
8. Discuss **subset sum** pseudo-polynomial nuance—input encoding matters.

---

### Lecture 6 — Dynamic programming II

**Builds on:** L5 (DP fundamentals).

**Teachable lines (8):**
1. Identify **state explosion** pitfalls—additional dimensions sometimes necessary.
2. Teach ** bitmask DP** toy examples—complexity consciousness.
3. Present **DAG shortest paths** as DP on topological order link (`L9`).
4. Discuss **memoization vs tabulation** trade-offs recursion depth limits.
5. Introduce **digit DP** flavor optional advanced puzzle.
6. Analyze **probability/expectation DP** bridge `MTH-210`.
7. Reflect **problem modeling** creativity—practice transforms recognition.
8. Warn **floating DP** rounding issues—prefer integers when possible.

---

### Lecture 7 — Graph algorithms I

**Builds on:** `CSE-030`/`CSE-040` graphs.

**Teachable lines (8):**
1. Restate **weighted graph** shortest path problem variants (single-source vs all-pairs teaser).
2. Present **Dijkstra** greedy proof relying on nonnegative edges—why fails negative.
3. Implement priority queue usage—**relaxation** operation semantics.
4. Analyze runtime **O((V+E) log V)** with binary heap overhead explicit.
5. Discuss **nonnegative constraint** physical interpretations ( nonnegative costs).
6. Present **Bellman-Ford** high-level negative edge tolerance—relax rounds.
7. Tie **routing** analogies networks (`CSE-220`).
8. Exercise: trace algorithm on tiny graph computing predecessor pointers.

---

### Lecture 8 — Graph algorithms II

**Builds on:** L7 (weighted graphs).

**Teachable lines (8):**
1. Present **MST** optimality condition (cut property sketch).
2. Teach **Kruskal** union-find integration—**path compression** amortized intuition.
3. Teach **Prim** growing tree via priority queue similarities Dijkstra.
4. Analyze complexities contrasting sparse vs dense graphs.
5. Discuss **Steiner tree** hardness mention—problem variant awareness.
6. Exercise: prove MST uniqueness under distinct edge weights sufficient condition.
7. Applications: **network design**, **clustering** hints (`CSE-330`).
8. Bridge **distributed MST** existence `CSE-230` teaser only.

---

### Lecture 9 — NP-completeness overview

**Builds on:** reductions mindset L1–8.

**Teachable lines (8):**
1. Define **decision problems** languages over encoded instances.
2. Present **P** vs **NP** informal: verifier vs solver existence.
3. Explain **polynomial-time reduction** A ≤p B implication chain.
4. Showcase **SAT → 3-SAT → CLIQUE** classical chain sketches—details optional.
5. Interpret **NP-hard** vs **NP-complete** vocabulary precisely.
6. Discuss **coping strategies**: approximation, heuristics, exponential exact small n.
7. Ethics: claiming “optimal” without hardness awareness—professional honesty.
8. Tie **cryptographic hardness assumptions** bridge `CSE-240`.

---

### Lecture 10 — Randomization (intro)

**Builds on:** counting/probability preview `CSE-030` L10.

**Teachable lines (8):**
1. Present **expected runtime** linearity tool solving randomized quicksort elegantly.
2. Teach **probability amplification** correctness boosting repeated trials.
3. Introduce **randomized hashing** universal families sketch—collision bounds.
4. Discuss **Monte Carlo vs Las Vegas** classification.
5. Analyze **randomized selection** median algorithm skeleton—proof optional depth.
6. Warn **pseudo-randomness** seeding reproducibility for tests (`CSE-250`).
7. Ethics: **randomness misuse** security (`CSE-240`).
8. Preview advanced randomized data structures (skip lists mention).

---

### Connections
- Supports: performance engineering, distributed systems (`CSE-230`), and many advanced electives.
