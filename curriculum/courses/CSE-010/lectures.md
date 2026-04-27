## CSE-010 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Programs, values, and behavior

**Builds on:** *Assumes:* none beyond general literacy; optional `CSE-000` tooling comfort.

**Teachable lines (8):**
1. Define **program** as structured instructions operating on **state** (memory, I/O).
2. Contrast **expressions** (produce values) vs **statements** (mutate/control).
3. Introduce **types** informally as sets of allowed values + operations.
4. Use **REPL** to make evaluation order and side effects observable.
5. Teach **variables** as bindings (name → value) with reassignment semantics.
6. Preview **immutability** vs mutation trade-offs for mental models.
7. Establish debugging mindset: predict output before running cells.
8. Set norm: small experiments beat big guesses.

---

### Lecture 2 — Control flow

**Builds on:** L1 (expressions, booleans, basic types).

**Teachable lines (8):**
1. Formalize **boolean operators** and short-circuit evaluation consequences.
2. Teach **if/elif/else** as exhaustive vs partial cases discipline.
3. Present **while/for** patterns: definite iteration vs indefinite with guards.
4. Highlight **off-by-one** and loop invariant thinking (light).
5. Introduce **break/continue** as structured exits—avoid flag spaghetti.
6. Compare **nested conditionals** vs table-driven branching readability.
7. Trace a small program **by hand** on the board as ritual.
8. Tie tests to expected branches (bridge L7).

---

### Lecture 3 — Functions as abstraction

**Builds on:** L2 (control flow inside callable units).

**Teachable lines (8):**
1. Present **parameters** as inputs, **return values** as outputs—contract view.
2. Explain **local scope** vs **global** and why globals complicate testing.
3. Differentiate **pure** vs **impure** functions using examples (time, I/O).
4. Teach **decomposition**: name functions after intent, not mechanics.
5. Introduce **default args** and keyword parameters as API ergonomics.
6. Discuss **docstrings** as executable specifications (light).
7. Refactor a script into functions—demonstrate duplicated logic removal.
8. Preview **recursion** cautiously with depth limits.

---

### Lecture 4 — Collections

**Builds on:** L3 (functions consuming/returning structured data).

**Teachable lines (9):**
1. Compare **list/tuple** mutability semantics and hashing implications (hashable constraint).
2. Teach **dict** as key→value finite map; **set** as uniqueness container.
3. Demonstrate **membership** big-O intuition at introductory level only.
4. Iterate protocols: `for x in container` vs index loops—prefer readability.
5. Introduce **list/dict comprehensions** as declarative loops.
6. Warn about **mutating while iterating** pitfalls.
7. Present **aliasing**: two names referencing same mutable object.
8. Optional **tuple unpacking** patterns for clarity.
9. Bridge: collections become **records** before classes (`CSE-020`).

---

### Lecture 5 — Strings + basic text processing

**Builds on:** L4 (iteration, slicing preview).

**Teachable lines (8):**
1. Explain **Unicode vs bytes** distinction at user-facing level.
2. Teach **slicing**, immutability of strings in Python, and concatenation costs (concept).
3. Introduce **encoding/decoding** errors as real-world bugs.
4. Parse **CSV/line-based** formats defensively—strip, split discipline.
5. Discuss **regex** only as optional power tool with readability warning.
6. Practice normalizing messy inputs (whitespace, casefold preview).
7. Tie text processing to **test cases** with edge strings.
8. Preview injection themes via format misuse (`CSE-240` distant bridge).

---

### Lecture 6 — Files and command-line programs

**Builds on:** L3–5 (functions, strings).

**Teachable lines (8):**
1. Present **context managers** (`with`) for deterministic file closing.
2. Teach **text vs binary** file modes and newline translation surprises.
3. Introduce **`argparse`** patterns: required vs optional flags.
4. Structure **main()** + `if __name__ == "__main__"` as reusable modules.
5. Discuss **stdin/stdout/stderr** roles for pipe composition.
6. Raise **exceptions** as boundary signals—catch narrowly.
7. Compare **raise vs print** for error reporting professionalism.
8. Tiny CLI capstone spec: ingest file, emit summary statistics.

---

### Lecture 7 — Testing for correctness

**Builds on:** L3–6 (functions, CLI, edge thinking).

**Teachable lines (8):**
1. Motivate tests as **executable specifications**.
2. Write **`unittest` or pytest** style tests—pick one consistently.
3. Teach **arrange/act/assert** structure readability.
4. Enumerate **edge cases**: empty input, singleton, large, malformed.
5. Define **regression test** as locking fixed bugs.
6. Introduce **fixtures** / tmp paths for file tests (concept).
7. Warn flaky tests vs code bugs—rerun discipline.
8. Tie coverage tools as hints, not goals (`CSE-000` preview).

---

### Lecture 8 — Debugging in practice

**Builds on:** L7 (tests localize faults).

**Teachable lines (7):**
1. Read **tracebacks** bottom-up: locate exception type and site.
2. Insert **temporary asserts** vs logging for hypotheses.
3. Teach **bisection** on code versions / test cases.
4. Use **debugger** breakpoints when available (IDE intro).
5. Explain **repro minimization** before asking for help.
6. Compareprintf-debug vs structured logging mindset.
7. Reinforce scientific method: hypothesis → experiment → record.

---

### Lecture 9 — Small data modeling

**Builds on:** L4 (dicts/tuples); preparing `CSE-020`.

**Teachable lines (8):**
1. Model entities as **dict records** or **named tuples/dataclasses** preview.
2. Separate **serialization** (`json`) from in-memory shapes.
3. Validate inputs with **explicit checks**—reject early.
4. Discuss **schema evolution** pain when dicts proliferate.
5. Introduce **dataclass** optional as typed record sugar (brief).
6. Sketch migration path toward classes as behavior attaches.
7. Exercise: load JSON dataset; compute aggregates safely.
8. Ethics: treating user data carefully even in homework-scale apps.

---

### Lecture 10 — Capstone patterns

**Builds on:** entire course—integration.

**Teachable lines (8):**
1. Present **problem-solving workflow**: understand → decompose → implement → verify.
2. Teach **refactor under tests**: rename/extract when green.
3. Introduce **feature creep** control via acceptance checklist.
4. Compare **prototype vs production** quality bars honestly.
5. Summarize **complexity preview**: recognize nested loops as risk (`CSE-040`).
6. Map next courses: **`CSE-020`** OOP, **`CSE-040`** structures.
7. Portfolio piece: README with setup + tests + limitations.
8. Celebrate disciplined curiosity—tooling modules continue in `CSE-000`.

---

### Connections
- Next: `CSE-020`
- Bridges to: `CSE-040` (iteration patterns, invariants), `CSE-030` (logic/invariants).
