# AA SL revision hub (test area)

IB Mathematics: Analysis and Approaches SL. Lives at `aa-sl/` and is not linked from the 0606 hub while it's being tested.

- Reuses `../shared/` (engine, ui, nav, styles). `nav.js` takes `data-home`, `data-brand` and `data-links` for this course; the 0606 pages are unchanged.
- Progress keys start with `aasl-` (`STORE` in `topics.js`), so the 0606 Reset never touches them and this hub's Reset never touches 0606.
- Booklet pages, the diagnostic and the exam papers are not built yet. Before booklets go in, `shared/ui.js` needs the storage prefix and title suffix made configurable (they are hard-coded to `0606-`).

## Booklet map (34 topics + 9 Foundations)

Sources: AA guide (first assessment 2021), department SoW (`IB_AA_order_and_hours_of_teaching_SL_and_HL.xlsx`). Hours are the guide's SL teaching hours.

| Booklet | Syllabus | SoW unit |
|---|---|---|
| **Number and algebra (19 h)** | | |
| 1A Arithmetic sequences and series | SL 1.2 | 1 |
| 1B Geometric sequences and series | SL 1.3, 1.8 | 1 |
| 1C Financial applications | SL 1.4 | 1 |
| 1D Exponents and logarithms | SL 1.1, 1.5, 1.7 | 1 (exponents), 8 (laws of logs) |
| 1E The binomial theorem | SL 1.9 | 8 |
| 1F Proof | SL 1.6 | 8 |
| **Functions (21 h)** | | |
| 2A Straight lines | SL 2.1 | 2 |
| 2B Functions and their graphs | SL 2.2, 2.3, 2.4, 2.10 | 2, 9 |
| 2C Composite and inverse functions | SL 2.5 | 2 |
| 2D Quadratic functions | SL 2.6, 2.7 | 6 |
| 2E Transformations of graphs | SL 2.11 | 6 |
| 2F Rational functions | SL 2.8 | 9 |
| 2G Exponential and logarithmic functions | SL 2.9 | 8 |
| **Geometry and trigonometry (25 h)** | | |
| 3A 3D geometry | SL 3.1 | 3 |
| 3B Trigonometry in triangles (incl. ambiguous case) | SL 3.2, 3.3, 3.5 | 3, 10 (ambiguous case) |
| 3C Radians and the unit circle | SL 3.4, 3.5 | 10 |
| 3D Trigonometric identities | SL 3.6 | 10 |
| 3E Trigonometric graphs | SL 3.7 | 10 |
| 3F Trigonometric equations | SL 3.8 | 10 |
| **Statistics and probability (27 h)** | | |
| 4A Sampling and summary statistics | SL 4.1, 4.3 | 4 |
| 4B Statistical diagrams | SL 4.2 | 4 |
| 4C Correlation and regression | SL 4.4, 4.10 | 4 |
| 4D Probability | SL 4.5, 4.6 | 4 |
| 4E Conditional probability and independence | SL 4.11 | 4 |
| 4F Discrete random variables | SL 4.7 | 12 |
| 4G The binomial distribution | SL 4.8 | 12 |
| 4H The normal distribution | SL 4.9, 4.12 | 12 |
| **Calculus (28 h)** | | |
| 5A Introduction to differentiation | SL 5.1, 5.3, 5.4 | 5 |
| 5B Further differentiation | SL 5.6 | 5 (chain/product/quotient), 11 (trig, e, ln) |
| 5C Stationary points and the second derivative | SL 5.2, 5.7, 5.8 | 7 |
| 5D Optimisation | SL 5.8 | 7 |
| 5E Kinematics | SL 5.9 | 7, 11 |
| 5F Integration | SL 5.5, 5.10 | 11 |
| 5G Definite integrals and areas | SL 5.5, 5.11 | 11 |

Foundations: F1–F7 as in 0606 (algebraic manipulation, indices and surds, linear equations and inequalities, quadratic equations, coordinate basics, trigonometry basics, mensuration), plus F8 Number skills (rounding, significant figures, scientific notation, percentages) and F9 Data and probability basics (averages, Venn and tree diagrams) from the guide's prior learning.

SL 2.10 (solving equations with technology) is in 2B and also turns up in the Exam style sections across the course.
