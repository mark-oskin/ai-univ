## CSE-310 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Robotics as systems engineering

**Builds on:** `CSE-200` embedded context; `CSE-180` signals basics helpful; `CSE-301` control vocabulary.

**Teachable lines (8):**
1. Decompose robot stack: **sensing → perception → planning → control → actuation**—iterate rates differ.
2. Identify **environment uncertainty**: slip, lighting, humans—models incomplete always honesty.
3. Define metrics: **accuracy**, **repeatability**, **latency**, **power**—choose per mission (`CSE-090`).
4. Discuss **safety envelope**: workspace limits, speed caps—non-negotiable guardrails (`CSE-260`).
5. Sketch **compute architecture**: MCU vs companion computer—partition by deadlines (`CSE-210`).
6. Ethics: **anthropomorphism trap**—capabilities oversold harm trust (`CSE-260`).
7. Preview integration pain: **sim ↔ reality gap**—theme all term (`L8–10`).
8. Assign reading: incident reports culture—learning from near misses professionally (`CSE-260`).

---

### Lecture 2 — Coordinate frames and kinematics (conceptual)

**Builds on:** `MTH-103` vectors; `CSE-180` spatial signals optional.

**Teachable lines (8):**
1. Define **frames** explicitly—never assume “the obvious frame,” common bug class.
2. Teach **rotation matrices / quaternions** naming—avoid deep derivations unless course extends.
3. Compose **transform chains**: base→link→tool—multiply order discipline (`MTH-103`).
4. Forward kinematics: joint angles → **end-effector pose**—repeatable pipeline (`MTH-103`).
5. Inverse kinematics overview: multiple solutions, singularities—numerical vs analytic awareness.
6. Jacobian intuition: joint velocities → twist—ties velocity control (`CSE-301`).
7. Calibration reality: **frame drift**—why periodic recalibration/procedures matter operationally.
8. Exercise: propagate a simple 2-link planar transform—paper trace beats vibes.

---

### Lecture 3 — Sensing pipelines

**Builds on:** L1 stack; `CSE-180` sampling.

**Teachable lines (8):**
1. Model sensor chain: **physics → analog front-end → digitize → filter → estimate** (`CSE-180`).
2. Teach **sampling rate** selection vs anti-alias filtering—Nyquist reminder (`CSE-180`).
3. Explain **noise models** qualitatively: thermal, quantization, timing jitter—cannot wish away.
4. Introduce **calibration**: intrinsics/extrinsics for cameras—offline procedures named (`CSE-200`).
5. Discuss **time synchronization** across sensors—why naive timestamps fail (`CSE-210`).
6. Filtering choices: **IIR vs FIR** trade-offs—latency vs attenuation (`CSE-180`).
7. Ethics: sensors can **surveillance-harm**—scope minimization (`CSE-260`).
8. Deliverable pattern: **sensor datasheet brief** per subsystem—engineering literacy habit.

---

### Lecture 4 — State estimation (intro)

**Builds on:** L3 sensing; probability intuition (`MTH-210` optional).

**Teachable lines (8):**
1. Pose estimation as **fusion** problem—multiple imperfect sensors combine (`MTH-210`).
2. **Complementary filter** intuition: low-pass/high-pass split trust—cheap baseline (`CSE-180`).
3. **Kalman filter** storyline: prediction + correction with gains—Gaussian assumptions honesty.
4. Discuss **covariance** significance: overconfident estimates diverge—tuning humility (`MTH-210`).
5. Sensor failures: **outlier rejection**, redundant sensing—robustness engineering.
6. Delay compensation: align measurements to common time—latency kills naive fusion (`CSE-301`).
7. Ethics: **opaque estimates** misleading operators—confidence visualization (`COM-120`).
8. Scope boundary: full SLAM deferred—motivate advanced electives pointer.

---

### Lecture 5 — Control integration

**Builds on:** `CSE-301` PID/state feedback intuition; L2 kinematics.

**Teachable lines (8):**
1. Close loops at **correct rate**: inner torque/current faster than outer pose loops (`CSE-301`).
2. Map **control modes**: position, velocity, torque cascades—anti-windup per stage (`CSE-301`).
3. Address **delay & packet loss** on networks: brittle gains—conservative tuning honesty (`CSE-220`).
4. Integrate **feedforward**: known dynamics compensation—PID handles residuals (`CSE-301`).
5. Discuss **contact dynamics**: impacts destabilize naive controllers—impedance idea named lightly.
6. Safety: **torque limits**, **workspace clamps** independent of fancy algorithms (`CSE-260`).
7. Measurement: **step responses** logged per axis—documentation discipline (`CSE-090`).
8. Failure injection tabletop: dropped packets—decide fail-safe freeze vs hold last (`CSE-270B` echo).

---

### Lecture 6 — Planning basics (overview)

**Builds on:** `CSE-110` search/graph intuition; L2 spatial reasoning.

**Teachable lines (8):**
1. Separate **global path** vs **local obstacle avoidance**—different horizons and representations.
2. Teach **configuration space** intuition: obstacles inflate—plan in C-space mentally (`CSE-110`).
3. Outline graph search: **Dijkstra/A\*** reminders—heuristic admissibility refresh optional (`CSE-110`).
4. Introduce **trajectory optimization** concept: smoothness costs—comfort/safety (`CSE-301`).
5. Discuss **dynamic obstacles**: reactive replanning limits—latency budgets realism (`CSE-210`).
6. Ethics: planning around **humans** requires conservative margins—social navigation norms (`CSE-260`).
7. Simulation necessity: **randomized worlds** expose failures—deterministic demos insufficient (`MTH-210`).
8. Pointer: motion planning depth is electives—capstone chooses lightweight planner honesty.

---

### Lecture 7 — Perception for robotics (overview)

**Builds on:** L3 sensing; ML literacy generic.

**Teachable lines (8):**
1. Position perception stack: **detection → tracking → semantic labeling**—don’t collapse steps.
2. Discuss **classical features** vs **learned detectors** trade-offs—latency vs robustness (`CSE-350` pointer).
3. Teach **dataset bias**: failure modes correlate with demographics/environments—ethical stakes (`CSE-260`).
4. Calibration coupling: perception errors dominate downstream—integration tests essential (`L4`).
5. Explain **tracking-by-detection** pipeline basics—IDs dropped under occlusion honesty.
6. Depth sensing modalities: stereo vs lidar vs ToF—failure cases in glass, reflectivity (`CSE-200`).
7. Operationalize **monitoring**: confidence thresholds + safe stop—no silent degradation (`CSE-350`).
8. Scope honesty: CV PhD ≠ this lecture—cite resources; focus system integration responsibilities.

---

### Lecture 8 — Real-time and safety

**Builds on:** `CSE-210` scheduling; `CSE-301` timing; ethical operation `CSE-260`.

**Teachable lines (8):**
1. Define **hard real-time**: missed deadline equals failure—name examples (motor brake) (`CSE-210`).
2. Introduce **watchdog timers** and **safe state** transitions—hardware last line of defense (`CSE-200`).
3. Teach **determinism**: priority inversion risks, mutex discipline—classic RT pitfalls (`CSE-210`).
4. Failsafe design: **ESTOP**, **limp mode**, **braking**—regulatory awareness light touch (`CSE-260`).
5. Simulation safety: never train only in perfect physics—inject noise adversarially (`MTH-210`).
6. Testing matrix: regression in sim + constrained real world—incremental exposure (`CSE-270B` habits).
7. Ethics: demo **safety theater** forbidden—documented limits instead (`CSE-260`).
8. Document **safety case** appendix for capstone-adjacent projects—traceability discipline (`COM-120`).

---

### Lecture 9 — Robot software architecture

**Builds on:** `CSE-230` message patterns; modular design `CSE-200`.

**Teachable lines (8):**
1. Choose **composition style**: publish/subscribe vs RPC—trade latency + coupling (`CSE-230`).
2. Sketch **component graph**: nodes + topics—explicit dataflow beats hidden globals (`CSE-230`).
3. Logging + **rosbag-like replay** concept: debug time travel—operations superpower (`CSE-230`).
4. Parameter service: tunable gains without rebuild—experimentation velocity (`CSE-301`).
5. Bridging languages: Python nodes for research vs C++ for tight loops—FFI caution (`CSE-070`).
6. Versioning messages: schema evolution discipline—backward compatibility (`CSE-230`).
7. Ethics: remote teleop **network trust** boundaries—assume compromise design (`CSE-240`).
8. Testing: inject message drops via fault suite—software fault injection culture (`CSE-270B`).

---

### Lecture 10 — Capstone-style integration review

**Builds on:** entire course strands; `CSE-260` professional practice.

**Teachable lines (8):**
1. Facilitate **cross-subsystem trace**: sensor tick → estimate → plan → command—end-to-end budget table (`CSE-090`).
2. Run **risk review**: singularities, lossy comms, bad perception—explicit mitigations (`CSE-270A` echo).
3. Robustness testing: **domain randomization** lite in sim + structured real scenarios (`MTH-210`).
4. Postmortems on integration bugs: categorize—timing vs model vs operator (`COM-120`).
5. Ethics & safety recap: stakeholder harms enumerated—non-technical audiences understand (`CSE-260`).
6. Documentation package: architecture, limits, calibration procedure—portfolio grade (`COM-120`).
7. Demonstrate honest **failure video** alongside success—engineering maturity signal (`COM-120`).
8. Transition: pointers to **`CSE-301` tuning logs**, **`CSE-230` observability**, capstone polish (`CSE-270B`).

---

### Connections

- Builds on: `CSE-200`, `CSE-180`, `CSE-301`; uses algorithmic ideas from `CSE-110`.
