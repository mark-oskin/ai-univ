## CSE-090 — Computer Organization & Assembly

### Summary
How software runs on real machines: ISA, assembly programming, datapaths, pipelining (intro), caches, and performance reasoning.

**Reference ISA:** Examples and vocabulary default to **RISC-V** (think **RV32I** or **RV64I** user-level integer code—`x` registers, `lw`/`sw`/`ld`/`sd`, `jal`/`jalr`, PC-relative branches). Other ISAs appear only for contrast (e.g. memory operands, legacy port I/O).

### Prerequisites
- `CSE-050`
- `CSE-020` (programming fluency)

### What this course enables next
- Strongly supports: `CSE-070`, required background for `CSE-210`, helpful for `CSE-240`

### Learning objectives
- Read/write basic **RISC-V** assembly and understand its calling conventions / ABI (intro).
- Explain how instructions execute via datapath/control.
- Reason about performance: CPI, cache behavior, locality.
- Connect high-level language constructs to machine behavior.

### Interactive web lectures (optional)
HTML versions of all lectures live under `web/courses/CSE-090/` (start at `index.html`). They share `web/styles/course-lecture.css` with other course pages (accent color set per course).
