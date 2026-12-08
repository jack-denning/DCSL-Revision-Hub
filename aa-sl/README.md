# AA SL revision hub (test area)

IB Mathematics: Analysis and Approaches SL. Lives at `aa-sl/` and is not linked from the 0606 hub while it's being tested.

- Reuses `../shared/` (engine, ui, nav, styles). `nav.js` takes `data-home`, `data-brand` and `data-links` for this course; the 0606 pages are unchanged.
- Progress keys start with `aasl-` (`STORE` in `topics.js`), so the 0606 Reset never touches them and this hub's Reset never touches 0606.
- `booklet.html?t=<id>` shows any booklet (same page design as 0606). `shared/ui.js` reads `STORE` and `COURSE_SHORT` from `aa-sl/topics.js`, so progress is saved under `aasl-` keys; 0606 has neither and is unchanged.
- The diagnostic and exam papers are not built yet.

## Building booklets

- Content lives in `tools/specs_topics.py` (Topics 1–21) and `tools/specs_bridging.py` (B1–B10), in the same format as the 0606 Foundations specs. Each PDF section is a tab (rules box, worked example, the PDF's questions with the same numbers), and the PDF's Section A/B questions form the last tab.
- `python3 aa-sl/tools/build.py` writes `booklets/*.js` after checking every `chk` value against its answer. `node aa-sl/tools/test.js` checks that every part accepts its own answer and that typical typed answers are marked as expected.
- The PDFs in `pdfs/` are the department's own booklets (the revision and bridging sets), unchanged.
- **Calculator instructions are for the TI-Nspire CX** (non-CAS): Numerical Solve (menu → Algebra), Analyze Graph → Intersection, Finance Solver (menu → Finance), Combinations (menu → Probability). In calculator instructions write "enter", not "type": the page turns sentences with "type" into typing examples for the answer box.
- Number answers can now carry a `form` check, as expressions already could (e.g. "7.00", a single logarithm, prime factors).

Built so far: Topics 1–3 and B1–B3. All 32 PDFs are in `pdfs/` (named `AA-SL-NN-….pdf` and `IB-Bridging-BN-….pdf`), so the remaining booklets can be built without re-uploading. Use the section ids in `diagnostic/sections.json`.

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
