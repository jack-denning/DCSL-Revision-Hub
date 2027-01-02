"""Build the AA SL Learn units (aa-sl/learn/*.js) from specs_learn_u*.py.

Run from the repository folder:  python3 aa-sl/tools/build_learn.py
Then:                            node aa-sl/tools/test_learn.js   (also looks for overlaps with the revision questions)

A unit has lessons in the order of the department's scheme of work, then a unit check. A lesson has: the key ideas, an example that
students step through (each step asks a question first), one guided question whose steps open one at a time, and practice questions.
learn-unit.html shows a unit with shared/ui.js, as if it were a booklet with learn: true. Helpers for writing lessons: learn_dsl.py.
Question ids are made from the lesson id, so adding a lesson never moves a student's saved answers. Add new questions at the end of a lesson.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
SITE = HERE.parent
sys.path.insert(0, str(HERE))
from build import ENGINE_KEYS, graphs_js, note_html, value  # noqa: E402
import specs_learn_u1, specs_learn_u2, specs_learn_u3, specs_learn_u4  # noqa: E402,E401

UNITS = [m.UNIT for m in (specs_learn_u1, specs_learn_u2, specs_learn_u3, specs_learn_u4)]
# the rest of the SL scheme of work, shown as "Coming soon"
LATER = [(5, 'Calculus', 'calc'), (6, 'Quadratics and transformations', 'fun'), (7, 'Uses of differentiation', 'calc'), (8, 'Number and proof', 'num'),
         (9, 'Rational functions', 'fun'), (10, 'Trigonometry', 'geo'), (11, 'Further derivatives and integration', 'calc'), (12, 'Probability distributions', 'stat')]
KEEP = ENGINE_KEYS | {'simplest', 'approx', 'hint', 'why', 'g', 'ph', 'showStep'}
topics = (SITE / 'topics.js').read_text()
NAMES = dict(re.findall(r"\{ id: '(\w+)', num: '\w+', name: '([^']+)'", topics))
LESSONS = {(u['id'], l['id']): l for u in UNITS for l in u['lessons']}
bad = checks = 0


def part(p, lab, where):
    global bad, checks
    p = dict(p)
    w = p.pop('w', None)
    if w: p['wrong'] = w
    if 'chk' in p:
        checks += 1
        got = p.get('chkv', value(p['a'])) if p['t'] == 'num' else None
        if got is None or abs(got - p['chk']) > 1e-6 * max(1, abs(got)) or abs(value(p['a']) - p['chk']) > 1e-6 * max(1, abs(p['chk'])):
            print('CHECK FAILED', where, lab, p['a'], p['chk']); bad += 1
    unknown = set(p) - KEEP - {'t', 'q', 'show', 'web', 'chk', 'chkv'}
    if unknown: sys.exit(f'{where}: unknown keys {unknown}')
    q = p['q'] + ((' ' if p['q'] else '') + p['web'] if p.get('web') else '')
    return {'l': lab, 'q': q, **{k: v for k, v in p.items() if k in KEEP}, 'show': p['show']}


def question(q, qid, n, where, guided=False, frm=None):
    ps = q['parts']
    labs = [''] if len(ps) == 1 else [str(i + 1) for i in range(len(ps))] if guided else [chr(97 + i) for i in range(len(ps))]
    stem = q['stem'] + (' ' + q['web'] if q.get('web') else '')
    d = {'id': qid, 'n': n, 'stem': stem, 'calc': q['calc'], 'hint': q['hint'], 'parts': [part(p, l, where) for p, l in zip(ps, labs)]}
    for k in ('graph', 'fig'):
        if q.get(k): d[k] = q[k]
    if guided: d['guided'] = True
    if frm: d['from'] = frm
    return d


def link(tid, sec=''):
    return f'<a href="booklet.html?t={tid}{"#" + sec if sec else ""}">{tid} {NAMES[tid]}</a>'


def unit_js(u):
    secs, graphs = [], {}
    for i, l in enumerate(u['lessons'], 1):
        graphs.update(l['graphs'])
        qs = [question(l['guided'], l['id'] + '-g', '', f"{u['id']} {l['id']} guided", True)]
        qs += [question(q, f"{l['id']}-{n}", n, f"{u['id']} {l['id']} Q{n}") for n, q in enumerate(l['practice'], 1)]
        s = {'id': l['id'], 'tab': l['tab'], 'num': str(i), 'title': l['title'], 'note': note_html(l['note']), 'examples': [l['example']], 'qs': qs}
        if l['before']: s['intro'] = 'Need a reminder first? ' + ' '.join(link(b) for b in l['before'])
        if l['later']: s['outro'] = 'When you revise this later: ' + ' '.join(link(*b) for b in l['later'])
        secs.append(s)
    qs = []
    for n, (src, q) in enumerate(u['check'], 1):
        uid, lid = src.split('#') if '#' in src else (u['id'], src)
        t = LESSONS[uid, lid]['title'] + ('' if uid == u['id'] else f' (Unit {uid[1:]})')
        qs.append(question(q, f'check-{uid}-{lid}', n, f"{u['id']} check Q{n}", frm={'href': f'#{lid}' if uid == u['id'] else f'learn-unit.html?u={uid}#{lid}', 'name': t}))
    secs.append({'id': 'check', 'tab': 'Unit check', 'num': '✓', 'title': f"Unit {u['num']} check", 'isCheck': True,
                 'note': '<div class="kp">One question on each lesson' + (', and some from earlier units' if u['num'] > 1 else '') + '. Answer them all, then press Check answers to see which lessons to look at again.</div>', 'qs': qs})
    for s in secs:
        for q in s['qs']:
            for p in q['parts']:
                if p['t'] == 'graph' and p['g'] not in graphs: sys.exit(f"{u['id']}: no graph {p['g']}")
    w = {'id': u['id'], 'learn': True, 'topic': u['name'], 'num': f"Unit {u['num']}", 'keys': u['keys'], 'sections': secs}
    return secs, (f"/* AA SL Learn Unit {u['num']}: generated by aa-sl/tools/build_learn.py from specs_learn_u{u['num']}.py */\n"
                  f"const WORKSHEET = {json.dumps(w, indent=1, ensure_ascii=False)};\nconst GRAPHS = {graphs_js(graphs)};\n")


out, rows = {}, []
for u in UNITS:
    secs, js = unit_js(u)
    out[u['id']] = js
    refs = {l['id']: l['refs'] for l in u['lessons']}
    rows.append({'id': u['id'], 'num': u['num'], 'name': u['name'], 'area': u['area'], 'lessons': [
        {'id': s['id'], 'title': s['title'], 'refs': refs.get(s['id'], ''), 't': sum(len(q['parts']) for q in s['qs'])} for s in secs]})
if bad: sys.exit(f'{bad} checks failed')
rows += [{'id': f'U{n}', 'num': n, 'name': name, 'area': a, 'lessons': []} for n, name, a in LATER]
for k, js in out.items(): (SITE / 'learn' / f'{k}.js').write_text(js)
(SITE / 'learn' / 'units.js').write_text('/* AA SL Learn units in teaching order: generated by aa-sl/tools/build_learn.py */\nconst UNITS = ' + json.dumps(rows, indent=1, ensure_ascii=False) + ';\n')
print(f"{checks} number checks passed;", ', '.join(f"{r['id']}: {len(r['lessons']) - 1} lessons, {sum(l['t'] for l in r['lessons'])} parts" for r in rows if r['lessons']))
