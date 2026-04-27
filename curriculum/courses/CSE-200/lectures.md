## CSE-200 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Embedded constraints and failure modes

**Builds on:** `CSE-070` C systems; `CSE-090` hardware mental model helpful.

**Teachable lines (8):**
1. Contrast **desktop assumptions** vs **embedded** limited RAM/CPU/power.
2. Explain **determinism** expectations in control loops vs best-effort OS scheduling.
3. Enumerate failure classes: **brown-out, watchdog reset, stack overflow**.
4. Introduce **observability** via UART/SWO logging trade secret bandwidth.
5. Present **toolchain** flash/debug/probe roles concretely.
6. Discuss **bare-metal vs RTOS** spectrum decision axes preview later.
7. Ethics/safety: **device misbehavior** physical consequences (`CSE-260`).
8. Lab habit: record **versions** hardware + firmware reproducibly.

---

### Lecture 2 — Microcontroller architecture

**Builds on:** L1; `CSE-090` ISA preview.

**Teachable lines (8):**
1. Present **memory map**: flash vs SRAM vs peripheral registers addresses.
2. Explain **MMIO** accessing peripherals via load/store (`CSE-090` L9 echo).
3. Walk **reset vector** → startup code initializing clocks/stacks minimally.
4. Discuss **vector table** interrupts mapping priorities hardware dependent.
5. Introduce **CMSIS** style headers abstracting registers typesafely concept.
6. Explain **clock tree** PLL multipliers affecting peripheral timing budgets.
7. Warn **undefined clock domains** crossing hazards preview (`CSE-050` CDC).
8. Exercise: blink LED bare-metal compile/debug pipeline familiarity.

---

### Lecture 3 — GPIO and basic peripherals

**Builds on:** L2 (MMIO map).

**Teachable lines (8):**
1. Teach **GPIO registers**: direction, output data, input read, pull configuration.
2. Explain **bit banding / atomic bit set** depending platform optional advanced.
3. Present **debouncing** switches RC hardware vs timer sampling software (`CSE-060`).
4. Discuss **current limits** sourcing/sinking LEDs series resistors calculations.
5. Introduce **HAL vs register** coding trade-offs readability vs transparency learning stages.
6. Exercise: read button state drive LED—poll vs interrupt preview next week.
7. Safety: **misconfigured pins** shorting rails—checklists matter.
8. Bridge **logic analyzer** verifying timing (`CSE-050` mindset).

---

### Lecture 4 — Timers and scheduling (intro)

**Builds on:** L3 (GPIO); interrupts upcoming.

**Teachable lines (8):**
1. Explain **hardware timers** prescaler, auto-reload, interrupt flags workflow.
2. Generate **PWM** duty cycle control motors/LED brightness physically.
3. Compare **busy-wait delays** vs timer interrupts efficiency implications.
4. Present **SysTick** as simple OS tick source optional RTOS bridge (`CSE-210`).
5. Discuss **jitter** sources interrupt preemption contention preview L5.
6. Exercise: schedule periodic sensor sampling at accurate intervals.
7. Introduce **time-base design** collaborating `CSE-301` control sampling theorem.
8. Document **timing diagrams** communication with teammates (`COM-120`).

---

### Lecture 5 — Interrupts

**Builds on:** L4 (timers generating IRQs).

**Teachable lines (9):**
1. Present **NVIC** priority masking nested interrupt concepts ARM-centric example.
2. Teach **ISR rules**: minimal work—defer heavy processing flags/semapaphores preview RTOS.
3. Explain **volatile** correctness hardware registers—compiler reorder cautions (`CSE-070`).
4. Discuss **race conditions** ISR vs main sharing data—critical sections preview.
5. Introduce **disabled interrupts** atomicity trade latency vs consistency.
6. Analyze **interrupt latency** components deterministic budgets control applications.
7. Exercise: UART RX interrupt ring buffer producer-consumer narrative.
8. Compare **polling vs interrupt** decision matrix rates/power (`CSE-090` L9).
9. Safety: **priority inversion** deadly when ISR blocked—RTOS deeper (`CSE-210`).

---

### Lecture 6 — Communication buses (overview)

**Builds on:** L3–5 (GPIO timing, ISR).

**Teachable lines (8):**
1. Teach **UART** framing baud vs bit period errors clock tolerance budgets.
2. Explain **SPI** master/slave signaling modes CPOL/CPHA selecting correctly.
3. Present **I2C** addressing ACK/NACK arbitration pull-ups calculation (`CSE-060`).
4. Discuss **DMA** relieving CPU per-byte ISR overhead preview L8 synergy `CSE-090`.
5. Sketch **CRC/error detection** necessity noisy environments wireless preview `CSE-220`.
6. Exercise: communicate sensor readings host diagram protocol layering mentally.
7. Debugging **logic analyzer captures** interpreting transactions educational.
8. Security: **unauthenticated bus segments** attackers physically tapping (`CSE-360` teaser).

---

### Lecture 7 — ADC/DAC and sampling

**Builds on:** `CSE-180` sampling/filtering; `CSE-060` analog front-end.

**Teachable lines (8):**
1. Quantify **resolution bits** vs reference voltage LSB voltage mapping.
2. Explain **sampling frequency** anti-alias analog hardware mandatory reminder.
3. Present **ADC modes** single vs scan vs DMA continuous streaming trade-offs.
4. Discuss **DAC reconstruction filter** smoothing staircases motor/audio contexts.
5. Analyze **noise floor** quantization vs analog noise dominance regimes.
6. Exercise: oversample+average trade latency vs SNR practically.
7. Calibration: **offset/gain** corrections storing coefficients flash parameters.
8. Tie **PID control** sampling alignment `CSE-301`.

---

### Lecture 8 — Power and reliability

**Builds on:** L4–7 (always-on subsystems).

**Teachable lines (8):**
1. Present **sleep modes** clock gating savings trade wake latency wake-up time.
2. Teach **watchdog timers** resetting stuck systems—design petting discipline carefully.
3. Explain **brown-out detectors** preventing flash corruption incomplete writes.
4. Discuss **energy harvesting** constraint applications intermittency implications advanced optional.
5. Introduce **fault handlers** collecting crash breadcrumbs retained memory regions.
6. Reliability testing: **temperature cycles** exposing solder mechanical failures awareness.
7. Ethics: **OTA updates** bricking devices responsibility (`CSE-260`).
8. Transition security **physical access** vectors debug ports (`CSE-360`).

---

### Lecture 9 — Real-time thinking (intro)

**Builds on:** L4–5 scheduling/interrupts; `CSE-210` conceptual parallels.

**Teachable lines (8):**
1. Define **deadline**, **period**, **WCET** vocabulary rigorously enough for discussion.
2. Explain **priority inversion** scenario classic Mars Pathfinder anecdote optionally.
3. Present **rate-monotonic** heuristic intuition priorities assignment vs periods.
4. Compare **RTOS tasks** scheduling preemptively vs cooperative superloops honestly.
5. Discuss **deterministic testing** challenges interrupts nondeterministic reorder reproduction.
6. Exercise: compute utilization bound simplistic Liu-Layland optional enrichment.
7. Bridge **control stability** sampling delays `CSE-301`.
8. Limit scope: **hard real-time certification** lifetimes beyond course—pointer only.

---

### Lecture 10 — Capstone integration

**Builds on:** entire course.

**Teachable lines (8):**
1. Architect **sensor→filter→compute→actuate** loop diagram deliverable-quality.
2. Integrate **DMA ADC + timer + PID** miniature capstone narrative possibilities.
3. Document **timing budget table** worst-case ISR durations measured profilers SWO.
4. Verify **fail-safe** behaviors watchdog + motor disable lines physically.
5. Testing: **fault injection** scenarios deliberate glitch inputs resilience.
6. Security recap: **debug port locking**, secure boot awareness (`CSE-360`).
7. Communication: **demo narrative** stakeholders non-engineers (`COM-120`).
8. Reflect continuous learning **reference manuals** primary sources discipline.

---

### Connections
- Builds on: `CSE-070`, `CSE-090`, `CSE-060`
- Supports: robotics/CPS and hardware security; complements `CSE-210` concurrency ideas.
