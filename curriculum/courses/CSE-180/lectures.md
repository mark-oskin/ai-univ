## CSE-180 — Lecture-by-lecture topics (10 lectures)

Pedagogy conventions: [`LECTURE-DESIGN-GUIDE.md`](../../LECTURE-DESIGN-GUIDE.md).

---

### Lecture 1 — What is a signal? what is a system?

**Builds on:** `CSE-060` RC intuition; calculus fluency.

**Teachable lines (8):**
1. Classify **continuous vs discrete-time** signals—sampling bridge upcoming.
2. Describe **systems** via input-output mapping possibly with state.
3. Introduce **superposition preview** motivating linearity definition next lecture.
4. Discuss **energy vs power** signals classification—boundedness notions.
5. Present **piecewise definitions** typical in engineering (pulse windows).
6. Preview **LTI stack** roadmap—why sinusoids matter (`L5–6`).
7. Connect **sensor/actuator** pipelines embedded framing (`CSE-200`).
8. Establish notation discipline—signals as functions not loose curves.

---

### Lecture 2 — LTI systems

**Builds on:** L1 (system view); linear algebra comfort.

**Teachable lines (8):**
1. Define **linearity**: superposition + scaling properties precisely.
2. Define **time-invariance**: shift input ⇒ shift output structure.
3. Present **impulse response** h(t)/h[n] characterization preview for LTI.
4. Explain **why LTI** enables composition analysis tractably—engineering dominance reasons.
5. Exercise: test linearity failures saturation/clipping examples **non-LTI**.
6. Discuss **causality** constraint physical realizability—zeros future dependence.
7. Stability preview: **BIBO** definition statement—defer tests later.
8. Tie **difference equations** representations discrete-time recurrent forms.

---

### Lecture 3 — Convolution

**Builds on:** L2 (LTI); discrete sums comfort.

**Teachable lines (8):**
1. Present **convolution integral/sum** as superposition of shifted impulses weighted.
2. Teach **flip-and-slide** visualization discrete finite support exercises.
3. Explain **commutativity** h*x = x*h convolution symmetry—algebraic identity proof sketch.
4. Discuss **LTI output** y = x*h foundational theorem statement—proof outlines optional.
5. Exercise: convolve rectangular pulses piecewise intervals carefully.
6. Numeric **boundary handling** finite sequences—zero-padding vs circular distinctions early awareness.
7. Tie **moving average** FIR filters preview (`L8`).
8. Computational note: FFT convolution fast algorithms pointer (`CSE-110` algorithms distant).

---

### Lecture 4 — Differential/difference equation view (concept)

**Builds on:** L2–3.

**Teachable lines (8):**
1. Write **first-order differential equation** RC circuit derived physically (`CSE-060`).
2. Solve **homogeneous + particular** decomposition method sketch linear first-order.
3. Map analogous **first-order difference equation** recursion stability condition |a|<1.
4. Present **step response** interpretations settling time constants.
5. Discuss **time constant τ** scaling halving/quartering rule-of-thumb.
6. Exercise: simulate discrete recursion vs continuous exponential sampling alignment.
7. Preview **higher-order systems** via cascades—dominant pole intuition.
8. Bridge **control loops** needing stability margins (`CSE-301`).

---

### Lecture 5 — Frequency domain intuition

**Builds on:** L3–4 (sinusoidal steady-state emerging).

**Teachable lines (8):**
1. Motivate **sinusoids as eigenfunctions** of LTI systems—eigenvalue = frequency response value.
2. Define **frequency response** H(jω) magnitude/phase curves conceptually.
3. Present **gain** and **phase shift** interpretations physically.
4. Sketch **Bode magnitude** plots piecewise slopes for poles/zeros first-order approximations.
5. Introduce **bandwidth** -3dB heuristic—communication engineering meaning.
6. Discuss **group delay** preview—phase linearity distortion signal shape.
7. Tie **filters** intentionally shaping frequency content (`L8`).
8. Preview **Fourier** formalism next lecture bridging time↔frequency.

---

### Lecture 6 — Fourier series/transform (conceptual)

**Builds on:** L5 (sinusoids building blocks).

**Teachable lines (8):**
1. Present **Fourier series** periodic signals superposition discrete frequency lines.
2. Explain **spectrum** visualization magnitude vs frequency bins intuition.
3. Transition **Fourier transform** aperiodic extension—continuum frequencies.
4. Discuss **convolution theorem** multiplication ↔ convolution dual domains statement only.
5. Mention **FFT** algorithm practicality—computational pillar (`CSE-110` flavor).
6. Exercise: sketch rough spectrum rectangular pulse sinc shape qualitative.
7. Ethics: **spectral leakage** misinterpretation if windows ignored—measurement honesty.
8. Bridge **communication modulation** intuitive (`CSE-220` RF distant).

---

### Lecture 7 — Sampling theorem (conceptual)

**Builds on:** L6 (frequency content); `CSE-060` sampling bridge.

**Teachable lines (8):**
1. State **Nyquist criterion** precisely relating bandwidth vs sampling rate.
2. Explain **aliasing** folding diagram—high frequencies impersonate low after sampling.
3. Present **ideal reconstruction** sinc interpolation conceptual unattainability practically.
4. Discuss **anti-alias filtering** analog front-end necessity before ADC (`CSE-060` L8).
5. Introduce **oversampling** trading rate for noise shaping advanced audio context.
6. Exercise: compute minimum sample rate given bandlimited assumption explicit.
7. Warn **bandlimit assumption** violations in real sensors—guard filters design.
8. Tie **DSP chain** embedded products (`CSE-200`).

---

### Lecture 8 — Filtering

**Builds on:** L5–7 (frequency shaping + sampling).

**Teachable lines (8):**
1. Compare **FIR vs IIR**: stability, phase linearity trade-offs overview.
2. Present **windowed sinc FIR design** intuition—ripple vs transition width trade.
3. Sketch **biquad IIR sections** cascaded common practice audio.
4. Discuss **numerical sensitivity** IIR coefficient quantization pitfalls.
5. Exercise: plot rough frequency response given pole/zero placements qualitatively.
6. Tie **anti-alias/reconstruction** filters practical orders selection.
7. Preview **adaptive filters** equalization communication advanced pointer.
8. Embedded latency: **filter group delay** affects control loops (`CSE-301`).

---

### Lecture 9 — Noise and estimation (intro)

**Builds on:** L8 (filters remove noise partly); `MTH-210` stats synergy.

**Teachable lines (8):**
1. Define **SNR** quantitatively power or amplitude variants—state which used.
2. Present **additive white Gaussian noise** modeling limitations honestly.
3. Teach **matched filter** intuition maximizing SNR detection simple setting.
4. Discuss **moving average vs median** smoothing trade delay vs noise.
5. Introduce **Kalman filter** concept state estimation without full derivation—Bayesian recursion story.
6. Exercise: propagate noise through linear system gain scaling.
7. Ethics: **overclaiming denoising** medical imaging etc.—`CSE-260`.
8. Bridge **sensor fusion** robotics (`CSE-310`).

---

### Lecture 10 — Signals in embedded systems

**Builds on:** entire course; `CSE-200` destination.

**Teachable lines (8):**
1. Walk **accelerometer pipeline**: mechanical → electrical → sampled → filtered → fused.
2. Discuss **audio path** latency budget real-time constraints.
3. Present **interrupt vs DMA** servicing data rates hardware perspective (`CSE-200`).
4. Address **fixed-point vs floating** DSP implementations cost tradeoffs.
5. Summarize **anti-alias + ADC + digital filter + decimation** chain design discipline.
6. Debugging signals: **oscilloscope vs logic analyzer** vs SW traces picking tools.
7. Reliability: **aliasing misreads** causing control instability deadly—case narrative.
8. Transition projects emphasizing **measurement-grounded design**.

---

### Connections
- Supports: `CSE-200` labs (sampling/filtering), and later robotics/control/ML-systems electives.
