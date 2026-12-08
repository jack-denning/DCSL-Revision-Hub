"""How many marks each AA SL booklet and section gets across the tagged past papers.

Run from the repository folder:  python3 aa-sl/diagnostic/weights.py
Reads paper-tags.json and sections.json, writes topic-weights.json and prints a table.
Weightings use each part's main section only, and leave out papers marked 'variant_of'
(the same paper as another zone with different numbers).
"""
import json
import pathlib
from collections import defaultdict

HERE = pathlib.Path(__file__).parent
tags = json.loads((HERE / 'paper-tags.json').read_text())
S = json.loads((HERE / 'sections.json').read_text())

papers = {k: v for k, v in tags['papers'].items() if 'variant_of' not in v}
for k, v in tags['papers'].items():
    tot = sum(p[2] for p in v['parts'])
    assert tot == 80, f'{k} totals {tot}, not 80'

book = defaultdict(lambda: {'P1': 0, 'P2': 0})
sect = defaultdict(lambda: {'P1': 0, 'P2': 0})
also = defaultdict(int)
appears = defaultdict(set)
n = {'P1': 0, 'P2': 0}
for k, v in papers.items():
    pn = v['paper']
    n[pn] += 1
    for q, part, mk, main, others, what in v['parts']:
        b = main.split('.')[0]
        book[b][pn] += mk
        sect[main][pn] += mk
        appears[b].add(k)
        for o in others:
            also[o.split('.')[0]] += mk

total = {pn: 80 * n[pn] for pn in n}
out = {'papers': {'P1': n['P1'], 'P2': n['P2']}, 'variants_left_out': [k for k, v in tags['papers'].items() if 'variant_of' in v],
       'booklets': {}, 'sections': {}}
order = list(S['topics']) + list(S['foundations'])
for b in order:
    name = (S['topics'].get(b) or S['foundations'][b])['name']
    m = book.get(b, {'P1': 0, 'P2': 0})
    allm = m['P1'] + m['P2']
    out['booklets'][b] = {
        'name': name,
        'marks': allm, 'marks_P1': m['P1'], 'marks_P2': m['P2'],
        'share': round(allm / (total['P1'] + total['P2']), 4),
        'per_P1': round(m['P1'] / max(1, n['P1']), 1), 'per_P2': round(m['P2'] / max(1, n['P2']), 1),
        'papers_with_topic': len(appears.get(b, ())),
        'marks_also_used_in': also.get(b, 0),
    }
for code in sorted(sect, key=lambda c: (order.index(c.split('.')[0]), c)):
    m = sect[code]
    out['sections'][code] = {'marks_P1': m['P1'], 'marks_P2': m['P2'], 'per_paper_P1': round(m['P1'] / max(1, n['P1']), 2),
                             'per_paper_P2': round(m['P2'] / max(1, n['P2']), 2)}
(HERE / 'topic-weights.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')

N = len(papers)
print(f"{n['P1']} Paper 1s and {n['P2']} Paper 2s ({N} papers; variants left out: {', '.join(out['variants_left_out'])})")
print(f"{'Booklet':<62}{'P1/paper':>9}{'P2/paper':>9}{'Share':>8}{'In papers':>11}{'Also used':>11}")
for b in sorted(out['booklets'], key=lambda b: -out['booklets'][b]['marks']):
    t = out['booklets'][b]
    if not t['marks'] and not t['marks_also_used_in']:
        continue
    print(f"{b + ' ' + t['name']:<62}{t['per_P1']:>9}{t['per_P2']:>9}{t['share'] * 100:>7.1f}%{t['papers_with_topic']:>8}/{N}{t['marks_also_used_in']:>8} mk")
