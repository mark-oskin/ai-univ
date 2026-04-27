## CSE-220 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — Network principles

**Builds on:** `CSE-070` byte streams; `CSE-210` I/O preview helpful.

**Teachable lines (8):**
1. Motivate **packet switching** vs circuit switching histories intuitive modern Internet.
2. Present **latency vs bandwidth** distinct bottlenecks—users confuse constantly.
3. Explain **queueing delay** intuition when utilization approaches capacity—preview L7.
4. State **end-to-end argument**: intelligence edges vs network minimalism design philosophy.
5. Introduce **layering** preview formalized L2—why separation helps reasoning engineeringly.
6. Discuss **MTU** concept segments large messages frames—fragmentation preview.
7. Exercise: ping/trace mental model correlating RTT geographical distance partially.
8. Ethics: **network neutrality** policy discussion optional societal framing (`CSE-260`).

---

### Lecture 2 — Layering and encapsulation

**Builds on:** L1 (layer motivation).

**Teachable lines (8):**
1. Compare **OSI vs TCP/IP** pragmatic teaching focus Internet suite layers subset.
2. Demonstrate **encapsulation** headers nested onion walking Ethernet/IP/TCP example bytes.
3. Teach **demultiplexing** via port/proto fields delivering correct socket buffers.
4. Explain **checksum/CRC roles** per-layer detection responsibilities boundaries.
5. Discuss **middleboxes** violating pure layering—real world complexity honesty.
6. Exercise: sketch header fields sizes approximate qualitative understanding not memorization trivia.
7. Preview **TLS** record sits where—security stack `CSE-240`.
8. Debugging **packet captures** Wireshark introduction ethics consent capturing networks.

---

### Lecture 3 — Link layer (overview)

**Builds on:** L2 (frames).

**Teachable lines (8):**
1. Present **Ethernet** framing MAC addresses CSMA/CD historical vs switched full-duplex modern.
2. Explain **switching** MAC learning tables flooding unknown destinations broadcast cautions.
3. Contrast **Wi-Fi** collision avoidance differences wireless hidden terminal problems storytelling.
4. Introduce **ARP** bridging layer3↔layer2 addresses—cache poisoning security teaser `CSE-240`.
5. Discuss **VLANs** segmentation logically single physical infrastructure enterprise concept.
6. Exercise: trace ARP exchange packet capture narrate fields highlighted.
7. Bridge **NIC offloads** checksum segmentation hardware performance influence `CSE-320`.
8. Limit depth: **physical PHY encoding** electrical engineering specialization pointer.

---

### Lecture 4 — IP and addressing

**Builds on:** L3 (ARP dependency).

**Teachable lines (9):**
1. Explain **IPv4 packet** header fields TTL fragmentation high-level purposes.
2. Teach **CIDR** aggregation notation converting slash prefixes mentally drills.
3. Present **longest prefix routing** forwarding table intuition basic algorithms references only.
4. Discuss **NAT** rewriting port space implications peer-to-peer breakage honestly.
5. Introduce **IPv6** enormous address space adoption realities transitional dual-stack operational challenges.
6. Exercise: subnet split planning allocate subnets laboratory exercise IP math.
7. Discuss **DHCP** lifecycle obtaining addresses leases renewals failures debugging tips.
8. Security: **IP spoofing** attacks routing filters mitigation awareness `CSE-240`.
9. Bridge **overlay networks** VPN tunnels conceptual `CSE-230`.

---

### Lecture 5 — Routing (conceptual)

**Builds on:** L4 (prefixes).

**Teachable lines (8):**
1. Differentiate **interior vs exterior** routing protocols BGP Internet scale storytelling.
2. Explain **distance-vector** Bellman-Ford counting-to-infinity failure anecdote optional.
3. Explain **link-state** Dijkstra conceptual CPU/memory trade-offs routers internal.
4. Discuss **policy routing** economics politics BGP_path attributes optional enrichment.
5. Present **convergence time** sensitivity failures replaying topology instability operational pain.
6. Exercise: compute shortest paths tiny graph manually relate link-state conceptual.
7. Preview **SDN** separating control plane centralized academic/industrial pointer `CSE-340`.
8. Ethics: **routing attacks** hijacking BGP incidents news articles optional discussion.

---

### Lecture 6 — Transport: UDP vs TCP

**Builds on:** L4 (endpoints IP addresses).

**Teachable lines (9):**
1. Present **UDP** datagrams connectionless checksum optional IPv4 historical nuance mention.
2. Teach **TCP** reliable byte-stream abstraction masking packetization reordering duplication recovery.
3. Explain **three-way handshake** SYN/SYN-ACK establishing state machines both endpoints.
4. Discuss **sequence/ack numbers** conceptual retransmission triggers timeout estimation high-level.
5. Differentiate **flow control** vs **congestion control** upcoming lecture separation clarity.
6. Exercise: identify TCP flags segments Wireshark snippet narrate connection teardown FIN/ACK.
7. Bridge **socket API** bind/listen/accept/connect mapping OS resources `CSE-210`.
8. Security: **SYN flood** DoS mitigation SYN cookies pointer `CSE-240`.
9. Performance: **segmentation offload** NIC interactions `CSE-320`.

---

### Lecture 7 — Congestion control (conceptual)

**Builds on:** L6 (TCP reliability basics).

**Teachable lines (8):**
1. Motivate **congestion collapse** historical ARPAnet narrative intuitive necessity controls.
2. Explain **AIMD** additive increase multiplicative decrease congestion window intuition plots.
3. Discuss **fairness** convergence multiple flows sharing bottleneck idealization assumptions critique.
4. Present **modern variants** BBR Cubic naming awareness not examination memorization trivia deep math.
5. Introduce **explicit congestion notification ECN** signaling routers endpoints optional advanced.
6. Exercise: qualitative plot cwnd Sawtooth pattern drop event storytelling.
7. Tie **bufferbloat** latency inflation excessive queues discussion activism optional `CSE-260`.
8. Preview **datacenter TCP** optimizations low latency environments `CSE-330`.

---

### Lecture 8 — DNS and naming

**Builds on:** L4–6 (application atop transport).

**Teachable lines (8):**
1. Explain **DNS hierarchy** root TLD authoritative recursive resolvers roles separation trust.
2. Describe **resolution iterative vs recursive** diagram queries flows Wireshark educational.
3. Teach **TTL caching** balancing load vs agility misconfiguration anecdotes debugging stale records production pain.
4. Discuss **DNSSEC** chain trust signatures high-level pointer security `CSE-240`.
5. Present **reverse DNS** PTR records debugging significance deliverability email servers optional context.
6. Exercise: `dig` traces dissect answers authority sections interpret flags errors NXDOMAIN vs SERVFAIL distinguishing troubleshooting workflow engineers actually follow.
7. Ethics: **DNS censorship / surveillance** geopolitical awareness optional `CSE-260`.
8. Bridge **service discovery** microservices `CSE-230`.

---

### Lecture 9 — Application protocols

**Builds on:** L6–8 (TCP + naming).

**Teachable lines (8):**
1. Walk **HTTP** request line, headers, body framing; distinguish **HTTPS** records in TLS outer wrapper (`CSE-240`).
2. Teach **methods** semantics (safe/idempotent) guiding caching/proxy correctness.
3. Explain **cookies/sessions** statefulness atop stateless HTTP—tradeoffs briefly.
4. Compare **REST** resource modeling vs **RPC** procedure calls modern gRPC bridging `CSE-230`.
5. Discuss **HTTP/2 multiplexing** vs head-of-line blocking solved partially—optional HTTP/3 QUIC pointer.
6. Exercise: inspect minimal GET/POST captures; narrate ordering and headers seen.
7. Debugging: **curl** reproduction discipline for bug reports (`COM-120`).
8. Ethics: **logging request bodies** privacy considerations (`CSE-260`).

---

### Lecture 10 — Measurement + security preview

**Builds on:** entire course.

**Teachable lines (8):**
1. Explain **timeouts, retries, exponential backoff** client libraries patterns reliability vs storms.
2. Sketch **TLS** handshake goals authentication encryption integrity—defer crypto depth `CSE-240`.
3. Present **certificates trust chains** validation failures common misconfigurations debugging workflow engineers follow.
4. Introduce **observability trio** logs metrics traces correlation IDs pointer `CSE-230` `COM-120`.
5. Discuss **throughput testing** pitfalls parallelization saturating incorrectly mismeasurements honesty `CSE-070` echoes.
6. Exercise: formulate **acceptance SLI** latency success criteria qualitative early `CSE-260`.
7. Security recap: **TLS stripping downgrade** HTTPS everywhere advocacy responsibly.
8. Close with pathways: **`CSE-230`**, **`CSE-240`**, and observability-heavy electives—pick depth by career vector.

---

### Connections
- Next: `CSE-230`, supports `CSE-240`.