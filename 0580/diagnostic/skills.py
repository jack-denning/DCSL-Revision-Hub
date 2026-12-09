"""Weight each skill in skill-map.json using the tagged 0580 past papers.

Run from the repository folder:  python3 0580/diagnostic/skills.py
Reads paper-tags.json and skill-map.json, writes skill-weights.json and prints a table.

Past-paper parts are already tagged with a booklet section, which is a skill id, so no matching rules are
needed. A few small sections share a skill (MERGE below).
Papers marked 'variant_of' are left out. Weights are marks per 100-mark paper, averaged over Paper 2 and Paper 4.
- direct: marks in parts whose main section is the skill.
- supports: marks in all the later skills that build on it.
- level: how far the skill sits from the foundations (0 = foundation).
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
MERGE = {'2.powers': '2.rules', '3.ordering': '3.fractions', '4.rounding': '4.calculator', '5.time': '5.rates',
         '7.expand': '7.simplify', '12.continuing': '12.linear', '13.inverse': '13.direct', '14.distance': '14.speed',
         '14.gradient': '14.speed', '15.exponential': '15.sketching', '19.vocabulary': '19.symmetry',
         '19.constructions': '19.bearings', '21.parallel': '21.facts', '23.compound': '23.area', '29.position': '29.column',
         '31.charts': '31.scatter', '30.frequency': '30.single'}

tags = json.loads((HERE / 'paper-tags.json').read_text())
smap = json.loads((HERE / 'skill-map.json').read_text())
skills = {s['id']: s for s in smap['skills']}

for s in skills.values():
    for n in s['needs']:
        if n not in skills:
            sys.exit(f"{s['id']} needs unknown skill {n}")
level = {}
def lvl(i, path=()):
    if i in path:
        sys.exit('Loop in the skill map: ' + ' -> '.join(path + (i,)))
    if i not in level:
        level[i] = 0 if skills[i]['topic'] == 'F' else 1 + max([lvl(n, path + (i,)) for n in skills[i]['needs']] or [0])
    return level[i]
for i in skills:
    lvl(i)

def skill_of(sec):
    if sec in MERGE:
        return MERGE[sec]
    if sec in skills:
        return sec
    b = sec.split('.')[0]
    if b.startswith('F') and b in skills:
        return b
    sys.exit(f'No skill for section {sec}')

papers = {k: v for k, v in tags['papers'].items() if 'variant_of' not in v}
n_papers = len(papers)
direct = {i: 0 for i in skills}
examples = {i: [] for i in skills}
for k, v in papers.items():
    for q, part, mk, main, others, desc in v['parts']:
        sid = skill_of(main)
        if sid is None:
            continue
        direct[sid] += mk
        if len(examples[sid]) < 4 and desc not in examples[sid]:
            examples[sid].append(desc)

children = {i: [] for i in skills}
for s in skills.values():
    for n in s['needs']:
        children[n].append(s['id'])
def later(i, seen=None):
    seen = set() if seen is None else seen
    for c in children[i]:
        if c not in seen:
            seen.add(c)
            later(c, seen)
    return seen

out = {}
for i in skills:
    lat = later(i)
    out[i] = {'level': level[i], 'direct': round(direct[i] / n_papers, 2),
              'supports': round(sum(direct[j] for j in lat) / n_papers, 2),
              'unlocks': sorted(children[i]), 'later': len(lat), 'examples': examples[i]}
(HERE / 'skill-weights.json').write_text(json.dumps({'papers': n_papers, 'skills': out}, indent=2, ensure_ascii=False) + '\n')

print(f"{'Skill':<52}{'Lvl':>4}{'Direct':>8}{'Supports':>10}{'Later':>7}")
for i in skills:
    o = out[i]
    print(f"{i + ' ' + skills[i]['name']:<52}{o['level']:>4}{o['direct']:>8}{o['supports']:>10}{o['later']:>7}")
print('Total direct per paper:', round(sum(direct.values()) / n_papers, 1))
