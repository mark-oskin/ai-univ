## MTH-103 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Vectors and geometry

**Builds on:** `MTH-101`/`102`; coordinate literacy.

**Teachable lines (8):**
1. Formalize **vectors** in \(\mathbb{R}^n\)—operations addition/scalar multiplication geometrically (`MTH-103`).
2. Teach **dot product**: algebraic definition ↔ geometric cosine form—angle interpretation (`MTH-103`).
3. Compute **projections** onto vectors—component decomposition (`MTH-103`).
4. Discuss **orthogonal bases** intuition—coordinate independence (`MTH-201` preview).
5. Geometry: **planes/lines** via normal vectors—equation translation skill (`MTH-103`).
6. Mini-bridge: **distance** point-plane formula—derived via projection (`MTH-103`).
7. Ethics: vector models simplify reality—declare coordinate choices (`CSE-260` lite).
8. Exercise: express forces as vectors—physics language bridge (`PHY-112` optional).

---

### Lecture 2 — Multivariable functions

**Builds on:** single-variable calculus; surfaces in space imagination.

**Teachable lines (8):**
1. Define **\(f:\mathbb{R}^n\to\mathbb{R}\)** surfaces—graphs vs level sets viewpoints (`MTH-103`).
2. Interpret **level curves/surfaces**—topographic map intuition (`MTH-103`).
3. Discuss **domains** constraints—physical feasibility (`PHY-112`).
4. Limits in multivariable caution: **path dependence** preview—distinct from single-variable (`MTH-103`).
5. Introduce **continuity** localized—epsilon-delta depth optional (`MTH-103`).
6. Visualization strategies: traces, slicing—reduce dimension mentally (`MTH-103`).
7. Bridge `CSE-180`: **signals as functions of time/frequency** metaphor optional (`CSE-180`).
8. Study skill: sketch level sets simple quadratics—pattern recognition (`MTH-103`).

---

### Lecture 3 — Partial derivatives

**Builds on:** L2 surfaces; derivative as sensitivity.

**Teachable lines (8):**
1. Define **partial derivative** fixing other variables—notation hygiene (`MTH-103`).
2. Interpret partials as **slopes of traces**—tangent lines in coordinate slices (`MTH-103`).
3. Compute partials applying single-variable rules—watch which variable active (`MTH-103`).
4. Introduce **gradient** \(\nabla f\) as vector of partials—definition first (`MTH-103`).
5. Explain gradient as **direction of steepest ascent**—why (∇) geometric argument (`MTH-103`).
6. Units check: partial carries units per independent variable division—sanity (`PHY-112`).
7. Common mistake: treating **mixed variables** as constants incorrectly—attention drills (`MTH-103`).
8. Activity: estimate gradient numerically tiny steps—verification idea (`MTH-103`).

---

### Lecture 4 — Linear approximation

**Builds on:** partial derivatives; tangent line generalization.

**Teachable lines (8):**
1. Develop **linearization** \(L(x,y)\) near \((a,b)\)—two-variable tangent plane equation (`MTH-103`).
2. Express linearization via **gradient dot differential** compactly—notation elegance (`MTH-103`).
3. Quantify **error intuition** via second derivative Hessian preview—honesty about local validity (`MTH-103`).
4. Introduce **Jacobian** for vector functions \(\mathbb{R}^n\to\mathbb{R}^m\) lightly—orientation (`MTH-103`).
5. Discuss **differentiability vs existence of partials**—stronger notion (`MTH-103`).
6. Applied micro story: linearize production function—economics/engineering elasticity optional (`PHY-112`).
7. Ethics: linear models **misrepresent curvature** outside neighborhood—communication (`COM-120`).
8. Exercise: tangent plane computation + interpret gradient vector direction (`MTH-103`).

---

### Lecture 5 — Optimization in many variables

**Builds on:** gradient; critical point hunting.

**Teachable lines (8):**
1. Locate **critical points**: \(\nabla f=\mathbf{0}\) or undefined—candidate harvest (`MTH-103`).
2. Classify via **second derivative test** Hessian determinant story—positive/negative definite intuition (`MTH-103`).
3. Discuss **constraints**: Lagrange multipliers geometric meaning—tangency narrative (`MTH-103`).
4. Global optimization cautions—**unbounded domains**, boundary checks (`MTH-103`).
5. Compare unconstrained vs constrained narratives—applications (`PHY-112`).
6. Bridge **`CSE-180`/`ML`** optimization culture—large-scale methods elsewhere (`CSE-180`).
7. Ethics: optimize surrogate objectives—impact awareness (`CSE-260`).
8. Extended problem—communicate reasoning steps clearly (`COM-120`).

---

### Lecture 6 — Multiple integrals

**Builds on:** `MTH-102` single integrals; planar regions.

**Teachable lines (8):**
1. Define **double integral** via Riemann over regions—orientation & Fubini roadmap (`MTH-103`).
2. Evaluate via **iterated integrals**—bounds determination discipline (`MTH-103`).
3. Switch **integration order** strategically—avoid impossible inner integrals (`MTH-103`).
4. Interpret double integral as **volume under surface**—sign interpretation (`MTH-103`).
5. Polar coordinates **Jacobian** \(r\) factor—motivation geometric (`MTH-103`).
6. Discuss **applications**: mass from density \(\rho(x,y)\)—weighted totals (`PHY-112`).
7. Ethics: aggregation integrals misuse if density wrong—assumptions explicit (`CSE-260`).
8. Triple integrals overview—`\(\rho dV\)` setups (`PHY-112` preview).

---

### Lecture 7 — Vector fields (intro)

**Builds on:** gradients; vectors as functions.

**Teachable lines (8):**
1. Define **vector fields** \(\mathbf{F}(x,y)\)—visual flow intuition (`MTH-103`).
2. Introduce **divergence** \(\nabla\cdot \mathbf{F}\) as flux expansion—conceptual computation (`PHY-112`).
3. Introduce **curl** \(\nabla\times \mathbf{F}\) rotation intensity—preview E&M significance (`PHY-112`).
4. Interpret **gradient fields** conservative—potential connection (`PHY-112`).
5. Discuss **physical units** per field interpretation—electric/magnetic previews optional naming (`PHY-112`).
6. Computation drill: divergence/curl polynomials—algebra practice (`MTH-103`).
7. Ethics: field models omit quantum—scope honesty (`PHY-112`).
8. Visualization activity: conceptual sketch streamlines coarse (`MTH-103`).

---

### Lecture 8 — Line integrals (concept)

**Builds on:** vector fields L7; parametrized curves.

**Teachable lines (8):**
1. Parametrize curves \(\mathbf{r}(t)\)—velocity tangent vectors (`PHY-112`).
2. Define **work integral** \(\int \mathbf{F}\cdot d\mathbf{r}\)—physical meaning (`PHY-112`).
3. Evaluate via **\(t\) substitution** systematically—orientation sign discipline (`MTH-103`).
4. Discuss **conservative fields**: path independence—potential simplifies (`PHY-112`).
5. Identify **potential function** \(\phi\) with \(\mathbf{F}=\nabla \phi\) when existence conditions met (`PHY-112`).
6. Warn **non-conservative fields** circulation—dissipation narratives (`PHY-112`).
7. Ethics: misuse potential energy concepts without conservative caveats misleading (`PHY-112`).
8. Exercise: compute work simple field—explicit parameterization narrative (`MTH-103`).

---

### Lecture 9 — Surface integrals (concept)

**Builds on:** vector fields; surfaces parametrization overview.

**Teachable lines (8):**
1. Parametrize surfaces \(\mathbf{r}(u,v)\)—normal vectors orientation (`PHY-112`).
2. Define **flux** \(\iint \mathbf{F}\cdot \mathbf{n}\,dS\) concept—through surface measure (`PHY-112`).
3. Mention **orientation** outward/inward conventions—sign consequences (`PHY-112`).
4. Sketch **Gauss divergence theorem** roadmap—volume/surface linkage preview (`PHY-112`).
5. Maintain **Jacobian surface element** intuition without excessive differential geometry (`MTH-103`).
6. Discuss **applications**: fluid flow electricity—motivation naming (`PHY-112`).
7. Mathematical honesty: detailed surface integral computation heavy—depth per syllabus calibration (`MTH-103`).
8. Conceptual quiz: dimensional analysis flux expression—sanity gate (`PHY-112`).

---

### Lecture 10 — Bridges to computing

**Builds on:** gradients, optimization, integration numerics touchpoints.

**Teachable lines (8):**
1. Reinforce **gradient descent** storyline—negative gradient direction descent (`CSE-180`).
2. Relate **Hessians** curvature—expensive second-order methods optional naming (`MTH-201`).
3. Summarize **multivariate modeling** pipelines—feature vectors as \(\mathbb{R}^p\) (`CSE-180`).
4. Discuss numerical **partial derivatives** finite differences stability—warnings (`MTH-103`).
5. Connect **probability densities** integrating to 1—triple integrals preview stats (`MTH-210`).
6. Ethics: optimization drives **automated decisions**—values embedded (`CSE-260`).
7. Pointer **`MTH-201`**: linear algebra formalizes \(\nabla\) Hessian computations elegantly (`MTH-201`).
8. Close vector calculus toolkit—future physics/systems reuse (`PHY-112`, `CSE-180`).

---

### Connections

- Supports: `MTH-201`, `PHY-112`, `CSE-180`.
