# Diagnostic test: working notes

This folder holds the groundwork for the 0606 diagnostic test. It isn't linked from the site yet.

## Files

- `paper-tags.json`: every question part of the past papers, tagged to the hub's topic ids from `topics.js`. Each part is listed as `[question, part, marks, main topic, other topics it uses, what it tests]`.
- `weights.py`: works out each topic's share of the marks. Run `python3 diagnostic/weights.py` after adding papers.
- `topic-weights.json`: the output of `weights.py`.
- `skill-map.json`: the skill map. Seven IGCSE foundations plus 44 skills across the 17 hub topics, each listing the skills it **needs first**. Edit this file to change the map.
- `skills.py`: checks the map has no loops, matches every past-paper part to one skill, and works out each skill's level and weight. Run `python3 diagnostic/skills.py` after editing the map or adding papers.
- `skill-weights.json`: the output of `skills.py`, which the diagnostic will read.
- `skill-map.html`: an interactive view of the map. Click a skill to see what it needs and what it unlocks.

## The skill map

- **Foundations (F1–F7)** are IGCSE skills that 0606 assumes: algebraic manipulation, indices and surds, linear equations and inequalities, quadratic equations, coordinate basics, trig basics and mensuration. Each has a short booklet in the hub's Foundations group.
- **Levels** show how far a skill sits from the foundations. Level 1 needs only foundations, and level 5 (motion graphs and distance) sits at the end of the longest chain.
- **Each skill has two weights**, both in marks per 80-mark paper:
  - *direct*: marks in parts that test that skill.
  - *supports*: marks in all the later skills that build on it.
- Skills with the most marks building on them: F2 Indices and surds (36), F3 Linear equations (32), F4 Quadratic equations (30), F1 Algebraic manipulation (28), 06a Laws of logarithms (28) and 14a1 Standard derivatives (22). Each is examined directly for well under 1 mark per paper, but a weakness in any of them drags down a large part of the paper.

## How the diagnostic will use the map

- **It starts with exam-style questions** on the main skills in each section.
- **A wrong answer triggers a check on what that skill needs first.** The diagnostic follows the map back with short questions until it reaches a skill the student can do. This separates "doesn't know how to find an inverse" from "can't rearrange formulae". Each prerequisite is checked at most once per sitting.
- **A right answer counts as evidence for what it needs first.** If a student gets an advanced question right, its prerequisites are treated as secure without testing them. Strong students get a shorter test, and weaker students spend their time on the drill-down.
- **Each skill ends up as Secure, Shaky or Not yet.** Shaky means the student got one of two questions right, or got a question right after using a hint.

## Sizing the diagnostic (`simulate.py`)

`simulate.py` simulates students on the skill map. A student can only usually do a skill if they can do what it needs first; a right answer comes 90% of the time on a known skill and 4% on an unknown one. It compares strategies by how often the report's Start here list matches the student's real priorities.

| Strategy | Questions | Start here matches (strong / average / weak) | Top pick right |
| --- | --- | --- | --- |
| Every skill once | 51 | 53% / 73% / 84% | 79% / 91% / 94% |
| Adaptive, chosen by importance × uncertainty, up to 25 | 20–24 | 50% / 78% / 88% | 69% / 94% / 95% |
| Same, up to 35, stricter stopping | 29–32 | 64% / 77% / 87% | 80% / 92% / 91% |

Plan: about 30 questions at most, chosen one at a time. The next question is the skill where the result is both most uncertain and most important (direct marks + half supported marks). Stop early once every skill is clearly secure or clearly not. Strong students finish in about 20 questions. The figures depend on the simulated students, so tune them with real results.

## The diagnostic page (preview: all five sections, version A)

- **Page:** `diagnostic/index.html`. Add `?preview` to the address to see the teacher panel: why each question was chosen, the accepted answer, each skill's chance of being secure, and buttons to show the report or reset.
- **Questions:** `items.js`: 102 version-A questions, two per skill. Each item tests one skill and belongs to a version (A, B, C, …). A version needs two items per skill. On a retake the page uses a version the student hasn't taken yet, and reuses old ones once all have been taken. Check with `node diagnostic/test.js`.
- **Model:** `estimate.js` runs the probability model from `simulate.py` in the browser. It uses 20,000 imagined students and a fixed seed, so estimates are rebuilt from the stored answers. Questions are chosen like this:
  - every topic in a section gets at least one question, starting with its most advanced skill
  - after that, the next question goes to the skill that is most uncertain × most important
  - each section asks at least half as many questions as it has skills (extra ones go to skills not yet asked), so a confident start can't end a section early
  - the section stops when every skill is below 15% or above 95%, or when it reaches its cap

| Section | Skills (incl. foundations) | Minimum | Cap |
| --- | --- | --- | --- |
| Algebra and functions | 20 | 10 | 10 |
| Coordinate geometry | 5 | 3 | 5 |
| Trigonometry | 7 | 4 | 6 |
| Series, counting and vectors | 9 | 5 | 7 |
| Calculus | 10 | 5 | 8 |

A student who gets everything right answers about 29 questions; one who struggles answers up to 36.
- **During the test:** students enter only their name. There are no hints, no feedback and no timer, and a "Don't know" button. Each question shows the calculator or no-calculator icon.
- **Storage:** one record per student in `localStorage['0606-diagnostic']`. It holds the name, the versions taken, the current attempt (each answer: item, skill, what was typed, right/wrong/partly/don't know) and the previous attempt's verdicts only, for "Last time". Older attempts are not kept.
- **Export:** "Download my results" saves a CSV with one row per skill (name, date, version, section, skill, result, chance, Start here, previous result). It's the same shape a Power Automate flow to Excel would send later.
- **Report:** three traffic-light columns:
  - Strengths, grouped by topic and expandable
  - Top priorities: the top 3, linked to booklet sections
  - Next steps, shown as "After X → Y"

  Below them, "How your skills connect" shows the skill map coloured by the student's own results. Clicking a skill shows what it builds on and leads to, with a link to its booklet section. The map opens on the first top priority.
- **How the report reads the model:**
  - A skill the student was asked directly is judged mainly on those answers. All right can't be a weakness; all wrong or "Don't know" can't be a strength.
  - A skill that wasn't asked is only called weak when its chance of being secure is 35% or less.
  - This stops inference about linked skills from overriding what the student actually showed.

## Tags on the hub

- **Where the data comes from:** each time a section finishes or the report opens, the diagnostic saves `summary` in `localStorage['0606-diagnostic']`. It holds a tag for each tested topic (priority, recommended or secure) and the top priorities and next steps as `{id, name, topic, link}`.
- **What the hub does with it:**
  - **Topic and Foundations rows** get a Priority (red), Recommended (amber) or Secure (green) tag. Once a Priority or Recommended topic's booklet reaches 100%, its tag becomes "✓ Worked on".
  - **A "My priorities" filter chip** shows Priority, then Recommended, then Worked on topics. It's selected by default while any priorities remain.
  - **The diagnostic card** lists the top priorities. Once all their booklets are complete, it suggests taking the diagnostic again.
  - **The blue Start here card:** if the student hasn't opened a booklet yet, it points to the first unfinished top priority, linking straight to its section.

## How the report will balance everything

Each weak skill gets a score: how weak it is × (its direct marks + half its supported marks). Then:

1. **Start here:** weak skills whose own prerequisites are all secure, ranked by score, showing the top 3. A weak foundation scores highly because so much builds on it, so it rises to the top by itself.
2. **Then:** weak skills that are waiting on something in Start here. They're shown as a chain, e.g. F2 Indices → 06a Laws of logarithms → 06b Log equations, so the student can see why the order matters.
3. **Secure:** what the student can already do.

On the hub, topics containing a Start here skill get a **Priority** tag. Topics with skills in Then get **Recommended**, and topics where every skill is secure get **Secure**. The "half its supported marks" factor is a setting that can be tuned once real results come in.

## Papers tagged (22 papers, 1757 marks)

| Series | Papers |
| --- | --- |
| February/March 2025 | 12, 22 |
| May/June 2025 | 11, 12, 13, 21, 22, 23 |
| October/November 2025 | 11, 12, 13, 21, 22, 23 |
| February/March 2026 | 12, 22 (question 7(b) withdrawn, so 22 totals 77) |
| May/June 2026 | 11, 12, 13, 21, 22, 23 |

The file uploaded as the March 2026 Paper 22 mark scheme was actually the February/March 2025 one. Paper 22 was tagged from the question paper alone, so the tags aren't affected.

## Decisions

- **Diagnostic questions are new, written in the same style as the past papers.** The papers set the topic weightings and the style; they aren't copied.
- There are five sections, one per area (algebra and functions, coordinate geometry, trigonometry, series/counting/vectors, calculus), each about 10 minutes long.
- Only parts with a final answer are used, so they can be marked online.
- Each topic gets a priority score: how weak the student was on it multiplied by how many marks it usually carries. The top 3 topics get a **Priority** tag, the next few get **Recommended**, and strong topics get **Secure**.

## Tagging rules

- Each part gets **one main topic**, and only main topics count towards the weightings. Other topics a part relies on are listed alongside.
- Sketching y = |f(x)|, inverses and composites count as **01 Functions**. Modulus equations and inequalities, hidden quadratics (e.g. in x^(1/3)), cubic sketches and graphical inequalities count as **04**.
- Linear law counts as **07**. Solving an equation from the model afterwards, or finding where it's valid, counts as **06**.
- Binomial expansion counts as **12 Series**. Velocity vectors count as **13**. Tangents, normals, small changes, rates of change, stationary points and optimisation count as **14b**. Finding a curve from its derivative, and areas, count as **14c**.
- Trig graphs, identities and equations all count as **10**.

## What the weightings show (22 papers)

| Topic | Share | Per paper | Papers it appears in | Also needed in |
| --- | --- | --- | --- | --- |
| 12 Series | 11.2% | 9.0 | 20/22 | 0 mk |
| 10 Trigonometry | 9.8% | 7.9 | 20/22 | 81 mk |
| 14c Integration | 9.7% | 7.7 | 18/22 | 24 mk |
| 14b Applications of differentiation | 9.0% | 7.2 | 18/22 | 49 mk |
| 01 Functions | 7.2% | 5.7 | 17/22 | 4 mk |
| 06 Logs and exponentials | 6.2% | 5.0 | 15/22 | 147 mk |
| 13 Vectors | 6.0% | 4.8 | 14/22 | 0 mk |
| 14d Kinematics | 5.7% | 4.5 | 12/22 | 3 mk |
| 04 Equations, inequalities and graphs | 5.2% | 4.2 | 19/22 | 43 mk |
| 11 Permutations and combinations | 5.2% | 4.1 | 17/22 | 4 mk |
| 08 Circles | 4.7% | 3.7 | 13/22 | 0 mk |
| 09 Circular measure | 4.5% | 3.6 | 11/22 | 0 mk |
| 07 Straight-line graphs | 4.4% | 3.5 | 13/22 | 86 mk |
| 03 Factors of polynomials | 3.8% | 3.0 | 11/22 | 11 mk |
| 02 Quadratic functions | 3.3% | 2.6 | 12/22 | 57 mk |
| 14a Differentiation | 3.1% | 2.5 | 16/22 | 101 mk |
| 05 Simultaneous equations | 1.0% | 0.8 | 4/22 | 17 mk |

- **12, 10, 14c and 14b** make up about 40% of the marks and appear in almost every paper.
- **06, 07, 14a and 02** are needed in far more marks than they get as main topics: 06 in a further 147 marks, 14a in 101, 07 in 86 and 02 in 57. The priority score should count these hidden uses, so a weak student isn't told one of them is low priority.
- **05** is almost never examined on its own but turns up inside line-and-curve and circle questions.

## Common errors from the examiner reports (useful for hints and wrong-answer checks)

From the May/June 2026, October/November 2025 and February/March 2025 reports:

- **01 Functions:** not rejecting a value outside the domain; ignoring the domain when sketching f and f⁻¹; reflecting in an axis instead of y = x; not seeing that a function is one-one when sketching its inverse.
- **02 Quadratics:** sign errors when completing the square, e.g. (x − ½)² − 6¼ written wrongly.
- **04 Modulus:** forgetting to square the coefficient when squaring both sides (4 in |4x − 1|); inaccurate drawn graphs.
- **06 Logs:** writing log₃ x = 4 as x = 4³ instead of 3⁴; missing the negative root; mixing bases (especially base 25) during change of base.
- **07 and 08 Coordinates:** answers with non-integer coefficients when integers are asked for; using the diameter as the radius; assuming a circle's centre instead of finding it.
- **10 Trig:** mixing up degrees and radians; losing brackets round compound arguments; rejecting valid solutions or missing negative ones in the range; wrong quadrant sign when finding sin or cos from tan.
- **11 P and C:** adding when you should multiply; using combinations where order matters; reading "and" conditions as "or"; not checking that a more restricted count is smaller.
- **12 Series:** setting up a term relationship the wrong way round; using one letter for the first term of both an AP and a GP; forgetting to multiply S₁₀ by 3; factorial slips such as (59 − (r + 1))! written as (60 − r)!.
- **13 Vectors:** wrong direction or sign when forming a vector; not negating a component from a bearing; giving a speed when a velocity vector is asked for; not scaling a direction vector to the right magnitude.
- **14a Differentiation:** wrong product rule (e.g. d/dx of x²e³ˣ as 2x · 3e³ˣ); sign and factor errors differentiating cos 2x; wrong power with the chain rule.
- **14b Applications:** not noticing a quantity is decreasing, so its rate is negative; being unable to find a second derivative.
- **14c Integration:** using a calculator for definite integrals instead of exact working; not using the previous part when a question says "Hence".
- **14d Kinematics:** finding when s is stationary when the question asks about v; assuming a velocity value instead of finding it; finding displacement when distance is asked for; using suvat (not needed on this syllabus).

## Still to build

- The diagnostic page with its five sections, new questions and prerequisite checks.
- Priority, Recommended and Secure tags on the hub, using `topic-weights.json` and the diagnostic results.
