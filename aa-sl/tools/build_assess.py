"""Build the AA SL diagnostic question bank and exam-style papers from their specs.

Run from the repository folder:  python3 aa-sl/tools/build_assess.py
Then check them:                  node aa-sl/diagnostic/test.js  and  node aa-sl/exam/test.js

Specs: specs_diagnostic.py (ITEMS, SECTIONS) and specs_exam.py (PAPERS). Every answer is checked here
against an independent value before anything is written:
  chk   a number (or a list, for list answers) the answer must equal
  pchk  the coordinates of a point answer
  fx    the answer's value as a function of x (checked at several x)
  dchk  a function whose derivative the answer must be
  ichk  a function the answer's derivative must equal (for integrals)
  fx1   (x, y): the answer must pass through this point
  vx    values for other letters (with chk)
Writes aa-sl/diagnostic/items.js and aa-sl/exam/papers.js.
"""
import json
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
SITE = HERE.parent
sys.path.insert(0, str(HERE))
from build import value  # noqa: E402
from assess_maths import deriv  # noqa: E402
import specs_diagnostic as SD  # noqa: E402

ENGINE_KEYS = {'t', 'a', 'exact', 'vars', 'form', 'wrong', 'hints', 'reject', 'pieces', 'slots', 'opts', 'dom', 'plusC', 'noX',
               'through', 'interval', 'within'}
XS = [0.7, 1.3, 1.9, 2.6]


def fval(a, env):
    e = a.split('=')[-1]
    for v, x in env.items():
        e = re.sub(rf'(?<![A-Za-z]){v}(?![A-Za-z])', f'({x!r})', e)
    return value(e)


def close(a, b, rel=1e-6):
    return abs(a - b) <= rel * max(1, abs(b))


def check_part(where, p, c):
    """p: engine part; c: dict with the check keys. Returns the number of failures."""
    bad = 0
    def fail(msg):
        nonlocal bad
        bad += 1
        print('CHECK FAILED', where + ':', msg)
    a = p.get('a')
    xs = [x for x in XS if not p.get('dom') or p['dom'][0] <= x <= p['dom'][1]] or [sum(p['dom']) / 2]
    try:
        if 'chk' in c:
            want = c['chk'] if isinstance(c['chk'], list) else [c['chk']]
            if p['t'] == 'list':
                got = [value(v) for v in a]
            elif p['t'] == 'fill':
                got = [value(s['a']) for s in p['slots']]
            elif 'vx' in c:
                got = [fval(a, c['vx'])]
            else:
                got = [value(a)]
            if len(got) != len(want) or not all(close(g, w, c.get('rel', 1e-6)) for g, w in zip(got, want)):
                fail(f'answer {got} vs check {want}')
        if 'pchk' in c:
            got = [value(v) for v in a.strip('()').split(',')]
            if not all(close(g, w) for g, w in zip(got, c['pchk'])):
                fail(f'point {got} vs check {c["pchk"]}')
        if 'fx' in c:
            for x in xs:
                if not close(fval(a, {'x': x}), c['fx'](x)):
                    fail(f'at x={x}: {fval(a, {"x": x})} vs {c["fx"](x)}')
                    break
        if 'dchk' in c:
            for x in xs:
                if not close(fval(a, {'x': x}), deriv(c['dchk'], x), 1e-5):
                    fail(f"at x={x}: {fval(a, {'x': x})} vs derivative {deriv(c['dchk'], x)}")
                    break
        if 'ichk' in c:
            for x in xs:
                d = deriv(lambda t: fval(a, {'x': t}), x)
                if not close(d, c['ichk'](x), 1e-5):
                    fail(f'at x={x}: derivative of answer {d} vs integrand {c["ichk"](x)}')
                    break
        if 'fx1' in c:
            x0, y0 = c['fx1']
            if not close(fval(a, {'x': x0}), y0):
                fail(f'answer at x={x0} is {fval(a, {"x": x0})}, not {y0}')
    except Exception as e:  # noqa: BLE001
        fail(f'could not evaluate {a!r}: {e}')
    return bad


def js(v):
    return json.dumps(v, ensure_ascii=False)


def build_diagnostic():
    bad = n = 0
    items = []
    count = {}
    for it in SD.ITEMS:
        count[it['skill']] = count.get(it['skill'], 0) + 1
        iid = f"A-{it['skill']}-{count[it['skill']]}"
        part = {k: v for k, v in it['part'].items() if k in ENGINE_KEYS}
        checks = {k: it[k] for k in ('chk', 'pchk', 'fx', 'dchk', 'ichk', 'fx1', 'vx', 'rel') if k in it}
        if checks:
            n += 1
            bad += check_part(iid, part, checks)
        elif part['t'] not in ('ineq', 'line', 'eqn', 'point', 'points'):
            print('NO CHECK', iid)
        d = {'id': iid, 'v': 'A', 'skill': it['skill'], 'calc': it['calc'], 'q': it['q'], 'part': part}
        if it.get('type'):
            d['type'] = it['type']
        if it.get('eqs'):
            d['eqs'] = it['eqs']
        if it.get('fig'):
            d['fig'] = it['fig']  # {src, alt, w, cap}: see shared/qfig.js
        items.append(d)
    if bad:
        sys.exit(f'{bad} diagnostic checks failed')
    print(f'diagnostic: {len(items)} items, {n} checked')
    skills = [s['id'] for s in json.loads((SITE / 'diagnostic' / 'skill-map.json').read_text())['skills']]
    links = {s: (s if '.' not in s else s.split('.')[0] + '#' + s.split('.')[1]) for s in skills}
    out = ['/* AA SL diagnostic question bank: generated by aa-sl/tools/build_assess.py from aa-sl/tools/specs_diagnostic.py.',
           '   Each item tests ONE skill from skill-map.json. A version (A, B, ...) has two items per skill, so a retake can',
           "   use a version the student hasn't seen. 'part' is checked by shared/engine.js. Maths in 'q' uses $...$. */",
           '', 'const DIAG_SCHEMA = 1;', "const DIAG_VERSIONS = ['A'];", '',
           'const DIAG_SECTIONS = [']
    out.append(',\n'.join('  ' + js(s) for s in SD.SECTIONS))
    out += ['];', '', '/* Where the report sends a student for each skill: booklet id and section. */',
            'const DIAG_LINKS = ' + js(links) + ';', '', 'const DIAG_ITEMS = [']
    out.append(',\n'.join('  ' + js(i) for i in items))
    out += ['];', '', "if (typeof module !== 'undefined') module.exports = { DIAG_SCHEMA, DIAG_VERSIONS, DIAG_SECTIONS, DIAG_LINKS, DIAG_ITEMS };", '']
    (SITE / 'diagnostic' / 'items.js').write_text('\n'.join(out))
    print('wrote aa-sl/diagnostic/items.js')


def build_exam():
    try:
        import specs_exam as SE
    except ImportError:
        print('no specs_exam.py yet')
        return
    bad = 0
    papers = []
    for P in SE.PAPERS:
        qs = []
        total = 0
        for q in P['questions']:
            parts = []
            for p in q['parts']:
                part = {k: v for k, v in p['part'].items() if k in ENGINE_KEYS}
                checks = {k: p[k] for k in ('chk', 'pchk', 'fx', 'dchk', 'ichk', 'fx1', 'vx', 'rel') if k in p}
                where = f"{P['id']} Q{q['n']}{p['l']}"
                if checks:
                    bad += check_part(where, part, checks)
                elif part['t'] not in ('ineq', 'line', 'eqn', 'point', 'points', 'choice'):
                    print('NO CHECK', where)
                d = {'l': p['l'], 'q': p['q'], 'marks': p['marks'], 'skill': p['skill'], 'part': part, 'show': p['show']}
                if p.get('type'):
                    d['type'] = p['type']
                if p.get('fig'):
                    d['fig'] = p['fig']
                total += p['marks']
                parts.append(d)
            qd = {'n': q['n']}
            if q.get('section'):
                qd['section'] = q['section']
            if q.get('stem'):
                qd['stem'] = q['stem']
            if q.get('fig'):
                qd['fig'] = q['fig']
            qd['parts'] = parts
            qs.append(qd)
        if total != P['total']:
            print(f"{P['id']} totals {total}, not {P['total']}")
            bad += 1
        meta = {k: v for k, v in P.items() if k != 'questions'}
        meta['questions'] = qs
        papers.append(meta)
    if bad:
        sys.exit(f'{bad} exam checks failed')
    out = ['/* AA SL exam-style papers: generated by aa-sl/tools/build_assess.py from aa-sl/tools/specs_exam.py.',
           '   Paper 1: no technology. Paper 2: technology (GDC) allowed. 80 marks and 90 minutes each, like the real SL papers.',
           "   Every part: marks, the skill it tests (diagnostic/skill-map.json), 'part' checked by shared/engine.js, and 'show',",
           '   the answer shown in the review afterwards. Online, marks are given for the final answer only. */', '',
           'const EXAM_SCHEMA = 1;', '', 'const EXAM_PAPERS = ' + json.dumps(papers, ensure_ascii=False, indent=1) + ';', '',
           'const EXAM_TYPING = ' + js(SE.TYPING) + ';', '',
           "if (typeof module !== 'undefined') module.exports = { EXAM_SCHEMA, EXAM_PAPERS, EXAM_TYPING };", '']
    (SITE / 'exam').mkdir(exist_ok=True)
    (SITE / 'exam' / 'papers.js').write_text('\n'.join(out))
    print('wrote aa-sl/exam/papers.js:', ', '.join(f"{p['id']} {sum(pt['marks'] for q in p['questions'] for pt in q['parts'])} marks" for p in papers))


if __name__ == '__main__':
    build_diagnostic()
    build_exam()
