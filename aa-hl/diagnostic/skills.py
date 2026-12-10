"""Weight each skill in skill-map.json using the tagged AA HL past papers.

Run from the repository folder:  python3 aa-hl/diagnostic/skills.py
Reads paper-tags.json and skill-map.json, writes skill-weights.json and prints a table.

Past-paper parts are already tagged with a booklet section, which is a skill id, so no matching rules are
needed. A few small sections share a skill (MERGE below, which includes the AA SL merges); proofs can't be
tested online and are left out. Papers marked 'variant_of' are left out.
Weights are marks per exam session (Paper 1 + Paper 2 + Paper 3 = 275 marks).
- direct: marks in parts whose main section is the skill.
- supports: marks in all the later skills that build on it.
- level: how far the skill sits from the foundations (0 = foundation).
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
MERGE = {'1.standard': '1.exponents', '3.expansions': '3.terms', '3.proof': None, '8.angles': '8.rightangled',
         '11.technology': '11.modelling', '12.sampling': '12.boxplots', '13.changes': '13.averages',
         '16.properties': '16.probabilities', '16.standardise': '16.unknown', '17.limit': '17.differentiating',
         'H4.induction': None, 'H4.contradiction': None, 'H7.polynomial': 'H7.modulus', 'H13.principles': 'H13.limits',
         'H15.yaxis': 'H15.yvolumes', 'H17.limits': 'H17.standard'}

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
    if b.startswith('B') and b in skills:
        return b
    sys.exit(f'No skill for section {sec}')

papers = {k: v for k, v in tags['papers'].items() if 'variant_of' not in v}
n_papers = len({(v['session'], v['zone']) for v in papers.values()})  # exam sessions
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
(HERE / 'skill-weights.json').write_text(json.dumps({'sessions': n_papers, 'papers': len(papers), 'skills': out}, indent=2, ensure_ascii=False) + '\n')

print(f"{'Skill':<52}{'Lvl':>4}{'Direct':>8}{'Supports':>10}{'Later':>7}")
for i in skills:
    o = out[i]
    print(f"{i + ' ' + skills[i]['name']:<52}{o['level']:>4}{o['direct']:>8}{o['supports']:>10}{o['later']:>7}")
print('Total direct per session (of 275):', round(sum(direct.values()) / n_papers, 1))
