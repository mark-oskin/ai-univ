## CSE-040 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — ADTs, invariants, and interfaces

**Builds on:** `CSE-020` (classes, encapsulation); `CSE-030` logic helpful.

**Teachable lines (8):**
1. Separate **abstract data type** (behavior contract) from **concrete representation**.
2. Write **representation invariant** predicates tying internal fields’ legality.
3. Explain **abstract/interface** boundaries enabling swap implementations.
4. Introduce **big-O** as asymptotic dominance language for operations.
5. Present **cost model**: assign unit costs to primitive ops—predict scaling.
6. Discuss **referential transparency** vs mutation within ADT methods—trade-offs.
7. Exercise: specify **Stack** ADT operations + pre/post conditions informally.
8. Preview **testing against ADT spec** independent of implementation.

---

### Lecture 2 — Arrays and dynamic arrays

**Builds on:** L1 (interfaces, cost model).

**Teachable lines (8):**
1. Explain **contiguous array** indexing + cache-friendly locality story (ties `CSE-090`).
2. Analyze **dynamic array** doubling strategy—amortized O(1) append sketch.
3. Compare **over-allocation** trade-offs: memory vs resize frequency.
4. Discuss **shrink** policies—often deferred in practice.
5. Python **list** as case study CPython-level overview without internals rabbit hole.
6. Pitfalls: **iterator invalidation** concept portable to C++ mindset (light).
7. Exercise: implement dynamic array operations with invariant checks.
8. Introduce **profiling** validation vs theory (`CSE-000`).

---

### Lecture 3 — Linked lists and pointer structures

**Builds on:** L2 (sequence ADTs).

**Teachable lines (8):**
1. Present **singly linked list** node diagram + head pointer conventions.
2. Analyze **prepend O(1)** vs **index access O(n)** contrast arrays.
3. Teach **doubly linked** benefits for removals—extra pointer costs.
4. Discuss **sentinel nodes** simplifying edge cases (concept).
5. Enumerate bug classes: **cycles**, lost pointers—testing strategies.
6. Compare memory overhead vs array compactness—constant factor matters.
7. Optional **xor-linked** curiosity—never production default.
8. Bridge **functional lists** immutable style contrast (`CSE-250` distant).

---

### Lecture 4 — Stacks and queues

**Builds on:** L1–3 (ADT thinking, lists).

**Teachable lines (8):**
1. Specify **stack** LIFO operations + applications (DFS, recursion simulation).
2. Specify **queue** FIFO + applications (BFS, scheduling buffers).
3. Implement queue via **circular buffer** array—index arithmetic discipline.
4. Analyze **deque** double-ended operations—library support rationale.
5. Discuss **bounded queues** backpressure semantics (systems preview).
6. Exercise: decode iterative **tree traversal** using explicit stack.
7. Compare **linked vs array** implementations under workload assumptions.
8. Tie to **call stacks** mental model (`CSE-070`).

---

### Lecture 5 — Hash tables (maps/sets)

**Builds on:** L2 (arrays); hashing intuition.

**Teachable lines (9):**
1. Present **hash function** goals: distribute keys; deterministic.
2. Explain **collision resolution**: chaining vs open addressing concepts.
3. Analyze **load factor** vs average probe length trade-off (qualitative).
4. Discuss **resize/rehash** amortization similar dynamic arrays.
5. Present **unordered iteration** nondeterminism implications for tests.
6. Security: **algorithmic complexity attacks** on collisions (`CSE-240`).
7. Introduce **cryptographic hash** distinction—do not conflate with table hashes.
8. Exercise: implement simple chaining map with metrics.
9. Preview **persistent maps** elsewhere (functional DS advanced).

---

### Lecture 6 — Trees I

**Builds on:** L4–5 (recursive structures, ordering).

**Teachable lines (8):**
1. Define **tree** vocabulary: root, depth, height, parent/child.
2. Specify **BST property** and **inorder** traversal ordering outcome.
3. Analyze **search/insert** path length vs height.
4. Present **traversals**: preorder/inorder/postorder + use cases.
5. Discuss degenerate BST linked-list behavior ⇒ need balancing overview.
6. Name **AVL/red-black** as restoration mechanisms—defer rotations proof.
7. Exercise: validate BST invariant helper recursively.
8. Bridge **filesystem trees** (`CSE-210`).

---

### Lecture 7 — Heaps and priority queues

**Builds on:** L6 (trees); arrays from L2.

**Teachable lines (8):**
1. Define **heap property** (max/min) vs BST—different structural invariant.
2. Explain **binary heap** array indexing arithmetic (parent/child formulas).
3. Analyze **insert** bubble-up vs **extract-max** sift-down complexities.
4. Present **priority queue** ADT usage: scheduling, simulation (`CSE-110`).
5. Sketch **heapsort** as side effect understanding stability trade-offs.
6. Mention **decrease-key** needs Fibonacci heaps advanced—name only.
7. Exercise: implement heapify loop invariant reasoning.
8. Tie to **event queues** in simulations (`CSE-301` distant).

---

### Lecture 8 — Graph representations

**Builds on:** `CSE-030` graphs + L2 arrays.

**Teachable lines (8):**
1. Compare **adjacency list** vs **matrix** memory vs query trade-offs.
2. Explain **sparse** graphs favor lists in practice.
3. Store **edge weights** parallel structures—tuple organization.
4. Discuss **directed multigraph** modeling looseness when simplifying reality.
5. Exercise: convert representations for tiny graph—verify traversals match.
6. Introduce **metadata** on nodes/edges for domain modeling.
7. Bridge **OS resource graphs** deadlocks (`CSE-210`).
8. Preview traversal algorithms next (`L9` uses structures).

---

### Lecture 9 — Graph traversal

**Builds on:** L8 (representations); stacks/queues L4.

**Teachable lines (8):**
1. Present **BFS** layered visits + shortest path unweighted.
2. Present **DFS** recursion/stack duality + timing classifications optional.
3. Compute **connected components** undirected via repeated BFS/DFS launches.
4. Explain **topological sort** on DAG—Kahn vs DFS postorder outline.
5. Discuss **cycle detection** directed vs undirected nuances.
6. Analyze **time** O(V+E) accounting—each edge considered constant times.
7. Application: **build systems** DAG (`CSE-070` toolchain echo).
8. Bridge **distributed graph processing** only as scaling motivation (`CSE-230`).

---

### Lecture 10 — Putting it together

**Builds on:** entire course.

**Teachable lines (8):**
1. Teach **selection workflow**: identify operations + frequency + memory budget.
2. Stress **measure** real workloads—don’t argue lists vs arrays purely theoretically.
3. Present **microbenchmark harness** checklist (`CSE-000`, `CSE-090`).
4. Discuss **cache effects** altering asymptotics constants (`CSE-320`).
5. Introduce **algorithm patterns catalog** mindset (`CSE-110`).
6. Case study walkthrough: word frequency counting pipeline choices.
7. Ethics: performance claims require reproducible methodology (`COM-120`).
8. Preview advanced electives tying DS to systems.

---

### Connections
- Next: `CSE-110`
- Supports: `CSE-210/220/230` and performance reasoning in many electives.
