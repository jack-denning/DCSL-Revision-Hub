"""How many marks each booklet and section gets across the tagged AA HL past papers.

Run from the repository folder:  python3 aa-hl/diagnostic/weights.py
Reads paper-tags.json and sections.json, writes topic-weights.json and prints a table.
Booklets are the HL booklets H1-H17, the AA SL topic booklets (the SL core, which HL papers
also examine) and the bridging booklets B1-B10. Weightings use each part's main section only,
and leave out any paper marked 'variant_of' (none so far).
"""
import json
import pathlib
from collections import defaultdict

HERE = pathlib.Path(__file__).parent
tags = json.loads((HERE / 'paper-tags.json').read_text())
S = json.loads((HERE / 'sections.json').read_text())
PAPERS = ('P1', 'P2', 'P3')
FULL = {'P1': 110, 'P2': 110, 'P3': 55}

papers = {k: v for k, v in tags['papers'].items() if 'variant_of' not in v}
for k, v in tags['papers'].items():
    tot = sum(p[2] for p in v['parts'])
    assert tot == FULL[v['paper']], f'{k} totals {tot}, not {FULL[v["paper"]]}'

zero = lambda: {p: 0 for p in PAPERS}
book = defaultdict(zero)
sect = defaultdict(zero)
also = defaultdict(int)
appears = defaultdict(set)
n = zero()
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

GROUPS = [('hl', 'HL'), ('topics', 'SL core'), ('foundations', 'Bridging')]
names = {}
group_of = {}
order = []
for g, label in GROUPS:
    for b, v in S[g].items():
        names[b] = v['name']
        group_of[b] = label
        order.append(b)

total = sum(FULL[p] * n[p] for p in PAPERS)
out = {'papers': dict(n), 'variants_left_out': [k for k, v in tags['papers'].items() if 'variant_of' in v],
       'booklets': {}, 'sections': {}}
for b in order:
    m = book.get(b, zero())
    allm = sum(m.values())
    row = {'name': names[b], 'group': group_of[b], 'marks': allm}
    for p in PAPERS:
        row['marks_' + p] = m[p]
    row['share'] = round(allm / total, 4)
    for p in PAPERS:
        row['per_' + p] = round(m[p] / max(1, n[p]), 1)
    row['papers_with_topic'] = len(appears.get(b, ()))
    row['marks_also_used_in'] = also.get(b, 0)
    out['booklets'][b] = row
for code in sorted(sect, key=lambda c: (order.index(c.split('.')[0]), c)):
    m = sect[code]
    row = {}
    for p in PAPERS:
        row['marks_' + p] = m[p]
    for p in PAPERS:
        row['per_paper_' + p] = round(m[p] / max(1, n[p]), 2)
    out['sections'][code] = row
(HERE / 'topic-weights.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')

N = len(papers)
print(f"{n['P1']} Paper 1s, {n['P2']} Paper 2s, {n['P3']} Paper 3s ({N} papers)")
print(f"{'Booklet':<66}{'P1':>7}{'P2':>7}{'P3':>7}{'Share':>8}{'Papers':>9}{'Also':>9}")
for g, label in GROUPS:
    bs = [b for b in order if group_of[b] == label]
    print(f'--- {label}: {sum(out["booklets"][b]["marks"] for b in bs) / total * 100:.1f}% of all marks')
    for b in sorted(bs, key=lambda b: -out['booklets'][b]['marks']):
        t = out['booklets'][b]
        if not t['marks'] and not t['marks_also_used_in']:
            continue
        print(f"{(b + ' ' + t['name'])[:65]:<66}{t['per_P1']:>7}{t['per_P2']:>7}{t['per_P3']:>7}"
              f"{t['share'] * 100:>7.1f}%{t['papers_with_topic']:>6}/{N}{t['marks_also_used_in']:>6} mk")
