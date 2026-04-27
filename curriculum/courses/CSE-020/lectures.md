## CSE-020 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — From scripts to systems

**Builds on:** `CSE-010` (functions, modules basics).

**Teachable lines (8):**
1. Define **module** boundaries as **deployment + reasoning** units—not just files.
2. Explain **package layout** (`__init__.py` / namespace packages) as namespace discipline.
3. Teach **dependency direction**: core domain should not import UI layers.
4. Contrast **public API** vs internal helpers using naming + exports.
5. Introduce **layering sketch**: models vs services vs interfaces.
6. Discuss **configuration injection** instead of global mutable singletons.
7. Preview **typing** (`Protocol`) as documenting duck contracts—optional depth.
8. Set expectation: OO is **structuring behavior around data**, not syntax sugar only.

---

### Lecture 2 — Classes as data + behavior

**Builds on:** L1 (modules, boundaries).

**Teachable lines (8):**
1. Present **class** as user-defined type bundling state + methods.
2. Teach **`__init__` invariants**: object valid at end of construction.
3. Differentiate **representation** (fields) from **interface** (methods users rely on).
4. Explain **mutability** consequences on aliasing—ties `CSE-010` lessons.
5. Introduce **`__str__`/`__repr__`** for debuggability contract.
6. Compare **dataclass** boilerplate reduction vs explicit classes.
7. Exercise: refactor procedural script into small collaboration of classes.
8. Warn against **god classes** accumulating unrelated methods.

---

### Lecture 3 — Encapsulation and contracts

**Builds on:** L2 (class invariants).

**Teachable lines (9):**
1. Define **encapsulation** as hiding representation to preserve invariants.
2. Teach **preconditions/postconditions** as lightweight Design-by-Contract thinking.
3. Recommend **defensive copying** when exposing mutable internals.
4. Compare **property getters/setters** vs bare fields for evolving constraints.
5. Discuss **iterators/views** exposing interior collections unsafely.
6. Introduce **immutability** patterns where feasible—fewer states to reason about.
7. Tie API stability to **semantic versioning** preview (`CSE-260`).
8. Exercise: enforce invariant with exceptions vs assertions—when each is appropriate.
9. Bridge `CSE-030`: formal specs optional rigorous layer.

---

### Lecture 4 — Composition over inheritance

**Builds on:** L2–3 (interfaces, invariants).

**Teachable lines (8):**
1. Catalog **inheritance risks**: fragile base class, deep hierarchies.
2. Teach **composition**: collaborators injected via constructors (dependency injection lite).
3. Explain **protocols / duck typing** as interface without inheritance ceremony.
4. Present **strategy pattern** replacing subclass polymorphism where behavior varies.
5. Compare **template method** sparingly—when shared skeleton truly stable.
6. Exercise: replace inheritance-based “is-a” misuse with composition.
7. Discuss testing doubles (fakes/mocks) respectfully—avoid over-mocking.
8. Preview **functional combo** (higher-order functions) as alternative glue.

---

### Lecture 5 — Error handling and reliability

**Builds on:** L1–4 (layered design).

**Teachable lines (8):**
1. Compare **exceptions vs Result-style** patterns; Python culture vs other langs.
2. Teach **exception boundaries**: catch at module edges, not everywhere.
3. Introduce **logging levels** and structured context fields (concept).
4. Discuss **validation** at trust boundaries (user input, network).
5. Tie **retry with backoff** preview for transient failures (`CSE-230`).
6. Ethics: **logging PII** hazards—minimize + redact.
7. Reliability: **fail fast** vs **degrade gracefully** product decision.
8. Exercise: convert silent failures into actionable error messages + tests.

---

### Lecture 6 — Testing strategy

**Builds on:** `CSE-010` testing + L1–5 modularity.

**Teachable lines (8):**
1. Present **test pyramid**: many unit, fewer integration, rare e2e—justify costs.
2. Teach **fixtures** sharing setup safely; avoid shared mutable state across tests.
3. Introduce **parametrization** for table-driven cases.
4. Explain **property-based tests** generative mindset—find edge cases lazily missed.
5. Discuss **test doubles** spectrum: dummy, fake, stub, spy, mock—use least power.
6. Align tests to **risk**: complex logic gets heavier coverage.
7. Performance: **test speed** matters—slow suites rot.
8. CI hook preview from `CSE-000`.

---

### Lecture 7 — Refactoring with confidence

**Builds on:** L6 (tests as safety net).

**Teachable lines (8):**
1. Define **refactoring** vs **behavior change**—only former keeps tests green without spec update.
2. Teach **mechanical refactors**: rename, extract function, move method.
3. Identify smells: **god object**, **feature envy**, **long parameter lists**.
4. Prefer **pure helpers** extracted from messy methods—test independently.
5. Introduce **gradual typing** to enable safer moves (optional).
6. Practice **small steps** committing frequently—bisect-friendly history.
7. Discuss **snapshot testing** dangers—brittle UI tests caution.
8. Celebrate readability metrics: reviewer comprehension time.

---

### Lecture 8 — Intro to complexity

**Builds on:** loops/collections intuition (`CSE-010`).

**Teachable lines (8):**
1. Define **growth rate** as asymptotic dominance—ignore constants initially.
2. Plot **n vs operations** for O(n), O(n²), O(log n) qualitatively.
3. Teach **measuring** wall time pitfalls vs reasoning about scaling.
4. Compare **best/average/worst** cases with examples (insertion sort story).
5. Explain why **data structure choice** couples to algorithm (`CSE-040` bridge).
6. Introduce **space complexity** trade-offs briefly.
7. Warn **premature Big-O quoting** without profiling evidence—tie L9 habits.
8. Assign micro-benchmark discipline preview (`CSE-000` L9 reinforcement).

---

### Lecture 9 — Basic design patterns (lightweight)

**Builds on:** L4–8 (composition, complexity awareness).

**Teachable lines (8):**
1. Present **strategy / adapter / factory** as **vocabulary**, not gospel.
2. Teach **dependency injection** pragmatically—pass collaborators explicitly.
3. Explain **observer/callback** patterns bridging to GUIs/async later.
4. Warn against **pattern theater**—complexity without payoff.
5. Evaluate **when indirection hurts traceability**.
6. Map patterns to testing ease (injectable seams).
7. Discuss **async-await** preview as alternative callback maze (`CSE-210` distant).
8. Reinforce **YAGNI** tempered with likely change axes.

---

### Lecture 10 — Capstone architecture review

**Builds on:** entire course.

**Teachable lines (8):**
1. Lead **architecture review**: diagram components + data flows + failure modes.
2. Require **explicit boundaries** between modules with documented contracts.
3. Discuss **technical debt ledger** honesty—interest payments metaphor.
4. Produce **API documentation** consumers can rely on (`COM-120`).
5. Preview **abstract data types** rigor awaiting `CSE-040`.
6. Preview **asymptotic reasoning** drills coming next term.
7. Evaluate project against **requirements traceability**: feature ↔ test.
8. Reflect on teamwork communication lessons (`CSE-260` teaser).

---

### Connections
- Next: `CSE-040` (ADTs, asymptotics), `CSE-030` (formal reasoning), `COM-120` (design docs).
