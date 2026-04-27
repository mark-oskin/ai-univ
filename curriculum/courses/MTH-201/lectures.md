## MTH-201 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Vectors and geometry

**Builds on:** college algebra/trigonometry; geometric intuition helpful.

**Teachable lines (8):**
1. Formalize \(\mathbb{R}^n\) vectors—operations algebraically/geometrically (`MTH-201`).
2. Teach **norms**, **angles**, **dot products** beyond \(\mathbb{R}^3\) abstraction (`MTH-201`).
3. Introduce **orthogonality** projections—foundation for Gram-Schmidt preview (`MTH-201`).
4. Lines/planes hyperplanes—normal equations unify (`MTH-201`).
5. Mini-bridge **complex numbers as \(\mathbb{R}^2\)** optional tie—rotation matrices preview (`MTH-201`).
6. Ethics: representation choices affect computation—coordinate honesty (`CSE-260` lite).
7. Exercise infrastructure: Gauss elimination warm-up—patterns before matrices (`MTH-201`).
8. Study habits: geometric picture + algebraic verification dual encoding (`MTH-201`).

---

### Lecture 2 — Linear systems

**Builds on:** solving equations; Lecture 1 vectors.

**Teachable lines (8):**
1. Encode linear systems **\(Ax=b\)**—matrix abbreviation discipline (`MTH-201`).
2. Execute **Gaussian elimination / row reduction** systematically—pivoting commentary (`MTH-201`).
3. Interpret solutions: unique, infinite, inconsistent—rank introduction (`MTH-201`).
4. Introduce **matrix-vector multiplication** as linear combination columns viewpoint (`MTH-201`).
5. Discuss computational stability—partial pivoting narrative (`MTH-201`).
6. Applications: circuits networks balance—motivation sketch (`PHY-112`).
7. Ethics: misuse linear models outside linear regimes—explicit assumptions (`CSE-260` lite).
8. Drill hierarchy: classify system type before solving—classification skill (`MTH-201`).

---

### Lecture 3 — Matrices as functions

**Builds on:** matrix-vector multiply; functions language `CSE-010`.

**Teachable lines (8):**
1. Define **linear transformations** \(T(x)=Ax\) properties—additive & homogeneous checks (`MTH-201`).
2. Explain **composition** corresponds matrix multiply—order matters vigilance (`MTH-201`).
3. Teach **inverse matrix** \(A^{-1}\) concept—existence \(\Leftrightarrow\) bijectivity (`MTH-201`).
4. Discuss **invertibility tests** row reduction viewpoint—computational pathway (`MTH-201`).
5. Geometric maps: rotations, reflections, stretches—determinant preview hooks (`MTH-201`).
6. Bridge **`CSE-110`**: adjacency matrices graph insights optional (`CSE-110`).
7. Ethics: linear assumptions in fairness contexts dangerous—critical perspective (`CSE-260`).
8. Exercise: derive matrix for specified transformation—communication of reasoning (`COM-120`).

---

### Lecture 4 — Vector spaces

**Builds on:** linear transformations; abstraction tolerance.

**Teachable lines (8):**
1. Define **vector space axioms**—motivate via \(\mathbb{R}^n\) exemplar (`MTH-201`).
2. Explain **subspaces**: closure under addition/scaling—examples polynomials piece (`MTH-201`).
3. Concepts **span, linear independence**—minimal generating sets intuition (`MTH-201`).
4. Define **basis & dimension**—coordinate uniqueness theorem (`MTH-201`).
5. Coordinate maps relative to bases—matrix representations change preview (`MTH-201`).
6. Discuss abstraction payoff: unify geometry, polynomials, functions—later signals (`CSE-180`).
7. Ethics: choice of basis representation bias—coordinate dependence awareness (`MTH-103` echo).
8. Assess readiness: independence tests short drill—foundation for eigen topics (`MTH-201`).

---

### Lecture 5 — Orthogonality

**Builds on:** dot products; Gram-Schmidt narrative.

**Teachable lines (8):**
1. Define **orthogonal complements** \(W^\perp\)—dimensions add in \(\mathbb{R}^n\) (`MTH-201`).
2. Teach **orthogonal projections** onto subspaces—normal equations geometric (`MTH-201`).
3. Execute **Gram–Schmidt**—orthogonal basis production (`MTH-201`).
4. Introduce **QR factorization** concept—numerical stability pointer (`MTH-201`).
5. Discuss **orthonormal bases** amenity—coordinates cheap (`MTH-201`).
6. Applications: least squares preview hook—orthogonal residuals (`MTH-201`).
7. Ethics: projecting data onto subspaces can erase variation—bias awareness (`CSE-260`).
8. Exercise: orthonormalize small set—arithmetic meticulousness (`MTH-201`).

---

### Lecture 6 — Least squares

**Builds on:** orthogonal projections L5; inconsistent systems reality.

**Teachable lines (8):**
1. Pose **overdetermined** \(Ax=b\) inconsistent—least squares minimizes the 2-norm **‖Ax − b‖** (Euclidean residual length) (`MTH-201`).
2. Derive **normal equations** \(A^TAx=A^Tb\)—geometry via projection (`MTH-201`).
3. Discuss conditions **\(A^TA\) invertible**—full column rank relevance (`MTH-201`).
4. Interpret residuals **\(r=b-Ax\)** orthogonal to column space—fitting narrative (`MTH-210`).
5. Applications: regression lines—interpret slope cautiously (`MTH-210`).
6. Numerical note: normal equations square condition number—QR/SVD better practice pointer (`MTH-201`).
7. Ethics: regression ≠ causation—communicate limits (`MTH-210`, `CSE-260`).
8. Mini project: fit toy dataset—document assumptions (`COM-120`).

---

### Lecture 7 — Determinants (light)

**Builds on:** square matrices; invertibility themes.

**Teachable lines (8):**
1. Define **determinant** properties axiomatically—geometric volume scaling \(\mathbb{R}^n\) (`MTH-201`).
2. Compute **3×3** efficiently—expansion cautiously vs row reduction (`MTH-201`).
3. Explain **det(AB)=det(A)det(B)**—composition multiplicative (`MTH-201`).
4. Connect **invertibility** \(\det\neq0\)—equivalence narrative (`MTH-201`).
5. Cramer’s rule mention optional—primarily conceptual (`MTH-201`).
6. Discuss determinants **numerical instability**—avoid for large n computing (`MTH-201`).
7. Ethics: determinant shortcuts mislead near singular—conditioning matters (`MTH-201`).
8. Transition eigenvalues—determinant zero singular preview (`MTH-201`).

---

### Lecture 8 — Eigenvalues/eigenvectors

**Builds on:** linear transformations; determinants.

**Teachable lines (8):**
1. Define **eigenpairs** \(Av=\lambda v\)—invariant directions (`MTH-201`).
2. Solve **characteristic polynomial** \(\det(A-\lambda I)=0\)—algebraic multiplicity (`MTH-201`).
3. Discuss **diagonalization** \(A=PDP^{-1}\)—when sufficient eigenbasis (`MTH-201`).
4. Interpret powers \(A^k\) via diagonalization—recurrence systems (`CSE-110`).
5. Discuss defective matrices—generalized eigenvectors pointer advanced (`MTH-201`).
6. Applications: dynamical systems stability—spectral radius intuition (`MTH-210`, `PHY-112`).
7. Ethics: spectral thinking in fairness metrics—design carefully (`CSE-260`).
8. Exercise: diagonalize **2×2** toy—story interpretation (`MTH-201`).

---

### Lecture 9 — SVD (conceptual)

**Builds on:** eigen machinery; orthogonal matrices.

**Teachable lines (8):**
1. State **SVD** \(A=U\Sigma V^T\) existence—all matrices (`MTH-201`).
2. Interpret singular values **axis stretches**—geometry (`MTH-201`).
3. Connect **PCA intuition**—dominant variance directions (`MTH-210`, `CSE-180`).
4. Discuss **low-rank approximation** truncation—compression narrative (`CSE-180`).
5. Numerical stability praise—prefer SVD for least squares ill-conditioned (`MTH-201`).
6. Ethics: PCA obscures sensitive attributes imperfectly—fair ML caution (`CSE-260`).
7. Computing pointer: libraries handle—know interpretation not manual 500×500 (`MTH-201`).
8. Case sketch: image matrix rank concept—applications motivational (`CSE-180`).

---

### Lecture 10 — Bridges to computing

**Builds on:** entire course themes.

**Teachable lines (8):**
1. Teach **condition number** \(\kappa(A)\)—error amplification solving systems (`MTH-201`).
2. Explain **floating-point** caveats—linear algebra idealizations depart (`MTH-201`).
3. Relate graphs **adjacency spectra** optional—community detection glimpse (`CSE-110`).
4. Summarize ML weight matrices—**linear algebra everywhere** mantra (`CSE-180`).
5. Ethics: black-box linear algebra libraries still encode assumptions—validate outputs (`CSE-260`).
6. Pointer **`MTH-210`**: random matrix eigen distributions advanced optional (`MTH-210`).
7. Study recap: eigen/SVD conceptual priority over arithmetic marathon (`MTH-201`).
8. Close: LA is lingua franca for computing/physics/data (`CSE-180`, `PHY-112`).

---

### Connections

- Supports: `CSE-180`, and later ML/graphics/numerical computing electives.
