## MTH-210 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Probability as modeling

**Builds on:** algebra; set notation; careful reading discipline.

**Teachable lines (8):**
1. Interpret **probability** as consistent assignment of uncertainty over events—frequentist vs Bayesian framing named lightly (`MTH-210`).
2. Define **sample space**, **events**, **disjoint/mutually exclusive**—foundational vocabulary (`MTH-210`).
3. State **axioms**: non-negativity, normalization, countable additivity—logical consequences (`MTH-210`).
4. Compute **probability by complement** and **inclusion-exclusion** two-event case—pattern library start (`MTH-210`).
5. Clarify **independence** vs “uncorrelated” preview—distinct concepts later (`MTH-210`).
6. Ethics: misuse probability rhetoric to justify harm—precision matters (`CSE-260`).
7. Misconception clinic: **uniform distribution** assumptions sneak in unwarranted (`MTH-210`).
8. Exercise: translate word problem → formal events—translation skill (`MTH-210`).

---

### Lecture 2 — Conditional probability

**Builds on:** L1 axioms; careful conditioning notation.

**Teachable lines (8):**
1. Define **conditional probability** \(P(A|B)\)—measure change of universe (`MTH-210`).
2. Teach **multiplication rule** \(P(A\cap B)=P(A|B)P(B)\)—chain constructions (`MTH-210`).
3. Derive **Bayes’ theorem**—diagnostic reasoning skeleton (`MTH-210`).
4. Work **base rate** examples—why intuition fails (`MTH-210`).
5. Introduce **law of total probability**—partition reasoning (`MTH-210`).
6. Discuss **independence** equivalent formulations—conditional equals marginal check (`MTH-210`).
7. Ethics: **Bayesian framing** abused in court/public discourse—communicate assumptions (`CSE-260`).
8. Exercise: medical test style problem—tabular organization (`MTH-210`).

---

### Lecture 3 — Random variables

**Builds on:** conditional probability; function concept.

**Teachable lines (8):**
1. Define **random variable** as measurable function \(X:\Omega\to\mathbb{R}\)—rigor depth per syllabus (`MTH-210`).
2. Separate **discrete vs continuous** regimes—different tools (`MTH-210`).
3. Present **PMF** discrete—probabilities sum to 1 sanity (`MTH-210`).
4. Present **PDF** continuous—interpret as density not probability pointwise (`MTH-210`).
5. Define **CDF** unified \(F_X(x)=P(X\le x)\)—tails complement discipline (`MTH-210`).
6. Transformations \(Y=g(X)\)—CDF method sketch (`MTH-210`).
7. Ethics: choosing RV models embeds assumptions—explicit (`CSE-260`).
8. Drill: compute CDF piecewise examples—careful boundaries (`MTH-210`).

---

### Lecture 4 — Expectation and variance

**Builds on:** L3 distributions; summation/integral skills.

**Teachable lines (8):**
1. Define **expectation** \(E[X]\) discrete/continuous parallel—interpret as center of mass (`MTH-210`).
2. Teach **LOTUS** \(E[g(X)]\) computation—avoid \(E[g]\neq g(E[X])\) trap (`MTH-210`).
3. Establish **linearity of expectation**—even if dependence (`MTH-210`).
4. Define **variance** \(\mathrm{Var}(X)=E[(X-\mu)^2]\)—spread measure (`MTH-210`).
5. Derive \(\mathrm{Var}(X)=E[X^2]-(E[X])^2\)—computational shortcut cautiously (`MTH-210`).
6. Discuss **covariance/correlation** preview—dependence strength (`MTH-210`).
7. Ethics: averages hide inequality—distribution stories matter (`CSE-260`).
8. Exercise: expectation splitting indicators—proof technique (`MTH-210`, `CSE-110`).

---

### Lecture 5 — Common distributions

**Builds on:** expectation/variance machinery.

**Teachable lines (8):**
1. Teach **Bernoulli/Binomial** stories—\(n\) identical trials caution (`MTH-210`).
2. Teach **Geometric** waiting time—memoryless property (`MTH-210`).
3. Introduce **Poisson** as rare event approximation—units consistency (`MTH-210`).
4. Present **Exponential** continuous analog—waiting times (`MTH-210`).
5. Present **Normal** Gaussian—central role preview CLT (`MTH-210`).
6. Discuss **parameter meanings** deeply—misparameterization common (`MTH-210`).
7. Ethics: choose distributions to fit narrative—scientific honesty (`CSE-260`).
8. Quick recognition drills—pattern ↔ story (`MTH-210`).

---

### Lecture 6 — Limit theorems (conceptual)

**Builds on:** L4–5 averages of RVs.

**Teachable lines (8):**
1. State **Law of Large Numbers** intuition—sample mean stabilizes (`MTH-210`).
2. Clarify **forms** weak vs strong—distinction depth optional (`MTH-210`).
3. Present **Central Limit Theorem** intuition—sums/averages approximately normal (`MTH-210`).
4. Discuss **when CLT misleading**: heavy tails, dependence—honesty (`MTH-210`).
5. Bridge **confidence intervals** motivation—defer formalism `L7` (`MTH-210`).
6. Ethics: LLN doesn’t erase historical injustice—interpret carefully (`CSE-260`).
7. Simulation demo optional—visual convergence (`MTH-210`).
8. Problem interpretation: averaging reduces variance—measurement replication (`MTH-210`).

---

### Lecture 7 — Estimation

**Builds on:** LLN; sampling viewpoint.

**Teachable lines (8):**
1. Define **parameter vs statistic**—observable estimates (`MTH-210`).
2. Discuss **bias** \(E[\hat{\theta}]-\theta\)—systematic error classification (`MTH-210`).
3. Discuss **variance** of estimator—precision separate from bias (`MTH-210`).
4. Introduce **mean squared error** decomposition bias-variance—preview `L9` regression tie (`MTH-210`).
5. Present **confidence intervals** interpretation—**not** “probability parameter in interval” frequentist caution (`MTH-210`).
6. Discuss sample size trade-offs—cost vs precision (`MTH-210`).
7. Ethics: **optional stopping** manipulates inference—honesty in experiments (`CSE-260`).
8. Exercise: CI for mean normal known sigma toy—communication sentence (`COM-120`).

---

### Lecture 8 — Hypothesis testing

**Builds on:** sampling distributions intuition; L7 estimation.

**Teachable lines (8):**
1. Frame **hypotheses** \(H_0\) vs \(H_A\)—asymmetry of burden narrative (`MTH-210`).
2. Explain **Type I/II errors** trade-off—threshold choice (`MTH-210`).
3. Teach **p-value** definition correctly—misinterpretations banned (`MTH-210`).
4. Discuss **power** increasing with sample/effect—planning experiments (`MTH-210`).
5. Introduce **multiple comparisons** issue—Bonferroni intuition (`MTH-210`).
6. Ethics: **p-hacking**, **file-drawer problem**—integrity (`CSE-260`).
7. Bridge `CSE-350`: offline metrics significance caution (`CSE-350`).
8. Exercise: reformulate sloppy claim statistically precise (`COM-120`).

---

### Lecture 9 — Regression (intro)

**Builds on:** least squares linear algebra `MTH-201`; L7–8 inference concepts.

**Teachable lines (8):**
1. Pose **simple linear regression** model—errors assumptions explicit (`MTH-210`).
2. Connect to **projection** geometrically—orthogonal residuals (`MTH-201`).
3. Interpret **slope/intercept**—units & sensitivity (`MTH-210`).
4. Discuss **\(R^2\)** usefulness/limits—explained variance not causation (`MTH-210`).
5. Introduce **overfitting** intuition—complex models chase noise (`MTH-210`).
6. Residual diagnostics **non-negotiable**—patterns violate assumptions (`MTH-210`).
7. Ethics: regression in sensitive domains—fairness scrutiny (`CSE-260`).
8. Pointer advanced: regularization ridge/lasso ML contexts (`CSE-350`).

---

### Lecture 10 — Experimental design for engineers

**Builds on:** hypothesis testing; practical measurement culture.

**Teachable lines (8):**
1. Outline **RCT** principles—randomization fights confounding (`MTH-210`).
2. Teach **A/B testing** pitfalls: peeking, network effects, Simpson’s paradox (`MTH-210`, `CSE-350`).
3. Discuss **blocking/stratification**—variance reduction (`MTH-210`).
4. Power calculations **before** running—ethical resource use (`CSE-260`).
5. **Reproducibility**: preregister metrics—integrity (`CSE-260`).
6. Reporting: **effect sizes** + CIs + context—beyond stars (`COM-120`).
7. Ethics: experiments on users—consent/review norms (`CSE-260`).
8. Close: probability/statistics enable **honest engineering evidence** (`CSE-090`, `CSE-350`).

---

### Connections

- Supports: randomized algorithms in `CSE-110`, measurement in systems, and data/ML pathways.
