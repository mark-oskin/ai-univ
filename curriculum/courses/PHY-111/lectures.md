## PHY-111 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Modeling physical systems

**Builds on:** algebra/trigonometry; comfort with graphs `MTH-101`.

**Teachable lines (8):**
1. Promote **models** as deliberate simplifications—assumptions explicit (`PHY-111`).
2. Teach **SI units** + **dimensional analysis**—sanity filter for equations (`PHY-111`).
3. Discuss **measurement uncertainty** basics—significant figures humility (`MTH-210` optional bridge).
4. Differentiate **scalar vs vector** quantities preview—direction matters soon (`PHY-111`).
5. Introduce **idealizations**: point mass, frictionless—limits of validity (`PHY-111`).
6. Ethics: omitting friction can mislead safety—label idealizations (`CSE-260` lite).
7. Problem-solving scaffold: **diagram → coordinate choice → apply principles** (`PHY-111`).
8. Lab mindset: record **procedure & raw data**—reproducibility (`COM-120` lite).

---

### Lecture 2 — Kinematics in 1D/2D

**Builds on:** vectors intro L1; derivatives `MTH-101`.

**Teachable lines (8):**
1. Define position, velocity, acceleration precisely—**instantaneous vs average** (`PHY-111`).
2. Use **calculus relationships** \(v=dx/dt\), \(a=dv/dt\) consistently (`MTH-101`).
3. Solve **constant acceleration** kinematic equations—derive not memorize blindly (`PHY-111`).
4. Extend to **2D** via vector components—independence per axis when appropriate (`PHY-111`).
5. Analyze **projectile motion** ignoring air drag—state regime (`PHY-111`).
6. Relative motion preview—reference frames honesty (`PHY-112` optional).
7. Common errors: **sign conventions** mixing—consistent axis discipline (`PHY-111`).
8. Exercise: interpret graphs x(t), v(t), a(t)—kinematic storytelling (`PHY-111`).

---

### Lecture 3 — Newton’s laws

**Builds on:** kinematics L2; free-body reasoning training.

**Teachable lines (8):**
1. State **Newton’s laws** verbal precision—**inertial frames** caveat (`PHY-111`).
2. Teach **free-body diagrams** isolating object—forces from interactions only (`PHY-111`).
3. Catalog **common forces**: gravity near Earth, normal, friction, tension, springs (`PHY-111`).
4. Apply **Newton’s second law** vectorially—choose coordinates wisely (`PHY-111`).
5. Discuss **Newton’s third law** pairs—never double-count interactions (`PHY-111`).
6. Elevator **apparent weight** example—coordinate acceleration (`PHY-111`).
7. Ethics: friction models oversimplify safety margins—engineering factor pointers (`CSE-260` lite).
8. Drill hierarchy: translate scenario → diagram → equations (`PHY-111`).

---

### Lecture 4 — Work and energy

**Builds on:** Newton’s laws; scalar accumulation concept `MTH-102`.

**Teachable lines (8):**
1. Define **work** \(W=\int \mathbf{F}\cdot d\mathbf{r}\)—path dependence preview (`PHY-111`).
2. State **work–energy theorem** \(\Delta K = W_{\text{net}}\) (`PHY-111`).
3. Define **potential energy** conservative forces—gradient relationship preview (`PHY-111`).
4. Teach **energy bar charts** intuition—bookkeeping storytelling (`PHY-111`).
5. Discuss **non-conservative** work—thermal losses named (`PHY-111`).
6. Power \(P=dW/dt\) applications—units check (`PHY-111`).
7. Ethics: energy arguments must **respect dissipation**—avoid perpetual motion dreams (`PHY-111`).
8. Exercise: roller coaster loop energy—approximate cautions (`PHY-111`).

---

### Lecture 5 — Momentum and collisions

**Builds on:** Newton’s laws; vectors `MTH-103` optional support.

**Teachable lines (8):**
1. Define **impulse–momentum** \(\int \mathbf{F}\,dt = \Delta \mathbf{p}\) (`PHY-111`).
2. Conservation of **linear momentum** isolated systems—when applicable (`PHY-111`).
3. Analyze **1D collisions** elastic vs inelastic—coefficient of restitution optional (`PHY-111`).
4. Introduce **center of mass** motion—particle superposition trick (`PHY-111`).
5. Discuss **rocket motion** momentum flow preview—advanced pointer (`PHY-112` optional).
6. 2D collisions vector components—simultaneous equations (`PHY-111`).
7. Ethics: collision models inform **safety design**—assumptions explicit (`CSE-260` lite).
8. Lab tie: momentum conservation verification—uncertainty propagation mention (`MTH-210`).

---

### Lecture 6 — Rotation basics

**Builds on:** linear kinematics analogies; cross products `MTH-103` helpful.

**Teachable lines (8):**
1. Define **angular displacement/velocity/acceleration**—radians discipline (`PHY-111`).
2. Link linear & angular **\(v=r\omega\), \(a_t=r\alpha\)** (`PHY-111`).
3. Define **torque** \(\boldsymbol{\tau}=\mathbf{r}\times\mathbf{F}\)—direction via right-hand rule (`PHY-111`).
4. Present **angular momentum** \(\mathbf{L}=\mathbf{r}\times\mathbf{p}\) (`PHY-111`).
5. Discuss **moment of inertia** \(I\)—extended object sums/integrals preview (`PHY-111`).
6. Compare translation vs rotation energy—rolling constraints preview (`PHY-112`).
7. Ethics: rotational hazards in machinery—guards culturally (`CSE-260` lite).
8. Exercise: simple pulley/torque problems—free-body extended objects (`PHY-111`).

---

### Lecture 7 — Oscillations

**Builds on:** energy; derivatives `MTH-101`; DE preview `MTH-102`.

**Teachable lines (8):**
1. Model **simple harmonic oscillator** \(x''+\omega^2 x=0\)—solution sinusoids (`PHY-111`).
2. Relate **\(\omega\)** to spring/mass parameters—dimensions sanity (`PHY-111`).
3. Discuss **phase/amplitude** determined by initial conditions (`PHY-111`).
4. Energy in SHM—exchange kinetic/potential (`PHY-111`).
5. Preview **damping & forcing** lightly—real systems (`PHY-112`, `CSE-180`).
6. Bridge **`CSE-180`**: sinusoids fundamental signals—motivate Fourier later (`CSE-180`).
7. Ethics: resonance **bridge failures** historically—design awareness (`CSE-260` lite).
8. Demonstration mindset: measure period vs amplitude small angle validity (`PHY-111`).

---

### Lecture 8 — Gravitation (overview)

**Builds on:** Newton’s laws; energy concepts.

**Teachable lines (8):**
1. Present **universal gravitation** \(F=Gm_1m_2/r^2\)—direction attractive (`PHY-111`).
2. Discuss **gravitational potential energy** \(U=-GmM/r\)—reference conventions (`PHY-111`).
3. Analyze **orbital motion** Kepler qualitative—energy & angular momentum (`PHY-111`).
4. Escape velocity derivation—energy conservation (`PHY-111`).
5. Contrast Earth surface \(g\) approximation vs general—limits honesty (`PHY-111`).
6. Ethics: orbital debris issue—global stewardship pointer (`CSE-260` lite).
7. Pointer `PHY-112`: electromagnetism parallels conceptual (`PHY-112`).
8. Exercise: satellite energy ranking—conceptual reasoning (`PHY-111`).

---

### Lecture 9 — Numerical simulation (bridge to computing)

**Builds on:** kinematics/forces; basic programming `CSE-010`.

**Teachable lines (8):**
1. Introduce **Euler integration** \(x_{n+1}=x_n+v_n\Delta t\)—simple unstable risks (`PHY-111`).
2. Discuss **timestep trade-offs**: accuracy vs stability (`CSE-180`).
3. Implement tiny simulation loop—units tested (`CSE-010`).
4. Validate against **known analytic** solutions—sanity harness (`PHY-111`).
5. Mention **energy drift** in naive integrators—symplectic methods pointer (`CSE-180`).
6. Ethics: simulations **can mislead** if timestep huge—verification mandatory (`CSE-260` lite).
7. Visualization: plot trajectories—communication (`COM-120`).
8. Bridge **`CSE-180`**: discrete-time systems theme resonance (`CSE-180`).

---

### Lecture 10 — Systems thinking wrap-up

**Builds on:** whole mechanics arc.

**Teachable lines (8):**
1. Emphasize **state variables** framing—position/velocity unified (`PHY-111`).
2. Compare **energy vs force** methods—choose by convenience (`PHY-111`).
3. Summarize **conservation laws** momentum/energy conditions—when each applies (`PHY-111`).
4. Reflect **measurement + modeling** loop—science process (`MTH-210`, `COM-120`).
5. Preview **`PHY-112`**: fields replace action-at-distance intuition (`PHY-112`).
6. Ethics: models enable technology—**dual-use awareness** (`CSE-260` lite).
7. Study strategy: **dimensional analysis + limiting cases** exam sanity (`PHY-111`).
8. Close mechanics foundation—prepare for E&M (`PHY-112`).

---

### Connections

- Next: `PHY-112`
- Bridges to: `CSE-180` (oscillations → signals), robotics/embedded modeling.
