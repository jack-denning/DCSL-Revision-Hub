# UKMT Intermediate diagnostic

Works like the 0580 diagnostic: see `diagnostic/README.md` at the top of the repository for the adaptive test, the report and the hub tags.

| File | What it holds |
|---|---|
| `skill-map.json`, `skill-weights.json` | 72 skills: the eight toolkit booklets (T1–T8, the starting points) and one skill per booklet section. Each has its direct prerequisites and a "watch out for" note, which are our own judgement. The counts are totals from the 250 questions in the 2016–2025 Intermediate Challenges. |
| `items.js` | 144 questions, two per skill, all our own. Typed answers, no calculator. |
| `index.html` | The test: five sections (toolkit, number, algebra, geometry, counting and logic) of 8, 10, 8, 10 and 5 questions, 41 in all. Add `?preview` for the teacher panel. Results are saved as `ukmt-diagnostic`; the UKMT hub reads them. A new attempt asks questions the student hasn't seen. |
| `skill-map.html` | The interactive skill map. |

To change skills or questions, edit `../tools/diag_skills.py` or `../tools/diag_items.py` (diagrams: `../tools/figs.py`), then run from the repository folder:

    python3 competitions/ukmt/tools/build.py && python3 competitions/ukmt/tools/build_diag.py
    node competitions/ukmt/diagnostic/test.js sim

**Keep out of this repository:** UKMT questions, papers and solutions, and any list of which past question tests which skill. Totals only.
