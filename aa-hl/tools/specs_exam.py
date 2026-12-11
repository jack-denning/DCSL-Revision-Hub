"""AA HL exam-style papers, version A. New questions in the style of the IB papers (not copied).
Like the real HL papers: Paper 1 (no technology) and Paper 2 (GDC) have 110 marks and 120 minutes, with Section A
(short questions) then Section B (longer questions); Paper 3 (GDC) has 55 marks, 60 minutes and two long problems.
The topic spread follows aa-hl/diagnostic/topic-weights.json (33 past papers).
The Mock Exam Practice papers (M1A, M2A, M3A) are in specs_exam_mock.py.
Each part: l, q, marks, skill (diagnostic/skill-map.json), part (engine), show (LaTeX answer), optional type
(a key of TYPING) and a check (see build_assess.py)."""
import cmath
import math
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'aa-sl' / 'tools'))
from assess_maths import normcdf, invnorm, binpdf, bincdf, root, integrate, deriv, num, D  # noqa: E402,F401

TYPING = {
    'list': 'Type all the answers, separated by commas.',
    'ineq': 'Type < or >, and <= or >= for ⩽ and ⩾.',
    'point': 'Type a point as (x, y).',
    'line': 'Type an equation, e.g. y = 2x − 5.',
    'sf': 'Give your answer correct to 3 significant figures.',
    'deg': 'Give your answer in degrees, correct to 3 significant figures (type the number only).',
    'money': 'Give your answer to the nearest cent (type the number only).',
    'plusc': 'Remember + C.',
    'x': 'Type your answer in terms of x.',
    'yx': 'Type y = ... in terms of x.',
    'exact': 'Give an exact answer, e.g. 2sqrt3 or 3ln2 + 1.',
    'pi': 'Give an exact answer. Type π as pi.',
    'pilist': 'Type all the answers, separated by commas. Give exact answers: type π as pi, e.g. 3pi/4.',
    'cart': 'Type complex numbers like 3 − 2i.',
    'polar': 'Type complex numbers like 2cis(π/3): type π as pi.',
    'euler': 'Type complex numbers like 2e^(iπ/3): type π as pi.',
    'cplxlist': 'Type all the answers, separated by commas, like 2cis(π/3) or 2e^(iπ/3): type π as pi.',
    'vec': 'Type the vector like (2, −1, 3) or 2i − j + 3k.',
    'pt3': 'Type the point like (1, 2, −3).',
    'vline': 'Type the line like r = (1, 2, 3) + λ(2, −1, 4). Type λ as lambda, or use t.',
    'plane': 'Type the plane like 2x − y + 4z = 12.',
    'z': 'Type your answer in terms of z.',
    'k': 'Type your answer in terms of k.',
    'n': 'Type your answer in terms of n.',
    'a': 'Type your answer in terms of a.',
    'c': 'Type your answer in terms of c.',
    'p': 'Type your answer in terms of p.',
    's': 'Type your answer in terms of s.',
}


def P(l, q, marks, skill, part, show, type=None, **chk):
    d = {'l': l, 'q': q, 'marks': marks, 'skill': skill, 'part': part, 'show': show}
    if type:
        d['type'] = type
    d.update(chk)
    return d


def gbin(n, k):
    c = 1.0
    for j in range(k):
        c *= (n - j) / (j + 1)
    return c


def rk4(f, x, y, x1, n=400):
    h = (x1 - x) / n
    for _ in range(n):
        k1 = f(x, y); k2 = f(x + h / 2, y + h * k1 / 2); k3 = f(x + h / 2, y + h * k2 / 2); k4 = f(x + h, y + h * k3)
        y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        x += h
    return y


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def mag(u):
    return math.sqrt(dot(u, u))


def fmin(f, a, b, n=20000):
    """Minimum of f on [a, b] by a fine search then golden refinement."""
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    i = min(range(n + 1), key=lambda j: f(xs[j]))
    lo, hi = xs[max(0, i - 1)], xs[min(n, i + 1)]
    g = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        c, d = hi - g * (hi - lo), lo + g * (hi - lo)
        if f(c) < f(d):
            hi = d
        else:
            lo = c
    return (lo + hi) / 2


def roots_in(f, a, b, n=4000):
    """All sign changes of f on [a, b], refined by bisection."""
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    out = []
    for x0, x1 in zip(xs, xs[1:]):
        if f(x0) == 0:
            out.append(x0)
        elif f(x0) * f(x1) < 0:
            out.append(root(f, x0, x1))
    return out


def shoelace(pts):
    return abs(sum(pts[i].real * pts[i - 1].imag - pts[i - 1].real * pts[i].imag for i in range(len(pts)))) / 2


# ================================================================ Paper 1 (no technology)
_w = -4 + 4 * math.sqrt(3) * 1j
_cr = sorted(np.roots([1, 0, 0, -_w]), key=cmath.phase)
_n1, _n2 = [1, 2, -1], [2, -1, 1]
f11 = lambda x: math.exp(x) * math.sin(x)  # noqa: E731

P1 = {
    'id': 'P1A', 'paper': 1, 'version': 'A', 'calc': False, 'title': 'Paper 1', 'time': '120 minutes', 'minutes': 120, 'total': 110,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'An arithmetic sequence has $u_2=7$ and $u_5=16$.', 'parts': [
            P('a', 'Find the common difference.', 2, '2.arithmetic', {'t': 'num', 'a': '3'}, 'd=3', chk=(16 - 7) / 3),
            P('b', 'Find $S_{20}$, the sum of the first 20 terms.', 3, '2.arithmetic', {'t': 'num', 'a': '650'}, 'S_{20}=650', chk=sum(4 + 3 * k for k in range(20)))]},
        {'n': 2, 'section': 'A', 'parts': [
            P('a', 'Solve $\\log_2(x+3)+\\log_2(x-1)=5$.', 4, '1.equations', {'t': 'list', 'a': ['5'], 'reject': {'-7': 'x = −7 must be rejected: you can\'t take the log of a negative number'}}, 'x=5', 'list',
              chk=[r for r in np.roots([1, 2, -35]).real if r > 1]),
            P('b', 'An infinite geometric series has first term 12 and sum 36. Find the common ratio.', 2, '2.infinity', {'t': 'num', 'a': '2/3'}, 'r=\\tfrac23', chk=1 - 12 / 36)]},
        {'n': 3, 'section': 'A', 'parts': [
            P('a', 'Find the number of different arrangements of the letters of the word PARALLEL.', 3, 'H1.counting', {'t': 'num', 'a': '3360', 'wrong': [{'v': '40320', 'msg': 'divide by the arrangements of the repeated letters: 2! for the As and 3! for the Ls'}]}, '\\dfrac{8!}{2!\\,3!}=3360',
              chk=math.factorial(8) / (math.factorial(2) * math.factorial(3))),
            P('b', 'Find the coefficient of $x^2$ in the expansion of $(1-3x)^{-\\frac13}$ in ascending powers of $x$.', 3, 'H1.binomial', {'t': 'num', 'a': '2'}, '2', chk=gbin(-1 / 3, 2) * 9)]},
        {'n': 4, 'section': 'A', 'stem': 'Let $f(x)=kx^2-4x+k-3$, where $k\\neq0$.', 'parts': [
            P('a', 'Find the values of $k$ for which the graph of $f$ touches the $x$-axis.', 4, '6.discriminant', {'t': 'list', 'a': ['4', '-1']}, 'k=4,\\ k=-1', 'list', chk=list(np.roots([1, -3, -4]).real)),
            P('b', 'For the positive value of $k$, write down the coordinates of the vertex of the graph of $f$.', 2, '6.forms', {'t': 'point', 'a': '(1/2,0)'}, '\\left(\\tfrac12,\\,0\\right)', 'point', pchk=[4 / (2 * 4), 4 * 0.25 - 2 + 1])]},
        {'n': 5, 'section': 'A', 'parts': [
            P('a', 'Find the complex number $z$ such that $z+2z^*=6-2i$. Give your answer in the form $a+bi$.', 3, 'H2.equations', {'t': 'cplx', 'a': '2+2i', 'form': 'cart'}, 'z=2+2i', 'cart', chk=complex(6 / 3, 2)),
            P('b', 'Hence find $z^4$.', 2, 'H3.demoivre', {'t': 'cplx', 'a': '-64'}, 'z^4=-64', 'cart', chk=(2 + 2j) ** 4)]},
        {'n': 6, 'section': 'A', 'parts': [
            P('a', 'Find the exact value of $\\tan75^\\circ$.', 3, 'H8.compound', {'t': 'num', 'a': '2+sqrt(3)', 'exact': True}, '2+\\sqrt3', 'exact', chk=math.tan(75 * D)),
            P('b', 'Solve $\\sec^2x=2\\tan x+4$ for $0<x<\\pi$.', 3, 'H8.reciprocal', {'t': 'list', 'a': ['arctan(3)', '3pi/4'], 'exact': True}, 'x=\\arctan3,\\ \\dfrac{3\\pi}{4}', 'pilist',
              chk=[x for x in roots_in(lambda x: 1 / math.cos(x) ** 2 - 2 * math.tan(x) - 4, 0.001, math.pi - 0.001) if abs(x - math.pi / 2) > 0.01])]},
        {'n': 7, 'section': 'A', 'stem': 'Let $p(x)=x^3+ax^2+bx+12$. $(x-2)$ is a factor of $p(x)$, and when $p(x)$ is divided by $(x+1)$ the remainder is 12.', 'parts': [
            P('a', 'Find the value of $a$ and the value of $b$. Type your answer as $(a,\\,b)$.', 3, 'H5.factor', {'t': 'point', 'a': '(-3,-4)'}, 'a=-3,\\ b=-4', pchk=list(np.linalg.solve([[4, 2], [1, -1]], [-20, 1]))),
            P('b', 'Factorise $p(x)$ fully.', 3, 'H5.factor', {'t': 'expr', 'a': '(x-2)(x+2)(x-3)', 'form': {'re': '^-?\\d*(\\([^()^]+\\)(\\^\\d)?)+$', 'msg': 'Right expression. Now write it fully factorised.'}}, '(x-2)(x+2)(x-3)', 'x',
              fx=lambda x: x ** 3 - 3 * x * x - 4 * x + 12)]},
        {'n': 8, 'section': 'A', 'parts': [
            P('a', 'Use the Maclaurin series for $\\ln(1+x)$ to find the Maclaurin series for $\\ln(1+2x)$, up to and including the term in $x^3$.', 2, 'H17.standard', {'t': 'expr', 'a': '2x-2x^2+8x^3/3'}, '2x-2x^2+\\tfrac83x^3', 'x',
              fx=lambda x: sum((-1) ** (n + 1) * (2 * x) ** n / n for n in range(1, 4))),
            P('b', 'Hence find $\\displaystyle\\lim_{x\\to0}\\frac{\\ln(1+2x)-2x}{x^2}$.', 2, 'H17.standard', {'t': 'num', 'a': '-2'}, '-2', chk=(math.log(1 + 2e-5) - 2e-5) / 1e-10, rel=1e-3),
            P('c', 'Use l\'Hôpital\'s rule to find $\\displaystyle\\lim_{x\\to0}\\frac{1-\\cos3x}{x^2}$.', 3, 'H13.limits', {'t': 'num', 'a': '9/2'}, '\\tfrac92', chk=(1 - math.cos(3e-4)) / 1e-8, rel=1e-4)]},
        {'n': 9, 'section': 'A', 'stem': 'A bag contains 5 red counters and 3 green counters. Two counters are taken at random, without replacement.', 'parts': [
            P('a', 'Find the probability that both counters are the same colour.', 3, '14.combined', {'t': 'num', 'a': '13/28'}, '\\tfrac{13}{28}', chk=(5 * 4 + 3 * 2) / (8 * 7)),
            P('b', 'Given that both counters are the same colour, find the probability that they are both red.', 2, '14.conditional', {'t': 'num', 'a': '10/13'}, '\\tfrac{10}{13}', chk=(20 / 56) / (26 / 56))]},
        {'n': 10, 'section': 'A', 'parts': [
            P('', 'Solve the differential equation $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=2xy^2$, given that $y=\\frac12$ when $x=1$. Give $y$ in terms of $x$.', 5, 'H16.separable', {'t': 'expr', 'a': '1/(3-x^2)', 'dom': [0, 1.5]}, 'y=\\dfrac{1}{3-x^2}', 'yx',
              fx=lambda x: rk4(lambda t, y: 2 * t * y * y, 1, 0.5, x))]},
        # ---------------- Section B
        {'n': 11, 'section': 'B', 'stem': 'Let $f(x)=e^x\\sin x$, for $0\\leqslant x\\leqslant\\pi$.', 'parts': [
            P('a', 'Find $f\'(x)$.', 2, '18.productquotient', {'t': 'expr', 'a': 'e^x*(sin(x)+cos(x))', 'dom': [0.2, 2.6]}, 'f\'(x)=e^x(\\sin x+\\cos x)', 'x', dchk=f11),
            P('b', 'Find the $x$-coordinate of the maximum point of the graph of $f$.', 2, '19.maxmin', {'t': 'num', 'a': '3pi/4', 'exact': True}, 'x=\\dfrac{3\\pi}{4}', 'pi', chk=root(lambda x: deriv(f11, x), 1.8, 3)),
            P('c', 'Show that $f\'\'(x)=ae^x\\cos x$, and write down the value of $a$.', 2, '18.second', {'t': 'num', 'a': '2'}, 'f\'\'(x)=2e^x\\cos x', chk=deriv(lambda x: deriv(f11, x, 1e-4), 1.0, 1e-4) / (math.exp(1) * math.cos(1)), rel=1e-4),
            P('d', 'Find the coordinates of the point of inflexion of the graph of $f$.', 2, '19.inflexion', {'t': 'point', 'a': '(pi/2,e^(pi/2))', 'exact': True}, '\\left(\\dfrac{\\pi}{2},\\,e^{\\pi/2}\\right)', 'point', pchk=[math.pi / 2, f11(math.pi / 2)]),
            P('e', 'Use integration by parts to find $\\displaystyle\\int e^x\\sin x\\,\\mathrm{d}x$.', 5, 'H14.parts', {'t': 'expr', 'a': 'e^x*(sin(x)-cos(x))/2', 'plusC': True, 'dom': [0.2, 2.6]}, '\\tfrac12e^x(\\sin x-\\cos x)+C', 'plusc', ichk=f11),
            P('f', 'Find the exact area of the region enclosed by the graph of $f$ and the $x$-axis.', 2, '20.definite', {'t': 'num', 'a': '(e^pi+1)/2', 'exact': True}, '\\dfrac{e^{\\pi}+1}{2}', 'exact', chk=integrate(f11, 0, math.pi)),
            P('g', 'Find the equation of the tangent to the graph of $f$ at the point where $x=\\pi$.', 3, '17.tangents', {'t': 'eqn', 'a': 'y=-e^pi*x+pi*e^pi', 'through': [math.pi, 0]}, 'y=-e^{\\pi}(x-\\pi)', 'line')]},
        {'n': 12, 'section': 'B', 'stem': 'Let $w=-4+4\\sqrt3\\,i$.', 'parts': [
            P('a', 'Write $w$ in the form $r\\operatorname{cis}\\theta$, where $r>0$ and $-\\pi<\\theta\\leqslant\\pi$.', 3, 'H3.polar', {'t': 'cplx', 'a': '8cis(2pi/3)', 'form': 'polar', 'principal': True, 'exact': True}, '8\\operatorname{cis}\\dfrac{2\\pi}{3}', 'polar', chk=_w),
            P('b', 'Solve $z^3=w$, giving your answers in the form $r\\operatorname{cis}\\theta$, where $r>0$ and $-\\pi<\\theta\\leqslant\\pi$.', 6, 'H3.demoivre',
              {'t': 'cplx', 'a': ['2cis(2pi/9)', '2cis(8pi/9)', '2cis(-4pi/9)'], 'form': 'polar', 'principal': True, 'exact': True}, '2\\operatorname{cis}\\dfrac{2\\pi}{9},\\ 2\\operatorname{cis}\\dfrac{8\\pi}{9},\\ 2\\operatorname{cis}\\left(-\\dfrac{4\\pi}{9}\\right)', 'cplxlist', chk=list(_cr)),
            P('c', 'The roots are shown on an Argand diagram. Find the exact area of the triangle with these three points as vertices.', 3, 'H2.argand', {'t': 'num', 'a': '3sqrt(3)', 'exact': True}, '3\\sqrt3', 'exact', chk=shoelace(_cr)),
            P('d', 'Find the product of the three roots, in the form $a+bi$.', 2, 'H5.roots', {'t': 'cplx', 'a': '-4+4sqrt(3)i', 'exact': True}, '-4+4\\sqrt3\\,i', 'cart', chk=_cr[0] * _cr[1] * _cr[2]),
            P('e', 'Let $z_1=2\\operatorname{cis}\\dfrac{2\\pi}{9}$. Find the smallest positive integer $n$ for which $z_1^{\\,n}$ is a real number.', 4, 'H3.demoivre', {'t': 'num', 'a': '9'}, 'n=9',
              chk=next(n for n in range(1, 50) if abs(math.sin(n * 2 * math.pi / 9)) < 1e-9))]},
        {'n': 13, 'section': 'B', 'stem': 'The planes $\\Pi_1$ and $\\Pi_2$ have equations $x+2y-z=4$ and $2x-y+z=3$.', 'parts': [
            P('a', 'Find $\\boldsymbol n_1\\times\\boldsymbol n_2$, where $\\boldsymbol n_1=\\begin{pmatrix}1\\\\2\\\\-1\\end{pmatrix}$ and $\\boldsymbol n_2=\\begin{pmatrix}2\\\\-1\\\\1\\end{pmatrix}$.', 2, 'H11.vector', {'t': 'vec', 'a': '(1,-3,-5)'}, '\\begin{pmatrix}1\\\\-3\\\\-5\\end{pmatrix}', 'vec', chk=cross(_n1, _n2)),
            P('b', 'Find a vector equation of the line of intersection of $\\Pi_1$ and $\\Pi_2$.', 5, 'H11.intersections', {'t': 'vline', 'a': '(2,1,0)+λ(1,-3,-5)'}, '\\boldsymbol r=\\begin{pmatrix}2\\\\1\\\\0\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\-3\\\\-5\\end{pmatrix}', 'vline'),
            P('c', 'The plane $\\Pi_3$ has equation $x+y+kz=3$. Find the value of $k$ for which the three planes meet in a line.', 3, 'H4.systems', {'t': 'num', 'a': '-2/5'}, 'k=-\\tfrac25',
              chk=root(lambda k: np.linalg.det([[1, 2, -1], [2, -1, 1], [1, 1, k]]), -5, 5)),
            P('d', 'Find the exact value of the acute angle between $\\Pi_1$ and $\\Pi_2$.', 3, 'H11.intersections', {'t': 'num', 'a': 'arccos(1/6)', 'exact': True}, '\\arccos\\tfrac16', 'exact',
              chk=math.acos(abs(dot(_n1, _n2)) / (mag(_n1) * mag(_n2)))),
            P('e', 'Find the exact distance from the point $(1,\\,-2,\\,3)$ to the plane $\\Pi_1$.', 4, 'H11.intersections', {'t': 'num', 'a': '5sqrt(6)/3', 'exact': True}, '\\dfrac{5\\sqrt6}{3}', 'exact',
              chk=abs(dot(_n1, [1, -2, 3]) - 4) / mag(_n1))]},
    ]}

# ================================================================ Paper 2 (GDC)
_AC = math.sqrt(49 + 81 - 126 * math.cos(52 * D))
_A = math.degrees(math.acos((49 + _AC ** 2 - 81) / (2 * 7 * _AC)))
_hx, _hy = [2, 4, 5, 7, 8, 10], [45, 52, 58, 63, 70, 77]
_mx, _my = sum(_hx) / 6, sum(_hy) / 6
_sxy = sum((x - _mx) * (y - _my) for x, y in zip(_hx, _hy))
_sxx = sum((x - _mx) ** 2 for x in _hx)
_syy = sum((y - _my) ** 2 for y in _hy)
_r = _sxy / math.sqrt(_sxx * _syy)
_y6 = _my + _sxy / _sxx * (6 - _mx)
_x60 = _mx + _sxy / _syy * (60 - _my)
_inv = 12000 * (1 + 0.045 / 12) ** 96
_yrs = next(n for n in range(1, 80) if 12000 * (1 + 0.045 / 12) ** (12 * n) > 20000)
_b5 = binpdf(20, 0.3, 5)
_b8 = 1 - bincdf(20, 0.3, 7)
_b85 = _b8 / (1 - bincdf(20, 0.3, 4))
_z1, _z2 = invnorm(0.1), invnorm(0.95)
_sig = 50 / (_z2 - _z1)
_mu = 480 - _z1 * _sig
_dh = 0.5 / deriv(lambda h: math.pi * h ** 3 / 12, 2)
import itertools  # noqa: E402
_seat = sum(1 for p in itertools.permutations(range(7)) if abs(p.index(0) - p.index(1)) > 1)
_comm = sum(1 for c in itertools.combinations(range(10), 5) if sum(1 for i in c if i >= 6) >= 2)
f8 = lambda x: (2 * x * x + x - 3) / (x - 2)  # noqa: E731
_fmin = f8(fmin(f8, 2.01, 10))
g9 = lambda t: t * math.exp(-t / 2)  # noqa: E731
_k9 = 1 / integrate(g9, 0, 8)
_E9 = _k9 * integrate(lambda t: t * g9(t), 0, 8)
_V9 = _k9 * integrate(lambda t: t * t * g9(t), 0, 8) - _E9 ** 2
_med9 = root(lambda m: _k9 * integrate(g9, 0, m, 4000) - 0.5, 0.5, 7)
_p5 = _k9 * integrate(g9, 5, 8)
_p53 = _p5 / (_k9 * integrate(g9, 3, 8))
_bin9 = 1 - bincdf(10, _p5, 2)
_eul = 2.0
_xx = 0.0
for _ in range(5):
    _eul += 0.1 * (_xx - _eul)
    _xx += 0.1
y10 = lambda x: rk4(lambda t, y: t - y, 0, 2, x)  # noqa: E731
_ymin = y10(fmin(y10, 0, 3, 600))
_area10 = integrate(lambda x: y10(x) - (x - 1), 0, 2, 200)
v11 = lambda t: 10 * math.exp(-0.3 * t) * math.sin(t)  # noqa: E731
_t0 = root(v11, 2, 4)
_vmax = max(abs(v11(8 * i / 80000)) for i in range(80001))
_a2 = deriv(v11, 2)
_disp = integrate(v11, 0, 8)
_dist = integrate(lambda t: abs(v11(t)), 0, 8, 80000)
_r2 = roots_in(lambda t: v11(t) - 2, 0, 8)
_t2 = sum(b - a for a, b in zip(_r2[::2], _r2[1::2])) + (8 - _r2[-1] if len(_r2) % 2 else 0)
_d1, _d2 = [2, 1, 3], [1, -1, 2]
_ang12 = math.degrees(math.acos(abs(dot(_d1, _d2)) / (mag(_d1) * mag(_d2))))
_nn = cross(_d1, _d2)
_dist12 = abs(dot(_nn, [4, 0, 5]) - dot(_nn, [1, 2, -1])) / mag(_nn)

P2 = {
    'id': 'P2A', 'paper': 2, 'version': 'A', 'calc': True, 'title': 'Paper 2', 'time': '120 minutes', 'minutes': 120, 'total': 110,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'In triangle $ABC$, $AB=7$ cm, $BC=9$ cm and angle $ABC=52^\\circ$.', 'parts': [
            P('a', 'Find $AC$.', 3, '9.cosine', {'t': 'num', 'a': num(_AC)}, f'AC={_AC:.3g}\\text{{ cm}}', 'sf', chk=_AC),
            P('b', 'Find angle $BAC$.', 3, '9.sine', {'t': 'num', 'a': num(_A)}, f'{_A:.3g}^\\circ', 'deg', chk=_A)]},
        {'n': 2, 'section': 'A', 'stem': 'The number of hours, $x$, that six students revised and their test scores, $y$, are $(2,\\,45)$, $(4,\\,52)$, $(5,\\,58)$, $(7,\\,63)$, $(8,\\,70)$ and $(10,\\,77)$.', 'parts': [
            P('a', 'Find Pearson\'s product-moment correlation coefficient, $r$.', 2, '13.regression', {'t': 'num', 'a': num(_r)}, f'r={_r:.3g}', 'sf', chk=_r),
            P('b', 'Use the regression line of $y$ on $x$ to estimate the score of a student who revised for 6 hours.', 2, '13.regression', {'t': 'num', 'a': num(_y6)}, f'{_y6:.3g}', 'sf', chk=_y6),
            P('c', 'Use the regression line of $x$ on $y$ to estimate the number of hours revised by a student who scored 60.', 2, '13.regression', {'t': 'num', 'a': num(_x60)}, f'{_x60:.3g}', 'sf', chk=_x60)]},
        {'n': 3, 'section': 'A', 'stem': 'Jun invests 12\\,000 dollars in an account that pays a nominal annual interest rate of 4.5%, compounded monthly.', 'parts': [
            P('a', 'Find the value of the investment after 8 years, to the nearest cent.', 3, '2.finance', {'t': 'num', 'a': num(_inv), 'within': 0.006}, f'\\${_inv:,.2f}'.replace(',', '\\,'), 'money', chk=_inv),
            P('b', 'Find the number of complete years until the value of the investment first exceeds 20\\,000 dollars.', 3, '2.finance', {'t': 'num', 'a': str(_yrs)}, f'{_yrs}\\text{{ years}}', chk=_yrs)]},
        {'n': 4, 'section': 'A', 'stem': 'The random variable $X$ follows a binomial distribution, $X\\sim B(20,\\,0.3)$.', 'parts': [
            P('a', 'Find $P(X=5)$.', 2, '15.binomial', {'t': 'num', 'a': num(_b5)}, f'{_b5:.3g}', 'sf', chk=_b5),
            P('b', 'Find $P(X\\geqslant8)$.', 2, '15.binomial', {'t': 'num', 'a': num(_b8), 'wrong': [{'v': num(1 - bincdf(20, 0.3, 8)), 'sf': True, 'msg': 'that is P(X ⩾ 9): P(X ⩾ 8) = 1 − P(X ⩽ 7)'}]}, f'{_b8:.3g}', 'sf', chk=_b8),
            P('c', 'Find $P(X\\geqslant8\\mid X\\geqslant5)$.', 2, '14.conditional', {'t': 'num', 'a': num(_b85)}, f'{_b85:.3g}', 'sf', chk=_b85)]},
        {'n': 5, 'section': 'A', 'stem': 'The masses of bags of flour are normally distributed with mean $\\mu$ grams and standard deviation $\\sigma$ grams. 10% of the bags have a mass less than 480 g and 5% have a mass greater than 530 g.', 'parts': [
            P('a', 'Find $\\sigma$.', 4, '16.unknown', {'t': 'num', 'a': num(_sig)}, f'\\sigma={_sig:.3g}', 'sf', chk=_sig),
            P('b', 'Find $\\mu$.', 2, '16.unknown', {'t': 'num', 'a': num(_mu)}, f'\\mu={_mu:.4g}', 'sf', chk=_mu)]},
        {'n': 6, 'section': 'A', 'parts': [
            P('', 'Water is poured at a rate of $0.5\\text{ m}^3$ per minute into a container in the shape of an inverted right circular cone, with its vertex at the bottom. The cone has radius 3 m and height 6 m. Find the rate at which the depth of the water is increasing when the depth is 2 m.', 6, 'H13.rates',
              {'t': 'num', 'a': num(_dh)}, f'{_dh:.3g}\\text{{ m min}}^{{-1}}', 'sf', chk=_dh)]},
        {'n': 7, 'section': 'A', 'parts': [
            P('a', 'Seven people, including Ana and Ben, sit in a row of seven chairs. Find the number of possible arrangements if Ana and Ben must not sit next to each other.', 3, 'H1.counting', {'t': 'num', 'a': '3600', 'wrong': [{'v': '1440', 'msg': 'that counts the arrangements where they DO sit together: subtract it from 7!'}]}, '7!-2\\times6!=3600', chk=_seat),
            P('b', 'A committee of 5 is chosen from 6 men and 4 women. Find the number of committees with at least 2 women.', 3, 'H1.counting', {'t': 'num', 'a': '186'}, '186', chk=_comm)]},
        {'n': 8, 'section': 'A', 'stem': 'Let $f(x)=\\dfrac{2x^2+x-3}{x-2}$, for $x\\neq2$.', 'parts': [
            P('a', 'Find the equation of the oblique asymptote of the graph of $f$.', 2, 'H6.rational', {'t': 'eqn', 'a': 'y=2x+5', 'through': [0, 5]}, 'y=2x+5', 'line'),
            P('b', 'Write down the equation of the vertical asymptote of the graph of $f$.', 1, 'H6.rational', {'t': 'line', 'a': 'x=2'}, 'x=2'),
            P('c', 'Find the minimum value of $f(x)$ for $x>2$.', 3, '19.maxmin', {'t': 'num', 'a': num(9 + 4 * math.sqrt(3.5))}, f'{_fmin:.4g}', 'sf', chk=_fmin)]},
        # ---------------- Section B
        {'n': 9, 'section': 'B', 'stem': 'The time, $T$ hours, that a phone battery lasts after a full charge is modelled by the probability density function $f(t)=kte^{-t/2}$ for $0\\leqslant t\\leqslant8$, and $f(t)=0$ otherwise.', 'parts': [
            P('a', 'Find the value of $k$.', 3, 'H12.continuous', {'t': 'num', 'a': num(_k9)}, f'k={_k9:.3g}', 'sf', chk=_k9),
            P('b', 'Find the mode of $T$.', 2, 'H12.continuous', {'t': 'num', 'a': '2'}, '2', chk=root(lambda t: deriv(g9, t), 1, 3)),
            P('c', 'Find $E(T)$.', 3, 'H12.continuous', {'t': 'num', 'a': num(_E9)}, f'{_E9:.3g}', 'sf', chk=_E9),
            P('d', 'Find $\\operatorname{Var}(T)$.', 3, 'H12.continuous', {'t': 'num', 'a': num(_V9)}, f'{_V9:.3g}', 'sf', chk=_V9),
            P('e', 'Find the median of $T$.', 3, 'H12.continuous', {'t': 'num', 'a': num(_med9)}, f'{_med9:.3g}', 'sf', chk=_med9),
            P('f', 'Given that a battery has lasted more than 3 hours, find the probability that it lasts more than 5 hours.', 3, '14.conditional', {'t': 'num', 'a': num(_p53)}, f'{_p53:.3g}', 'sf', chk=_p53),
            P('g', 'Ten batteries are fully charged. Assuming they last independently, find the probability that at least 3 of them last more than 5 hours.', 3, '15.binomial', {'t': 'num', 'a': num(_bin9)}, f'{_bin9:.3g}', 'sf', chk=_bin9)]},
        {'n': 10, 'section': 'B', 'stem': 'Consider the differential equation $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=x-y$, with $y=2$ when $x=0$.', 'parts': [
            P('a', 'Use Euler\'s method with a step length of 0.1 to find an approximate value of $y$ when $x=0.5$.', 3, 'H16.euler', {'t': 'num', 'a': num(_eul)}, f'{_eul:.4g}', 'sf', chk=_eul),
            P('b', 'Use an integrating factor to solve the differential equation. Give $y$ in terms of $x$.', 6, 'H16.integrating', {'t': 'expr', 'a': 'x-1+3e^(-x)'}, 'y=x-1+3e^{-x}', 'yx', fx=y10),
            P('c', 'Hence find the value of $y$ when $x=0.5$.', 2, 'B4', {'t': 'num', 'a': num(y10(0.5))}, f'{y10(0.5):.3g}', 'sf', chk=y10(0.5)),
            P('d', 'Find the minimum value of $y$.', 3, '19.maxmin', {'t': 'num', 'a': num(math.log(3))}, '\\ln3\\approx1.10', 'sf', chk=_ymin),
            P('e', 'Find the area of the region enclosed by the graph of $y$ against $x$, the line $y=x-1$ and the lines $x=0$ and $x=2$.', 3, '20.definite', {'t': 'num', 'a': num(3 - 3 * math.exp(-2))}, f'{3 - 3 * math.exp(-2):.3g}', 'sf', chk=_area10)]},
        {'n': 11, 'section': 'B', 'stem': 'A particle moves in a straight line. Its velocity after $t$ seconds is $v(t)=10e^{-0.3t}\\sin t\\ \\text{m s}^{-1}$, for $0\\leqslant t\\leqslant8$.', 'parts': [
            P('a', 'Find the first time after $t=0$ at which the particle is at rest.', 1, '21.differentiating', {'t': 'num', 'a': 'pi'}, 't=\\pi', 'sf', chk=_t0),
            P('b', 'Find the maximum speed of the particle.', 2, '21.differentiating', {'t': 'num', 'a': num(_vmax)}, f'{_vmax:.3g}\\text{{ m s}}^{{-1}}', 'sf', chk=_vmax),
            P('c', 'Find the acceleration of the particle when $t=2$.', 2, '21.differentiating', {'t': 'num', 'a': num(_a2)}, f'{_a2:.3g}\\text{{ m s}}^{{-2}}', 'sf', chk=_a2),
            P('d', 'Find the displacement of the particle from its initial position when $t=8$.', 2, '21.integrating', {'t': 'num', 'a': num(_disp)}, f'{_disp:.3g}\\text{{ m}}', 'sf', chk=_disp),
            P('e', 'Find the total distance travelled by the particle in the 8 seconds.', 3, '21.distance', {'t': 'num', 'a': num(_dist)}, f'{_dist:.3g}\\text{{ m}}', 'sf', chk=_dist),
            P('f', 'Find the total length of time for which the velocity is greater than $2\\text{ m s}^{-1}$.', 3, '7.solving', {'t': 'num', 'a': num(_t2)}, f'{_t2:.3g}\\text{{ s}}', 'sf', chk=_t2)]},
        {'n': 12, 'section': 'B', 'stem': 'The lines $L_1$ and $L_2$ have equations $\\boldsymbol r=\\begin{pmatrix}1\\\\2\\\\-1\\end{pmatrix}+\\lambda\\begin{pmatrix}2\\\\1\\\\3\\end{pmatrix}$ and $\\boldsymbol r=\\begin{pmatrix}4\\\\0\\\\5\\end{pmatrix}+\\mu\\begin{pmatrix}1\\\\-1\\\\2\\end{pmatrix}$.', 'parts': [
            P('a', 'Find the acute angle between $L_1$ and $L_2$.', 3, 'H10.relationships', {'t': 'num', 'a': num(_ang12)}, f'{_ang12:.3g}^\\circ', 'deg', chk=_ang12),
            P('b', 'Find a vector perpendicular to both $L_1$ and $L_2$.', 3, 'H11.vector', {'t': 'vec', 'a': '(5,-1,-3)', 'pm': True, 'par': 'Right direction: any non-zero multiple is fine.'}, '\\begin{pmatrix}5\\\\-1\\\\-3\\end{pmatrix}', 'vec', chk=_nn),
            P('c', 'Find the Cartesian equation of the plane $\\Pi$ that contains $L_1$ and is parallel to $L_2$.', 3, 'H11.planes', {'t': 'plane', 'a': '5x-y-3z=6'}, '5x-y-3z=6', 'plane'),
            P('d', 'Find the distance from the point $(4,\\,0,\\,5)$ to $\\Pi$. (This is the shortest distance between the two lines.)', 3, 'H11.intersections', {'t': 'num', 'a': num(_dist12)}, f'\\dfrac{{1}}{{\\sqrt{{35}}}}\\approx{_dist12:.3g}', 'sf', chk=_dist12)]},
    ]}

# ================================================================ Paper 3 (GDC)
_u5 = [cmath.exp(2j * math.pi * k / 5) for k in range(5)]
_c25, _c45 = math.cos(2 * math.pi / 5), math.cos(4 * math.pi / 5)
f2 = lambda x: x * x * math.exp(-x)  # noqa: E731
_k32 = 1 / integrate(f2, 0, 60, 60000)
_E32 = _k32 * integrate(lambda x: x * f2(x), 0, 60, 60000)
_V32 = _k32 * integrate(lambda x: x * x * f2(x), 0, 60, 60000) - _E32 ** 2
_P32 = _k32 * integrate(f2, 0, 2)
_med32 = root(lambda m: _k32 * integrate(f2, 0, m, 4000) - 0.5, 1, 5)
_pent = shoelace(_u5)

P3 = {
    'id': 'P3A', 'paper': 3, 'version': 'A', 'calc': True, 'title': 'Paper 3', 'time': '60 minutes', 'minutes': 60, 'total': 55,
    'questions': [
        {'n': 1, 'stem': 'This question uses the fifth roots of unity to find exact values of trigonometric ratios.', 'parts': [
            P('a', 'Solve $z^5=1$, giving your answers in the form $\\operatorname{cis}\\theta$, where $-\\pi<\\theta\\leqslant\\pi$.', 3, 'H3.demoivre',
              {'t': 'cplx', 'a': ['1', 'cis(2pi/5)', 'cis(-2pi/5)', 'cis(4pi/5)', 'cis(-4pi/5)'], 'exact': True}, '1,\\ \\operatorname{cis}\\left(\\pm\\dfrac{2\\pi}{5}\\right),\\ \\operatorname{cis}\\left(\\pm\\dfrac{4\\pi}{5}\\right)', 'cplxlist', chk=_u5),
            P('b', 'Write down the sum of the five roots.', 1, 'H5.roots', {'t': 'num', 'a': '0'}, '0', chk=abs(sum(_u5))),
            P('c', 'Hence find the value of $\\cos\\dfrac{2\\pi}{5}+\\cos\\dfrac{4\\pi}{5}$.', 3, 'H3.polar', {'t': 'num', 'a': '-1/2'}, '-\\tfrac12', chk=_c25 + _c45),
            P('d', 'Use a double-angle identity and your answer to part (c) to find the exact value of $\\cos\\dfrac{2\\pi}{5}$.', 6, '10.identities', {'t': 'num', 'a': '(sqrt(5)-1)/4', 'exact': True}, '\\dfrac{\\sqrt5-1}{4}', 'exact', chk=_c25),
            P('e', 'Find the exact value of $\\cos\\dfrac{4\\pi}{5}$.', 2, '10.unitcircle', {'t': 'num', 'a': '-(1+sqrt(5))/4', 'exact': True}, '-\\dfrac{1+\\sqrt5}{4}', 'exact', chk=_c45),
            P('f', 'Hence write $z^4+z^3+z^2+z+1$ as a product of two quadratic factors with real coefficients, using exact values.', 5, 'H3.conjugate',
              {'t': 'expr', 'a': '(z^2-((sqrt(5)-1)/2)z+1)(z^2+((sqrt(5)+1)/2)z+1)', 'vars': ['z'], 'noX': True, 'form': {'re': '^\\(z\\^\\(?2\\)?.+\\)\\*?\\(z\\^\\(?2\\)?.+\\)$', 'msg': 'Right polynomial. Now write it as a product of two quadratics.'}},
              '\\left(z^2-\\tfrac{\\sqrt5-1}{2}z+1\\right)\\left(z^2+\\tfrac{\\sqrt5+1}{2}z+1\\right)', 'z', vx={'z': 1.3}, chk=float(np.real(np.prod([1.3 - r for r in _u5[1:]])))),
            P('g', 'Find the exact value of $\\sin\\dfrac{2\\pi}{5}$.', 3, '10.identities', {'t': 'num', 'a': 'sqrt(10+2sqrt(5))/4', 'exact': True}, '\\dfrac{\\sqrt{10+2\\sqrt5}}{4}', 'exact', chk=math.sin(2 * math.pi / 5)),
            P('h', 'The five roots are the vertices of a regular pentagon on an Argand diagram. Find the exact area of the pentagon.', 5, 'H2.argand', {'t': 'num', 'a': '5sqrt(10+2sqrt(5))/8', 'exact': True}, '\\dfrac{5\\sqrt{10+2\\sqrt5}}{8}', 'exact', chk=_pent)]},
        {'n': 2, 'stem': 'This question explores the family of functions $f_n(x)=x^ne^{-x}$, for $x\\geqslant0$ and $n\\in\\mathbb{Z}^+$, and the integrals $I_n=\\displaystyle\\int_0^\\infty x^ne^{-x}\\,\\mathrm{d}x$.', 'parts': [
            P('a', 'For $n=2$, find $f_2\'(x)$.', 2, '18.productquotient', {'t': 'expr', 'a': '2x*e^(-x)-x^2*e^(-x)'}, '2xe^{-x}-x^2e^{-x}', 'x', dchk=f2),
            P('b', 'Find the $x$-coordinate of the maximum point of the graph of $f_2$.', 2, '19.maxmin', {'t': 'num', 'a': '2'}, 'x=2', chk=root(lambda x: deriv(f2, x), 1, 3)),
            P('c', 'Find, in terms of $n$, the $x$-coordinate of the maximum point of the graph of $f_n$.', 2, '19.maxmin', {'t': 'expr', 'a': 'n', 'vars': ['n'], 'noX': True}, 'x=n', 'n',
              vx={'n': 3}, chk=root(lambda x: deriv(lambda t: t ** 3 * math.exp(-t), x), 2, 4)),
            P('d', 'Find the value of $I_0$.', 1, 'H13.limits', {'t': 'num', 'a': '1'}, 'I_0=1', chk=integrate(lambda x: math.exp(-x), 0, 60, 60000)),
            P('e', 'Integration by parts gives $I_n=nI_{n-1}$. Find the value of $I_3$.', 2, 'H14.parts', {'t': 'num', 'a': '6'}, 'I_3=6', chk=integrate(lambda x: x ** 3 * math.exp(-x), 0, 60, 60000), rel=1e-5),
            P('f', 'The continuous random variable $X$ has probability density function $g(x)=kx^2e^{-x}$ for $x\\geqslant0$. Find the value of $k$.', 2, 'H12.continuous', {'t': 'num', 'a': '1/2'}, 'k=\\tfrac12', chk=_k32, rel=1e-5),
            P('g', 'Find $E(X)$.', 3, 'H12.continuous', {'t': 'num', 'a': '3'}, 'E(X)=\\tfrac12I_3=3', chk=_E32, rel=1e-5),
            P('h', 'Find $\\operatorname{Var}(X)$.', 3, 'H12.continuous', {'t': 'num', 'a': '3'}, '\\tfrac12I_4-9=3', chk=_V32, rel=1e-4),
            P('i', 'Find $P(X<2)$.', 3, 'H12.continuous', {'t': 'num', 'a': num(_P32)}, f'1-5e^{{-2}}\\approx{_P32:.3g}', 'sf', chk=1 - 5 * math.exp(-2)),
            P('j', 'Write down the mode of $X$.', 2, 'H12.continuous', {'t': 'num', 'a': '2'}, '2', chk=2),
            P('k', 'Find the median of $X$.', 3, 'H12.continuous', {'t': 'num', 'a': num(_med32)}, f'{_med32:.4g}', 'sf', chk=_med32),
            P('l', 'Find the exact $x$-coordinates of the points of inflexion of the graph of $f_2$.', 2, '19.inflexion', {'t': 'list', 'a': ['2+sqrt(2)', '2-sqrt(2)'], 'exact': True}, 'x=2\\pm\\sqrt2', 'list',
              chk=roots_in(lambda x: deriv(lambda t: deriv(f2, t, 1e-4), x, 1e-4), 0.1, 5))]},
    ]}

PAPERS = [P1, P2, P3]

from specs_exam_mock import M1, M2, M3, M1B, M2B, M3B  # noqa: E402

PAPERS += [M1, M2, M3, M1B, M2B, M3B]
