# AA SL revision hub (test area)

IB Mathematics: Analysis and Approaches SL. Lives at `aa-sl/` and is not linked from the 0606 hub while it's being tested.

- Reuses `../shared/` (engine, ui, nav, styles). `nav.js` takes `data-home`, `data-brand` and `data-links` for this course; the 0606 pages are unchanged.
- Progress keys start with `aasl-` (`STORE` in `topics.js`), so the 0606 Reset never touches them and this hub's Reset never touches 0606.
- `booklet.html?t=<id>` shows any booklet (same page design as 0606). `shared/ui.js` reads `STORE` and `COURSE_SHORT` from `aa-sl/topics.js`, so progress is saved under `aasl-` keys; 0606 has neither and is unchanged.
- The diagnostic and exam papers are not built yet.

## Building booklets

- Content lives in `tools/specs_topics.py` (Topics 1–3), `tools/specs_topics_4_7.py` (Topics 4, 4B, 5, 6, 7), `tools/specs_topics_8_11.py` (Topics 8–11), `tools/specs_topics_12_16.py` (Topics 12–16), `tools/specs_topics_17_21.py` (Topics 17–21), `tools/specs_bridging.py` (B1–B3), `tools/specs_bridging_4_6.py` (B4–B6), `tools/specs_bridging_7_9.py` (B7–B9) and `tools/specs_bridging_10.py` (B10), in the same format as the 0606 Foundations specs. Later batches go in new `specs_*` files, imported at the top of `tools/build.py`. Each PDF section is a tab (rules box, worked example, the PDF's questions with the same numbers), and the PDF's Section A/B questions form the last tab.
- `python3 aa-sl/tools/build.py` writes `booklets/*.js` after checking every `chk` value against its answer. `node aa-sl/tools/test.js` checks that every part accepts its own answer and that typical typed answers are marked as expected.
- The PDFs in `pdfs/` are the department's own booklets (the revision and bridging sets), unchanged.
- **Calculator instructions are for the TI-Nspire CX** (non-CAS): Numerical Solve (menu → Algebra), Analyze Graph → Intersection, Finance Solver (menu → Finance), Combinations (menu → Probability). In calculator instructions write "enter", not "type": the page turns sentences with "type" into typing examples for the answer box.
- Number answers can now carry a `form` check, as expressions already could (e.g. "7.00", a single logarithm, prime factors).
- **Sketch questions** are `graph` parts, as on the 0606 hub: students tap the grid to place the key points and the correct graph appears once they are right. A booklet's `graphs` dict gives each curve as a JavaScript expression in x (`build.py` turns it into a function); `pts` are the key points, `keys` says what they are, `lines` are asymptotes, `snap` sets the grid. A `graph` on a question shows a given graph under its stem (e.g. Topic 5 Q8); a `graph` on a worked example draws it there.
- **Other letters** in answers (formulas in B4, e.g. T, l, g, A, P, E, u_1, S_n): list them in the part's `vars`. The checker then reads those letters for that part only. A capital listed alone also accepts its small letter, except E (a small e is the number e).
- **Interval notation**: inequality answers also read [a, b], ]a, b[, [a, b[ and (a, b), with ∞ or inf. `"interval": True` asks for interval notation (an inequality with the right values gets "now write it in interval notation"). `ph` sets an answer box's placeholder.
- **Sets** can be typed with braces, {6, 12}, in list answers.
- **Trig graphs**: a graph's `xticks` ([[x, 'π/3'], ...]) labels the x-axis in multiples of π, `snap` can be [π/6, 0.5] and `snapLabel` says "π/6" under the grid.
- **Diagrams**: a question's `fig` is an SVG shown under its stem (e.g. the cuboid in Topic 8 Q5).
- **Estimates from a graph** (medians, quartiles from a cumulative frequency curve) use `within`: a number part or a fill-in slot is right within that distance. Fill-in slots can also use `approx` (3 s.f. is enough, e.g. regression coefficients).
- **Data tables** in a question go in its `web` text as `<table class="dtab">`. Box plots are SVGs from `boxplot()` in `specs_topics_12_16.py`. A graph label starting `text:` is shown as plain words.
- Integrals use `plusC` (an answer without + C is marked partly right); `test.js` adds + C to the own answer.
- Angles in degrees are typed as plain numbers (a ° sign is ignored). Engine trig functions work in radians, so a degree value in an answer string is written like sin(35pi/180).

All 22 topic booklets (1–21 with 4B) and all 10 bridging booklets (B1–B10) are built. All 32 PDFs are in `pdfs/` (named `AA-SL-NN-….pdf` and `IB-Bridging-BN-….pdf`). Section ids match `diagnostic/sections.json`, which the diagnostic and exam papers will use.

Past-paper tags, topic weightings, grade boundaries and common errors are in `diagnostic/` (see its README).

## Booklets (agreed 8 Dec 2026)

The hub follows the department's existing AA SL revision booklets, so the numbers match the PDFs students already have. The hub is aimed at students near the end of the course. A second version that follows the teaching order (SoW units) may come later.

| Booklet | Syllabus |
|---|---|
| 1 Exponents, logarithms and standard form | SL 1.1, 1.5, 1.7 |
| 2 Sequences, series and financial applications | SL 1.2, 1.3, 1.4, 1.8 |
| 3 The binomial theorem and proof | SL 1.6, 1.9 |
| 4 Straight lines and functions | SL 2.1, 2.2, 2.5 |
| 4B Straight lines and functions: further practice | SL 2.1–2.5 |
| 5 Graphs, key features and transformations | SL 2.3, 2.4, 2.11 |
| 6 Quadratic functions | SL 2.6, 2.7 |
| 7 Rational, exponential and logarithmic functions | SL 2.8, 2.9, 2.10 |
| 8 3D geometry and right-angled trigonometry | SL 3.1, 3.3 |
| 9 Sine and cosine rules, radians, arcs and sectors | SL 3.2, 3.4, 3.5 |
| 10 Unit circle, exact values and identities | SL 3.5, 3.6 |
| 11 Trigonometric functions and equations | SL 3.7, 3.8 |
| 12 Sampling and presenting data | SL 4.1, 4.2 |
| 13 Averages, spread, correlation and regression | SL 4.3, 4.4, 4.10 |
| 14 Probability | SL 4.5, 4.6, 4.11 |
| 15 Discrete random variables and the binomial distribution | SL 4.7, 4.8 |
| 16 The normal distribution | SL 4.9, 4.12 |
| 17 Introduction to differentiation | SL 5.1, 5.2, 5.3, 5.4 |
| 18 Chain, product and quotient rules | SL 5.6, 5.7 |
| 19 Stationary points, inflexion and optimisation | SL 5.7, 5.8 |
| 20 Integration and areas | SL 5.5, 5.10, 5.11 |
| 21 Kinematics | SL 5.9 |

Foundations are the department's IGCSE→IB bridging booklets: B1 Number, B2 Indices and surds, B3 Algebraic manipulation, B4 Rearranging and substitution, B5 Linear equations, inequalities and sets, B6 Quadratics, B7 Straight lines and coordinates, B8 Functions and graphs, B9 Trigonometry and mensuration, B10 Data, probability and rates. Some bridging sections are marked HL only (e.g. HCF/LCM, algebraic fractions, quadratic inequalities).

## Diagnostic and exam-style papers (9 Dec 2026)

- `diagnostic/`: the adaptive diagnostic test, the skill map and its weights (see `diagnostic/README.md`).
- `exam/`: Paper 1 and Paper 2, version A, with an approximate IB grade (see `exam/README.md`).
- Both are built by `python3 aa-sl/tools/build_assess.py` from `tools/specs_diagnostic.py` and `tools/specs_exam.py`. Then run `node aa-sl/diagnostic/test.js` and `node aa-sl/exam/test.js`.
- The AA pages' top bar now shows Practice · Diagnostic · Exam style, and the hub has a diagnostic card.

## Learn: the course in teaching order (Jan 2027)

- `learn.html` lists the units in the order of the department's SoW (SL content only). `learn-unit.html?u=U1#lesson` shows one unit. Units 1-4 are built and 5-12 show as "Coming soon".
- Each lesson: key ideas, an example to step through (each step asks a question first), one guided question whose steps open one at a time, then practice. Each unit ends with a check, which links back to the lessons behind any wrong answers.
- In guided questions only, "Show me this step" appears after two wrong tries, so nobody gets stuck. A step shown this way doesn't count as correct. Practice questions have hints only, as on the revision pages.
- Content: `tools/specs_learn_u1.py` to `specs_learn_u4.py`, with helpers in `learn_dsl.py`. Build: `python3 aa-sl/tools/build_learn.py`. Test: `node aa-sl/tools/test_learn.js`, which also lists possible overlaps with the booklets, challenges, diagnostic and exam papers. Then bump `LEARN_VERSION` in `learn-unit.html` and the `?v=` on `units.js` in `learn.html`.
- `shared/ui.js` does the Learn features only when a WORKSHEET has `learn: true`. `shared/nav.js` shows the Learn link for `aasl` and calls Practice "Revise" there.
- Storage: `aasl-answers-U1`, `aasl-progress-U1` (with `sec`, the progress for each lesson) and `aasl-learn-last`.
- Limits from the SoW: Unit 1 has no laws of logs or equations that need logs; Unit 2 leaves out AHL 2.14; Unit 3 is in degrees, with no ambiguous case.
