# Challenge tabs

One harder question per topic, on every hub (0606, 0580, AA SL, AA HL). It sits in its own tab, **★ Challenge**, after the Exam style tab of each topic booklet. It is not in the PDFs, and it does not count towards the topic's progress (the booklet saves it separately as `ch` in `<store>progress-<id>`).

- **Specs:** `specs_0606.py`, `specs_0580.py`, `specs_aasl.py`, `specs_aahl.py`. Each has `CHALLENGES = {topic id: C(title, Q(...), links)}`; `links` names the other topics the question uses, shown in the tab's intro.
- **Build:** `python3 tools/challenges/build.py` checks every answer against an independently worked value (the exam papers' checks: `chk`, `pchk`, `fx`, `dchk`, `ichk`, `vx`, `rel`) and writes `challenges.js` next to each hub's `booklet.html`. `python3 tools/challenges/build.py 0580` builds one course.
- **Test:** `node tools/challenges/test.js` checks that every topic has a challenge (AA SL 4B shares topic 4's) and that every auto-marked part accepts its own answer.
- **Page:** each `booklet.html` loads `challenges.js` before `shared/ui.js`; `ui.js` adds the tab when `CHALLENGES[W.id]` exists.
- **Parts that can't be checked by value** (lines, inequalities, points, planes, "show that") were checked by hand when written; "show that" and proof parts are self-marked against a model answer.
