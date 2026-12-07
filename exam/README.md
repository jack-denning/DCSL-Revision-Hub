# Exam-style papers

`exam/index.html` lets students sit full papers in the format of the real exam and get a breakdown afterwards. It's linked from the "Exam style" tab in the navigation bar (`shared/nav.js`) on every page.

## Files

- `papers.js`: the papers (`EXAM_PAPERS`). Each paper has questions, and each part has its marks, the skill it tests (from `diagnostic/skill-map.json`), a `part` checked by `shared/engine.js` exactly like a booklet part, and `show`, the answer shown in the review.
- `test.js`: checks every part accepts its own answer (also typed with ² and ³), uses a real skill, and that each paper adds up to its total. Run `node exam/test.js`.

## Papers so far

| Paper | Calculator | Questions | Marks |
| --- | --- | --- | --- |
| P1A (Paper 1, version A) | No | 14 | 80 |
| P2A (Paper 2, version A) | Yes | 13 | 80 |

Topic marks follow the average of the 11 real Paper 1s and 11 real Paper 2s in `diagnostic/paper-tags.json`. Paper 1 leans on integration, logs, series and vectors. Paper 2 leans on trigonometry, series, applications of calculus, kinematics and permutations.

To add a version, copy a paper's structure with a new `id` (e.g. `P1B`) and `version: 'B'`. The home page groups versions under Paper 1 and Paper 2 automatically.

## How it works

- **Sitting a paper:** all questions are on one page, with marks in brackets after each part. Answers save on the device as students type, so they can stop and come back. A sticky bar at the bottom has the symbol keys, "How to type answers" and the count of parts answered.
- **Finishing:** "Finish paper" warns if parts are unanswered (click again to finish anyway).
- **Marking:** final answers only. A right answer gets full marks; a partly right answer (e.g. one of two solutions, or a value not in the requested form) gets half the marks, rounded down. Students are told that the real exam also gives method marks.
- **Results:**
  - the score
  - topics to follow up: up to 3 topics where most marks were lost, each linked to the booklet section for the skill that lost the most marks
  - marks by topic
  - a question-by-question review showing the student's answer, the correct answer and the marks
- **Home page:** for each finished paper, the score and topics to follow up, with buttons to see the breakdown or try again.
- **Storage:** `localStorage['0606-exams']` = `{schema, papers: {P1A: {answers, finished, date, result}}}`. Only the latest attempt at each paper is kept. Exam results do not change the diagnostic tags on the hub.
