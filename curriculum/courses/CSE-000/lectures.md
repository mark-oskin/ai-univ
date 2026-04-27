## CSE-000 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — How engineers work

**Builds on:** *Assumes:* none; orientation week suitable.

**Teachable lines (8):**
1. Contrast **opinion vs evidence** in technical disagreements.
2. Teach **iterate**: hypothesis → smallest experiment → measurement → adjust.
3. Map **filesystem paths** (absolute vs relative) and why reproducibility depends on them.
4. Explain **environment variables** as configuration injection (`PATH`, `HOME`).
5. Introduce **shell vs editor vs VCS** roles without mastering any yet.
6. Define **minimal reproducible example** as the professional courtesy unit.
7. Sketch **README contract**: what a teammate needs to run your artifact.
8. Preview **git** as time machine next week—motivation only.

---

### Lecture 2 — Unix shell fundamentals

**Builds on:** L1 (paths, env).

**Teachable lines (9):**
1. Explain **process** model: argv, exit codes 0 vs non-zero semantics.
2. Teach **pipes** as stdout→stdin chaining; **redirects** to files.
3. Demonstrate **combining commands** vs scripts when reuse appears.
4. Present **permissions** `rwx` for user/group/other at conceptual level.
5. Explain **executable bit** + shebang line purpose.
6. Navigate **`which` / `command -v`** for discovering binaries via `PATH`.
7. Warn about **quoting** rules—spaces break naive automation.
8. Introduce **job control** preview (`&`, `Ctrl-Z`) lightly.
9. Safety: **`rm -rf`** cautionary tale without fearmongering.

---

### Lecture 3 — Text, data, and automation

**Builds on:** L2 (pipes); optional `CSE-010` Python for glue.

**Teachable lines (8):**
1. Argue **plain text** as durable interface between tools.
2. Parse **CSV/JSON** lines with defensive assumptions (headers, commas in fields).
3. Introduce **`jq`-like mindset** even if tool optional—structured extraction.
4. Teach **idempotent scripts**: rerunnable without corruption side effects.
5. Compare **batch vs streaming** processing trade-offs.
6. Show **UTF-8** awareness when grepping mixed corpora.
7. Encourage **versioned datasets** alongside code.
8. Bridge: logs become observability (`CSE-260` teaser).

---

### Lecture 4 — Git basics that actually matter

**Builds on:** L1–3 (files, pipelines); collaboration motivation.

**Teachable lines (9):**
1. Present **commit** as snapshot with message contract (imperative mood habit).
2. Teach **staging area** purpose—separate “what changed” from “what ships.”
3. Demonstrate **branch** as parallel narrative; **merge** joins stories.
4. Walk **conflict anatomy**: markers `<<<<<<<`, resolution strategies.
5. Introduce **`git diff` / `git status`** as daily introspection loop.
6. Discuss **`.gitignore`** preventing noise commits.
7. Outline **pull request** review as learning surface—social technical skill.
8. Mention **signing commits** only as advanced availability.
9. Ethics: authorship, plagiarism, secret leakage in repos.

---

### Lecture 5 — Debugging method

**Builds on:** L2–4 (reproducible env, history).

**Teachable lines (8):**
1. Encode **hypothesis** before changing code—write it down.
2. Teach **binary search on diffs/commits** to locate regressions.
3. Insert **assertions** vs logging trade-offs for probe cost.
4. Present **invariants** as statements true at control points.
5. Demonstrate **minimal failing test** encapsulating bug—ties future courses.
6. Schedule **time boxing** to avoid infinite printf spirals.
7. Compare **interactive debuggers** vs tracing—pick tool for fault class.
8. Document root cause + fix in commit message for future you.

---

### Lecture 6 — Testing fundamentals

**Builds on:** L5 (minimize repro); `CSE-010` helpful.

**Teachable lines (8):**
1. Separate **unit vs integration** tests by dependency boundaries.
2. Teach **fixtures** as reusable setup—not copy/paste harness.
3. Argue **determinism**: ban random order dependence without seed control.
4. Introduce **property-based testing** as fuzz-light mindset.
5. Discuss **flaky tests** environmental causes vs code bugs.
6. Position **coverage** as discovery tool, not quality proxy.
7. CI preview: tests as merge gates (`Lecture 8` deeper).
8. Culture: failing test must reproduce failure—no “works on my laptop.”

---

### Lecture 7 — Packaging & environments

**Builds on:** L3–6 (dependencies, reproducibility).

**Teachable lines (8):**
1. Explain **virtual environments** isolating Python packages (or language analog).
2. Teach **pinning versions** (`requirements.lock`, `poetry.lock` concept).
3. Describe **container** as stronger isolation—when warranted.
4. Present **CLI entrypoints** (`console_scripts`) for distributable tools.
5. Discuss **configuration hierarchy**: env vars vs files vs flags precedence.
6. Warn **secrets** never committed—use env + secret managers preview.
7. Build **one-command setup** goal for teammates.
8. Trade-offs: heavyweight docker vs lightweight venv for homework scale.

---

### Lecture 8 — Tooling for quality

**Builds on:** L6–7 (tests, env).

**Teachable lines (8):**
1. Introduce **linters/formatters** as automated style contracts.
2. Explain **type checkers** as optional safety nets—incremental adoption.
3. Present **pre-commit hooks** philosophy—fast feedback locally.
4. Sketch **CI pipeline**: lint → test → artifact (diagram).
5. Differentiate **meaningful coverage** vs excluded trivial files.
6. Teach **build caching** pitfalls when CI mysteriously passes/fails.
7. Position **code review bots** as assistants not authorities.
8. Ethics: automation encodes values—choose rules deliberately.

---

### Lecture 9 — Performance & profiling (preview)

**Builds on:** L5–8 (measurement discipline); `CSE-040` destination.

**Teachable lines (8):**
1. State **“correct first, fast second”** as professional ordering.
2. Introduce **profiler types**: sampling vs instrumentation trade-offs.
3. List **benchmarking pitfalls**: warm-up, caching, background noise.
4. Contrast **Big-O** reasoning vs constant factors in hot loops.
5. Tie **I/O latency** dominance vs CPU micro-opts (`CSE-070` bridge).
6. Recommend **record environment** when publishing benchmark numbers.
7. Show **time command** / coarse tools before fancy profilers.
8. Avoid premature micro-optimization stories as cautionary tales.

---

### Lecture 10 — Reading technical docs like an engineer

**Builds on:** entire course—consolidate habits.

**Teachable lines (8):**
1. Parse **RFC/manpage structure**: summary, semantics, errors, examples.
2. Teach **spec vs implementation** tension—test behavior when unsure.
3. Build **personal knowledge base** (notes, snippets, bookmarks with context).
4. Compare **tutorial vs reference** docs—when each is appropriate.
5. Practice **extracting invariants** from specs for testing.
6. Encourage **secondary sources** verification—trust but verify.
7. Map questions to **minimal experiments** before asking seniors.
8. Lifelong learning posture: docs change—pin versions.

---

### Connections
- Leads into: `CSE-010` (coding), `CSE-050` (labs), `CSE-070` (C toolchains), `CSE-210` (systems workflow).
