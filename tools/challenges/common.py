"""Helpers for the challenge specs (specs_0606.py, specs_0580.py, specs_aasl.py, specs_aahl.py).

P(l, q, t, a, show, **kw): one part. Engine keys (exact, vars, form, ...) go to the page; check keys are used by
build.py only: chk, pchk, fx, dchk, ichk, fx1, vx, rel (see aa-hl/tools/build_assess.py).
Q(stem, parts, calc, hint): the challenge question. C(title, q): one topic's challenge.
"""
CHECK_KEYS = ('chk', 'pchk', 'fx', 'dchk', 'ichk', 'fx1', 'vx', 'rel')


def P(l, q, t, a=None, show='', **kw):
    d = {'l': l, 'q': q, 't': t}
    if a is not None:
        d['a'] = a
    d['show'] = show
    d.update(kw)
    return d


def Q(stem, parts, calc, hint=None, fig=None):
    d = {'n': 1, 'stem': stem, 'calc': calc, 'parts': parts}
    if hint:
        d['hint'] = hint
    if fig:
        d['fig'] = fig
    return d


def C(title, q, links):
    """links: the other topics the question draws on, shown in the intro."""
    return {'title': title, 'q': q, 'links': links}


def roots_in(f, a, b, n=4000):
    """All roots of f in [a, b], found by scanning for sign changes then bisecting."""
    out, xs = [], [a + (b - a) * i / n for i in range(n + 1)]
    for x0, x1 in zip(xs, xs[1:]):
        f0, f1 = f(x0), f(x1)
        if f0 == 0:
            out.append(x0)
        elif f0 * f1 < 0:
            for _ in range(80):
                m = (x0 + x1) / 2
                if f(x0) * f(m) <= 0:
                    x1 = m
                else:
                    x0 = m
            out.append((x0 + x1) / 2)
    return out
