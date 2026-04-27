## PHY-112 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Charge and electric force

**Builds on:** `PHY-111` vectors; Newtonian reasoning.

**Teachable lines (8):**
1. Introduce **charge** quantization—**Coulomb’s law** magnitude/direction (`PHY-112`).
2. Teach **superposition** principle—vector sum of pairwise forces (`PHY-112`).
3. Use **symmetry** to simplify arrangements—physical reasoning shortcuts (`PHY-112`).
4. Units & constants **\(k\)**—precision culture (`PHY-112`).
5. Contrast **conductors vs insulators** microscopically—preview polarization (`PHY-112`).
6. Ethics: electrostatic demos safe parameters—professional lab habits (`CSE-260` lite).
7. Exercise: compute net force symmetric configurations—vector components (`PHY-112`).
8. Bridge **`CSE-060`**: charge as discrete information carrier metaphor optional (`CSE-060`).

---

### Lecture 2 — Electric field

**Builds on:** Coulomb concept L1; vector fields `MTH-103`.

**Teachable lines (8):**
1. Define **electric field** \(\mathbf{E}=\mathbf{F}/q\) test charge limit—operational (`PHY-112`).
2. Compute fields **superposition** discrete charges (`PHY-112`).
3. Discuss **continuous distributions** \(\sigma,\lambda,\rho\)—integral setups (`PHY-112`).
4. Introduce **dipole field** qualitative—alignment torque preview (`PHY-112`).
5. Visualize **field lines** rules—density meaning (`PHY-112`).
6. Ethics: fields invisible—validate predictions vs measurement (`PHY-112`).
7. Exercise: infinite line/plane symmetry—Gauss teaser (`PHY-112`).
8. Mathematical hygiene: track **vector directions** meticulously (`PHY-112`).

---

### Lecture 3 — Gauss’s law (conceptual)

**Builds on:** flux intuition `MTH-103`; symmetry arguments.

**Teachable lines (8):**
1. Define **electric flux** \(\Phi_E=\int \mathbf{E}\cdot d\mathbf{A}\) (`PHY-112`).
2. State **Gauss’s law** \(\oint \mathbf{E}\cdot d\mathbf{A}=Q_{\text{enc}}/\varepsilon_0\) (`PHY-112`).
3. Apply to **spherical/cylindrical/planar** symmetry—quick field magnitude (`PHY-112`).
4. Discuss **Gaussian surface choice** artistry—symmetry honesty (`PHY-112`).
5. Connect to **Coulomb** outside sphere—inside uniform charge distributions preview (`PHY-112`).
6. Ethics: symmetry assumptions rare perfectly—approximation transparency (`PHY-112`).
7. Exercise: slab vs sheet distinctions—boundary clarity (`PHY-112`).
8. Pointer **Maxwell patch**: displacement current later (`PHY-112` L10).

---

### Lecture 4 — Electric potential

**Builds on:** conservative electrostatic field path independence.

**Teachable lines (8):**
1. Define **potential difference** \(\Delta V = -\int \mathbf{E}\cdot d\mathbf{l}\) (`PHY-112`).
2. Explain **potential energy** \(U=qV\) interpretations (`PHY-112`).
3. Compute potentials **superposition** scalar ease vs vector fields (`PHY-112`).
4. Equipotentials **perpendicular** field lines—geometry storytelling (`PHY-112`).
5. Discuss **reference choice** infinity zero convention (`PHY-112`).
6. Ethics: potentials easier human-friendly—still models (`PHY-112`).
7. Exercise: potential of dipole along axis—Taylor expansion optional (`MTH-101`).
8. Bridge circuits **L7**—potential drives current intuition (`PHY-112`).

---

### Lecture 5 — Capacitance

**Builds on:** potential energy; separation of charges.

**Teachable lines (8):**
1. Define **capacitance** \(C=Q/V\) geometry dependence (`PHY-112`).
2. Derive **parallel plate** \(C=\varepsilon_0 A/d\) approximations—limits honesty (`PHY-112`).
3. Energy stored \(U=\tfrac12 CV^2\)—where physically (`PHY-112`).
4. Discuss **dielectrics** \(\kappa\) qualitative—microscopic polarization (`PHY-112`).
5. Introduce **RC time constant** \(\tau=RC\)—transient preview (`PHY-112`).
6. Bridge **`CSE-180`**: exponentials ubiquitous signals (`CSE-180`).
7. Ethics: energy density safety—charged caps hazard (`CSE-260` lite).
8. Lab measurement: \(RC\) discharge curve logging (`PHY-112`).

---

### Lecture 6 — Current and resistance

**Builds on:** electrostatics → dynamics charges moving.

**Teachable lines (8):**
1. Define **current** \(I=dQ/dt\) **conventional** direction—electron drift opposite (`PHY-112`).
2. Present **microscopic Ohm’s law** \(\mathbf{J}=\sigma \mathbf{E}\) (`PHY-112`).
3. Macroscopic **\(V=IR\)** circuits—linear regime limits honesty (`PHY-112`).
4. Discuss **resistivity** temperature dependence—material science pointer (`PHY-112`).
5. Introduce **power dissipation** \(P=IV=I^2R\) heating (`PHY-112`).
6. Ethics: wiring gauge safety—engineering margins (`CSE-260` lite).
7. Exercise: combine series/parallel resistors reasoning (`PHY-112`).
8. Bridge **`CSE-060`**: binary voltage abstraction physically grounded (`CSE-060`).

---

### Lecture 7 — Circuits I

**Builds on:** Ohm’s law; Kirchhoff concepts.

**Teachable lines (8):**
1. State **KCL** junction currents—conservation charge (`PHY-112`).
2. State **KVL** loop voltages—conservation energy (`PHY-112`).
3. Solve **series/parallel** reductions systematically (`PHY-112`).
4. Introduce **ideal voltage/current sources** models—limits honesty (`PHY-112`).
5. **Voltage divider** caution—loading effects preview (`PHY-112`).
6. Ethics: idealizations fail high frequency—scope honesty (`CSE-180`).
7. Exercise: multi-loop circuit practice—algebra organization (`PHY-112`).
8. Lab skill: breadboard debugging narrative (`COM-120` lite).

---

### Lecture 8 — Circuits II (transients)

**Builds on:** capacitors/inductors dynamics `PHY-112` L5–7.

**Teachable lines (8):**
1. Analyze **RC charging/discharging** exponentials—time constant meaning (`PHY-112`).
2. Sketch **RL** circuits inductor basics—\(L\) introduced qualitatively (`PHY-112`).
3. Discuss **initial conditions** storing energy—cap voltage continuity (`PHY-112`).
4. Introduce **RLC** harmonic oscillator analogy mechanics (`PHY-111` resonance echo).
5. Qualitative damping under/over/critical preview (`PHY-112`).
6. Bridge **`CSE-180`**: impulse/step responses signals courses (`CSE-180`).
7. Ethics: transient spikes damage—engineering protection devices pointer (`CSE-260` lite).
8. Measurement: oscilloscope conceptual—trigger basics (`PHY-112`).

---

### Lecture 9 — Magnetism (overview)

**Builds on:** currents L6–8; vectors `MTH-103`.

**Teachable lines (8):**
1. Magnetic force **\(\mathbf{F}=q\mathbf{v}\times\mathbf{B}\)**—right-hand discipline (`PHY-112`).
2. Force on **current wire** \(\mathbf{F}=I\mathbf{L}\times\mathbf{B}\) (`PHY-112`).
3. Introduce **Biot–Savart / Ampère** conceptual—symmetry applications (`PHY-112`).
4. Define **flux** \(\Phi_B\) magnetic—Gauss magnetism zero net (`PHY-112`).
5. **Lorentz force** combined \(\mathbf{F}=q(\mathbf{E}+\mathbf{v}\times\mathbf{B})\) (`PHY-112`).
6. Motion in uniform **B**: circular/helical paths—cyclotron pointer (`PHY-112`).
7. Ethics: strong magnets hazards—medical devices awareness (`CSE-260` lite).
8. Exercise: direction reasoning cross products—vector fluency (`PHY-112`).

---

### Lecture 10 — Maxwell viewpoint (very light)

**Builds on:** electricity + magnetism strands.

**Teachable lines (8):**
1. Summarize **Maxwell equations** integral form—big picture (`PHY-112`).
2. Present **Faraday induction** \(\mathcal{E}=-d\Phi_B/dt\)—changing fields (`PHY-112`).
3. Mention **displacement current** completes Ampère—symmetry narrative (`PHY-112`).
4. Preview **electromagnetic waves** \(c=1/\sqrt{\mu_0\varepsilon_0}\) (`PHY-112`).
5. Energy **Poynting vector** optional sketch—power flow (`PHY-112`).
6. Ethics: EM tech ubiquitous—privacy/safety considerations (`CSE-260`).
7. Bridge **`CSE-180`**: signals/radio physically grounded (`CSE-180`).
8. Close E&M gateway—deeper fields courses ahead (`PHY-112`).

---

### Connections

- Supports: `CSE-060`, `CSE-180`, and physical intuition for embedded sensing/actuation.
