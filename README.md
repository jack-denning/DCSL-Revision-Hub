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
| `shared/nav.js` | The Practice · Diagnostic · Exam style bar at the top of every page, with the Black & white switch |
| `shared/theme-mono.css` | The Black & white colour scheme (black, white and greys with pale orange highlights). Every rule is scoped to `html.mono`, so it does nothing when the switch is off |
| `shared/answerbox.js` | Typing tidy-up, symbol keys and help for the diagnostic and exam pages |

## Adding a booklet

1. Upload its file to `booklets/` and its PDF to `pdfs/`.
2. In `topics.js`, fill in `file` and `pdf` on that topic's line.
3. Change `SITE_VERSION` in `topics.js` to today's date, so browsers fetch the new files.

**Foundations booklets** (F1–F7) are listed in `FOUNDATIONS` in `topics.js` and shown as their own group on the hub. To change one, edit `tools/foundations/specs.py`, then run `python3 tools/foundations/build.py` and `node tools/foundations/test.js`.

Don't reorder or remove questions in a booklet students are already using: saved answers are matched to questions by position.

## Progress

Answers and progress are saved in each student's browser (`localStorage` keys starting `0606-`). Nothing is sent anywhere.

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
