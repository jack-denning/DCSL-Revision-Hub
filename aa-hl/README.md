# AA HL revision hub (test area)

IB Mathematics: Analysis and Approaches HL. Lives at `aa-hl/`; the course menu's "Analysis and Approaches HL" item links here (`data-course="aahl"`).

- **HL topics:** the department's 17 AA HL revision booklets (H1–H17, the AHL content), numbered as the PDFs students have. Each PDF section is a tab with its rules box, a worked example and the PDF's questions; the Section A, Section B and Paper 3 style questions form the last tab, "Exam style".
- **SL core and Foundations:** the hub also lists the 22 AA SL booklets and the bridging booklets B1–B10. These open the SL pages (`../aa-sl/booklet.html?t=…&from=hl`, whose back link then returns to the HL hub), so a student's progress on them is shared between the SL and HL hubs (`aasl-` keys).
- Progress keys for the HL booklets start with `aahl-` (`STORE` in `topics.js`). The hub's Reset clears only these.
- **Diagnostic and skill map:** `diagnostic/` (see `diagnostic/README.md`), built from 33 tagged HL past papers.
- **Exam-style papers:** `exam/` (see `exam/README.md`): P1A, P2A and P3A, and Mock Exam Practice papers M1A, M2A and M3A, which leave out the scheme of work's last two units (vectors; ODEs and limits). The top bar shows Practice, Diagnostic and Exam style.

## Building booklets

- Content lives in `tools/specs_h1_4.py`, `specs_h5_8.py`, `specs_h9_12.py` and `specs_h13_17.py`, in the same format as the AA SL specs (see `aa-sl/README.md`).
- `python3 aa-hl/tools/build.py` writes `booklets/*.js` after checking every `chk` value (computed independently, including complex numbers and vector components) against its answer.
- `node aa-hl/tools/test.js` checks that every part accepts its own answer, and runs the typed-answer checks in `tools/typed.js` (what a student might type, and whether it should be marked correct, nearly or wrong).
- The PDFs in `pdfs/` are the department's own booklets, unchanged.
- **Calculator instructions are for the TI-Nspire CX** (non-CAS). Write "enter", not "type", in calculator instructions.
- Keep typing instructions ("Type … like …") in a question's `web` text, not in a rules box.

## HL answer types (in `shared/engine.js`)

| Type | Students type | Notes |
|---|---|---|
| `cplx` | `3 - 2i`, `(1+3i)/2`, `2cis(π/3)`, `2e^(iπ/3)`, `2(cos(π/3) + i sin(π/3))` | Checked by value. `form: 'cart'` asks for a + bi, `'polar'` for r cis θ (or Euler), `'euler'` for re^(iθ); `principal: true` asks for −π < θ ⩽ π. `a` can be a list (roots). √3i is read as (√3)i. A conjugate gets its own message. |
| `vec` | `(2, -1, 3)`, `2i - j + 3k`, `(1/√21)(1, 4, -2)`, `(1, 1, -1)/√3` | 2D or 3D. `pm: true` accepts either direction; `par: '…'` is the message for the right direction but the wrong length. |
| `point3` | `(1, 2, -3)` | |
| `vline` | `r = (1, 2, 3) + λ(2, -1, 4)` (λ as lambda, or t, s, μ), `(1 + 2λ, 2 - λ, 3 + 4λ)`, `x = 1 + 2λ, y = …, z = …`, `(x-1)/2 = (y-2)/-1 = (z-3)/4` | Any point on the line and any parallel direction. `form` (a regex) can insist on vector, parametric or Cartesian form. Also used for general solutions of linear systems. |
| `plane` | `2x - y + 4z = 12`, `r·(2, -1, 4) = 12` | Any multiple of the equation. |
| `ode` | any general solution with one constant (C, A, B or k): `y = x ln|x| + Cx`, `y/x = ln x + c`, `y^2 = …` | Checks that the answer satisfies dy/dx = `f` (the part's `f`, in x and y) for several values of the constant. `dom` and `ydom` set where it samples. |

Also added for HL: `arcsin`, `arccos`, `arctan` (and `sin^-1 x` is read as arcsin x); `|x| < k` as an inequality answer; `approx: true` on `ineq`/`ineqs` parts accepts GDC critical values to 3 s.f.; graph options `free: true` (several points with the same x, for Argand diagrams) and `axes: ['Re', 'Im']`; symbol keys `k`, `z`, `lam` (λ), `cis`, `ei`, `arcsin`, `arccos`, `arctan`, `C`, `le`, `cbrt`, `vec3`.

## Booklets

| Booklet | Syllabus |
|---|---|
| H1 Counting, extended binomial theorem and partial fractions | AHL 1.10, 1.11 |
| H2 Complex numbers: Cartesian form | AHL 1.12 |
| H3 Complex numbers: polar form and De Moivre’s theorem | AHL 1.13, 1.14 |
| H4 Proof and systems of linear equations | AHL 1.15, 1.16 |
| H5 Polynomial functions | AHL 2.12 |
| H6 Rational functions and further graphs | AHL 2.13, 2.14, 2.16 |
| H7 Inequalities and modulus equations | AHL 2.15, 2.16 |
| H8 Further trigonometry | AHL 3.9, 3.10, 3.11 |
| H9 Vectors and the scalar product | AHL 3.12, 3.13 |
| H10 Vector equations of lines | AHL 3.14, 3.15 |
| H11 Vector product and planes | AHL 3.16, 3.17, 3.18 |
| H12 Bayes’ theorem and continuous random variables | AHL 4.13, 4.14 |
| H13 Limits, implicit differentiation and related rates | AHL 5.12, 5.13, 5.14 |
| H14 Further differentiation and integration | AHL 5.15, 5.16 |
| H15 Areas and volumes of revolution | AHL 5.17 |
| H16 Differential equations | AHL 5.18 |
| H17 Maclaurin series | AHL 5.19 |
