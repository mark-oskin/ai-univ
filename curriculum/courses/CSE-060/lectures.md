## CSE-060 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Circuit abstractions for computing people

**Builds on:** *Assumes:* calculus I in progress; no circuits lab required.

**Teachable lines (7):**
1. Introduce **lumped element model** scope and when it breaks down.
2. Define **ideal components** (R/L/C) as modeling contracts vs physical parts.
3. State **conservation** intuition: charge/current continuity as bookkeeping.
4. Preview **KCL/KVL** as algebraic constraints on node/loop equations next lecture.
5. Differentiate **DC vs transient** analysis purposes.
6. Connect circuits to **embedded sensing/actuation** motivation (`CSE-200`).
7. Safety framing: **energy storage** (caps/inductors) hazard awareness.

---

### Lecture 2 — DC analysis

**Builds on:** L1 (lumped model, symbols).

**Teachable lines (8):**
1. Teach **KCL** at nodes—sum currents zero with consistent reference directions.
2. Teach **KVL** around loops—sum voltage rises/drops zero.
3. Practice **nodal analysis** template on small networks.
4. Compute **series/parallel** resistor combinations systematically.
5. Introduce **Thévenin/Norton** equivalents for simplifying loads—conceptual power.
6. Exercise: divider bias network for MCU GPIO pull assumptions later.
7. Discuss **measurement loading** when meters have finite resistance—error budgets intro.
8. Bridge **Ohm’s law** power dissipation heat implications.

---

### Lecture 3 — Capacitors and inductors

**Builds on:** L2 (DC steady state).

**Teachable lines (8):**
1. Present **i-v** relationships for C and L with derivative/posture intuition.
2. Explain **energy storage** `½Cv²`, `½Li²` as budget concepts.
3. Solve **first-order RC/RL** step responses—time constant τ significance.
4. Sketch **charging/discharging** curves linking to digital edge rates noise-wise.
5. Discuss **LC resonance** glance only—feeds `CSE-180`.
6. Practical: **decoupling capacitors** near IC supply pins rationale (`CSE-200`).
7. Warn **inrush currents** when caps charge suddenly.
8. Simulation/lab preview if applicable—validate τ experimentally.

---

### Lecture 4 — AC and impedance (intro)

**Builds on:** L3 (sinusoidal steady-state motivation).

**Teachable lines (8):**
1. Motivate **sinusoidal steady state** as eigenmode of linear circuits.
2. Introduce **phasors** representing amplitude+phase at fixed frequency.
3. Define **impedance** Z(ω) for R/L/C extending Ohm’s law formally.
4. Present **frequency** as design axis—filters ahead.
5. Complex arithmetic review minimal—polar form-friendly.
6. Exercise: voltage divider with complex impedances—magnitude/phase interpretation.
7. Preview **Bode plots** mental picture (`CSE-180`).
8. Practical: **why digital clocks aren’t pure squares** at chip pins—bandlimiting intuition.

---

### Lecture 5 — Filters (RC)

**Builds on:** L4 (impedance, frequency).

**Teachable lines (8):**
1. Analyze **RC low-pass** transfer magnitude vs frequency—corner frequency fc.
2. Contrast **high-pass** companion topology.
3. Discuss **roll-off** slopes qualitatively—poles concept light touch.
4. Tie corner frequency selection to **sampling anti-alias** preview (`CSE-180`).
5. Exercise: choose R,C for target fc given constraints.
6. Discuss **loading effects** when cascading passive stages—buffering need.
7. Mention **active filters** when gain/buffering required—operations amp next.
8. Bridge **EMI** low-pass on sensor lines (`CSE-200`).

---

### Lecture 6 — Operational amplifiers (conceptual)

**Builds on:** L5 (filters context).

**Teachable lines (8):**
1. State **ideal op-amp rules**: infinite gain ⇒ virtual short concept when negative feedback.
2. Derive **inverting/non-inverting** gains via feedback ratios only—pattern templates.
3. Explain **bandwidth/gain trade-off** (GBW) real op-amps—preview non-ideal.
4. Present **comparator** mode without linear feedback—hysteresis optional advanced.
5. Exercise: design simple buffer/gain stage for sensor ADC front-end.
6. Discuss **rail-to-rail** constraints affecting dynamic range choices.
7. Safety: **no infinite ideal currents**—saturation & thermal limits real world.
8. Tie **ADC driver** conditioning before sampling (`CSE-200`).

---

### Lecture 7 — Diodes and switching (overview)

**Builds on:** L2–3 (nonlinear preview).

**Teachable lines (7):**
1. Present **diode** exponential model sketch—forward drop ~0.6–0.7 V silicon typical.
2. Explain **rectification** AC→DC basic half/full bridge pictures.
3. Sketch **SMPS** buck/boost intuition—efficiency vs linear regulators trade (`CSE-200`).
4. Mention **LED** current-limit resistor calculations simple application.
5. Discuss **reverse breakdown** zener usage regulator concept—caution power dissipation.
6. Preview **power integrity** noise when switching fast edges (`CSE-360` distant).
7. Ethics: **energy waste** heat—thermal design awareness.

---

### Lecture 8 — Sampling and quantization (bridge)

**Builds on:** L5–6 (signals conditioned before ADC).

**Teachable lines (8):**
1. Explain **Nyquist**: sample rate > 2× highest frequency component of interest.
2. Present **aliasing** diagrammatically—why anti-alias filter matters.
3. Quantify **quantization noise** ladder steps—resolution vs reference voltage.
4. Compare **ADC architectures** trade-offs flash vs SAR vs sigma-delta names only.
5. Exercise: choose bits for target SNR ballpark—back-of-envelope.
6. Tie to **`CSE-180`** formal DSP pipeline upcoming.
7. Embedded context: **sensor rates vs control loop** budgets (`CSE-200`).
8. Warn **ground loops** / analog-digital partition layout hygiene concept.

---

### Lecture 9 — Noise and measurement

**Builds on:** L6–8 (signals are noisy).

**Teachable lines (8):**
1. Catalog noise sources: thermal, shot, 1/f storytelling level.
2. Present **SNR** definition—improve via averaging vs bandwidth trade.
3. Discuss **instrumentation amplifier** differential measurement rejecting common-mode.
4. Introduce **error budgets**: combine tolerances statistically vs worst-case consciously.
5. Practical: **ADC ENOB** vs datasheet claims skepticism.
6. Discuss **calibration** procedures offset/gain drift over temperature.
7. Ethics: **measurement honesty** reporting uncertainty bands (`COM-120`).
8. Bridge **logging sensor noise** debugging autonomous systems (`CSE-310`).

---

### Lecture 10 — Interface to embedded systems

**Builds on:** entire course; leads `CSE-200`.

**Teachable lines (8):**
1. Teach **pull-up/pull-down** resistor selection for buttons/ buses.
2. Explain **switch bounce** mechanical—debounce RC vs software timers.
3. Introduce **level shifting** when interfacing 3.3V ↔ 5V domains—protocol cautions.
4. Sketch **protection** diodes/series resistors on GPIO exposed externally.
5. Discuss **current sourcing/sinking** limits per pin and package thermal aggregate.
6. Map **peripheral buses** UART/I2C/SPI physical layer voltage/current basics (`CSE-200`).
7. Safety: **ESD** handling practice—professional habit.
8. Transition: **sensor→ADC→DSP→actuator** loop capstone preview.

---

### Connections
- Supports: `CSE-200` (hardware interfacing) and `CSE-180` (frequency-domain thinking).
