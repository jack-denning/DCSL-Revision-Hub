"""Build the AA HL diagnostic question bank from its specs.

Run from the repository folder:  python3 aa-hl/tools/build_assess.py
Then check it:                    node aa-hl/diagnostic/test.js

The bank is the new HL items (aa-hl/tools/specs_diagnostic.py: ITEMS and SECTIONS) plus the AA SL items for the
SL-core and bridging skills (aa-sl/tools/specs_diagnostic.py), so a student's HL diagnostic covers the whole course.
Every answer is checked here against an independent value before anything is written:
  chk   a number, complex number or list the answer must equal (lists in any order)
  pchk  the coordinates of a point answer (2D or 3D)
  fx    the answer's value as a function of x (checked at several x)
  dchk  a function whose derivative the answer must be
  ichk  a function the answer's derivative must equal (for integrals)
  fx1   (x, y): the answer must pass through this point
  vx    values for other letters (with chk)
Writes aa-hl/diagnostic/items.js.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
SITE = HERE.parent
ROOT = SITE.parent
sys.path.insert(0, str(HERE))
from build import value, vec_value  # noqa: E402
import specs_diagnostic as HD  # noqa: E402
sys.path.insert(1, str(ROOT / 'aa-sl' / 'tools'))
from assess_maths import deriv  # noqa: E402
import importlib.util  # noqa: E402
_spec = importlib.util.spec_from_file_location('sl_specs_diagnostic', ROOT / 'aa-sl' / 'tools' / 'specs_diagnostic.py')
SL = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(SL)

ENGINE_KEYS = {'t', 'a', 'exact', 'vars', 'form', 'wrong', 'hints', 'reject', 'pieces', 'slots', 'opts', 'dom', 'plusC', 'noX',
               'through', 'interval', 'within', 'pm', 'par', 'principal', 'f', 'ydom', 'approx'}
XS = [0.7, 1.3, 1.9, 2.6]
NO_CHECK_OK = ('ineq', 'ineqs', 'line', 'eqn', 'point', 'points', 'vline', 'plane', 'ode')


def fval(a, env):
    e = a.split('=')[-1]
    for v, x in env.items():
        e = re.sub(rf'(?<![A-Za-z]){v}(?![A-Za-z])', f'({x!r})', e)
    return value(e)


def close(a, b, rel=1e-6):
    return abs(a - b) <= rel * max(1, abs(b))


def same_multiset(got, want, rel):
    left = list(want)
    for g in got:
        k = next((i for i, w in enumerate(left) if close(g, w, rel)), None)
        if k is None:
            return False
        left.pop(k)
    return not left


def check_part(where, p, c):
    """p: engine part; c: dict with the check keys. Returns the number of failures."""
    bad = 0

    def fail(msg):
        nonlocal bad
        bad += 1
        print('CHECK FAILED', where + ':', msg)
    a = p.get('a')
    rel = c.get('rel', 1e-6)
    xs = [x for x in XS if not p.get('dom') or p['dom'][0] <= x <= p['dom'][1]] or [sum(p['dom']) / 2]
    try:
        if 'chk' in c:
            want = c['chk'] if isinstance(c['chk'], list) else [c['chk']]
            if p['t'] in ('list', 'cplx') and isinstance(a, list):
                got = [value(v) for v in a]
            elif p['t'] == 'vec':
                got = vec_value(a)
            elif p['t'] == 'fill':
                got = [value(s['a']) for s in p['slots']]
            elif 'vx' in c:
                got = [fval(a, c['vx'])]
            else:
                got = [value(a)]
            ok = same_multiset(got, want, rel) if (p['t'] in ('list', 'cplx') and isinstance(a, list)) else \
                (len(got) == len(want) and all(close(g, w, rel) for g, w in zip(got, want)))
            if not ok:
                fail(f'answer {got} vs check {want}')
        if 'pchk' in c:
            got = [value(v) for v in a.strip('()').split(',')]
            if len(got) != len(c['pchk']) or not all(close(g, w) for g, w in zip(got, c['pchk'])):
                fail(f'point {got} vs check {c["pchk"]}')
        if 'fx' in c:
            for x in xs:
                if not close(fval(a, {'x': x}), c['fx'](x), rel):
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
    smap = json.loads((SITE / 'diagnostic' / 'skill-map.json').read_text())['skills']
    skills = [s['id'] for s in smap]
    in_sections = set()
    for sec in HD.SECTIONS:
        in_sections.update(sec['skills'] + sec['core'] + sec['found'])
    missing = [s for s in skills if s not in in_sections]
    if missing:
        sys.exit(f'skills in no section: {missing}')
    sl_items = [it for it in SL.ITEMS if not it['skill'].startswith('H')]
    bad = n = 0
    items = []
    count = {}
    for src, it in [('SL', i) for i in sl_items] + [('HL', i) for i in HD.ITEMS]:
        if it['skill'] not in skills:
            sys.exit(f"item for unknown skill {it['skill']}")
        count[it['skill']] = count.get(it['skill'], 0) + 1
        iid = f"A-{it['skill']}-{count[it['skill']]}"
        part = {k: v for k, v in it['part'].items() if k in ENGINE_KEYS}
        checks = {k: it[k] for k in ('chk', 'pchk', 'fx', 'dchk', 'ichk', 'fx1', 'vx', 'rel') if k in it}
        if checks:
            n += 1
            bad += check_part(iid, part, checks)
        elif part['t'] not in NO_CHECK_OK:
            print('NO CHECK', iid)
        d = {'id': iid, 'v': 'A', 'skill': it['skill'], 'calc': it['calc'], 'q': it['q'], 'part': part}
        if it.get('type'):
            d['type'] = it['type']
        if it.get('eqs'):
            d['eqs'] = it['eqs']
        if it.get('fig'):
            d['fig'] = it['fig']
        items.append(d)
    if bad:
        sys.exit(f'{bad} diagnostic checks failed')
    print(f'diagnostic: {len(items)} items ({len(sl_items)} from AA SL, {len(HD.ITEMS)} HL), {n} checked')
    links = {s: (s if '.' not in s else s.split('.')[0] + '#' + s.split('.')[1]) for s in skills}
    out = ['/* AA HL diagnostic question bank: generated by aa-hl/tools/build_assess.py from aa-hl/tools/specs_diagnostic.py',
           '   (the HL items) and aa-sl/tools/specs_diagnostic.py (the SL-core and bridging items).',
           '   Each item tests ONE skill from skill-map.json. A version (A, B, ...) has two items per skill, so a retake can',
           "   use a version the student hasn't seen. 'part' is checked by shared/engine.js. Maths in 'q' uses $...$.",
           "   Sections: 'skills' are the HL skills (each HL booklet gets at least one question), 'core' the SL skills,",
           "   'found' the bridging foundations. */",
           '', 'const DIAG_SCHEMA = 1;', "const DIAG_VERSIONS = ['A'];", '',
           'const DIAG_SECTIONS = [']
    out.append(',\n'.join('  ' + js(s) for s in HD.SECTIONS))
    out += ['];', '',
            "/* Where the report sends a student for each skill: booklet id and section. Booklets H1-H17 are on the HL pages;",
            '   the SL topics and bridging booklets B1-B10 are on the SL pages (../aa-sl/booklet.html). */',
            'const DIAG_LINKS = ' + js(links) + ';', '', 'const DIAG_ITEMS = [']
    out.append(',\n'.join('  ' + js(i) for i in items))
    out += ['];', '', "if (typeof module !== 'undefined') module.exports = { DIAG_SCHEMA, DIAG_VERSIONS, DIAG_SECTIONS, DIAG_LINKS, DIAG_ITEMS };", '']
    (SITE / 'diagnostic' / 'items.js').write_text('\n'.join(out))
    print('wrote aa-hl/diagnostic/items.js')


if __name__ == '__main__':
    build_diagnostic()
