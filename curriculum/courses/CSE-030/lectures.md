## CSE-030 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Propositions and logic

**Builds on:** *Assumes:* algebra maturity; comfort with sets helpful.

**Teachable lines (8):**
1. Define **proposition** as declarative statement with definite truth value in context.
2. Build **truth tables** for ∧, ∨, ¬, →, ↔ with concrete English translations.
3. Practice **equivalence laws** (De Morgan) as algebraic manipulation on formulas.
4. Translate ambiguous English (“unless”, “only if”) into precise connectives.
5. Introduce **normal forms** (CNF) as structured representations—SAT bridge preview.
6. Discuss **vacuous truth** in implications—common student confusion point.
7. Connect logic to **boolean conditions** in programs (`CSE-010`).
8. Preview: proofs turn informal claims into structured arguments (L2).

---

### Lecture 2 — Proof style and structure

**Builds on:** L1 (logical connectives, truth tables).

**Teachable lines (8):**
1. Differentiate **definition / lemma / theorem / corollary** roles in a theory stack.
2. Teach **direct proof** pattern: assume hypotheses, chain deductions to conclusion.
3. Use **counterexamples** to disprove ∀ claims efficiently.
4. Introduce **proof by cases** exhaustively—justify coverage of cases.
5. Highlight **quantifier hygiene**: never drag variables across scopes illegally.
6. Practice writing **paragraph proofs** vs bullet sketches—clarity expectations.
7. Discuss common fallacies (**affirming the consequent**) with examples.
8. Bridge program **assertions** as executable proof obligations (`CSE-070`).

---

### Lecture 3 — Quantifiers and predicates

**Builds on:** L2 (proof scaffolding).

**Teachable lines (8):**
1. Parse **∀x·P(x)** and **∃x·P(x)**—domain explicit always.
2. Teach **negation rules**: ¬∀ becomes ∃¬; ¬∃ becomes ∀¬—mechanical drills.
3. Contrast **nested quantifier order** meaning (∀∃ vs ∃∀) with examples.
4. Translate specifications: “every user has an email” vs “some email belongs to all users.”
5. Prepare **proof strategies**: ∀ introduction (generic element), ∃ witness construction.
6. Discuss **unique existence** (∃!) as definitional sugar sometimes.
7. Tie **loop invariants** preview: ∀ iterations maintain predicate (`CSE-070`).
8. Warn about **ambiguous English quantifiers** in requirements (`COM-120`).

---

### Lecture 4 — Sets and functions

**Builds on:** L3 (predicates define subsets).

**Teachable lines (9):**
1. Operations: ∪, ∩, −, complement; visualize with Venn scaffolding when helpful.
2. Define **power set** size intuition for finite sets.
3. Formalize **function** as assignment **total on domain** (unless partial noted).
4. Classify **injective/surjective/bijective** with small finite examples + counterexamples.
5. Show **inverse** exists iff bijection—counting bridge (`CSE-110`).
6. Model **finite types** as sets—bridge to ADT thinking (`CSE-040`).
7. Introduce **cardinality** notation lightly for finite sets only here.
8. Translate **function composition** laws—associativity, identity.
9. Preview **graphs** as relations (L8).

---

### Lecture 5 — Relations and equivalence

**Builds on:** L4 (sets, ordered pairs intuition).

**Teachable lines (8):**
1. Define **relation** as subset of cartesian product; matrix picture optional.
2. Properties: **reflexive, symmetric, transitive**—verify mechanically on small sets.
3. Present **equivalence classes** partition the set—examples mod arithmetic.
4. Introduce **partial orders** for task precedence DAG intuition (`CSE-110`).
5. Discuss **closures**: reflexive/symmetric/transitive closure motivation only.
6. Bridge OS **scheduling constraints** as posets conceptually (`CSE-210`).
7. Exercise: prove ≡ mod m is equivalence relation skeleton.
8. Tie **relational DB** idea very lightly (optional demo).

---

### Lecture 6 — Induction (and why it matches recursion)

**Builds on:** L2–4 (proofs, naturals as domain).

**Teachable lines (9):**
1. Explain **weak induction** schema on ℕ—base + step ⇒ ∀n≥n₀ P(n).
2. Present **strong induction** when P(n+1) needs all prior P(k).
3. Map induction to **recursive functions** terminating by decreasing structure.
4. Prove **sum formulas** as warmups; insist explicit IH invocation.
5. Introduce **structural induction** on lists/trees informally.
6. Connect to **loop invariants** as induction across execution steps (`CSE-070` preview).
7. Pitfalls: **off-by-one** in IH statement—common exam mistake.
8. Optional: **well-founded induction** name-drop for advanced readers.
9. Discuss proof readability vs clever one-liners—prefer clarity.

---

### Lecture 7 — Counting

**Builds on:** L4–6 (functions, induction).

**Teachable lines (8):**
1. **Sum/product rules** for disjoint unions / sequential choices.
2. **Bijection principle**: count by pairing with known set.
3. **Pigeonhole**: existence proofs without explicit construction.
4. Introduce **binomial coefficients** via subset counting argument.
5. Relate **permutations/combinations** formulas with small applications.
6. Bridge **probability** preview (L10) combinatorially.
7. Connect counting to **algorithm case analysis** (`CSE-110`).
8. Discuss overflow hazards when counting in programs (`CSE-240` integer caution).

---

### Lecture 8 — Graphs I

**Builds on:** L5 (relations), sets.

**Teachable lines (8):**
1. Define **graph** G=(V,E); directed vs undirected distinctions.
2. Present **adjacency list vs matrix** trade-offs (memory vs query).
3. Define **paths, cycles, connectivity** components.
4. Introduce **trees** as connected acyclic graphs—many equivalent definitions sketch.
5. Practice modeling: dependencies, networks, social graphs (conceptual).
6. Euler/Hamilton teaser names only—defer algorithms course.
7. Bridge **filesystem directory** graphs (`CSE-210`).
8. Preview traversals powering `CSE-040`/`CSE-110`.

---

### Lecture 9 — Graphs II + algorithms preview

**Builds on:** L8 (terminology).

**Teachable lines (8):**
1. Define **bipartite** graphs + matching intuition (assignment problems).
2. Mention **planarity** as face-counting curiosity—optional deeper reading.
3. Motivate **why graphs appear**: sparse relationships dominate CS modeling.
4. Sketch **shortest path** narrative without full Dijkstra proofs yet (`CSE-110`).
5. Highlight **topological sort** prerequisite for build DAGs (`CSE-070` toolchains echo).
6. Discuss **network reliability** modeling edges probabilistically—light.
7. Ethics: graphs of people/data—privacy caution (`CSE-260`).
8. Transition to probability speak (L10).

---

### Lecture 10 — Discrete probability (preview)

**Builds on:** L7 (counting), `MTH-210` destination.

**Teachable lines (8):**
1. Define **sample space** and **event** as subsets—probability as consistent assignment.
2. Teach **conditional probability** P(A|B) with readable examples.
3. Present **independence** vs correlation caution in natural language.
4. Introduce **expectation** linearity intuition—future analyses rely on this.
5. Sketch **birthday paradox** as counting triumph.
6. Tie **randomized algorithms** motivation (`CSE-110`)—expected time preview.
7. Warn misapplication of naive independence assumptions in benchmarking.
8. Position rigorous probability in upcoming stats course (`MTH-210`).

---

### Connections
- Immediate payoff in: `CSE-040` (trees/graphs), `CSE-110` (proofs/analysis), `CSE-210` (invariants), `CSE-240` (crypto reasoning).
