# Lecture design conventions (catalog-wide)

Every `courses/*/lectures.md` file is an **instructional blueprint**, not a syllabus slogan list. Each lecture entry should make three things explicit:

## 1. Builds on prior knowledge

For **Lecture 1**, state assumed **external prerequisites** (e.g. first programming course, calculus I).

For **Lecture N (N≥2)**, state:

- What **prior lectures in the same course** the student must have internalized (usually N−1, sometimes also N−2).
- Which **ideas need a one-sentence refresher** if students are rusty (without re-teaching the whole prior lecture).

If something new appears that was not promised earlier, either:

- Move prerequisite material into an earlier lecture, or  
- Mark it **“mini-bridge”** and spend a short, explicit subsection so the progression stays valid.

## 2. Teachable lines (5–15 per lecture)

Each lecture lists **numbered teachable lines**: the **minimum ordered concepts** actually taught in the room—short enough to skim when preparing, dense enough that nothing essential is vague.

Rules:

- **Target 5–15 lines** per lecture (inclusive). Fewer than five usually means topics are still bundled; split them. More than fifteen usually means items should merge into higher-level lines with optional sub-bullets elsewhere.
- One line ≈ one **student-facing learning step** (definition, contrast, procedure, or misconception addressed)—not an entire chapter.
- Order matters: later lines should use vocabulary established in earlier lines **of the same lecture**, and should assume **Builds on** for cross-lecture vocabulary.

These lines are **not** meant to add new scope beyond what the course already promised; they **decompose** existing topics into teachable units.

## 3. Optional detail layer

Courses may also use:

- **Segment / sub-topic labels** (e.g. `#### Segment A`, `A1`, `A2`) as a **finer checklist** for authors building slides or web segments—especially when one teachable line maps to several interactives or figures.
- A **Connections** footer listing next courses—unchanged.

Relationship:

- **Teachable lines** = mandatory spine (what must be covered in sequence).
- **Segments / sub-bullets** = optional expansion for authoring fidelity (especially in `CSE-090` interactive tracks).

## Review checklist (per lecture)

1. Does every line follow from **Builds on** or from an earlier line in the list?  
2. Are there **5–15** teachable lines?  
3. Would a new instructor know **what to say and in what order** without guessing?  

Edits to any `lectures.md` should preserve these three sections when present: **Builds on**, **Teachable lines**, and (if used) segment detail.
