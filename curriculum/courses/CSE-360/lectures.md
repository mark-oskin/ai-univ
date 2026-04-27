## CSE-360 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Why hardware security exists

**Builds on:** `CSE-090` machine model; `CSE-240` threat framing; `CSE-320` microarchitecture awareness.

**Teachable lines (8):**
1. Argue **software-only trust** insufficient when adversary physically or logically nears hardware (`CSE-240`).
2. Map **trust anchors**: CPU ROM, TPM, HSM—chain of custody narrative (`CSE-320`).
3. Classify adversaries: **lab attacker**, **network remote**, **insider supply chain**—calibrate models (`CSE-240`).
4. Explain **root of trust** concept—everything attests upward eventually (`CSE-230` integrity echo).
5. Ethics: **dual-use knowledge**—defensive posture explicit (`CSE-260`).
6. Preview course arc: side channels → boot trust → TEEs → embedded (`L2–10`).
7. Legal awareness light: export controls exist—professional responsibility (`CSE-260`).
8. Mindset: measure **leakage**, not magic exploits—engineering discipline (`CSE-090`).

---

### Lecture 2 — Side channels (overview)

**Builds on:** L1 adversary model; measurement thinking `CSE-090`.

**Teachable lines (8):**
1. Define **side channel**: unintended observables correlated with secrets (`CSE-320`).
2. Catalog classic channels: **timing**, **power**, **EM**, **acoustic**—physical reality (`CSE-090`).
3. Explain **signal vs noise**: repeated measurements + statistics—basic methodology honesty (`MTH-210`).
4. Discuss **constant-time** programming intent vs **compiler/µarch** interference (`CSE-255`).
5. Lab safety: **no weaponization labs**—measurement understanding goal (`CSE-260`).
6. Ethics: publishing **POCs** responsibly—coordinate disclosure norms (`CSE-240`).
7. Bridge **physical security** controls: tamper seals, Faraday cages—operational layer (`CSE-260`).
8. Pointer: deep crypto engineering courses—this overview systems literacy (`CSE-240`).

---

### Lecture 3 — Microarchitectural leakage

**Builds on:** `CSE-320` caches/speculation; L2 measurement.

**Teachable lines (8):**
1. Explain **cache timing**: hits faster than misses—observable secret-dependent branches (`CSE-320`).
2. Teach **prime+probe** intuition—learn vocabulary not full attack lab (`CSE-320`).
3. Discuss **speculative execution** leaking via microarchitectural buffers—Spectre narrative (`CSE-320`).
4. Cover **mitigations** costs: barriers, retpoline, reduced speculation—performance trade honesty (`CSE-320`).
5. Hyperthreading **shared resources** complications—security vs perf tensions (`CSE-320`).
6. Ethics: **PoC hype** vs operational risk—calibrate communications (`CSE-260`).
7. Verification: **microarchitectural testing** difficult—assume leakage absent foolishly (`CSE-240`).
8. Bridge **constant-time crypto libraries** expectations—contract with toolchain (`CSE-070`/`255`).

---

### Lecture 4 — Fault attacks (conceptual)

**Builds on:** L1 trust; reliability vs security distinction.

**Teachable lines (8):**
1. Explain **fault injection**: voltage/clock glitching induces misbehavior—skip exploit recipes (`CSE-200`).
2. Teach **Rowhammer** intuition: DRAM disturbance errors—systems implications (`CSE-330`).
3. Discuss **error handling** as security surface—fault → skip checks horror stories (`CSE-240`).
4. Mitigations: **ECC**, **memory isolation**, **secure coding**—layered (`CSE-330`).
5. Ethics: **public glitch tutorials** harm—focus defenses (`CSE-260`).
6. Supply chain: **tamper resistance** costs—threat proportional design (`CSE-260`).
7. Testing: **fault tolerance** vs **attack tolerance** differ—clarify goals (`CSE-230`).
8. Embedded preview **L8**—physical access assumptions sharpen (`CSE-200`).

---

### Lecture 5 — Secure boot and firmware trust chains

**Builds on:** L1 roots of trust; `CSE-230` integrity concepts.

**Teachable lines (8):**
1. Walk **boot chain**: ROM → bootloader → kernel → policy—each verifies next (`CSE-210`).
2. Teach **signature verification** role—keys baked vs updatable trade-offs (`CSE-240`).
3. Explain **rollback protection**: anti-downgrade to vulnerable firmware—version monotonicity (`CSE-240`).
4. Discuss **measured boot vs verified boot** distinction—attestation hooks (`L6`).
5. Supply chain: **vendor signing keys** compromise blast radius—HSM usage (`CSE-230`).
6. Ethics: **right to repair** vs lockdown—values tension honesty (`CSE-260`).
7. Operations: **firmware update** channels secure—avoid HTTP trivial (`CSE-240`).
8. Debugging tension: **JTAG open** aids dev, harms prod—lifecycle discipline (`CSE-200`).

---

### Lecture 6 — Trusted execution concepts

**Builds on:** L5 boot trust; isolation vocabulary `CSE-210`.

**Teachable lines (8):**
1. Define **TEE / enclave** goals: isolate code+data from OS/hypervisor—trust assumptions explicit (`CSE-210`).
2. Explain **remote attestation** flow: quote → verify—identity of software state (`CSE-230`).
3. Discuss **secure provisioning** of secrets into enclaves—bootstrap challenges (`CSE-240`).
4. Limitations: **side channels** still exist—TEEs not magic (`L2–3`).
5. Compare **SGX-like** vs **TrustZone-like** models—different threat boundaries (`CSE-210`).
6. Ethics: **DRM vs whistleblowing** debates—technology not neutral socially (`CSE-260`).
7. Performance costs: **context switches**, **memory pins**—measure (`CSE-090`).
8. Pointer: formal verification niche—optional advanced reading (`CSE-030`).

---

### Lecture 7 — Hardware roots of trust

**Builds on:** L5–6; key lifecycle `CSE-240`.

**Teachable lines (8):**
1. Compare **TPM** roles: measured boot storage, sealed keys—API philosophy (`CSE-240`).
2. Teach **HSM** usage: cloud KMS hardware backing—latency/cost (`CSE-340`).
3. Explain **secure element** in mobile—user vs chipmaker trust split (`CSE-240`).
4. Cover **key hierarchy**: master → derived keys—rotation stories (`CSE-240`).
5. Discuss **physical tamper response**: zeroization—when acceptable (`CSE-260`).
6. Supply chain: **counterfeit parts** risk—integrity checks (`CSE-230`).
7. Ethics: **lawful access** debates—engineers clarify capabilities vs policy (`CSE-260`).
8. Failure stories: weak **RNG** seeds—lesson eternal (`CSE-240`).

---

### Lecture 8 — Embedded/IoT security

**Builds on:** `CSE-200` embedded; physical access L4.

**Teachable lines (8):**
1. Model **physical access** adversary—UART/JTAG default exposure (`CSE-200`).
2. Teach **secure boot** on MCUs—small trust stores resource constraints (`CSE-200`).
3. Discuss **OTA updates** signing + rollback—transport TLS insufficient alone (`CSE-240`).
4. Device **identity** provisioning at factory—key injection logistics (`CSE-230`).
5. Network reality: **IoT botnets**—default passwords epidemic (`CSE-240`).
6. Ethics: **safety-critical** embedded—security ties to physical harm (`CSE-260`).
7. Minimalism: reduce attack surface—disable debug in production builds (`CSE-200`).
8. Pointer automotive/medical regs—domain courses (`CSE-310` adjacent).

---

### Lecture 9 — Mitigations and trade-offs

**Builds on:** L2–8 defense catalog.

**Teachable lines (8):**
1. Layer mitigations: **crypto**, **isolation**, **monitoring**, **physical controls**—defense in depth (`CSE-240`).
2. Teach **constant-time** patterns + **masking** naming—depth optional electives (`CSE-070`).
3. Discuss **partitioning**: separate sensitive ops to minimal cores (`CSE-320`).
4. Performance trade honesty: mitigations slow systems—measure impact (`CSE-090`).
5. Usability: **secure defaults** still usable—otherwise bypassed (`CSE-260`).
6. Verification: **pen testing** plus **crypto review**—different skills (`CSE-240`).
7. Ethics: **security theater** wastes budgets—evidence-based prioritization (`CSE-260`).
8. Integrate **risk management**: fix highest risk first—Amdahl-like prioritization metaphor (`CSE-320`).

---

### Lecture 10 — Case studies and responsible disclosure

**Builds on:** entire course; `CSE-260` professional practice.

**Teachable lines (8):**
1. Read **public advisories** structurally: impact, affected versions, mitigations—literacy practice (`COM-120`).
2. Analyze **Spectre/Meltdown** timeline—coordination complexity (`CSE-320`).
3. Study **supply chain** incidents—trust but verify pipelines (`CSE-230`).
4. Discuss **responsible disclosure** workflow—vendor timelines ethics (`CSE-260`).
5. Team simulation: **incident comms** draft—clear non-technical summary (`COM-120`).
6. Personal ethics: **bug bounties** vs employer policies—know rules (`CSE-260`).
7. Future awareness: **post-quantum crypto migration** planning pointer (`CSE-240`).
8. Close: hardware security is **continuous**—monitor advisories forever (`CSE-230`).

---

### Connections

- Builds on `CSE-090` and `CSE-240`; pairs strongly with `CSE-320` and `CSE-200`.
