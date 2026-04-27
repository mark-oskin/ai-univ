## CSE-255 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Compiler goals and constraints

**Builds on:** `CSE-070` (programs as artifacts); `CSE-090` (performance measurement mindset).

**Teachable lines (8):**
1. State compiler jobs: **translate** source to executable while preserving **observable semantics** (per language spec).
2. Balance **correctness**, **performance**, **diagnostics**, **compile time**—four-way tension.
3. Sketch **frontend / middle / backend** responsibilities—where each failure mode appears.
4. Introduce **IR** as contract between phases—tooling reuse (`LLVM` as exemplar name only).
5. Explain **optimization levels** `-O0..-O3`: debuggability vs speed trade-offs.
6. Tie **warnings** to cost of reliability—treat serious warnings as errors culturally.
7. Ethics: **miscompilation** is a security issue—trust chain starts here (`CSE-240` bridge).
8. Preview whole course arc: analysis enables optimization enables codegen discipline.

---

### Lecture 2 — Lexing and parsing (overview)

**Builds on:** L1 pipeline; informal grammars from prior programming courses.

**Teachable lines (8):**
1. Separate **lexical** structure (tokens) from **syntactic** structure (trees)—why two phases.
2. Describe **regex / DFAs** intuition for tokens—avoid full automata proofs unless course extends.
3. Present **CFGs** as recursive structure—ambiguity as language design bug or feature.
4. Compare **parse trees vs ASTs**—ASTs drop punctuation; easier semantic attachment.
5. Name **recursive descent** vs **table-driven** parsers—trade-offs for error messages.
6. Discuss **error recovery**: panic mode vs fancier sync sets—student-facing compiler UX.
7. Misconception: parsing ≠ semantics—types come next lecture.
8. Exercise: sketch AST shape for tiny expression grammar—shared vocabulary with `CSE-250`.

---

### Lecture 3 — Semantic analysis

**Builds on:** L2 (AST); `CSE-250` typing intuition optional reinforcement.

**Teachable lines (8):**
1. Define **symbol tables**: scopes → bindings for values/types—stack of maps mental model.
2. Explain **name resolution**: imports, shadowing, qualified names—tie to language rules literally.
3. Outline **type checking** as recursive AST walks emitting errors with source locations.
4. Introduce **overload resolution** sketch—candidate sets and conversions—keep high level.
5. Cover **semantic constraints**: definite assignment, reachability—soundness helpers.
6. Describe **AST decoration**: attach types/symbols to nodes for backend consumers.
7. Bridge **attributes** (inherited/synthesized) concept—fundamentals for later dataflow (`L5`).
8. Operational discipline: **good diagnostics** cite spans; compilers teach empathy.

---

### Lecture 4 — Intermediate representations

**Builds on:** L3 decorated AST; control flow intuition from programming.

**Teachable lines (8):**
1. Motivate lowering AST → **IR**: uniform nodes for optimization + codegen.
2. Present **three-address code** shape: temporaries, explicit operations—readable pseudo-ASM.
3. Explain **CFG**: basic blocks + edges—foundation for analyses (`L5`).
4. Introduce **SSA** intuition: each variable assigned once—φ-nodes at merges named, not derived fully.
5. Discuss **Phi functions** purpose: reconcile merged paths—why SSA aids optimization.
6. Compare **high-level IR** vs **machine IR**—when lowering happens multi-stage.
7. Tie IR to **debug info mapping**: line tables between IR and source (`L9`).
8. Warn: IR choices affect **optimization power**—engineering decisions, not trivia.

---

### Lecture 5 — Data-flow analysis (conceptual)

**Builds on:** L4 CFG/SSA intuition.

**Teachable lines (8):**
1. Frame analyses as **fixed-point iteration** over finite lattices—termination intuition only.
2. Work **liveness**: variable live if used before redefine—register pressure motivation.
3. Work **reaching definitions**: which assignments can reach a point—foundation for many opts.
4. Explain **approximation**: conservative may-must sets—soundness vs precision trade-off.
5. Describe **iteration order** and efficiency: reverse postorder heuristics named lightly.
6. Connect to **dead code elimination** and **store/load forwarding** opportunities.
7. Ethics: optimizations must preserve **language-specified observability**—undefined behavior caveat (`CSE-070`).
8. Scope: **no full monotone framework exam** unless course extends—patterns matter.

---

### Lecture 6 — Optimization basics (overview)

**Builds on:** L4–5 (IR + analyses).

**Teachable lines (8):**
1. Classify optimizations: **local/peephole** vs **global** vs **interprocedural** scope.
2. Teach **constant folding/propagation** as analysis + rewrite—quick wins.
3. Explain **common subexpression elimination (CSE)**—redundancy removal on IR.
4. Discuss **inlining** benefits (context) vs costs (code size, compile time)—judgment calls.
5. Introduce **strength reduction** / **induction variables** loops preview—ties runtime gains.
6. Warn about **speculation** and guards—must respect memory and exception models.
7. Measurement: **profile-guided optimization** idea—evidence-based compiler flags (`CSE-090`).
8. Reiterate soundness: each pass proves **refinement** not “clever hacks” ad hoc only.

---

### Lecture 7 — Register allocation (concept)

**Builds on:** L5 live ranges; `CSE-090` machine model.

**Teachable lines (8):**
1. State problem: map **many temporaries** to **k registers** with interference constraints.
2. Explain **interference graph**: edges if live ranges overlap—cannot share register.
3. Sketch **graph coloring** allocator—spill when χ > k—spills cost loads/stores.
4. Discuss **coalescing** moves to eliminate copy instructions—engineering detail big impact.
5. Cover **calling conventions**: caller-saved vs callee-saved—ABI forces partial coloring.
6. Mention **linear scan** as fast alternative—used in JITs—trade precision for time.
7. Tie to **debuggability**: variable locations during optimization—DWARF complexity hint (`L9`).
8. Performance story: spills dominate sometimes—why **instruction scheduling** neighbors matter.

---

### Lecture 8 — Code generation basics

**Builds on:** L4 IR; `CSE-090` ISA exposure.

**Teachable lines (8):**
1. Outline **instruction selection**: IR patterns → machine instructions—DAG tiling intuition.
2. Explain **calling conventions** tie-in: arguments/results/stack alignment—ABI as contract.
3. Discuss **instruction scheduling** basics: pipelines expose ILP (`CSE-320` preview).
4. Present **legalization**: widen/narrow ops to ISA-supported forms—before register allocation.
5. Cover **position-independent code** concerns on modern OSes—PC-relative addressing named.
6. Safety: **sandboxed codegen** vs trusted compilers—supply chain angle (`CSE-240`).
7. Exercise mental: map tiny three-address sequence to pseudo-ASM with calling convention labels.
8. Bridge: codegen quality interacts with **microarchitecture**—measure end-to-end (`CSE-090`).

---

### Lecture 9 — Runtime and ABI integration

**Builds on:** L7–8 (ABI, codegen).

**Teachable lines (8):**
1. Describe **stack frames**: locals, spills, outgoing args, return linkage—diagram discipline.
2. Explain **exceptions** lowering: tables + unwind metadata—why binaries grow.
3. Outline **dynamic linking**: PLT/GOT concepts—lazy symbol resolution costs/security (`CSE-210`).
4. Discuss **debug info**: DWARF line tables + variables—optimized code challenges honesty.
5. Mention **sanitizers instrumentation** as compiler collaboration—catch UB earlier (`CSE-070`).
6. Cover **profiling hooks** and **coverage instrumentation**—compiler-supported workflows.
7. Ethics: **stable ABIs** affect ecosystems—breaking changes harm users (`CSE-260`).
8. Tie **JIT** snapshot: compile fast vs optimize later—warmup truths for services.

---

### Lecture 10 — Secure/robust compilation (overview)

**Builds on:** L1–9; `CSE-070` UB; `CSE-240` mindset.

**Teachable lines (8):**
1. Explain **undefined behavior** as optimizer license—real security consequence when misread.
2. Teach **constant-time** coding expectations: compiler **must not** undo crypto efforts—contract needed.
3. Discuss **spectre-class** mitigations interacting with codegen—trade performance (`CSE-320`/`360` hooks).
4. Introduce **Stack canaries**, **CFI**, **SafeStack** as toolchain features—limits candid.
5. Position **sanitizers and fuzzers** as dev-time complements to formal proof absence.
6. Supply chain: **reproducible builds** + signed toolchains—trust but verify (`CSE-260`).
7. Responsible behavior: **don’t ship `-Ofast` UB** thinking into security boundaries—measure and test.
8. Close: compilers are **policy executors**—language rules + flags = social contract encoded.

---

### Connections

- Builds on: `CSE-070`; complements `CSE-090` and `CSE-110`; pairs with `CSE-250` semantics lens.
