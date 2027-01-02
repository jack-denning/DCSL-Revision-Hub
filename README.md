# 0606 Revision Hub

Learning booklets with automatic answer checking for Cambridge IGCSE Additional Mathematics (0606).

Open `index.html` (the hub) to see every topic and your progress. Each booklet opens in `booklet.html?t=<id>`.

## Folders

| Path | What it holds |
| --- | --- |
| `index.html` | The hub: topic list, progress bars, "pick up where you left off" |
| `booklet.html` | The page every booklet uses |
| `topics.js` | The list of topics; fill in `file` and `pdf` to switch a topic on |
| `shared/` | Answer checking (`engine.js`), page behaviour (`ui.js`), styles, KaTeX maths fonts |
| `booklets/` | One file per booklet: questions, answers, hints, worked examples |
| `pdfs/` | The printable learning booklets |
| `tools/foundations/` | Builds the seven Foundations booklets (F1–F7), web and PDF, from `specs.py` |
| `diagnostic/` | Past-paper analysis, the skill map and the diagnostic test |
| `exam/` | Exam-style papers with marking and a breakdown (see `exam/README.md`) |
| `shared/nav.js` | The top bar on every page: course name and course menu, Practice · Diagnostic · Exam style, the Black & white switch. Optional `data-hub` says which folder those links point to (used by the UKMT pages, which have Practice and Exam style). It also enforces the IGCSE / IB choice |
| `welcome.html` | Landing page: students choose IGCSE or IB once |
| `teacher.html` | Teacher page to clear a student's choice, or give a device access to both courses |
| `competitions/` | Competitions page (UKMT, WMC), open to every student |
| `aa-sl/` | IB Mathematics: Analysis and Approaches SL (see `aa-sl/README.md`) |
| `shared/theme-mono.css` | The Black & white colour scheme (black, white and greys with pale orange highlights). Every rule is scoped to `html.mono`, so it does nothing when the switch is off |
| `shared/answerbox.js` | Typing tidy-up, symbol keys and help for the diagnostic and exam pages |
| `shared/qfig.js` | Diagrams in diagnostic and exam questions, on every hub. A question, stem, part or diagnostic item with `fig: {src, alt, w, cap}` shows the picture (`src` relative to the page, `alt` a text description, `w` its natural width, `cap` e.g. `NOT TO SCALE`). It also lets wide KaTeX tables scroll sideways on a phone |
| `tools/svgfig.py` | Python helper for drawing those diagrams as SVG: triangles, angle and right-angle marks, labels, circles, grids and axes, graphs, 3D sketches. Used by `0580/tools/figs_assess.py` |

## Adding a booklet

1. Upload its file to `booklets/` and its PDF to `pdfs/`.
2. In `topics.js`, fill in `file` and `pdf` on that topic's line.
3. Change `SITE_VERSION` in `topics.js` to today's date, so browsers fetch the new files.

**Foundations booklets** (F1–F7) are listed in `FOUNDATIONS` in `topics.js` and shown as their own group on the hub. To change one, edit `tools/foundations/specs.py`, then run `python3 tools/foundations/build.py` and `node tools/foundations/test.js`.

Don't reorder or remove questions in a booklet students are already using: saved answers are matched to questions by position.

## Progress

Answers and progress are saved in each student's browser (`localStorage` keys starting `0606-`). Nothing is sent anywhere.

## Choosing IGCSE or IB (9 Dec 2026)

**Currently switched off for testing** (`COURSE_LOCK = false` in `shared/nav.js` and in `welcome.html`). While it is off, nothing redirects, every course menu lists both IGCSE and IB, and `welcome.html` just links to the courses. Set both to `true` to switch the lock on as described below.

The first time a student opens any IGCSE or IB page, they are sent to `welcome.html` to choose **IGCSE** or **IB**. After a "check your choice" step, the choice is saved on that device (`localStorage` key `dcsl-track`: `igcse`, `ib` or `all`) and they go to the page they first tried to open, or their course's topic page.

- From then on, `shared/nav.js` sends IGCSE students away from IB pages and the other way round. Opening `welcome.html` again goes straight to their own topic page.
- **Course menu:** the course name in the top left goes back to that course's topic page. The small arrow next to it opens a menu with the courses in the student's own track only: IGCSE has 0606 and 0580 (coming later), IB has AA SL and AA HL (coming later). Both menus also have **Competitions**.
- Each page says which course it belongs to with `data-course` on the `nav.js` script: `0606` (the default), `aasl` or `comp`. When 0580 or AA HL is built, give its pages `data-course="0580"` or `"aahl"` and add its link in the menu section of `nav.js`.
- **Teachers:** `teacher.html` (not linked anywhere) asks for the teacher code. On a student's device, **Clear the choice** lets them choose again. **Teacher access** lets that device open both courses. To change the code, see the comment in `teacher.html`.
- It is a soft lock: it lives in one browser, so clearing the browser's data or using another device gets round it. Resetting progress doesn't clear it.

## Black & white colour scheme

Students asked for an alternative to the blue colour scheme, so the top bar has a **Black & white** switch on every page.

- `shared/nav.js` adds the switch and loads `shared/theme-mono.css`. Turning it on adds the class `mono` to `<html>`. The choice is saved on the device under `theme-0606`, a key that the hub's Reset button doesn't clear.
- The page stays hidden for the moment it takes the stylesheet to load, so it never flashes blue first.
- `nav.js` also sets `data-page` (practice, diagnostic or exam) on `<html>`. This lets the theme style buttons and bars that share a class name across pages.
- **Meaning without colour** is the same everywhere:
  - good, correct or secure: white with a black outline
  - partly right, recommended or next step: pale orange
  - wrong, needs work or top priority: black with pale orange text
- **Graphs:** curve 1 is black and curve 2 is orange. `ui.js` tags curves with the classes `cv c1` / `cv c2` for this.
- **New pages or components:** if a colour is hard-coded in a page or set inline from code, add a matching `html.mono` rule to `theme-mono.css`.
- The teacher skill map (`diagnostic/skill-map.html`) keeps its topic colours, which it needs to show the areas. Only its top bar changes.

## How maths and typing instructions are shown (8 Dec 2026)

- **Typing examples** in "Type …" instructions (e.g. "Type a root like sqrt3/2.") are found when the page is drawn by `Engine.markTyping` / `Engine.typingHTML` in `shared/engine.js`. They are used by the booklets (`rich()` in ui.js), the diagnostic and the exam papers.
  - Each example shows in a keyboard chip, tidied the way the answer box tidies it (x^2 → x², sqrt → √, pi → π).
  - If the example has a fraction or a power that stays as ^, the typeset version follows it: `sqrt3/2` → √3⁄2.
  - Sentences that explain the keys themselves ("Type π as pi", "<= or >= for ⩽ and ⩾", "(or type !=)") show the exact keys.
  - New content needs nothing special: write "Type …, e.g. …" as before.
- **`\$`** in booklet text is a dollar sign.
- **Graph labels** ("y = x² − 6x + 5") are typeset when shown in "Plot …" questions and graph keys (`labelTex` in ui.js).
- **Rules boxes:** formula lines in `<div class="dm">` are split at their top-level `\qquad` / `\quad` gaps into separate formulas that wrap (`wrapRules` in ui.js), so rules boxes never scroll.
- **Worked examples** start closed.
- **Hints:** a hint button disappears once its question part is answered correctly.

## UKMT challenges (`competitions/ukmt/`)

- **Pages:** `index.html` (topic list), `booklet.html?t=<id>`, `topics.js`. Progress keys start `ukmt-`. They use the same engine, styles and `ui.js` as every other hub.
- **Booklets:** T1–T8 are the problem-solving toolkit (listed in `FOUNDATIONS`), 1–16 are the skill topics. Specs are in `tools/specs_*.py`, diagrams in `tools/figs.py`.
- **Build:** `python3 competitions/ukmt/tools/build.py`, then `node competitions/ukmt/tools/test.js`. Every part must have a `chk`, a second working of the answer.
- **Practice papers:** `exam/index.html` shows the two papers in `exam/papers.js`, written by the build from `tools/papers_imc.py`. Marking follows the Intermediate challenge (Q1–15: 5; Q16–25: 6; wrong answers lose 1 in Q16–20 and 2 in Q21–25). Attempts are saved under `ukmt-papers`.
- **PDFs:** after a build, run `python3 competitions/ukmt/tools/pdfs.py` (needs Chrome and Playwright) to print every booklet and paper to `pdfs/`.
- **Questions are all our own.** Never copy a UKMT question or solution into this public repository.
