## CSE-301 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Why feedback exists

**Builds on:** *Assumes:* differential calculus basics (`MTH-101`–level); intuitive familiarity with dynamics from physics helpful.

**Teachable lines (8):**
1. Contrast **open-loop** execution (planned only) vs **closed-loop** (measure → compare → correct).
2. Identify **plant**, **actuator**, **sensor**, **controller** roles—vocabulary alignment across domains.
3. Explain **reference** inputs vs **disturbances**—what we want vs what knocks us off track.
4. Introduce **uncertainty** sources: sensor noise, modeling error, delays—humility core theme.
5. Sketch **block diagrams** as communication tool—signals as directed edges (`CSE-180` preview optional).
6. Safety framing: control enables **dangerous plants** responsibly—ethics implicit (`CSE-260`).
7. Preview stability/performance tensions—course trajectory map explicitly.
8. Exercise: annotate a household thermostat loop with signals above vocabulary—shared mental model.

---

### Lecture 2 — Modeling dynamical systems (intro)

**Builds on:** L1 feedback vocabulary; calculus for rates of change.

**Teachable lines (8):**
1. Define **state** as smallest summary predicting future given inputs—dimension choices matter.
2. Separate **inputs**, **outputs**, **states**—avoid conflating measurable vs latent (`MTH-103` bridge optional).
3. Present **continuous-time ODE intuition** \(\dot{x}=f(x,u)\)—linearization preview next units.
4. Explain **linearization** near operating point—local validity honesty disclaimer (`MTH-103`).
5. Discuss **nonlinear realities**: saturation, deadzones—models are deliberate simplifications.
6. Units/dimensions sanity pass—dimensionless groups preview advanced courses only.
7. Ethics: models enable control—**wrong models misused** harm—validation habit (`CSE-260`).
8. Activity: derive tiny first-order RC-like model from narrative—scalable template.

---

### Lecture 3 — Stability intuition

**Builds on:** L2 state concepts; qualitative DE behavior.

**Teachable lines (8):**
1. Define **equilibrium** points—constant input may yield steady state—not always desirable.
2. Introduce **local stability** intuition: small perturbations decay vs grow—no Lyapunov proofs required here unless extended.
3. Connect **pole locations** metaphor (coming) to convergence speed and oscillation—preview L4 bridge.
4. Discuss **bounded-input bounded-output** practical mindset—saturation interplay real systems.
5. Address **limits of linear analysis** for aggressive maneuvers—global behavior may differ honesty.
6. Visualize phase-line / phase-plane sketches for 2nd order—pattern recognition training.
7. Safety: unstable controllers can damage hardware—software limits (`CSE-310` robotics echo).
8. Exercise: classify sketched responses as stable/unstable/neutral without heavy math machinery.

---

### Lecture 4 — Frequency-domain view (light)

**Builds on:** L3 stability intuition; complex numbers at high school level (mini-bridge if rusty).

**Teachable lines (8):**
1. Motivate sinusoidal probing: **eigenresponse** concept for linear time-invariant systems—intuition first.
2. Define **transfer function** \(G(s)\) as ratio in Laplace domain—engineering bookkeeping device.
3. Explain **gain and phase** of \(G(j\omega)\)—Bode plot as organizing picture (not computational exam).
4. Teach **bandwidth** as useful imprecise term—rise time relation named qualitatively.
5. Emphasize **delay** \(e^{-sT}\): adds **phase lag** → undermines stability—critical practical insight.
6. Warn **non-minimum phase** zeros—preview limitations of naive loop shaping.
7. Ethics: frequency tools can mislead if linearity violated—verify in time domain when unsure.
8. Bridge: **noise filtering** uses same language—ties `CSE-180` signals optional pointer.

---

### Lecture 5 — PID control

**Builds on:** L1–4 (feedback, models, frequency intuition light).

**Teachable lines (8):**
1. Present **PID** structure: proportional, integral, derivative on error—sign conventions explicit.
2. Explain **P** raises gain but steady-state error may remain—trade speed vs residual error.
3. Explain **I** removes steady-state offset—danger: integrator windup described narratively (`L9` forward).
4. Explain **D** anticipates trends—amplifies noise; filtering D term common practice named.
5. Discuss **anti-windup need** preview when actuators saturate—tie to ethics of “pretending.”
6. Implementation note: discrete-time **velocity form** PID—bridge to embedded (`CSE-310`).
7. Tuning myth busting: **Ziegler–Nichols** as starting point—not universal truth (`L6`).
8. Safety: derivative kick on setpoint changes—setpoint filtering mitigation named.

---

### Lecture 6 — Tuning and experimentation

**Builds on:** L5 PID; empirical measurement honesty (`CSE-090` spirit).

**Teachable lines (8):**
1. Specify **step test** protocol: amplitude safe for plant—document input limits hardware safety (`CSE-310`).
2. Read **rise time**, **overshoot**, **settling**, **steady-state error** from responses—consistent definitions.
3. Iterative tuning workflow: change one knob, wait, observe—scientific patience (`MTH-210` optional stats for noise).
4. Discuss **gain/phase margin** targets qualitatively—robustness vs performance trade-off.
5. Simulation first: validate in model before hardware—cheap fails (`CSE-180` sim link optional).
6. Logging: capture **inputs/outputs/time** aligned—debuggability discipline (`COM-120` data narrative).
7. Ethics: hide unsafe tuning gains to “make demo work”—professional refusal stance (`CSE-260`).
8. Deliverable pattern: **tuning logbook**—reproducible parameter history—not hero memory.

---

### Lecture 7 — Discretization

**Builds on:** L5–6 continuous controller intuition; sampling in embedded context.

**Teachable lines (8):**
1. Explain **sampler + hold**: ZOH effect adds delay/phase loss—limits achievable bandwidth honesty.
2. Teach **Nyquist intuition**: sampling rate vs plant dynamics—aliasing dangers named (`CSE-180`).
3. Present **discrete PID** forms: position vs velocity—windup parallels continuous case.
4. Discuss **quantization** and **time jitter**—why “same code” behaves worse in field (`CSE-310`).
5. Introduce **backward/forward Euler** stepping as naive discretization—stability caution flags.
6. Practical rule: sampling **10× faster** than desired loop bandwidth—heuristic not law.
7. Ethics: silent **control thread misses deadlines**—assert + log; don’t hide (`CSE-210` scheduling echo).
8. Bridge: scheduling + control co-design preview for robotics capstones (`CSE-310`).

---

### Lecture 8 — State-space (intro)

**Builds on:** L2 modeling; linear algebra comfort (`MTH-201` optional support).

**Teachable lines (8):**
1. Write **linear state-space** \(\dot{x}=Ax+Bu,\; y=Cx+Du\)—matrix size discipline via small examples only.
2. Interpret **A** eigenvalues as modes—connects stability to L3 intuition concretely.
3. Explain **controllability/observability** as existence questions—definitions, not Gramian arithmetic unless extended.
4. Introduce **state feedback** \(u=-Kx\) **concept**—pole placement story at high level.
5. Preview **observers**: estimate \(\hat{x}\) from noisy \(y\)—Kalman filter as optimal linear estimator pointer.
6. Discuss **coupling MIMO** interactions—PID per SISO channel can be insufficient honesty.
7. Ethics: **state estimates wrong** → control harmful—monitor innovations/residuals conceptually.
8. Bridge: advanced robotics/vehicles rely on state-space toolkit—motivation forward (`CSE-310`).

---

### Lecture 9 — Constraints and saturation

**Builds on:** L5–7 actuation reality; anti-windup promises.

**Teachable lines (8):**
1. Model **saturation** as nonlinear element—linear analysis only local validity repeated for emphasis.
2. Explain **integrator windup** mechanism with saturated actuator—persistent error integrates dreamily.
3. Teach **anti-windup strategies**: back-calculation, clamping—conceptual sketches not vendor-specific tuning.
4. Discuss **slewing rate limits** distinct from magnitude limits—different limiting nonlinearity.
5. Safety: **hardware interlocks** software cannot override—layered responsibility (`CSE-310`).
6. Performance trade: aggressive control near limits excites unmodeled flex modes—honesty in mechanical systems.
7. Ethics: tuning around limits ignoring thermal/mechanical wear—long-term stewardship (`CSE-260`).
8. Activity: trace windup scenario qualitatively on whiteboard—shared narrative beats algebra alone.

---

### Lecture 10 — Implementing control in the real world

**Builds on:** L7 discretization; systems practice courses.

**Teachable lines (8):**
1. Budget **timing**: control loop period, sensor latency, actuator delay—stacked budget table template.
2. Coordinate with **scheduler** priorities and CPU load—measure, don’t assume (`CSE-210`).
3. Instrument loops: **setpoint, error, command, measured output** logged synchronously (`CSE-090`).
4. Debug workflow: inject small steps, compare to sim, diff—scientific triage (`CSE-090`).
5. Operational practice: **bump tests** in production gently—humans in loop safety (`CSE-260`).
6. Documentation: **PID parameter table** versioned—config as code discipline (`COM-120`).
7. Ethics: silent **override** switches for emergency—transparent modes, not Easter eggs (`CSE-260`).
8. Close: robust control is **measurement + modesty**—welcome to `CSE-310` integration projects.

---

### Connections

- Feeds into: `CSE-310` and embedded/robotics capstones.
