"""Turn tags.txt into paper-tags.json (same layout as aa-sl/diagnostic/paper-tags.json) and check it.

Run from the repository folder:  python3 0580/diagnostic/make_tags.py
"""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
S = json.loads((HERE / 'sections.json').read_text())
codes = {f'{b}.{s}' for grp in ('topics', 'foundations') for b, v in S[grp].items() for s in v['sections']}
papers, cur, bad = {}, None, 0
for line in (HERE / 'tags.txt').read_text().splitlines():
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    if line.startswith('=='):
        key, session, var, pn = [x.strip() for x in line[2:].split('|')]
        cur = papers[f'{session} {var}'] = {'session': session, 'variant': var, 'paper': pn, 'calculator': pn == 'P4', 'parts': []}
        if key == 's26-41':
            cur['note'] = 'Tagged from the mark scheme only; some short items are best guesses.'
        continue
    head, what = [x.strip() for x in line.split(';', 1)]
    q, part, mk, secs = head.split()
    main, *others = secs.split('+')
    for c in [main] + others:
        if c not in codes:
            print('unknown section', c, 'in', line)
            bad += 1
    cur['parts'].append([int(q), '' if part == '-' else part, int(mk), main, others, what])
for k, v in papers.items():
    t = sum(p[2] for p in v['parts'])
    if t != 100:
        print(f'{k} totals {t}')
        bad += 1
out = {'about': "Every question part of the uploaded 0580 Extended past papers (Paper 2 non-calculator, Paper 4 calculator), tagged to the 0580 hub's booklet sections (codes in sections.json). Each part is [question, part, marks, main section, other sections it also uses, what it tests (own words)]. No question text is stored: the papers are not in this repository. Generated from tags.txt by make_tags.py.",
       'papers': papers}
(HERE / 'paper-tags.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
print(len(papers), 'papers,', sum(len(v['parts']) for v in papers.values()), 'parts,', bad, 'problems')
