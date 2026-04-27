## CSE-240 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Security mindset

**Builds on:** `CSE-070` (memory and untrusted input); `CSE-210` (isolation concepts help).

**Teachable lines (8):**
1. Frame **CIA** (confidentiality, integrity, availability) plus **authenticity** where identity matters.
2. Inventory **assets**: data, credentials, machines, CI, backups—scope drives priorities.
3. Sketch **adversaries** by capability (script kiddie → insider → nation-state) without caricature.
4. Map **attack surfaces**: network, parsers, authentication, humans, dependencies.
5. Walk one **threat-modeling** loop: scenario → threats → mitigations → residual risk.
6. Argue **risk trade-offs**: defenses cost money, latency, usability—prioritize by impact × likelihood.
7. Ethics: **responsible disclosure** and proportionate incident response (`CSE-260` ties).
8. Position security as **engineering plus process**, not only purchasing tools.

---

### Lecture 2 — Memory safety bug classes

**Builds on:** L1; `CSE-070` pointers, lifetimes, UB.

**Teachable lines (8):**
1. Narrate **buffer overflows** (stack/heap) as lost bounds vs intended invariants—defensive framing.
2. Explain **use-after-free** as broken lifetime; why it often becomes exploitable under allocators.
3. Show **integer overflow → wrong size → overflow** as a chained failure mode.
4. Summarize mitigations: **ASLR**, **stack canaries**, **DEP / W+X**—what each does and does not fix.
5. Reinforce **sanitizers** in development as amplifiers, not substitutes for reasoning.
6. Introduce **control-flow integrity** as incomplete hardening—state limits honestly.
7. Ethics: distinguish **defensive education** from weaponization; course stays protective.
8. Point exploit-depth topics to advanced electives; set scope boundary.

---

### Lecture 3 — Authentication and passwords

**Builds on:** L1–2 (assets, hashing vs storage errors).

**Teachable lines (8):**
1. Separate **authentication** (prove identity) from **authorization** (what is allowed)—deeper authZ next lecture.
2. Require **slow, salted password hashes**; never store recoverable passwords; avoid “encrypting” passwords by mistake.
3. Compare **MFA** factors; name **WebAuthn** as phishing-resistant direction without full protocol lab.
4. Explain **session tokens**: HTTP-only cookies, rotation, fixation—HTTP mechanics level.
5. Discuss **rate limits and lockouts**: abuse resistance vs lockout denial-of-service tension.
6. Flag **password reset** as high-risk UX: tokens, expiry, enumeration, support social engineering.
7. Name **credential stuffing** as a societal-scale issue—users cannot “just choose better passwords” alone.
8. Bridge to **`CSE-220`**: TLS protects tokens **in transit**—layered controls, not either/or.

---

### Lecture 4 — Authorization

**Builds on:** L3 (identity established); L1 threat modeling.

**Teachable lines (8):**
1. Require an **explicit check** on every sensitive action after authentication succeeds.
2. Contrast **ACLs**, **RBAC**, and **ABAC**—fit vs org complexity and audit needs.
3. Teach **least privilege** and **separation of duties** as defaults, not slogans.
4. Walk **IDOR**-style failures: trusting client-supplied IDs without server-side policy.
5. Introduce **capability** thinking (ambient authority vs explicit rights) at overview level.
6. Connect **audit logs** to authorization events—non-repudiation and incident response hooks.
7. Warn about **policy sprawl**: when every service invents roles, review becomes impossible.
8. Exercise: given a simple API sketch, list missing checks before coding.

---

### Lecture 5 — Cryptographic primitives (engineering view)

**Builds on:** L3–4 (when crypto is needed); `CSE-030` logic for specification reading.

**Teachable lines (9):**
1. Draw the **symmetric vs public-key** split: bulk data vs key agreement / signatures at box level.
2. State what **authenticated encryption** provides; why “encrypt-only” misleads integrity.
3. Position **hash functions** for fingerprints and password hashing contexts (different constructions).
4. Name **digital signatures** for integrity + non-repudiation of artifacts and releases.
5. Hammer **don’t roll your own crypto**—use vetted libraries and follow docs literally.
6. Teach **key management** as the hard part: generation, rotation, storage, revocation storylines.
7. Brief **randomness** requirements: OS CSPRNG; why predictable seeds break everything.
8. Compare **TLS** roles to primitives—handshake intuition only (`CSE-220` complements).
9. Ethics: export controls and dual-use awareness—cite policy lightly, emphasize responsibility.

---

### Lecture 6 — Network security basics

**Builds on:** `CSE-220`; L5 primitives.

**Teachable lines (8):**
1. Restate TLS goals: confidentiality, integrity, authenticity for bytes on the wire.
2. Explain **certificate chains** and why clients must validate names and trust stores.
3. Discuss **mixed content** and downgrade risks at web boundary—developer-facing summary.
4. Outline **DNS / BGP** trust assumptions at “things break at scale” awareness.
5. Cover **firewalls and segmentation** as coarse policy enforcement—not semantic security alone.
6. Describe **VPN / tunnel** roles vs TLS for application traffic—when overlap is sane.
7. Mention **DoS** surface: amplification, resource exhaustion—availability as security property.
8. Tie monitoring: **TLS visibility** vs privacy trade-offs for operators.

---

### Lecture 7 — Web security overview

**Builds on:** L6 TLS; `CSE-070` parsing/untrusted input.

**Teachable lines (9):**
1. Frame web apps as **trust-boundary machines**: browser ↔ server ↔ third parties.
2. Teach **XSS** classes (stored/reflected/DOM) and defenses: encoding, CSP, sanitization discipline.
3. Teach **CSRF**: why cookies plus ambient authority hurt; tokens and SameSite preview.
4. Introduce **SSRF**: server-side fetchers become attackers’ intranet proxy—network policy matters.
5. Cover **injection** family at pattern level: SQL with parameterization as exemplar.
6. Discuss **open redirects** and **OAuth** misuse as confusion-of-delegate problems (high level).
7. Security headers overview: **HSTS**, **X-Frame-Options / frame-ancestors**, **Referrer-Policy**—purpose not trivia.
8. Connect **dependency risk** (supply chain) to update hygiene and provenance basics.
9. Lab mindset: reproduce in **staging**, fix root cause, add regression tests—shift-left tie to L8.

---

### Lecture 8 — Secure software development lifecycle

**Builds on:** L1–7 recurring themes.

**Teachable lines (8):**
1. Map **requirements** to abuse cases alongside user stories—same backlog discipline.
2. Put **design reviews** and **threat modeling** on the critical path for risky features.
3. Standardize **code review** checklists for auth, crypto, parsing, and error handling.
4. Automate **SAST/DAST** where ROI is clear; interpret noise vs signal honestly.
5. Require **fuzzing** or property tests for parsers and protocol-ish code (`CSE-070` ties).
6. Operationalize **patch cadence**: dependencies, containers, OS—inventory before panic.
7. Run **tabletop incidents** before breach: roles, comms, legal/compliance hooks (`CSE-260`).
8. Define **secure defaults**: deny, fail closed, minimal permissions at install time.

---

### Lecture 9 — Privacy engineering

**Builds on:** L1 assets; L4 authorization; light policy hook to `CSE-260`.

**Teachable lines (8):**
1. Define **privacy** as constraint on collection and use—not “security plus marketing.”
2. Practice **data minimization**: collect what you need now, delete when done—schemas reflect policy.
3. Explain **purpose limitation** and consent realism—UX and law intersect; engineering must implement both.
4. Implement **access controls** on PII like any crown jewel—same mechanisms, sharper auditing.
5. Teach **retention schedules** as automated deletes—avoid “forever databases” by accident.
6. Introduce **anonymization vs pseudonymization** limits—re-identification risks named honestly.
7. Discuss **logging redaction**: secrets and PII leak via logs and traces—telemetry discipline.
8. Tie **privacy reviews** next to threat models for features touching sensitive data.

---

### Lecture 10 — Security in distributed systems

**Builds on:** `CSE-230` boundaries; L5 crypto; L6–7 network and web patterns.

**Teachable lines (8):**
1. Restate **trust boundaries** between services—zero implicit LAN trust in cloud-native layouts.
2. Introduce **mTLS** or JWT-between-services trade-offs—identity for machines, not only humans.
3. Cover **secrets management**: vaults, rotation, short-lived credentials vs static env vars.
4. Discuss **blast radius**: compartments, regions, backups—failure containment as security property.
5. Align **authorization** across services (central policy vs distributed enforcement pitfalls).
6. Mention **observability** security: high-cardinality traces must not exfiltrate secrets.
7. Connect **supply chain** at deploy time: signed artifacts, immutable infra patterns overview.
8. Close loop: tie course outcomes to **`CSE-270A/B`** projects—threat models in design reviews.

---

### Connections

- Builds on: `CSE-070`, `CSE-210`, `CSE-220` (as helpful), `CSE-230` (distributed framing).
- Feeds into: advanced security topics, privacy-heavy electives, and stronger capstone engineering rigor.
