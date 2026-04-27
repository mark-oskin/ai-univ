## CSE-090 — Lecture-by-lecture topics (10 lectures)

This file is the **authoritative outline**: each **segment** breaks a lecture into teachable chunks; **sub-topics** under a segment are the minimum ideas to cover in prose, examples, figures, or interactives before moving on. **Teachable lines** (below each lecture title) are the ordered **5–15 must-cover steps** for that day; segments A1, B2, etc. are the finer authoring checklist mapped to web segments.

Pedagogy conventions for every course appear in [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

Interactive HTML implements these segments under `web/courses/CSE-090/lecture-NN.html` (see segment ↔ anchor names in each lecture’s outline). Assembly examples assume **RISC-V** unless stated otherwise.

**Web enrichment standard:** every lecture page includes at least one **worked RV64 listing**, **execution-style table** (PC / registers / memory), or **datapath snapshot**—not only prose—so students can rehearse “what happens step by step.”

---

### Lecture 1 — The abstraction stack

**Builds on:** None (course entry). *Assumes:* prior exposure to programming; no architecture background required.

**Teachable lines (10):**
1. Motivate layered vocabulary: “same program, different laptops” ⇒ need names for where performance differs.
2. Define **ISA** as the correctness contract (instructions, programmer-visible registers, memory model).
3. Contrast **microarchitecture**: implementation choices change speed/power, not ISA meaning for user-level code.
4. State **OS** responsibilities (virtual memory, processes, privileges, interrupts) as policy on top of ISA mechanisms.
5. Separate **ABI** from ISA: calling conventions and object formats so `.o` files link across TU boundaries.
6. Trace **toolchain**: preprocessor → compiler → assembler → relocatable object → linker → loader / dynamic linker.
7. Explain **stored-program model**: PC advances through instruction bytes; von Neumann vs split I-fetch bandwidth (Harvard flavor).
8. Apply **CPU time = IC × CPI × clock period**; relate **IPC** to CPI and frequency for throughput.
9. Contrast **wall time** vs **CPU time**; contrast optimizing **latency** vs **throughput**.
10. Practice classifying observations by layer; address misconceptions (ISA⇒speed, GHz-only, “compiler picks ISA”).

#### Segment A — Why layers exist
- **A1** Problem: same program, different speed on two laptops—need vocabulary for *where* differences live.
- **A2** ISA as contract: programmer-visible instructions, registers, memory model; correctness portability.
- **A3** Microarchitecture as implementation: pipelines, caches, predictors; performance portability not guaranteed.
- **A4** OS role: virtual memory, processes, privileges, interrupts—uses ISA mechanisms but defines policy.
- **A5** ABI vs ISA: calling conventions and object formats so separately compiled objects link.

#### Segment B — End-to-end toolchain
- **B1** Source → preprocessor → compiler: what each stage preserves or throws away.
- **B2** Assembly and machine encoding: mnemonics vs bit patterns; object file as relocatable machine code + metadata.
- **B3** Linker: symbol resolution, relocation, static vs dynamic libraries; typical “undefined reference” causes.
- **B4** Loader / OS: segments, mmap, entry point; dynamic linker’s role for shared objects.

#### Segment C — Stored-program model
- **C1** Von Neumann: instructions and data in one address space; PC semantics.
- **C2** Harvard vs unified ISA: split I/D at μarch for bandwidth even when ISA looks unified.
- **C3** Self-modifying code and I/D coherence (preview only).

#### Segment D — Performance decomposition
- **D1** CPU time = IC × CPI × clock period; identify which term moved when speed changes.
- **D2** IPC = 1/CPI (scalar intuition); relationship to frequency for instruction throughput.
- **D3** Wall time vs CPU time: I/O, scheduling, DVFS.
- **D4** Throughput vs latency: one critical path vs many instructions in flight.

#### Segment E — Classify observations
- **E1** Practice: assign phenomena to ISA / μarch / OS / toolchain layers.
- **E2** Edge cases: syscall opcode (ISA) vs handler policy (OS); cache size (μarch).

#### Segment F — Misconceptions & recap
- **F1** Same ISA ⇒ same speed; GHz-only thinking; “compiler picks ISA.”

---

### Lecture 2 — Data representation

**Builds on:** L1 (bits as instruction/data in memory; toolchain mentions integers). *Mini-bridge if needed:* remind positional notation from prior math.

**Teachable lines (11):**
1. Interpret **unsigned** *n*-bit patterns as 0 … 2ⁿ−1 and relate bit weights to hex dumps.
2. Read **hex** groupings as an alignment/endian visualization aid, not semantic by itself.
3. State **two’s complement** signed range and why there is one extra negative.
4. Negate via **NOT + 1**; recognize −2ⁿ⁻¹ has no positive partner.
5. Treat signed overflow as modular arithmetic; flag **C signed overflow UB** at high level.
6. Choose **zero-extend vs sign-extend** when widening based on signedness intent.
7. Explain **narrowing** as low-bit truncation with possible reinterpretation.
8. Label **IEEE-754** fields (sign, exponent, fraction) and implicit leading bit for normals.
9. Explain **biased exponent** storage and why it helps comparison hardware.
10. Catalog **zeros, subnormals, ∞, NaN** and NaN propagation in typical ops.
11. State **non-associativity** / rounding vs real arithmetic and testing hazards.

#### Segment A — Unsigned integers
- **A1** Positional interpretation; range 0 … 2ⁿ−1.
- **A2** Hex & grouping for reading dumps; alignment visibility in hex editors (preview).

#### Segment B — Two’s complement
- **B1** Range −2ⁿ⁻¹ … 2ⁿ⁻¹−1; why there is one extra negative.
- **B2** Negation: bitwise NOT + 1; edge case −2ⁿ⁻¹.
- **B3** Overflow as modular arithmetic; C undefined behavior reminder (brief).

#### Segment C — Extension and narrowing
- **C1** Zero-extend vs sign-extend when widening.
- **C2** Narrowing truncates high bits; value may change interpretation.

#### Segment D — IEEE-754 floating (conceptual)
- **D1** Fields: sign, exponent, fraction; implicit leading bit for normals.
- **D2** Bias and exponent encoding; why bias helps comparison.
- **D3** Zeros, subnormals, infinity, NaN; NaN propagation.
- **D4** Non-associativity and rounding; contrast with real arithmetic.

---

### Lecture 3 — Assembly essentials

**Builds on:** L2 (bit patterns, extend/narrow); L1 (ISA vs ABI preview). *Introduce if missing:* register vs memory operands.

**Teachable lines (9):**
1. Name **x0–x31** plus ABI roles (**x0** wired zero, **ra** return link, **sp**, **a0–a7** args, **s0–s11** callee-saved); connect register pressure to spills (preview).
2. Contrast **load/store ISAs** (RISC-V: memory only via load/store ops) vs CISC-style memory operands.
3. Build **effective addresses** RISC-V-style: loads/stores use **rs1 + 12-bit imm**; arrays often need **slli/add** then load (no fused x86-style EA in one insn).
4. Explain **PC-relative** branches (BEQ/BNE/…) and **auipc + jalr** patterns for PIC / far calls.
5. State **12-bit immediate** limits and **lui / auipc + addi** sequences for large constants.
6. Tie **compare + branch** RISC-V-style: branches compare two registers (or vs **x0**); wider compares use **slt/sltu** then branch—no implicit flags register.
7. Point forward: branch latency motivates prediction (L6).
8. Position **calls**: **jal/jalr**, arguments in **a0–a7**, link in **ra** unless overridden.
9. Motivate **alignment** and struct padding as ISA/ABI-facing performance issues.

#### Segment A — Registers and operands
- **A1** `x` registers + **`x0`**, **`sp`**, **`ra`**, PC semantics; finite pressure → spills (preview).
- **A2** Load/store architectures vs memory operands (CISC contrast).

#### Segment B — Addressing modes
- **B1** Base + **imm₁₂** for loads/stores; indexed addressing via explicit ALU ops first (contrast fused addressing on other ISAs).
- **B2** PC-relative branches and **`auipc`/`jalr`** PIC intuition.
- **B3** Immediate width; **`lui`/`auipc`** materialization patterns.

#### Segment C — Control flow
- **C1** Conditional branches compare registers; optional **`slt`**/**`sltu`** pipelines—no flags machine.
- **C2** Basic blocks, jumps, merge points; loops as backward branches.
- **C3** Why branch resolution latency motivates prediction (forward pointer to L6).

#### Segment D — Calls (preview)
- **D1** Argument passing contract points to ABI (L4); call instruction saves return address.

#### Segment E — Alignment & memory access
- **E1** Why aligned accesses are cheaper; struct padding (preview).

---

### Lecture 4 — Calling conventions + stack

**Builds on:** L3 (calls preview, alignment); L1 (ABI definition). *Concrete syntax:* **RISC-V RV64** ELF psABI unless noted.

**Teachable lines (12):**
1. State **stack growth** toward **lower addresses** and allocate/free via **`addi sp`** (no hardware push/pop).
2. Apply **16-byte SP alignment** before calls (RV64 psABI) and name **red-zone** idea where platforms define it.
3. Enumerate **frame contents**: saved **ra**, callee-saved **s0–s11**, locals/spills, **outgoing args** for the next call.
4. Connect **prologue/epilogue** to concrete **`sd`** / **`ld`** sequences; optional **frame pointer** **`s0`** for debuggers.
5. Separate **caller-saved** (**t0–t6**, **a0–a7**) vs **callee-saved** (**s0–s11**) obligations across a **`jal`**.
6. Trace **`jal`** / **`jalr`**: **`jal rd, label`** writes **PC+4** into **`rd`** (usually **`ra`**); **`ret`** ≡ **`jalr zero, 0(ra)`** (pseudoinstruction).
7. Explain **leaf** vs **non-leaf**: any callee that performs **`jal`** must preserve **`ra`** (usually spill **`ra`** first).
8. Explain **scalar returns** in **a0**/**a1** and **large struct return** via hidden buffer pointer (ABI-specific pattern).
9. Cover **variadic** argument overflow from registers onto the stack; **format-string** type hazards.
10. Tie **DWARF** unwind info and symbols to **backtraces** under **inlining**/**`-O`**.
11. Read a short **RV64 listing** and narrate **register + stack** state after each instruction (execution walkthrough).
12. Preserve **caller-saved** temps across a nested **`jal`** by spill/reload or register choice.

#### Segment A — Stack discipline
- **A1** Descending stack; **`addi sp, sp, -N`** allocates **N** bytes.
- **A2** Alignment / red-zone awareness (platform doc).

#### Segment B — Stack frames & RISC-V examples
- **B1** Frame slots: saved **ra**, saves, locals, outgoing args; map to **`sd` offsets**.
- **B2** Prologue/epilogue patterns; **`ret`** pseudoinstruction.

#### Segment C — RV64 psABI register roles
- **C1** **`t*`/`a*` caller-saved** vs **`s*` callee-saved** table; who saves **`ra`** when calling deeper.
- **C2** Returns in **a0/a1**; large aggregates via pointer argument (concept).

#### Segment D — Variadic and edge cases
- **D1** Variadic + safe **`printf`** discipline.
- **D2** DWARF / optimized backtraces.

#### Segment E — Execution walkthroughs
- **E1** Step **PC**, **sp**, **ra** through a minimal **`jal`/`jalr`** sequence (table or interactive).
- **E2** Caller saves a **temp** across an inner call (spill to stack or move to **callee-saved**).

---

### Lecture 5 — Datapath and control

**Builds on:** L1 (fetch/decode mental model); L3–4 (what instructions *do*). *Bridge:* opcode → actions.

**Teachable lines (9):**
1. Place **PC, I-mem, RF, ALU, D-mem, muxes** in the mental datapath picture.
2. Contrast **single-cycle vs multi-cycle vs pipelined** stories (preview pipeline overlap).
3. Walk **F/D/X/M/W** responsibilities for one instruction’s snapshot.
4. Note **immediate extension** timing and register read/write conceptual timing.
5. Map **opcode → control signals** (ALU op, mem RW, reg write, branch select).
6. Argue **critical path** sets clock in single-cycle designs.
7. Name **structural / RAW / control** hazards at a high level; pointer to L6.
8. Contrast **`add`** vs **`ld`/`sd`**: memory stage busy on loads/stores; address generation before data memory.
9. Follow sign/zero extension path for **`lw`/`ld`** results into the register file at writeback.

#### Segment A — Datapath building blocks
- **A1** PC, instruction memory, register file, ALU, data memory, muxes.
- **A2** Single-cycle vs multi-cycle vs pipelined *mental* models.

#### Segment B — Five-stage path
- **B1** Fetch, decode, execute, memory, writeback responsibilities.
- **B2** Where immediates are extended; register file read/write timing (concept).

#### Segment C — Control unit
- **C1** Opcode → control signals: ALU op, mem read/write, reg write, branch mux.
- **C2** Critical path sets clock period in single-cycle designs.

#### Segment D — Hazards (preview)
- **D1** Structural, data (RAW), control; forward to L6.

#### Segment E — Worked RV snapshots (web)
- **E1** Trace **`add`** vs **`ld`** through F/D/X/M/W—highlight when **M** touches D-cache.
- **E2** (preview) **`jal`** PC mux vs pure ALU ops—ties L3–4 to datapath picture.

---

### Lecture 6 — Pipelining (intro)

**Builds on:** L5 (five-stage path, hazards preview).

**Teachable lines (8):**
1. Separate **throughput** (ideal CPI→1) from **latency** through the pipe for one instruction.
2. Use a **space-time / reservation** diagram for overlapping ops.
3. Define **RAW** and explain **forwarding** vs bubbles.
4. Explain **load-use** as a forwarding limit requiring stalls.
5. Describe **branch resolution delay** and **mispredict flush** cost scaling with depth.
6. Combine **event rates × penalties** for simple CPI storytelling.
7. Walk a concrete **`lw` → dependent op** pair and insert the **bubble** where forwarding cannot reach.
8. Relate **structural hazards** (single memory port) to **load/use** scheduling in microbenchmarks.

#### Segment A — Throughput vs latency
- **A1** Ideal CPI → 1 on scalar pipeline; latency of one op still multi-cycle through pipe.
- **A2** Space-time / reservation view of overlapping instructions.

#### Segment B — Data hazards
- **B1** RAW definition; forwarding paths; when bubbles still needed (load-use).

#### Segment C — Control hazards
- **C1** Branch resolution delay; mispredict flush cost grows with depth.

#### Segment D — CPI with stalls
- **D1** Combine event rates with penalties for first-order CPI storytelling.

#### Segment E — Load-use worked trace (web)
- **E1** RV **`lw`/`add`** pairing with explicit stall notation on the reservation table.

---

### Lecture 7 — Memory hierarchy

**Builds on:** L5–6 (memory stage, stalls); L1 (CPI factors).

**Teachable lines (9):**
1. Motivate **latency vs capacity** tradeoffs in a layered hierarchy.
2. Define **temporal** and **spatial** locality with concrete access patterns.
3. Explain **cache line** and **tag/index/offset** address decomposition (high level).
4. Contrast **direct-mapped** vs **set-associative** conflict behavior.
5. Classify **compulsory / capacity / conflict** misses and levers for each.
6. Apply **AMAT** and sensitivity to hit time, miss rate, penalty.
7. Relate **stride, working set, prefetch** to observed miss behavior; note pointer chasing limits.
8. Compute **AMAT** numerically from toy **t_hit**, **miss rate**, **penalty**—state which knob helps which workload.
9. Tie **`lw`/`ld`** effective address bits to tag/index/offset **after** translation (conceptual ordering).

#### Segment A — Why hierarchy
- **A1** Latency vs capacity tradeoff; technology cost.
- **A2** Temporal and spatial locality definitions with examples.

#### Segment B — Cache basics
- **B1** Line/block; tag/index/offset address decomposition (high level).
- **B2** Direct-mapped vs set-associative conflict behavior.

#### Segment C — Misses
- **C1** Compulsory, capacity, conflict; which levers fix which.

#### Segment D — AMAT
- **D1** AMAT = hit time + miss rate × penalty; sensitivity to each term.

#### Segment E — Program interaction
- **E1** Stride, working set, prefetch (concept); pointer chasing pain.

---

### Lecture 8 — Virtual memory overview

**Builds on:** L7 (physical memory latency); L1 (OS role preview).

**Teachable lines (7):**
1. Motivate **large private VA space** per process and **isolation** goals.
2. Split VA into **VPN + offset**; map VPN→PFN via **multi-level page tables** (cost of walks).
3. Position **TLB** as translation cache; distinguish **TLB miss** vs **page fault**.
4. Describe **demand paging** vs **invalid access** outcomes (fault → OS handler).
5. Interpret **PTE permission bits** and **W^X / DEP** intuition.
6. Narrate three outcomes for one **`ld`**: **TLB hit**, **TLB miss + successful walk**, **faultable PTE**.
7. Note **fence / SFENCE.VMA** class instructions exist for OS-visible translation coherence (preview only).

#### Segment A — Goals
- **A1** Illusion of large private address space; isolation between processes.

#### Segment B — Translation
- **B1** VPN/PFN; multi-level page tables; page walk cost.
- **B2** TLB as translation cache; TLB miss vs page fault distinction.

#### Segment C — Faults and OS
- **C1** Valid reference but not resident → page-in; invalid → SIGSEGV path (concept).

#### Segment D — Protection
- **D1** PTE permission bits; W^X / DEP intuition.

---

### Lecture 9 — I/O and interrupts (preview)

**Builds on:** L8 (physical address spaces / kernel); L5–6 (exceptions as control hazards preview).

**Teachable lines (8):**
1. Compare **MMIO vs port I/O** and typical **memory-map regions**.
2. Enumerate **status/data/control** register roles and polling loops.
3. Outline **IRQ delivery**, masking, priority; note **kernel transition** overhead.
4. Explain **DMA descriptor** programming and **completion** paths (IRQ vs poll).
5. Flag **DMA/cache coherence** as an OS/hardware follow-on topic.
6. Reason **polling vs interrupts** from event rate and latency budgets.
7. Connect **user → kernel** via **syscall** (**`ecall`**) on RISC-V to the “exception as control hazard” mental model.
8. Name **fence / cache maintain I/D** as the class of ISA-level tools for DMA visibility (hand-wavy, OS-course follow-on).

#### Segment A — Device visibility
- **A1** MMIO vs port I/O; memory map regions.
- **A2** Device registers: status, data, control—polling loops.

#### Segment B — Interrupts
- **B1** IRQ delivery, masking, priority (concept); user vs kernel transition cost.

#### Segment C — DMA
- **C1** CPU programs descriptors; completion via IRQ or status bit.
- **C2** Cache coherence with DMA (pointer to OS/hardware courses).

#### Segment D — Polling vs interrupts
- **D1** Rate-based tradeoff: when polling wastes cycles vs when IRQ overhead dominates.

---

### Lecture 10 — Performance case studies

**Builds on:** L1 (CPU time), L7 (AMAT), L6 (CPI stalls), full course vocabulary.

**Teachable lines (8):**
1. Argue **profile-first** and distinguish hotspot from noise.
2. List **microbenchmark traps**: warm-up, DCE, turbo, affinity.
3. Combine **IC×CPI×T** with **AMAT** narratives for end-to-end stories.
4. Apply qualitative **Amdahl**: serial fraction caps speedup.
5. Narrate **memory vs frontend vs compute** bounds with evidence, not labels alone.
6. Map continuations to **CSE-070**, **CSE-210**, **CSE-320**.
7. Build one **integrated numeric story**: IC × CPI × T plus memory contribution via AMAT/CPI inflation—not independent anecdotes.
8. Cross-check **profiler hotspots** against **`objdump`** RV listings so measured time matches retired instructions.

#### Segment A — Measurement hygiene
- **A1** Profile before optimize; hotspot vs noise.
- **A2** Microbenchmark pitfalls: warm-up, DCE, turbo, affinity.

#### Segment B — Reasoning tools
- **B1** Revisit IC×CPI×T and AMAT together for end-to-end stories.
- **B2** Amdahl: serial fraction caps parallel speedup.

#### Segment C — Bottleneck narrative
- **C1** Memory vs frontend vs compute bound; use evidence not slogans.

#### Segment D — Continuations
- **D1** Map to CSE-070 (measurement), CSE-210 (OS paths), CSE-320 (μarch depth).

---

### Connections
- Next: `CSE-070`, `CSE-210`; supports `CSE-240` (low-level security).
