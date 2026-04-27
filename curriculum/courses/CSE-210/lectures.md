## CSE-210 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — What an OS is (and isn’t)

**Builds on:** *Assumes:* programming + basic computer literacy; `CSE-070` helpful for syscall mindset.

**Teachable lines (8):**
1. Define OS as **multiplexing**, **protection**, and **abstraction** over hardware.
2. Explain **kernel vs user mode** and why privileged instructions gate hardware access.
3. Present **syscalls** as the controlled boundary—numbers vs stable APIs vs libc wrappers.
4. Contrast **mechanism** (what hardware allows) vs **policy** (what OS chooses).
5. Name major subsystems: **CPU scheduling, memory, files, devices, networking stack hook**.
6. Position virtualization containers vs VMs only as motivation (depth elsewhere).
7. Assign reading: trace one libc call to syscall (conceptual).
8. Ask what failures look like: panic vs signal vs errno.

---

### Lecture 2 — Processes

**Builds on:** L1 (privilege, syscall boundary).

**Teachable lines (8):**
1. Define **process** as address space + threads + kernel metadata.
2. Explain **fork**: copy-on-write intuition and file descriptor inheritance rules (high level).
3. Explain **exec** family: replace address space image while preserving chosen FD hygiene.
4. Map **process states**: runnable, blocked, zombie—tie to scheduler wait queues.
5. Introduce **waitpid** reaping and orphan adoption preview.
6. Connect **environment** and argument vectors as part of the execution contract.
7. Relate to **shell job control** as a UX layer (optional demo).
8. Bridge security: separate address spaces implement isolation (`CSE-240`).

---

### Lecture 3 — Threads and concurrency

**Builds on:** L2 (address space); `CSE-070` threads preview.

**Teachable lines (8):**
1. Compare **kernel threads** vs **user threads** models and mapping to schedulable entities.
2. Explain shared address space ⇒ shared heap/static; **stack per thread** intuition.
3. Define **race** on unsynchronized shared mutable state.
4. Present **atomicity** requirements for check-then-act sequences.
5. Introduce **mutex** lock/unlock pairing discipline.
6. Show **deadlock** cycle conditions at a schematic level.
7. Differentiate **parallelism** vs **concurrency** goals.
8. Tie to kernel synchronization primitives implementation preview (later lectures).

---

### Lecture 4 — Synchronization primitives

**Builds on:** L3 (races, mutex intro).

**Teachable lines (8):**
1. Formalize **critical section** and **invariant** reasoning around locks.
2. Teach **condition variables**: predicate + while-loop retest pattern.
3. Compare **spinlocks** vs **blocking** mutex use-cases (kernel vs user).
4. Present **readers-writers** tradeoffs at concept level.
5. Outline **deadlock avoidance**: ordering locks, timeouts (policy).
6. Mention **priority inversion** as scheduling interaction (concept).
7. Connect to **futex**-style kernel assist behind pthread (name only).
8. Safety: never signal holding wrong lock; teach standard patterns.

---

### Lecture 5 — Scheduling

**Builds on:** L2–4 (states, locks).

**Teachable lines (8):**
1. State scheduling goals: **latency, throughput, fairness, power**—often in tension.
2. Describe **preemption** vs **cooperative** models historically.
3. Explain **priority scheduling** benefits and starvation pitfalls.
4. Sketch **CFS-like** fairness intuition vs strict priority queues.
5. Introduce **nice** levels / priority classes as policy knobs.
6. Relate **I/O-bound vs CPU-bound** behavior to scheduler choices observable in perf.
7. Present **multicore scheduling**: run queues, affinity, load balance (concept).
8. Bridge real-time only as motivation for `CSE-200` depth.

---

### Lecture 6 — Virtual memory

**Builds on:** L2 (address space); `CSE-090` VM lecture alignment.

**Teachable lines (9):**
1. Motivate **virtual vs physical** addresses for isolation and overcommit.
2. Explain **pages and frames** as fixed-size translation granules.
3. Walk **page table** lookup roles: VPN→PFN + permission bits (multi-level sketch).
4. Define **TLB** and why miss cost differs from page fault cost.
5. Describe **page fault** paths: demand zero, file-backed mapping, copy-on-write break.
6. Explain **swap** / backing store role when RAM pressure hits.
7. Introduce **mmap** as kernel-mediated mapping API tying files into VA (concept).
8. Tie performance to **page walk** + **TLB reach** vocabulary.
9. Connect **ASLR** preview to security (`CSE-240`).

---

### Lecture 7 — Memory allocation

**Builds on:** L6 (pages, mmap); `CSE-070` malloc familiarity.

**Teachable lines (8):**
1. Contrast **kernel page allocator** vs **malloc heap** layers.
2. Explain **sbrk/mmap** backing for malloc arenas (concept).
3. Describe **internal vs external fragmentation** tradeoffs.
4. Sketch **allocator strategies**: bins, freelists, bump pointer regions.
5. Summarize **malloc/free** rules and double-free UB interaction with allocator metadata.
6. Provide **GC preview** as automatic reclamation contrast (PL bridge).
7. Discuss **jemalloc/tcmalloc** as systems engineering artifacts.
8. Performance: allocator-induced **false sharing** mention.

---

### Lecture 8 — Filesystems

**Builds on:** L1 (block devices abstraction); `CSE-070` FD I/O.

**Teachable lines (8):**
1. Present filesystem as **namespace + metadata + data blocks** mapping.
2. Explain **inode** model: metadata vs directory entries referencing inodes.
3. Walk **path resolution** / walking components with permission checks.
4. Introduce **hard vs symbolic links** semantics and cycle hazards.
5. Describe **journal / copy-on-write** crash consistency approaches (concept).
6. Explain **VFS** layering letting multiple FS types coexist.
7. Tie **buffer cache** / page cache interactions to VM (`CSE-330` bridge).
8. Assign thinking: `fsck` purpose after unclean shutdown.

---

### Lecture 9 — I/O and networking boundary

**Builds on:** L1 (interrupts preview), `CSE-090` I/O lecture; `CSE-220` bridge.

**Teachable lines (8):**
1. Summarize **interrupt-driven** device servicing vs polling tradeoffs.
2. Explain **DMA** offload and cache coherence responsibilities (high level).
3. Map socket layer to **file descriptor** integration in Unix kernels.
4. Sketch **network stack** receive path: NIC → DMA → driver → softirq → socket buffer.
5. Introduce **blocking read** vs **epoll/kqueue** readiness models.
6. Tie **throughput vs latency** tuning at OS buffers.
7. Preview **zero-copy** APIs conceptually (`sendfile`).
8. Security: kernel parses packets—attack surface (`CSE-240`).

---

### Lecture 10 — Isolation and security basics

**Builds on:** L2,6,8 (address space, FS permissions).

**Teachable lines (8):**
1. Restate isolation goals: **confidentiality, integrity, availability** framing.
2. Explain **UID/GID**, **permission bits**, **capabilities** preview.
3. Introduce **sandboxing** primitives: chroot limits, namespaces preview (containers).
4. Describe **seccomp-bpf** style syscall filtering as defense in depth.
5. Connect **VM + syscall** boundaries to exploit mitigation story.
6. Provide **threat modeling** steps on a toy service.
7. Bridge **authn vs authz** at OS layers (ties `CSE-240`).
8. Close with course connections: `CSE-220/230/240`.

---

### Connections
- Next: `CSE-220`, `CSE-230`, `CSE-240`
