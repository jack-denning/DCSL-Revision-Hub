# AA SL diagnostic: groundwork

The diagnostic test and exam-style papers are not built yet. This folder holds what they will be built from.

| File | What it holds |
|---|---|
| `sections.json` | Section codes for all 22 topic booklets and 10 bridging booklets (`booklet.section`, e.g. `17.tangents`), in PDF order. Booklets built later must use these ids. |
| `paper-tags.json` | Every question part of 22 SL past papers (May 2024 TZ1–2, Nov 2024 TZ1–2, May 2025 TZ1–3, Nov 2025 TZ1, May 2026 TZ1–3; Paper 1 and Paper 2 of each): marks, main section, other sections used, and what it tests in our own words. No IB text is stored, and the papers are not in this repository. |
| `weights.py` → `topic-weights.json` | Marks per booklet and per section, split by Paper 1 and Paper 2. Nov 2024 TZ2 repeats TZ1 with different numbers, so it is marked `variant_of` and left out. |
| `grade-boundaries.json` | SL Paper 1, Paper 2 and overall grade boundaries for the 8 sessions with subject reports, plus the median for P1 and P2. |
| `common-errors.json` | Common errors from the subject reports, summarised in our own words and filed by section. For hints, wrong-answer messages and diagnostic distractors. |

Re-run `python3 aa-sl/diagnostic/weights.py` after adding papers to `paper-tags.json`.

## What the weightings show (20 papers, variants left out)

- **Paper 1 (no technology)** leans on stationary points and optimisation (19), quadratics (6), sequences (2), functions and inverses (4), integration (20), probability (14) and logs (1).
- **Paper 2 (technology)** leans on trig with triangles and sectors (9), sequences and finance (2), the binomial and DRVs (15), the normal distribution (16), kinematics (21), regression and averages (13) and 3D geometry (8).
- The most-used skills that are rarely the main topic: Graphs/GDC features (5), Unit circle and identities (10), Logs (1), Chain/product/quotient (18), Integration (20), and from the bridging set B6 Quadratics, B5 Simultaneous equations and B3 Algebra.
