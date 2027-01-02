"""Short helpers for writing Learn lessons (specs_learn_u*.py). See build_learn.py for the format."""
from math import floor, log10


def sf(v, n=3):
    """v to n significant figures, as LaTeX text."""
    if v == 0:
        return '0'
    d = n - 1 - floor(log10(abs(v)))
    r = round(v, d)
    s = f'{r:.{max(d, 0)}f}'
    return s


def N(q, a, show=None, **k):
    """A number. a is an answer string, or a float (then it's shown to 3 s.f.)."""
    if not isinstance(a, str):
        v = a
        a = repr(round(v, 10))
        show = show or '\\approx' + sf(v)
    return {'t': 'num', 'q': q, 'a': a, 'show': show or a, **k}


def E(q, a, show, **k): return {'t': 'expr', 'q': q, 'a': a, 'show': show, **k}
def L(q, a, show, **k): return {'t': 'list', 'q': q, 'a': [x if isinstance(x, str) else repr(round(x, 10)) for x in a], 'show': show, 'web': 'Type all the answers, separated by commas.', **k}
def I(q, a, show, **k): return {'t': 'ineq', 'q': q, 'a': a, 'show': show, **k}
def Q(q, a, show, **k): return {'t': 'eqn', 'q': q, 'a': a, 'show': show, **k}
def LN(q, a, show=None, **k): return {'t': 'line', 'q': q, 'a': a, 'show': show or a, **k}
def PT(q, a, show=None, **k): return {'t': 'point', 'q': q, 'a': a, 'show': show or a, **k}
def PTS(q, a, show, **k): return {'t': 'points', 'q': q, 'a': a, 'show': show, **k}
def P3(q, a, show=None, **k): return {'t': 'point3', 'q': q, 'a': a, 'show': show or a, **k}
def C(q, opts, a, **k): return {'t': 'choice', 'q': q, 'opts': opts, 'a': a, 'show': '\\text{' + opts[a].replace('%', '\\%').replace('$', '\\$') + '}', **k}
def S(q, model, **k): return {'t': 'self', 'q': q, 'show': model, **k}
def G(q, g, show, **k): return {'t': 'graph', 'q': q, 'g': g, 'show': show, **k}


def F(q, pieces, show, **k):
    """Fill-in boxes. pieces: strings are LaTeX; tuples are boxes: (answer, {options}) with options sup, sub, wide, within, approx."""
    ps, sl = [], []
    for p in pieces:
        if isinstance(p, str):
            ps.append({'tex': p})
            continue
        o = dict(p[1]) if len(p) > 1 else {}
        ps.append({'s': len(sl), **{x: o.pop(x) for x in ('sup', 'sub', 'wide') if x in o}})
        a = p[0]
        sl.append({'a': a if isinstance(a, str) else repr(round(a, 10)), **o})
    return {'t': 'fill', 'q': q, 'pieces': ps, 'slots': sl, 'show': show, **k}


def SF(q, a, k, **kw):
    """Standard form: a x 10^k in boxes."""
    o = {'approx': True} if not isinstance(a, str) else {}
    sa = a if isinstance(a, str) else repr(a)
    return F(q, [(a, o), '\\times10', (str(k), {'sup': True})], f'{sa if isinstance(a, str) else sf(a)}\\times10^{{{k}}}', **kw)


def W(v, msg): return {'v': v, 'msg': msg}


def ask(calc, stem, hint, *parts, **k): return {'stem': stem, 'calc': calc, 'hint': hint, 'parts': list(parts), **k}


def ex(q, *steps, **k): return {'q': q, 'steps': [list(s) for s in steps], **k}


def lesson(id, tab, title, refs, idea, example, guided, practice, laws=None, after=None, before=(), later=(), graphs=None, noteGraph=None):
    return dict(id=id, tab=tab, title=title, refs=refs, note={'text': idea, 'laws': laws, 'after': after}, example=example, guided=guided,
                practice=practice, before=before, later=later, graphs=graphs or {}, noteGraph=noteGraph)
