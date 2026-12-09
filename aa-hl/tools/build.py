"""Build the AA HL online booklets (aa-hl/booklets/*.js) from the specs in this folder.

Run from the repository folder:  python3 aa-hl/tools/build.py
Then check them:                  node aa-hl/tools/test.js

The printable PDFs are the department's own AA HL revision booklets (H1-H17), copied into aa-hl/pdfs/;
this script only writes the web versions. The spec format is the same as aa-sl/tools/build.py:
text fields use $...$ for maths and <b>...</b> for bold; 'rows' and 'show' are LaTeX without $
(except for 'self' parts, whose 'show' is text with $...$). 'chk' is an independent check of the answer:
a number (or complex number) for num/cplx/expr-free answers, a list for list, vec and point3 answers.
HL answer types (see shared/engine.js): cplx (complex numbers, form 'cart' / 'polar' / 'euler'), vec (2D or 3D),
point3, vline (lines in 3D), plane, ode (general solutions of dy/dx = f(x, y)).
"""
import json
import cmath
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
SITE = HERE.parent
sys.path.insert(0, str(HERE))
import importlib  # noqa: E402
TOPIC_BOOKLETS = []
for _m in ['specs_h1_4', 'specs_h5_8', 'specs_h9_12', 'specs_h13_17']:
    try:
        TOPIC_BOOKLETS += importlib.import_module(_m).BOOKLETS
    except ModuleNotFoundError as e:
        if e.name != _m:
            raise

COURSE = 'Mathematics: analysis and approaches HL'
ENGINE_KEYS = {'t', 'a', 'exact', 'vars', 'form', 'wrong', 'hints', 'reject', 'pieces', 'slots', 'opts', 'dom', 'plusC', 'noX', 'letter', 'wrongs', 'through', 'interval', 'within',
               'pm', 'par', 'principal', 'f', 'ydom', 'approx', 'simplest'}
KEYS = ['x2', 'pow', 'sqrt', 'frac', 'exp', 'ln', 'log', 'logb', 'br', 'ge', 'ne', 'pm']


def value(s):
    """Evaluate a simple answer string such as 4sqrt(3), (1+sqrt(3))/2, ln(2)/0.035 or 2^3*3^5."""
    e = re.sub(r'log_(\d+)\(([^()]*)\)', r'LOGB(\2,\1)', s)
    e = re.sub(r'(?<![A-Za-z])log\(', 'LGT(', e)
    e = re.sub(r'(?<![A-Za-z])ln\(', 'LN(', e)
    e = re.sub(r'(?<![A-Za-z])(arcsin|arccos|arctan|sin|cos|tan|cis)\(', lambda m: m.group(1).upper() + '(', e)
    e = re.sub(r'(?<![A-Za-z])i(?![A-Za-z])', 'I', e)
    e = re.sub(r'\be\^\(', 'E^(', e)
    e = re.sub(r'(?<![A-Za-z])cbrt', 'CBRT', e)
    e = re.sub(r'(?<![A-Za-z])sqrt', 'SQRT', e).replace('pi', 'PI').replace('^', '**')
    e = re.sub(r'(?<![A-Za-z])e(?![A-Za-z])', 'E', e)
    e = re.sub(r'(\d)([A-Z(])', r'\1*\2', e)
    e = re.sub(r'\)([\dA-Z(])', r')*\1', e)
    env = {'LOGB': lambda x, b: math.log(x, b), 'LGT': math.log10, 'LN': math.log, 'SQRT': lambda z: cmath.sqrt(z) if (isinstance(z, complex) or z < 0) else math.sqrt(z),
           'PI': math.pi, 'E': math.e, 'CBRT': lambda x: math.copysign(abs(x) ** (1 / 3), x), 'SIN': math.sin, 'COS': math.cos, 'TAN': math.tan, 'CIS': lambda t: cmath.exp(1j * t), 'I': 1j,
           'ARCSIN': math.asin, 'ARCCOS': math.acos, 'ARCTAN': math.atan}
    v = eval(e, env)
    return v.real if isinstance(v, complex) and abs(v.imag) < 1e-12 else v


def vec_value(s):
    """(3, -1, 2), (1/3)(1, 2, 2) or (1, 1, -1)/sqrt(3) as a list of numbers."""
    m = re.match(r'^(.*?)\(([^()]*(?:\([^()]*\)[^()]*)*,[^()]*(?:\([^()]*\)[^()]*)*)\)(.*)$', s.strip())
    k = 1
    pre, inner, post = m.group(1).strip().rstrip('*'), m.group(2), m.group(3).strip()
    if pre == '-':
        k = -1
    elif pre:
        k = value(pre)
    if post.startswith('/'):
        k /= value(post[1:])
    depth, parts, last = 0, [], 0
    for i, c in enumerate(inner):
        depth += c == '('
        depth -= c == ')'
        if c == ',' and depth == 0:
            parts.append(inner[last:i]); last = i + 1
    parts.append(inner[last:])
    return [k * value(x) for x in parts]


def run_checks(books):
    bad = n = 0
    for b in books:
        for sec in b['sections']:
            for q in sec['qs']:
                for p in q['parts']:
                    if 'chk' not in p:
                        continue
                    n += 1
                    chks = p['chk'] if isinstance(p['chk'], list) else [p['chk']]
                    if p.get('t') in ('list', 'cplx') and isinstance(p['a'], list):
                        wants = [value(a) for a in p['a']]
                    elif p.get('t') in ('vec', 'point3'):
                        wants = vec_value(p['a'])
                    elif p.get('t') == 'fill':
                        wants = [value(s['a']) for s in p['slots']]
                    else:
                        wants = [p['chkv'] if 'chkv' in p else value(p['a'])]
                    for w, c in zip(wants, chks):
                        tol = p.get('tol', 1e-9 * max(1, abs(w)))
                        if isinstance(c, (int, float, complex)) is False:
                            continue
                        if abs(w - c) > tol:
                            print(f"CHECK FAILED {b['id']} {sec['id']} Q{q.get('_n')}{p.get('l')}: answer {w} vs check {c}")
                            bad += 1
    if bad:
        sys.exit(f'{bad} checks failed')
    print(f'all {n} number checks passed')


def eqs_html(eqs):
    return '<span class="eqs">' + ''.join(f'<span>${e}$</span>' for e in eqs) + '</span>'


def note_html(note):
    h = f'<div class="kp">{note["text"]}</div>'
    if note.get('laws'):
        h += '<div class="dm laws">' + ' '.join(f'$\\displaystyle {l}$' for l in note['laws']) + '</div>'
    if note.get('after'):
        h += f'<div class="kp">{note["after"]}</div>'
    return h


def web_booklet(b, foundation):
    n = 0
    sections = []
    for i, sec in enumerate(b['sections'], 1):
        qs = []
        for q in sec['qs']:
            n = q.get('num', n + 1)
            q['_n'] = n
            stem = q['stem']
            if q.get('eqs'):
                stem = (stem or '') + ' ' + eqs_html(q['eqs'])
            if q.get('web'):
                stem = (stem + (' ' if stem.rstrip()[-1:] in '.?!:)' else '<br>') if stem else '') + q['web']
            parts = []
            for p in q['parts']:
                text = p['q'] + (eqs_html(p['eqs']) if p.get('eqs') else '')
                if p.get('web'):
                    text += ' ' + p['web']
                part = {'l': p['l'], 'q': text}
                for k, v in p.items():
                    if k in ENGINE_KEYS:
                        part[k] = v
                part['show'] = p['show']
                for k in ('hint', 'marks', 'g', 'ph'):
                    if k in p:
                        part[k] = p[k]
                parts.append(part)
            qd = {'n': n, 'stem': stem, 'calc': q['calc'], 'hint': q['hint'], 'parts': parts}
            for k in ('graph', 'fig'):
                if q.get(k):
                    qd[k] = q[k]
            qs.append(qd)
        exs = []
        for ex in sec['examples']:
            e = {'q': ex['q'] + (' ' + eqs_html(ex['eqs']) if ex.get('eqs') else ''), 'rows': ex['rows']}
            if ex.get('graph'):
                e['graph'] = ex['graph']
            exs.append(e)
        sd = {'id': sec['id'], 'tab': sec['tab'], 'num': str(i), 'title': sec['title'],
              'note': note_html(sec['note']), 'examples': exs, 'qs': qs}
        if sec.get('noteGraph'):
            sd['noteGraph'] = sec['noteGraph']
        sections.append(sd)
    ws = {'id': b['id'], 'pdf': b['pdf'], 'course': COURSE, 'topic': b['name'], 'num': b['id'],
          'foundation': foundation, 'keys': b.get('keys', KEYS), 'sections': sections}
    kind = 'topic'
    return (f"/* AA HL {kind} {b['id']} {b['name']}: generated by aa-hl/tools/build.py from aa-hl/tools/specs_*.py */\n"
            f"const WORKSHEET = {json.dumps(ws, indent=1, ensure_ascii=False)};\nconst GRAPHS = {graphs_js(b.get('graphs', {}))};\n")


def graphs_js(graphs):
    """GRAPHS as JavaScript: each fns[].f expression becomes a function of x."""
    if not graphs:
        return '{}'
    out = []
    for key, g in graphs.items():
        g = dict(g)
        fns = []
        for fn in g.pop('fns'):
            fn = dict(fn)
            f = fn.pop('f')
            rest = json.dumps(fn, ensure_ascii=False)[1:-1]
            fns.append('{ f: x => ' + f + (', ' + rest if rest else '') + ' }')
        rest = json.dumps(g, ensure_ascii=False)[1:-1]
        out.append(f'  {json.dumps(key)}: {{ {rest}, fns: [{", ".join(fns)}] }}')
    return '{\n' + ',\n'.join(out) + '\n}'


def main():
    books = [(b, False) for b in TOPIC_BOOKLETS]
    outs = {b['file']: web_booklet(b, f) for b, f in books}   # numbers questions first, for check messages
    run_checks([b for b, _ in books])
    for f, src in outs.items():
        (SITE / f).parent.mkdir(exist_ok=True)
        (SITE / f).write_text(src)
        print('wrote', f)


if __name__ == '__main__':
    main()
