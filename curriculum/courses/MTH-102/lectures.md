## MTH-102 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Integrals as accumulation

**Builds on:** `MTH-101` derivative concepts; area intuition.

**Teachable lines (8):**
1. Motivate definite integral via **net signed area** interpretation—orientation matters (`MTH-102`).
2. Introduce **Riemann sums** scaffolding—finite approximations before limits (`MTH-102`).
3. Explain **partition refinement** intuition—exactness emerges as limit (`MTH-102`).
4. Notate **definite integral** carefully—bounds & variable dummy conventions (`MTH-102`).
5. Units discipline: integral of rate → accumulated quantity—physical meaning (`PHY-112`).
6. Discuss **piecewise integration** splitting—domain decomposition skill (`MTH-102`).
7. Ethics: accumulation models **totals**—ensure integrand matches narrative (`CSE-260` lite).
8. Preview FTC connection—differentiation/linked integration promises (`MTH-102`).

---

### Lecture 2 — Fundamental theorem of calculus

**Builds on:** L1 Riemann scaffolding; `MTH-101` differentiation.

**Teachable lines (8):**
1. State **FTC Part 1**: derivative of accumulation function restores integrand—conceptual marvel (`MTH-102`).
2. State **FTC Part 2**: antiderivatives evaluate definite integrals—computational bridge (`MTH-102`).
3. Clarify **antiderivative family** + constant—initial conditions pin constant (`MTH-102`).
4. Contrast **definite vs indefinite** integral roles—syntax vigilance (`MTH-102`).
5. Execute classic **applications** verifying FTC numerically vs symbolically—sanity checks (`MTH-102`).
6. Mini-bridge: **average value** theorem interpretation—mean of function on interval (`MTH-102`).
7. Common errors: **missing dx**, wrong bounds orientation—sign discipline (`MTH-102`).
8. Conceptual homework: narrate FTC story without symbols—communication (`COM-120`).

---

### Lecture 3 — Integration techniques I

**Builds on:** FTC; algebraic substitution fluency.

**Teachable lines (8):**
1. Teach **substitution** as inverse chain rule—identify inner function patterns (`MTH-102`).
2. Handle **definite integral substitution** bounds change—avoid back-substitution hazards (`MTH-102`).
3. Practice **recognition drills** vs blind `u`-assignment—metacognition (`MTH-102`).
4. Integrate **basic trig powers** patterns—without excessive trig identity marathon unless syllabus demands (`MTH-102`).
5. Discuss symmetry: **even/odd** shortcuts on symmetric intervals—efficiency (`MTH-102`).
6. Translate applied substitution problems—units track (`PHY-112`).
7. Ethics: substitution errors **silent**—verify derivative du matches (`MTH-102`).
8. Error clinic: share classic mis-substitutions—peer diagnosis (`MTH-102`).

---

### Lecture 4 — Integration techniques II

**Builds on:** L3 substitution.

**Teachable lines (8):**
1. Develop **integration by parts**: \(\int u\,dv\)—LIATE heuristic optional cautiously (`MTH-102`).
2. Recognize **cyclic IBP** cases—algebra until equation solves integral (`MTH-102`).
3. Introduce **partial fractions** skeleton—linear factors case focus (`MTH-102`).
4. Separate **simple vs repeated** linear factor patterns—without overwhelming algebra (`MTH-102`).
5. Trig integrals subset per syllabus—identity economy (`MTH-102`).
6. Strategic integration: **multiple methods exist**—justify elegance vs brute force (`MTH-102`).
7. Numerical difficulties preview when symbolic fails—humility (`MTH-102` L5).
8. Exercise design: mix techniques—classification before solving (`MTH-102`).

---

### Lecture 5 — Improper integrals + numerical integration (preview)

**Builds on:** definite integrals; limits at infinity from `MTH-101`.

**Teachable lines (8):**
1. Define **Type I improper** integrals—infinite intervals via limits (`MTH-102`).
2. Define **Type II improper** integrals—unbounded integrands via limits (`MTH-102`).
3. Teach **comparison tests** intuition—dominance bounding areas (`MTH-102`).
4. Introduce **p-integrals** benchmarks—convergence vocabulary (`MTH-102`).
5. Preview **trapezoid/Simpson** rules—error scales honesty (`MTH-102`).
6. Discuss numerical stability—step size trade-offs (`CSE-180` numeric preview optional).
7. Ethics: numerical answers **without error awareness** misleading (`MTH-210` stats future).
8. Pointer: differential equations upcoming—improper integrals arise in expectations (`MTH-102` L10).

---

### Lecture 6 — Applications of integration

**Builds on:** definite integral geometry/physics interpretations.

**Teachable lines (8):**
1. Compute **areas between curves**—upper minus lower vigilance (`MTH-102`).
2. Volumes: **disk/washer** method—radius functions clarity (`MTH-102`).
3. Volumes: **shell** method alternative—choose axis wisely (`MTH-102`).
4. Work integrals narrative—variable force along path (`PHY-111`).
5. Optional center of mass preview—weighted averages (`PHY-111`).
6. Setup discipline: **draw representative slice**—geometry before algebra (`MTH-102`).
7. Ethics: models assume **density uniform** unless stated—label assumptions (`CSE-260` lite).
8. Extended problem walkthrough—communication heavy (`COM-120`).

---

### Lecture 7 — Sequences

**Builds on:** limit concepts `MTH-101`; discrete viewpoint.

**Teachable lines (8):**
1. Define **sequences** as functions \(\mathbb{N}\to\mathbb{R}\)—index conventions (`MTH-102`).
2. Compute limits of sequences—reduce to continuous techniques when justified (`MTH-102`).
3. Teach **monotonicity** & **boundedness**—convergence intuition (`MTH-102`).
4. Formal **bounded monotone convergence** named—proof optional depth (`MTH-102`).
5. Growth rates: compare polynomials, logs, exponentials—CS bridge (`CSE-110`).
6. Introduce **recursive sequences** gently—fixed point preview (`MTH-103` optional).
7. Ethics: asymptotic intuition can **misinterpret constants**—care in applications (`MTH-210`).
8. Exercise: sequence from algorithm iteration—tie CS loops metaphor (`CSE-110`).

---

### Lecture 8 — Series + convergence tests (overview)

**Builds on:** L7 sequences; partial sums viewpoint.

**Teachable lines (8):**
1. Define **series** as limit of partial sums—nuanced divergence possibilities (`MTH-102`).
2. **Geometric series** prototype—threshold \(|r|<1\) mastery (`MTH-102`).
3. **\(p\)-series** convergence facts—harmonic divergence memorable (`MTH-102`).
4. Teach **comparison / limit comparison** tests—inequality instincts (`MTH-102`).
5. Introduce **ratio test** intuition—factorials/exponentials regimes (`MTH-102`).
6. Discuss **alternating series test**—error bounds preview (`MTH-102`).
7. Ethics: manipulating divergent series nonsense—guardrails (`MTH-102`).
8. Study strategy: choose test via dominant term growth—classification trees (`MTH-102`).

---

### Lecture 9 — Power series / Taylor approximation (light)

**Builds on:** L8 convergence reasoning; differentiation skills.

**Teachable lines (8):**
1. Define **power series** \(\sum c_n(x-a)^n\)—radius of convergence overview (`MTH-102`).
2. Differentiate/integrate series **termwise within radius**—toolkit carefully (`MTH-102`).
3. Construct **Taylor/Maclaurin** expansions—coefficient pattern recognition (`MTH-102`).
4. Interpret Taylor as **local polynomial approximation**—ties `MTH-101` linearization (`MTH-101`).
5. Discuss **remainder intuition** lightly—Lagrange named optional (`MTH-102`).
6. Applications: approximate functions/numerics—accuracy pragmatics (`CSE-180`).
7. Ethics: approximation without **error bounds** hubris (`MTH-210`).
8. Bridge `MTH-103`: multivariate Taylor preview optional (`MTH-103`).

---

### Lecture 10 — Differential equations preview

**Builds on:** integration as antiderivatives; modeling mindset.

**Teachable lines (8):**
1. Define **ODE** unknown function—motivate with population/decay narratives (`PHY-112`).
2. Solve **\(y'=ky\)** exponential solutions—parameters from initial conditions (`MTH-102`).
3. Introduce **separable** equations skeleton—without full DE course depth (`MTH-102`).
4. Discuss **modeling assumptions** explicitly—constants empirical (`PHY-112`).
5. Preview **systems & forcing**—oscillation motivation (`PHY-112`, `CSE-180`).
6. Ethics: extrapolate DE solutions beyond validated regime dangerous (`CSE-260` lite).
7. Pointer: full DE sequence if curriculum adds—scope honesty (`MTH-102`).
8. Close `MTH-102`: integration enables **accumulation models** everywhere (`PHY-112`, `CSE-180`).

---

### Connections

- Next: `MTH-103`
- Supports: `PHY-112`, `CSE-180`.
