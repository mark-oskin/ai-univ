## CSE-070 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — C as a “portable assembly”

**Builds on:** *Assumes:* solid imperative programming (`CSE-010`–level); first exposure to memory-address reasoning.

**Teachable lines (8):**
1. Separate what the **C abstract machine** guarantees from what is **implementation-defined** or **undefined**.
2. Explain why C is used for systems: predictable mapping toward machine operations without hiding pointers.
3. Outline the **compile → link → load → run** toolchain at a student-debuggable level.
4. Introduce translation units as boundaries that determine ** linkage and visibility**.
5. Connect `-std`, `-Wall`, `-g`, `-O` switches to diagnostics vs optimization surprises (preview).
6. State why “works on my machine” differs from portable C (ABI, endianness preview).
7. Preview **sanitizers** as correctness amplifiers without replacing reasoning.
8. Pose the course question: how do we keep **intent** aligned with **representation**?

---

### Lecture 2 — Memory model basics

**Builds on:** L1 (translation units; C’s bare memory view).

**Teachable lines (9):**
1. Draw **automatic vs static vs allocated** lifetime regions and tie each to activation/scope rules.
2. Explain **stack frames** without yet doing full ABI (defer details to motivation only).
3. Define **pointer** as an address-valued expression; **`&` / `\*`** operations at a schematic level.
4. Introduce **aliasing**: two pointers may name the same storage; optimizer assumptions vs `restrict` preview.
5. Explain **heap allocation** (`malloc`/`free`) as explicit lifetime responsibility.
6. Enumerate classic errors: **use-after-free**, **double-free**, **leaks**—as patterns, not anecdotes.
7. Tie **sizes** (`sizeof`) and **alignment** awareness without full layout rules yet.
8. Warn that **integer ↔ pointer** casts hide platform dependence.
9. Bridge: memory bugs are security bugs (`CSE-240` teaser).

---

### Lecture 3 — Structs and data layout

**Builds on:** L2 (lifetime, pointers, sizeof introduction).

**Teachable lines (8):**
1. Present **structs** as grouped offsets; motivate **.member** vs contiguous byte views.
2. Explain **alignment and padding** as ABI-driven insertion between members.
3. Demonstrate layout can change with **reordering**—teach “never rely on unpublished layout” default.
4. Sketch **endianness** when dumping structs as bytes (`uint8_t *` walks).
5. Discuss **serialization risks**: naive `fwrite(struct)` breaks across compilers/platforms.
6. Preview **packed** pragma costs (alignment faults, slower access).
7. Tie to network byte order preview for `CSE-220`.
8. Reinforce invariant thinking: representational choices are part of the API contract.

---

### Lecture 4 — Ownership discipline in C

**Builds on:** L2–3 (heap, layout, pointers).

**Teachable lines (8):**
1. Define **ownership**: who allocates, who frees, who may alias during lifetime.
2. Teach **paired acquire/release** idioms (`fopen`/`fclose`, `malloc`/`free`).
3. Discuss **transfer of ownership** across APIs (caller vs callee frees) via documentation discipline.
4. Outline **error handling conventions**: sentinel returns, `errno`, and avoiding half-initialized outputs.
5. Present **goto cleanup** vs deep nesting trade-offs ( readability vs correctness).
6. Warn about **exceptions** absent—errors are values and control flow.
7. Tie **consistent error paths** to debuggable programs.
8. Preview **resource trees** for multi-handle subsystems.

---

### Lecture 5 — Debugging low-level programs

**Builds on:** L1–4 ( toolchain + memory errors).

**Teachable lines (8):**
1. Teach **breakpoint / step / examine memory** workflows in a debugger tied to source + disassembly glance.
2. Interpret **stack traces** with missing symbols vs `-g` builds.
3. Explain **core dumps**: when generated, how to relate to crashing instruction.
4. Introduce **watchpoints** on addresses for heap corruption hunts.
5. Position **sanitizers** (ASan/UBSan) as repro-first accelerators.
6. Give **printf debugging** discipline: flush, ordering, not altering timing bugs accidentally.
7. Teach **binary search on commits** for regressions (ties `CSE-000`).
8. Emphasize minimal reproducers as professional habit.

---

### Lecture 6 — Building and linking

**Builds on:** L1 (toolchain overview); `CSE-090` bridge optional for symbol mental model.

**Teachable lines (8):**
1. Separate **declaration** (`*.h`) from **definition** (`*.c`) and include guard hygiene.
2. Explain **ODR-like discipline** in C: exactly one definition across TU for non-inline symbols.
3. Describe **object files** carrying symbols and unresolved references.
4. Contrast **static** vs **shared** libraries: link-time embedding vs runtime `dlopen` preview.
5. Walk **linker errors**: undefined reference vs multiply defined symbols.
6. Introduce `-L/-l` search paths and ordering pitfalls.
7. Mention **version scripts** / sonames only as “exists” for later systems courses.
8. Connect to reproducible builds: flags recorded in build system.

---

### Lecture 7 — Systems I/O

**Builds on:** L4 (ownership); L6 (building programs using libc).

**Teachable lines (8):**
1. Present **file descriptors** as the Unix unifying handle for byte streams.
2. Contrast **POSIX read/write** vs **stdio buffering** model (`FILE*`).
3. Explain **buffering modes** (full/line/none) and surprise latency in logs/pipes.
4. Teach correct **partial read/write** loops; never assume “all bytes at once.”
5. Introduce **non-blocking** and **select/poll** as preview (`CSE-210`).
6. Map **errno** patterns for recoverable vs fatal I/O errors.
7. Discuss **binary vs text** I/O and newline portability.
8. Tie slow I/O to **wall time** vs CPU time (`CSE-090` callback).

---

### Lecture 8 — Concurrency foundations

**Builds on:** L2 (shared memory); `CSE-210` preview cooperation.

**Teachable lines (8):**
1. Differentiate **process** isolation vs **threads** sharing an address space.
2. Define **data race**: unsynchronized concurrent rw to the same location—UB in C11 memory model terms (informal).
3. Introduce **mutex** as mutual exclusion and **deadlock** sketch.
4. Present **condition variables** as “wait until predicate true” pattern.
5. Warn about **atomicity** of read-modify-write on counters without atomics.
6. Show how **compiler reorderings** break naive flag polling (ties optimization course later).
7. Position **pthread** vs platform APIs as secondary; concepts primary.
8. Bridge to OS scheduler view in `CSE-210`.

---

### Lecture 9 — Networking preview

**Builds on:** L7 (byte streams); `CSE-220` as destination course.

**Teachable lines (8):**
1. Present **socket** as FD + bind/connect/accept vocabulary only.
2. Explain **byte order** (`htonl`, `htons`) before writing structs into packets.
3. Motivate **framing**: messages need length/type boundaries atop byte streams.
4. Sketch **blocking vs non-blocking** accept loops (ties L7/L8).
5. Introduce **UDP vs TCP** responsibilities at API level (reliability preview).
6. Warn about **partial sends** mirroring partial writes.
7. Tie **string protocols** parsing hazards (injection preview `CSE-240`).
8. Position full layering story for `CSE-220`.

---

### Lecture 10 — Security and robustness preview

**Builds on:** L2–5 (memory), L7–9 (I/O + net).

**Teachable lines (9):**
1. Classify **memory safety** bug families: overflow, UAF, format string, integer wrap (bridge `CSE-240`).
2. Teach **input validation** as boundaries: trust zones and parsing discipline.
3. Introduce **threat modeling** light: assets, adversaries, attack surfaces on a student project scale.
4. Recommend **least privilege** for file permissions and dropping credentials when possible.
5. Tie **secure coding** habits: initialize, check lengths, avoid undefined prints.
6. Summarize sanitizer + fuzzing roles as *testing amplifiers*.
7. Map **next systems courses**: `CSE-210` (kernel), `CSE-220` (network stack depth).
8. Reinforce professional narrative: robustness is measurable and negotiable.
9. Close loop with L1—why C responsibility matters at scale.

---

### Connections
- Next: `CSE-210`; supports `CSE-220`, `CSE-200`, `CSE-240`.
