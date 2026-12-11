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
| M1A (Mock Exam Practice, Paper 1, version A) | No | 14 | 80 |
| M2A (Mock Exam Practice, Paper 2, version A) | Yes | 11 | 80 |
| M1B (Mock Exam Practice, Paper 1, version B) | No | 12 | 80 |
| M2B (Mock Exam Practice, Paper 2, version B) | Yes | 10 | 80 |

Topic marks follow the average of the 11 real Paper 1s and 11 real Paper 2s in `diagnostic/paper-tags.json`. Paper 1 leans on integration, logs, series and vectors. Paper 2 leans on trigonometry, series, applications of calculus, kinematics and permutations.

### Mock Exam Practice

The papers with `set: 'mock'` (ids `M1A`, `M2A`, …) leave out differentiation, integration and kinematics (14a–14d), which classes haven't covered by the mocks. The other topics fill the 80 marks in proportion to their marks on the real papers (average marks with calculus removed, scaled up from about 58 to 80):

| Topic | Paper 1 target → M1A | Paper 2 target → M2A |
| --- | --- | --- |
| 01 Functions | 8.4 → 8 | 7.4 → 7 |
| 02 Quadratic functions | 4.1 → 4 | 3.1 → 3 |
| 03 Factors of polynomials | 7.0 → 7 | 1.3 → 2 |
| 04 Equations, inequalities and graphs | 6.7 → 6 | 4.9 → 5 |
| 05 Simultaneous equations | 1.8 → 3 | 0.5 → 2 |
| 06 Logs and exponentials | 12.3 → 12 | 1.4 → 2 |
| 07 Straight-line graphs | 1.6 → 3 | 8.0 → 7 |
| 08 Circles | 6.9 → 7 | 3.4 → 4 |
| 09 Circular measure | 2.8 → 3 | 7.3 → 7 |
| 10 Trigonometry | 6.4 → 6 | 15.3 → 14 |
| 11 Permutations and combinations | 3.0 → 3 | 8.4 → 8 |
| 12 Series | 9.8 → 10 | 14.9 → 15 |
| 13 Vectors | 9.2 → 8 | 4.0 → 4 |

Version B (M1B, M2B, added 11 Dec 2026) leaves out the same topics and has the same marks per topic as version A, with new questions. `node exam/test.js` also checks that no mock part uses a 14a–14d skill.

On the home page the mock papers have their own section, "Mock Exam Practice", below the full papers. They have no "+ c" key, and their instructions say which topics are left out.

### Adding versions

Copy a paper's structure with a new `id` and `version` (e.g. `P1B` or `M1B`, `version: 'B'`), keeping `set: 'mock'` for mock papers. The home page groups versions under Paper 1 and Paper 2 in the right section automatically.

## How it works

- **Sitting a paper:** all questions are on one page, with marks in brackets after each part. Answers save on the device as students type, so they can stop and come back. A floating bar stays at the bottom of the screen the whole time, with the symbol keys, "How to type answers", the count of parts answered (shown as "12/34 answered" on wide screens), a ≠ key among the symbols, Save for later and Finish paper. On smaller screens it drops the count, shortens labels and lets the keys scroll sideways, so the keys stay usable.
- **Timer (optional):** a floating "Timer" button in the top corner (bottom corner on phones) opens a countdown from the paper's time (2 hours, or `minutes` on a paper). Students start, pause, resume and reset it (reset needs a second click), and can minimise it to a small pill that keeps showing the time. When it reaches zero it says "Time's up" and counts on in red (+0:42), but never ends the paper. Its state is saved with the attempt (`timer: {ms, at, open}`), so it survives a refresh, and it pauses when the paper is finished. "Try again" resets it.
- **Finishing:** Finish paper always asks for a second click, because answers lock afterwards ("3 parts not answered: finish anyway?" or "Sure? Your answers will lock"). The button goes back to normal after 6 seconds.
- **Marking:** final answers only. A right answer gets full marks; a partly right answer (e.g. one of two solutions, or a value not in the requested form) gets half the marks, rounded down. Students are told that the real exam also gives method marks.
- **Results:**
  - the score
  - topics to follow up: up to 3 topics where most marks were lost, each linked to the booklet section for the skill that lost the most marks
  - marks by topic
  - a question-by-question review showing each question, the student's answer, the correct answer and the marks
- **Home page:** for each finished paper, the score and topics to follow up, with buttons to see the breakdown or try again.
- **Storage:** `localStorage['0606-exams']` = `{schema, papers: {P1A: {answers, finished, date, result}}}`. Only the latest attempt at each paper is kept. Exam results do not change the diagnostic tags on the hub.
