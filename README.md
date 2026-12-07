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
| `shared/nav.js` | The Practice · Diagnostic · Exam style bar at the top of every page |
| `shared/answerbox.js` | Typing tidy-up, symbol keys and help for the diagnostic and exam pages |

## Adding a booklet

1. Upload its file to `booklets/` and its PDF to `pdfs/`.
2. In `topics.js`, fill in `file` and `pdf` on that topic's line.
3. Change `SITE_VERSION` in `topics.js` to today's date, so browsers fetch the new files.

**Foundations booklets** (F1–F7) are listed in `FOUNDATIONS` in `topics.js` and shown as their own group on the hub. To change one, edit `tools/foundations/specs.py`, then run `python3 tools/foundations/build.py` and `node tools/foundations/test.js`.

Don't reorder or remove questions in a booklet students are already using: saved answers are matched to questions by position.

## Progress

Answers and progress are saved in each student's browser (`localStorage` keys starting `0606-`). Nothing is sent anywhere.
