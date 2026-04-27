## CSE-050 — Lecture-by-lecture topics (10 lectures)

This file is the **authoritative outline** for teaching and for building interactive web pages under `web/courses/CSE-050/`. Pedagogy conventions for all catalog courses appear in [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

### How to use this document

- **Teachable lines** — Ordered steps for class: definitions before applications; each line should be intelligible given **Builds on** and earlier lines in the same lecture.
- **Segments (A1, B2, …)** — Granular authoring checklist for slides or HTML anchors. Nothing is listed as “read in the book instead”—if it matters for the course outcome, it appears here or in teachable lines.
- **Web authoring checklist** (per lecture) — Minimum **SVG figures** and **interactive tutorials** so online pages match the “slow, thorough, undergraduate-first” standard. Examples assume **Verilog / SystemVerilog subset** with simulation as in the syllabus.

**Web enrichment standard:** each lecture page should ship **at least three** accessible SVG diagrams (concept-first layout; labels in a `diagram-labels` group or equivalent) **and at least three** student-driven interactions (checkpoint quizzes, toggle/slider labs, truth-table builders, waveform prediction checks, etc.). Static prose alone is insufficient for this course’s online track.

---

### Lecture 1 — Why digital? Bits, wires, and the abstraction ladder

**Builds on:** None (course entry). *Assumes:* high-school algebra; comfort with “function” and “variable” from programming (`CSE-010` helpful). No prior electronics required.

**Teachable lines (12):**
1. Motivate **analog continuity** vs **digital discreteness**: we choose a small set of interpreted levels so circuits are **noise-tolerant** and specifications can be crisp.
2. Explain a **wire over time**: voltage is the physical quantity; **logic levels** HIGH/LOW are interpretation rules agreed by designers.
3. Define **noise margin** qualitatively: allowed variation around interpreted thresholds before mis-decoding—why digital systems “scale” despite imperfect wires.
4. Separate **bit** (information symbol 0/1, independent of volts) from **logic level** (physical encoding on a node at a sample time).
5. Present the **abstraction ladder**: physics → devices → gates → combinational/sequential blocks → RTL/HDL → ISA / processor (preview only)—each layer hides detail below but must remain consistent with contracts above.
6. State that **gates are not delay-free**; introduce **propagation delay** as “output settles after inputs” and why later lectures need **timing analysis**.
7. Preview **meta-stability** in one sentence: sampling an **async** signal at a clock edge can leave a latch/FF in a **metastable** condition; real systems use **synchronizers**—full treatment in Lectures 4–5.
8. Connect **sampling / discretization** mindset to signals courses (`CSE-180`): bit streams in time resemble sampling without replacing that course’s math.
9. Frame **disciplined modeling**: draw schematics or write HDL **before** random breadboard changes—reproducibility beats “it works once on the bench.”
10. Ethics / safety primer: hardware controls real energy; **explicit fail-safe** thinking and documentation matter as in `CSE-260` / professional practice.
11. Name the **course arc**: combinational reasoning → sequential + FSM → datapath/control → HDL simulation/synthesis literacy.
12. Close with “**what to bring next class**”: Boolean laws + truth tables (Lecture 2), pencil-and-paper comfort with small tables.

#### Segment A — Analog world, digital decision
- **A1** Voltage is continuous; “binary” is an **engineering choice** (few levels, wide margins).
- **A2** Noise, cross-talk, supply droop—why margins are not optional.
- **A3** **Bit rate** vs **toggle rate** on a wire: distinguish information from physical transitions.

#### Segment B — Logic levels and noise margins
- **B1** Nominal HIGH/LOW and **threshold region** (avoid operating a gate in the “undefined” band on purpose).
- **B2** Sketch **VTC** (inverter transfer) at intro level—enough to see steep middle vs flat plateaus (optional math: no derivative detail required).
- **B3** **Noise margin** as “how much crud can we tolerate and still decode 0/1 reliably.”

#### Segment C — Abstraction ladder (no gate internals yet)
- **C1** Devices (MOSFET as controlled switch—**one** metaphor only this week).
- **C2** **Gates** as packaged building blocks with delay and power (not magic).
- **C3** **RTL** as “what should happen each cycle” before cycle-accurate microarch (Lecture 7 preview).
- **C4** **ISA** appears at the top as **agreement** between software and hardware teams (`CSE-090`).

#### Segment D — Time enters: delay and sampling preview
- **D1** Event ordering: inputs stable → propagate → outputs settle (informal **propagation delay**).
- **D2** Why “instantaneous AND” is a modeling lie for real silicon.
- **D3** **Meta-stability** teaser + pointer to synchronizers (Lecture 5).

#### Segment E — Professional habits and course contract
- **E1** Document assumptions; version your schematics/HDL like code.
- **E2** Lab safety mindset (power limits, shorts, grounding vocabulary at appropriate level).

#### Segment F — Misconceptions & recap
- **F1** “Digital means no noise”; “GHz = instantaneous gates”; “HDL runs like software line-by-line on the CPU.”

#### Web authoring checklist — Lecture 1
- **Figures (minimum):** (1) wire over time with HIGH/LOW bands and noise envelope; (2) stacked abstraction layers (SVG); (3) simple VTC or inverter symbol with input/output arrows; (4) optional: meta-stability “ball on hill” cartoon.
- **Interactives (minimum):** (1) **noise margin slider** — adjust noise amplitude, see decoded bit stability; (2) **checkpoint** — classify scenarios (noise vs threshold vs timing); (3) **layer quiz** — match phenomenon to abstraction layer (physics vs RTL vs ISA).
- **Worked narrative:** one short story: “same logical 1, three physical readings—still decodes correctly if within margin.”

---

### Lecture 2 — Boolean algebra: laws, truth tables, and canonical forms

**Builds on:** L1 (bits vs wires, noise margins motivate clean 0/1 reasoning). *Mini-bridge:* refresh reading **function notation** *f*(*A*,*B*).

**Teachable lines (13):**
1. Define **Boolean algebra** as manipulation of expressions over **{0,1}** with **AND**, **OR**, **NOT**—postulates first, gates second.
2. Build **truth tables** for 2- and 3-variable functions methodically (rows in **Gray code** optional for K-maps next segment).
3. Apply **basic identities** (identity, null, idempotent, complement, absorption) without memorization drills—recognize shapes.
4. Prove and apply **De Morgan’s laws**: swap AND/OR with inverted inputs—tie to **NAND/NOR** universality preview.
5. Introduce **Sum of Products (SOP)** and **Product of Sums (POS)** as **canonical** structured forms—compare literal counts for the same function.
6. Demonstrate **algebraic minimization** on small examples (factor, cancel, absorb).
7. Present **Karnaugh maps** (2–4 variables) as **visual** simplification—group 1s, honor **adjacency**; **don’t-care** entries `X` shrink logic.
8. Explain that **two-level** AND-OR / NAND-NAND structures map cleanly to many standard cell libraries—**depth vs area** intuition.
9. Warn: **logical** minimal form can differ from **lowest switching energy** or **best delay** once physical mapping exists—optimization has multiple objectives.
10. Preview **hazards** (Lecture 4): algebraically equivalent forms can differ in **transient glitches** when gates have delay.
11. Exercise template: given spec → truth table → SOP → K-map → minimal gates.
12. Connect to **programming**: Boolean conditions in `if` are the same algebra with different syntax.
13. Reinforce **consistency**: one function, many equivalent expressions—**equivalence** is proven by identical truth tables.

#### Segment A — Algebra first
- **A1** Variables **A, B, C ∈ {0,1}**; operators ∧, ∨, ¬ with precedence conventions.
- **A2** Truth tables as **complete specification** of a finite function.

#### Segment B — Laws and rewriting
- **B1** Commutative / associative / distributive (finite domain—prove by exhaustion on tiny tables if needed).
- **B2** **De Morgan**: ¬(A∧B) = ¬A ∨ ¬B; dual for OR.

#### Segment C — Canonical forms and minimization
- **C1** **Minterms / maxterms** naming—connect row indices to canonical SOP/POS.
- **C2** **K-map** grouping rules (powers of two, wrap on 4-var).
- **C3** **Don’t cares**: incompletely specified outputs in encoders/decoders.

#### Segment D — From algebra to gates (preview of L3)
- **D1** Two-level realization; inverter push-through with De Morgan.

#### Segment E — Misconceptions & recap
- **E1** “Minimal K-map cover” equals “fastest circuit”; “POS vs SOP always equal cost.”

#### Web authoring checklist — Lecture 2
- **Figures:** (1) Truth table template with highlighted minterm; (2) De Morgan gate transformation pair; (3) 3-variable K-map blank + example groups; (4) SOP vs POS side-by-side for one function.
- **Interactives:** (1) **truth-table fill-in** for 2–3 vars; (2) **De Morgan click-to-transform** gates; (3) **K-map practice** — select valid groupings, get feedback; (4) **don’t-care** toggle on one row and show cover change.
- **Worked:** one 3-variable function from English spec → table → K-map → minimal SOP.

---

### Lecture 3 — Combinational building blocks: adders, muxes, decoders

**Builds on:** L2 (expressions + gates); L1 (delay exists). *Mini-bridge:* truth table → gate implementation.

**Teachable lines (12):**
1. Treat **gates** as typed icons with **fan-in / fan-out** vocabulary (qualitative)—delay grows with context even when abstracted away.
2. Construct **half adder** and **full adder** from specs; cascade into **ripple-carry adder**—identify **critical path** length grows with bit width (linear delay sketch).
3. Present **carry-lookahead** idea at block level: **generate / propagate** signals reduce depth at cost of wider fan-in logic—trade **area vs delay** (no full CLA derivation required in lecture; optional reading).
4. Define **multiplexer** as “**k**-bit select chooses one of **2^n** data inputs”; show **tree** construction for wide muxes.
5. Define **demultiplexer** / **decoder** roles: decoder as “minterm generator”; **encoder** / **priority encoder** compress first active line to binary.
6. Assemble a **simple ALU slice**: **arithmetic** (add/sub via xor + carry trick) + **logic** ops selected by mux; control bits as **micro-op** preview.
7. Design a **magnitude comparator** for small width from subtractor + sign/zero logic—reuse blocks instead of gates-from-scratch every time.
8. Compare metrics: **gate count**, **logic depth**, **regularity** (Ripple adder regular; CLA structure repetitive but wider).
9. Reinforce **hierarchy**: symbols hide interior—same discipline as functions in software.
10. Preview **timing hazards** when mux selects switch with skewed paths (pointer L4).
11. Exercise: 2-bit comparator or small ALU slice truth table → gates → sketch block diagram.
12. Transition message: combinational clouds will sit between **registers** once timing is formalized.

#### Segment A — Adders
- **A1** HA / FA equations and icons.
- **A2** Ripple carry timing story (worst-case carry propagate).

#### Segment B — Select and route
- **B1** Mux/demux symbolic notation; enable inputs.
- **B2** Decoder ↔ memory row select intuition.

#### Segment C — ALU composition
- **C1** Operand-wide mux selects function.
- **C2** Subtraction via **two’s complement** addition (tie `CSE-090` math preview if cohort shared).

#### Segment D — Hierarchy and reuse
- **D1** Black boxes with documented interfaces (width, latency qualitative).

#### Segment E — Misconceptions & recap
- **E1** “More gates always slower”; “lookahead is free.”

#### Web authoring checklist — Lecture 3
- **Figures:** (1) FA block + truth; (2) ripple chain with highlighted longest path; (3) 4:1 mux schematic; (4) decoder → OR implementation of arbitrary function.
- **Interactives:** (1) **ripple delay slider** — bit width vs symbolic delay bars; (2) **mux simulator** — choose select lines, watch output; (3) **build ALU control** — pick op codes, see data path cartoon.
- **Worked:** 1-bit FA from NAND only (optional challenge) or trace 3-bit ripple addition bit-by-bit.

---

### Lecture 4 — Timing: propagation, hazards, and why registers sample

**Builds on:** L3 (paths through combinational clouds); L2 (algebraic equivalence). *Mini-bridge:* two circuits same truth table, different transient behavior.

**Teachable lines (12):**
1. Define **propagation delay** \(t_{pd}\) along a **critical path** as dominant limiter of **combinational settling time** in the slowest case.
2. Contrast **contamination delay** \(t_{cd}\) (“earliest invalidation”) vs **propagation** (“latest stabilization”)—optional depth for honors track; core course can emphasize \(t_{pd}\) first.
3. Explain **static hazard**: momentary wrong output while inputs hold steady due to reconvergent paths—mitigate by **consensus terms** / redundant covers (concept + tiny example).
4. Explain **dynamic hazard** as multiple transitions—pointer only unless cohort needs depth.
5. Motivate **synchronous discipline**: **flip-flops** sample **once per cycle** after combinational logic has settled—**clock period ≥ critical path + setup + skew budget** (first-order inequality).
6. Preview **setup time** \(t_{su}\) and **hold time** \(t_h\) as **contract windows** around the sampling clock edge (deepen Lecture 5).
7. Introduce **clock skew** between registers as shrinking effective cycle time—why CAD tools fight skew.
8. Describe **metastability** when **async** meets **clocked** domain—need **synchronizer** chains; probability decreases with **wait time** (qualitative MTBF story).
9. Tie “**software timing illusions**” to hardware: `CSE-090` assumes **ISA** steps; real machines pipeline—digital timing is why microarchitecture matters.
10. Exercise: annotate a tiny circuit with rough delays; identify critical path; choose safe clock lower bound **before** FF timing numbers added.
11. Reinforce **simulation**: waveforms reveal glitches algebra hides.
12. Misconception pass: “same Boolean ⇒ same timing”; “setup/hold only matter at GHz.”

#### Segment A — Delay models
- **A1** Gate delay abstraction; rising vs falling optional asymmetry note.
- **A2** Path summation intuition (not formal STA).

#### Segment B — Hazards
- **B1** Timing diagrams showing glitch.
- **B2** Hazard-free **mux** implementations vs AND-OR hazards.

#### Segment C — Sampling and clocks
- **C1** Why registers **quantize time** into cycles.
- **C2** Setup/hold as contracts (diagram).

#### Segment D — Clock skew & async ingress
- **D1** Skew diagram between two FFs.
- **D2** Synchronizer block diagram (two-FF classic).

#### Segment E — Misconceptions & recap
- **E1** “Simulation always shows all real noise”; “Metastability can be eliminated with better code.”

#### Web authoring checklist — Lecture 4
- **Figures:** (1) reconvergent paths with different delays; (2) glitch on timing diagram; (3) clock waveform + setup/hold windows; (4) synchronizer chain.
- **Interactives:** (1) **path delay calculator** — assign delays, highlight critical path; (2) **glitch predictor** — toggle arrival times, show momentary bad output; (3) **clock budget** slider — skew + logic delay vs period.
- **Worked:** Given delays, compute minimum safe period ignoring setup for simplification OR include setup numbers in second pass.

---

### Lecture 5 — Sequential primitives: latches, flip-flops, registers

**Builds on:** L4 (why sampling exists); L1 (meta-stability teaser). *Mini-bridge:* combinational vs **state**.

**Teachable lines (12):**
1. Contrast **combinational** (output = f(inputs now)) vs **sequential** (output depends on **history** via **state**).
2. Sketch **SR latch** behavior enough to see **stored** feedback and **illegal** input combinations—motivate **D latch** / **edge-triggered D FF** as engineering fixes.
3. Explain **level-sensitive latch** vs **edge-triggered flip-flop** sampling semantics—timing diagrams mandatory.
4. Quantify **setup** and **hold** constraints for D-FF: data must be stable **before/after** the active edge within vendor windows.
5. Build **multi-bit register** as parallel FFs sharing clock; introduce **enable** / **clock gating** preview (power/clarity trade).
6. Compare **asynchronous reset** vs **synchronous reset** at a system level—**deassert** synchronously to avoid recovery meta-stability.
7. Present **metastability** in more depth: probability model sketched; **two-FF synchronizer** for single-bit async; **MTBF** grows with slower source or faster clk (qualitative).
8. Walk a **shift register** timing diagram (parallel load optional)—ties to serialization later.
9. Bridge to **pipelines**: registers segment combinational chunks—preview `CSE-090` pipeline pictures as “digital timing idea applied to instructions.”
10. Exercise: given waveform, identify setup violation vs hold violation vs clean capture.
11. Warn: **clock domain crossing** without care loses determinism—forward to Lecture 9.
12. Misconceptions: “Latch equals FF”; “Hold checks never fail in FPGA tools if I ignore them.”

#### Segment A — Memory element taxonomy
- **A1** Bistable element intuition.
- **A2** SR forbidden inputs → D latch cleanup.

#### Segment B — Edge-triggered discipline
- **B1** Sampling instant vs transparent phase.
- **B2** Master–slave story optional (historical); modern teaching often stays **edge-triggered black box**.

#### Segment C — Timing contracts
- **C1** Setup/hold diagrams.
- **C2** Recovery/removal for async reset (concept).

#### Segment D — Metastability & synchronizers
- **D1** Chain depth vs latency trade.

#### Segment E — Misconceptions & recap
- **E1** “Simulation defaults match silicon”; “More FFs always safer across domains without protocol.”

#### Web authoring checklist — Lecture 5
- **Figures:** (1) SR latch NAND/NOR cartoons; (2) D latch vs D FF timing; (3) setup/hold windows on clock edge; (4) synchronizer chain + MTBF cartoon axis.
- **Interactives:** (1) **waveform quiz** — drag data transitions, flag violations; (2) **reset strategy** multiple-choice with rationale; (3) **shift register stepper** — advance clock ticks, watch bits move.
- **Worked:** Trace 4-bit SIPO shift register through 8 cycles.

---

### Lecture 6 — Finite state machines: Moore vs Mealy, encoding, practice

**Builds on:** L5 (state stored in registers); L2 (truth tables). *Mini-bridge:* **state** = bits in a register.

**Teachable lines (13):**
1. Define **finite state machine (FSM)** components: finite **states**, **inputs**, **outputs**, **transition function**, **output function**.
2. Contrast **Moore** (outputs depend on **state only**) vs **Mealy** (outputs depend on **state + inputs**)—timing implications (Mealy outputs can change without clock if inputs glitch—design care).
3. Teach **state diagram** notation: nodes, arcs labeled with input conditions; outputs on nodes (Moore) or arcs (Mealy).
4. Convert **diagram → transition/output table → Boolean equations / next-state logic**.
5. Discuss **state encoding**: **binary** (fewest FFs), **one-hot** (simple next-state logic, more FFs), **gray** codes for low transition power—tradeoffs listed, not optimized by hand for large machines here.
6. Handle **unused states**: safe **reset** to known state; optionally self-correct to idle—**fault tolerance** sketch.
7. Walk a **traffic controller** toy: inputs (cars/peds/timers abstracted), outputs (lights), explicit timing assumptions (“yellow lasts N cycles”—still FSM-level abstraction).
8. Preview **microcode**: control store as **FSM interpreting opcode**—direct bridge to `CSE-090` control unit narratives.
9. Debugging emphasis: mismatch often **wrong arc** or **implicit priority** among concurrent inputs—use simulation lists.
10. Exercise: build Mealy vs Moore variants of a simple sequence detector (e.g., “…011”) and compare output timing.
11. Reinforce **verification**: FSM correctness is **temporal**—unit tests over **sequences**, not single vectors.
12. Misconceptions: “Moore always slower”; “More states always needs more inputs.”
13. Transition: FSM becomes **controller** for datapath (Lecture 7).

#### Segment A — FSM vocabulary
- **A1** Moore vs Mealy definitions with tiny examples.

#### Segment B — Methodology
- **B1** Diagram conventions and completeness (every state/input combo).

#### Segment C — Encoding & unused states
- **C1** Encoding trade table.
- **C2** Safe one-hot lockup risks if arcs omitted—pointer.

#### Segment D — Worked controller
- **D1** Traffic or vending machine style spec.

#### Segment E — Misconceptions & recap
- **E1** “Outputs change only on clock always”—false for asynchronous Mealy outputs unless registered.

#### Web authoring checklist — Lecture 6
- **Figures:** (1) Moore vs Mealy side-by-side diagrams; (2) state bubble diagram with labeled arcs; (3) encoding tradeoff chart; (4) unused-state reset sketch.
- **Interactives:** (1) **FSM simulator** — step inputs, watch state/output; (2) **Moore vs Mealy toggle** — same language spec, compare glitches; (3) **sequence detector** keyboard / button stream.
- **Worked:** Sequence detector “…011” full table + diagram.

---

### Lecture 7 — Datapath + control: partitioning a digital system

**Builds on:** L3 (ALU/mux/datapath blocks); L6 (FSM as controller). *Mini-bridge:* separate **what computes** from **who decides next op**.

**Teachable lines (12):**
1. Partition systems into **datapath** (muxes, ALU, registers, buses) vs **controller** (FSM / microprogram) communicating via **status** and **control signals**.
2. Define a **control word**: bit fields that select ALU operation, mux sources, register enables each cycle—like **micro-op fields**.
3. Contrast **hardwired control** (random logic / PLA style) vs **microprogrammed control** (wide microstore, flexible dispatch)—flexibility vs speed/area.
4. Sketch a **single-cycle “toy processor”**: fetch/decode abstracted; opcode → control bits fanout—shows **why everything meets in one long combinational blob** before register update (preview only).
5. Explain **why pipelining** (`CSE-090`) breaks the single blob into staged registers—digital timing + throughput story.
6. Annotate **multi-cycle** datapath timing qualitatively: reuse ALU across cycles by muxing **time-multiplexed** resources.
7. Discuss **verification**: check **sequences** of control words against specs; random corners hit **illegal control** combinations—assertions in SVA optional shout-out.
8. Exercise: draw control signals for a **shift-and-add multiplier** iterative algorithm over N cycles—table of states × controls.
9. Reinforce **documentation**: block interfaces + timing protocol between controller and datapath like API docs.
10. Misconceptions: “Controller is software running on CPU inside our CPU”—avoid cartoon confusion; distinguish **hardware FSM** from **ISA execution**.
11. Ethics pointer: side channels often exploit **datapath observable timing**—`CSE-240` teaser.
12. Bridge explicitly to Lecture 8: **need simulation** for multi-signal timelines.

#### Segment A — Partitioning pattern
- **A1** Status flags from datapath → controller inputs.
- **B1** Control outputs → mux selects / enables.

#### Segment B — Control implementation styles
- **B1** ROM microstore vs explicit FSM gates.

#### Segment C — Educational datapath examples
- **C1** Multi-cycle gcd or multiply-step toy.

#### Segment D — Verification hooks
- **D1** Assertion mindset on illegal encodings.

#### Segment E — Misconceptions & recap
- **E1** “Single-cycle implies simplest design”—often false at ISA scale.

#### Web authoring checklist — Lecture 7
- **Figures:** (1) datapath blocks + annotated control buses; (2) FSM steering mux/ALU cartoon; (3) microstore wide word diagram; (4) single-cycle vs pipelined cartoon (`CSE-090` teaser).
- **Interactives:** (1) **control word builder** — toggle bits, highlight mux paths; (2) **multi-cycle stepping** — one clock at a time through multiply algorithm; (3) **illegal control detector** quiz.
- **Worked:** Fill transition table for gcd controller skeleton.

---

### Lecture 8 — HDL I: modules, combinational modeling, testbenches, waveforms

**Builds on:** L7 (need executable model); prior lectures (logic blocks). *Assumes:* programming discipline (`CSE-010`). *Mini-bridge:* schematic symbol ↔ **module** interface.

**Teachable lines (12):**
1. Position **Verilog/SystemVerilog** as **languages for describing hardware structure and behavior**—syntax is secondary to **discipline** (some courses allow VHDL—adjust locally).
2. Teach **module boundaries**: ports (`input/output/inout`), parameters for widths—mirror hierarchical blocks on paper.
3. Differentiate **continuous assignment** (`assign`) vs **procedural blocks** (`always`) at high level—students must know what implies **combinational** vs **sequential** intent (details sharpen in L9).
4. Write **`always_comb`** / `always @(*)` **combinational** blocks with **complete assignments** or **default** arms—avoid accidental latches (preview Lecture 9 deep dive).
5. Model **simple sequential** elements initially using **nonblocking assignments** (`<=`) in **`always_ff @(posedge clk)`** — single-clock style only at first.
6. Construct **testbench** anatomy: clock generator (`forever`), stimulus threads, **self-checking** compares, `$finish`.
7. Run simulation; interpret **waveform viewers**: correlate signals with predicted truth tables / FSM traces.
8. Reinforce **time scales** (`timescale`) as documentation—precision vs confusion.
9. State **simulation ≠ synthesis**: **delay lines** `#`, initial blocks for TB-only, etc.
10. Exercise: **2-bit synchronous counter**—predict waveform, simulate, reconcile—first full loop experience.
11. Debugging habits: **iverilog / verilator / vendor sim**—pick one stack consistently in labs.
12. Misconceptions: “`reg` means hardware register”; “always_ff runs like a software function call stack.”

#### Segment A — Why HDL exists
- **A1** Schematics don’t scale; reuse via text.

#### Segment B — Combinational modeling hygiene
- **B1** Complete sensitivity lists / `always_comb`.
- **B2** Avoid mixing blocking/nonblocking thoughtlessly.

#### Segment C — Sequential modeling intro
- **C1** always_ff discipline; sync reset template.

#### Segment D — Testbench craft
- **D1** Clock/procedural flow; dumping VCD/FST.

#### Segment E — Misconceptions & recap
- **E1** “Passing compile means matches silicon.”

#### Web authoring checklist — Lecture 8
- **Figures:** (1) module box with ports; (2) TB architecture diagram; (3) waveform screenshot annotation template (SVG replica); (4) assign vs always decision tree.
- **Interactives:** (1) **code sort** — classify snippets as combinational vs sequential hazard; (2) **waveform quiz** — given inputs, plot expected output toggles (click cells); (3) **counter step** simulation mimic.
- **Worked:** Minimal SV counter listing + expected first 16 cycles table.

---

### Lecture 9 — HDL II: synthesizable style, latches, clocks, resets

**Builds on:** L8 (basic modules + TB). *Mini-bridge:* incomplete assignments create **memory**.

**Teachable lines (12):**
1. Define **synthesizable subset**: constructs that map to gates/FFs on target FPGA/ASIC flow—reject `#delay` for synthesis outcomes in student projects unless explicitly marked sim-only.
2. Teach **blocking (`=`) vs nonblocking (`<=`)** semantics in **`always_ff`**: nonblocking schedules updates at NBA—matches FF parallelism; blocking misuse can imply **unexpected ordering**.
3. Demonstrate **inferred latch**: combinational `always` missing cases → transparent latch inference—show **before/after** fix via `default` / full case.
4. Enforce **single-clock domain** discipline in student designs; **CDC** intro: never sample async signals without synchronizers (pointer Lab policy).
5. Outline **reset strategies**: async assert / sync deassert pattern; **reset synchronizer** chain—why vendor templates exist.
6. Introduce **lint / synthesis warnings** as **first-class graders**—warnings are not “optional noise.”
7. Exercise: take buggy **incomplete case** code, **waveform glitch**, fix to latch-free combinational or registered outputs intentionally.
8. Prepare integration: small **datapath + controller** SV modules hookup—sets capstone labs.
9. Misconceptions: “If simulation passes, latch won’t exist”; “I can mix clocks if `always` blocks compile.”
10. Tools reality: **Yosys / Vivado / Quartus** student editions—consistency matters more than vendor.
11. Ethics: **hardware Trojans** / trust—`CSE-360` pointer.
12. Forward: Lecture 10 integration stories.

#### Segment A — Synthesis mindset
- **A1** Hardware is parallel; simulation cycles approximate time steps.

#### Segment B — Latches & cases
- **B1** Full case / parallel case (vendor-specific pragmas caution).

#### Segment C — Clocks & resets
- **C1** Clock domain diagram; **no ad-hoc gating** early projects.

#### Segment D — CDC minimal policy
- **D1** Two-FF sync; multi-bit uses **gray** or **handshake** (named only).

#### Segment E — Misconceptions & recap
- **E1** “Nonblocking is optional style preference.”

#### Web authoring checklist — Lecture 9
- **Figures:** (1) latch inference schematic from incomplete case; (2) blocking vs NBA scheduling timeline; (3) async reset assert / sync deassert timing; (4) CDC failure cartoon.
- **Interactives:** (1) **spot the latch** — choose code fragments; (2) **blocking vs NBA ordering** mini quiz; (3) **reset policy** scenario picker.
- **Worked:** Fix one always_comb case statement + show pre/post synthesis-eligible code.

---

### Lecture 10 — Integration: verification mindset, flows, and next courses

**Builds on:** entire course (combinational → sequential → FSM → datapath/control → HDL).

**Teachable lines (11):**
1. Retell the **journey**: Boolean reasoning → timed sequential discipline → structured system partition → executable HDL artifacts.
2. Draw **parallel** to software engineering: specifications, modular boundaries, revision control, reviews—**hardware benefits identically**.
3. Summarize **verification pyramid** for student scope: directed tests + self-checking TB + **waveform sanity** + peer review (formal methods named only).
4. Contrast **FPGA prototype** vs **ASIC fab** flows at cartoon level: cost, turnaround, reprogrammability—same HDL mindset.
5. Map course skills onto **`CSE-090`**: microarchitecture lectures assume you can **read** control/datapath diagrams and timing reasoning you practiced here.
6. Map onto **`CSE-200`**: peripherals, interrupts, **real I/O timing** constraints.
7. Ethics: **hardware trust boundaries**, supply chain, firmware signing—`CSE-240` / `CSE-360` teasers.
8. Communication: document interfaces for graders and teammates (`COM-120` alignment)—**readme + timing assumptions** deliverable standard.
9. Debugging analogy: SW unit tests ↔ HDL TBs; printf debugging ↔ waveform probes—**observe internal signals legally** via hierarchy.
10. Reflection prompt: “What would you verify differently on a team project redo?”
11. Final misconception sweep: “Digital once verified never fails in field”; “Simulation exhaustive for large designs.”

#### Segment A — Course synthesis narrative
- **A1** Concept map diagram references.

#### Segment B — Professional practice
- **B1** Documentation + ethics + tooling consistency.

#### Segment C — Continuations
- **C1** Specific pointers to `CSE-090`, `CSE-200`, advanced electives.

#### Segment D — Misconceptions & recap
- **D1** Career-facing realities without fear-mongering.

#### Web authoring checklist — Lecture 10
- **Figures:** (1) whole-course concept map; (2) verification pyramid; (3) FPGA vs ASIC flow cartoon; (4) next-course bridge diagram.
- **Interactives:** (1) **course concept matching** drag bins; (2) **“what tool for what job”** quiz; (3) **reflection checklist** printable/export stub.
- **Worked:** none heavy—focus capstone pointers and portfolio advice.

---

### Connections

- **Requires this course next:** `CSE-090` (Computer Organization & Assembly), `CSE-200` (Embedded Systems).
- **Supports later:** `CSE-240` (hardware-oriented security concepts), `CSE-360` (trust / HW security depth).
- **Companion math / signals:** `CSE-030` (logic notation overlap), `CSE-180` (sampling mindset).
