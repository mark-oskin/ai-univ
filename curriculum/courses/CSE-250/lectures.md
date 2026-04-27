## CSE-250 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — What is a programming language?

**Builds on:** *Assumes:* imperative programming fluency (`CSE-010`–level); reading grammars informally helpful.

**Teachable lines (8):**
1. Separate **syntax** (surface rules) from **semantics** (meaning of programs).
2. Compare **interpretation vs compilation** by where errors surface and what gets shipped.
3. Sketch a **pipeline**: source → AST → evaluations or machine code (`CSE-255` teaser).
4. Define **programs as values**: expressions, bindings, sequencing without full calculus yet.
5. Introduce **abstract syntax** mindset: languages are **inductive definitions**, not vibes.
6. Preview **evaluation rules** as small-step relations—precision beats prose.
7. Position “language” broadly: configs, shells, DSLs tied to **`CSE-090`** ergonomics.
8. State course goal: **predict behavior** via models, not memorize language trivia.

---

### Lecture 2 — Expression evaluation

**Builds on:** L1 (syntax vs semantics pipeline).

**Teachable lines (8):**
1. Represent programs as **ASTs** vs concrete syntax trees—why ASTs simplify semantics.
2. Specify **evaluation** as recursive rules over AST nodes (“math over syntax”).
3. Introduce **environment** ρ as finite map **name → value** for lookups.
4. Separate **pure reduction** steps from bookkeeping (scopes preview next lecture).
5. Teach **evaluation order** as language choice—left-to-right vs unspecified consequences.
6. Explain **termination vs divergence** examples without deep computability theory.
7. Tie **referential transparency** intuition to substitutability of identical expressions.
8. Exercise: annotate a tiny expression’s evaluation trace on the board.

---

### Lecture 3 — Variables and scope

**Builds on:** L2 (environments).

**Teachable lines (8):**
1. Define **binding** sites vs **occurrences**—shadowing explained precisely.
2. Contrast **lexical (static)** vs **dynamic** scope with contrasting mini-programs.
3. Model **nested scopes** as structured environments—push/pop frames mentally.
4. Explain **lifetime** vs **scope**—heap breaks simple stack intuition (`CSE-070` bridge).
5. Discuss **shadowing**: legal but readability hazards—linting discipline.
6. Preview **closures** needing stable environments—motivation before L4.
7. Mini-bridge: **parameter binding** as local immutable names unless language says otherwise.
8. Misconception check: “variable = memory cell” vs “binding as meaning”—language-dependent.

---

### Lecture 4 — Functions and closures

**Builds on:** L2–3 (evaluation + environments).

**Teachable lines (8):**
1. Define **first-class functions**: passed/returned/stored like data.
2. Explain **closures**: function value packages **code + captured environment**.
3. Contrast **static vs dynamic** binding of free variables—lexical wins in most modern langs.
4. Sketch **β-reduction** / apply rule: argument substition vs environment extension—design choice.
5. Connect to **callbacks** and event handlers in real systems (`CSE-090`/`CSE-210` intuition).
6. Warn about **mutual recursion** initialization order—late binding facts.
7. Efficiency note: closures can mean heap allocation—ties performance culture, not algorithms course.
8. Exercise: identify free vs bound variables in short nested lambdas.

---

### Lecture 5 — Mutation and state

**Builds on:** L3–4 (bindings + closures).

**Teachable lines (8):**
1. Introduce **references/cells**: mutable containers vs immutable value bindings.
2. Explain **aliasing**: two names → same cell—sharing breaks naive substitution reasoning.
3. Reason about **small-step updates**: read/modify/write sequences as stories.
4. Compare **functional updates** vs **imperative loops** for same intent—trade-offs named.
5. Tie **undefined behavior** in low-level langs to representation exposure (`CSE-070` bridge).
6. Preview **type-and-effect** intuition: tracking mutation in types helps APIs.
7. Discuss **equational reasoning loss** when mutation appears—why pure cores matter.
8. Case: **single-thread assumption** vs concurrency—defer to runtime course except warning.

---

### Lecture 6 — Types as a correctness tool

**Builds on:** L5 (values + mutation framing).

**Teachable lines (8):**
1. Separate **static** vs **dynamic** typing by **when** mismatches fail—trade-offs honest.
2. Define **type soundness** slogan: **well-typed programs don’t go wrong**—qualify assumptions.
3. Explain **typing judgments** Γ ⊢ e : τ as compact specifications—contracts before code.
4. Present simple rules for literals, variables, applications—pattern for inference later.
5. Discuss **implicit coercions** vs explicit casts—where bugs hide (`CSE-070` casts echo).
6. Introduce **sum/product** types as modeling OR/AND—foundation for modeling invalid states narrowly.
7. Ethics of **dynamic “truthiness”**—predictability vs flexibility in language design.
8. Position types as **partial proofs** users rely on—social + technical artifact.

---

### Lecture 7 — Type inference (conceptual)

**Builds on:** L6 (typing judgments).

**Teachable lines (8):**
1. Motivate inference: programmers want **concise** code without sacrificing checking.
2. Explain **constraints**: equality constraints between unknown types unify solutions.
3. Sketch **Hindley–Milner** outcome: principal types when polymorphism allowed—no exam proofs.
4. Describe **let-polymorphism** intuitively: generalizing at `let` bindings—why `let` matters.
5. Cover **limitations**: subtyping, advanced features explode inference complexity—languages split.
6. Practical failure modes: **error messages** as compiler UX problem—student empathy.
7. Compare **whole-program** vs **modular** inference trade-offs for tooling speed.
8. Bridge to **`CSE-255`**: IR typing mirrors front-end inference outputs.

---

### Lecture 8 — Control effects

**Builds on:** L2–4 (evaluation + functions).

**Teachable lines (8):**
1. Catalog effects: **exceptions**, **continuations**, **async**—non-local control flow.
2. Explain **exceptions** as dynamic jumps with stack unwinding semantics sketch.
3. Present **continuations** as “future of evaluation”—power + spaghetti risk (`CSE-110` teasers optional).
4. Differentiate **checked vs unchecked** exceptions—API stability debates briefly.
5. Introduce **coroutines/async** as cooperative scheduling—collaboration with runtime (`CSE-210`).
6. Note **structured concurrency** trends—region-based lifetimes for tasks (naming only).
7. Discuss **algebraic effects** as unification story—advanced reading pointer, not core.
8. Tie back to **reasoning**: effects break substitution—type systems extensions preview.

---

### Lecture 9 — Runtime systems (overview)

**Builds on:** L4–8 (closures, mutation, effects).

**Teachable lines (8):**
1. Outline **stack frames**: calls, returns, spill slots—coordination with **calling conventions** (`CSE-090`).
2. Describe **heap** allocation for closures, boxed values—GC when language automates memory.
3. Explain **GC basics**: tracing roots, stop-the-world pauses vs incremental trade-offs named.
4. Mention **JIT/AOT** spectrum—startup vs peak performance framing (`CSE-255`/`CSE-090`).
5. Sketch **memory model** challenges with threads—happens-before named lightly (`CSE-210`).
6. Connect **exceptions** to stack unwinding costs at ABI boundaries.
7. Ethics: performance claims require measurement—avoid mythology (`CSE-260` honesty tie).
8. Scope guard: **one lecture cannot replace** compilers + OS courses—coverage realistic.

---

### Lecture 10 — Language design trade-offs

**Builds on:** L1–9 recurring tensions.

**Teachable lines (8):**
1. Frame trade-off axes: **safety vs control**, **simplicity vs expressiveness**, **speed vs clarity**.
2. Discuss **DSL design**: narrow domains, restricted semantics, escape hatches discipline.
3. Compare **gradual typing** philosophy—optional safety ramp vs unsound corners honesty.
4. Review **interoperability** pain: FFI and memory models across languages (`CSE-070`).
5. Ethics: **who pays for complexity**—experts vs newcomers; inclusivity in language UX (`CSE-260`).
6. Summarize **design process**: user studies, RFCs, versioning pain—engineering not art alone.
7. Bridge explicitly to **`CSE-255`**: implementations force honest semantics decisions.
8. Close: languages shape thought—**choose abstractions responsibly** in your own APIs.

---

### Connections

- Complements: `CSE-070`, `CSE-090`, `CSE-210`; enables deeper work in `CSE-255`.
