"""AA HL diagnostic question bank, version A: two new items for each HL skill in aa-hl/diagnostic/skill-map.json.
The SL-core and bridging skills reuse the AA SL items (aa-sl/tools/specs_diagnostic.py), so the HL test covers
the whole course. New questions in the style of the IB papers (not copied). build_assess.py checks every answer
against an independent value: 'chk' (a number, complex number or list), 'pchk' (a point), 'fx' (the answer's
value as a function of x), 'dchk' (the answer is the derivative of this function) or 'ichk' (the derivative of
the answer is this function). Answers worked out with a GDC are given to 12 s.f. and accepted to 3 s.f."""
import cmath
import math
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'aa-sl' / 'tools'))
from assess_maths import root, integrate, num, deriv, D  # noqa: E402

LIST = 'Type all the answers, separated by commas.'
CART = 'Type complex numbers like 3 − 2i.'
POLAR = 'Type a complex number like 2cis(π/3): type π as pi.'
EULER = 'Type a complex number like 2e^(iπ/3): type π as pi.'
SF3 = 'Give your answer correct to 3 significant figures.'
DEG = 'Give your answer in degrees, correct to 3 significant figures (type the number only).'
ROOT = 'Type a root like 2sqrt3 or 2√3.'
PI = 'Type π as pi, e.g. 2pi/3.'
LN = 'Type ln for natural log, e.g. ln(5)/2.'
FX = 'Type your answer in terms of x.'
YX = 'Type y = ... in terms of x.'
PLUSC = 'Remember + C.'
PT3 = 'Type the point like (1, 2, −3).'
VEC = 'Type the vector like (2, −1, 3) or 2i − j + 3k.'
LINE = 'Type the line like r = (1, 2, 3) + λ(2, −1, 4). Type λ as lambda, or use t.'
PLANE = 'Type the plane like 2x − y + 4z = 12.'
GENERAL = 'Give the general solution with one arbitrary constant C, e.g. y = x ln x + Cx.'
INEQ = 'Type < or >, and <= or >= for ⩽ and ⩾.'

PF = {'re': '^(?!.*\\)\\().*/.*/', 'msg': 'Right expression. Now split it into partial fractions.'}
FACT = {'re': '^-?\\d*(\\([^()^]+\\)(\\^\\d)?)+$', 'msg': 'Right expression. Now write it fully factorised, as a product of brackets.'}
PRODUCT = {'re': '^\\((?:[^()]|\\(\\d\\))+\\)\\*?\\((?:[^()]|\\(\\d\\))+\\)$', 'msg': 'Right polynomial. Now write it as a product of two quadratics.'}
VEC_FORM = {'re': '^(r=)?[^=]*$', 'msg': 'Right line. Now write it in vector form, r = (…) + λ(…).'}

SECTIONS = [
    {'id': 'num', 'name': 'Number and algebra',
     'skills': ['H1.counting', 'H1.binomial', 'H1.partial', 'H2.arithmetic', 'H2.equations', 'H2.argand', 'H3.polar', 'H3.demoivre', 'H3.conjugate', 'H4.systems'],
     'core': ['1.exponents', '1.logs', '1.equations', '2.arithmetic', '2.geometric', '2.infinity', '2.finance', '3.terms'],
     'found': ['B1', 'B2', 'B3'], 'cap': 8, 'keys': ['x2', 'pow', 'sqrt', 'frac', 'exp', 'ln', 'i', 'cis', 'pi', 'br', 'pm']},
    {'id': 'fun', 'name': 'Functions',
     'skills': ['H5.factor', 'H5.roots', 'H5.graphs', 'H6.rational', 'H6.symmetry', 'H6.transformations', 'H7.modulus'],
     'core': ['4.lines', '4.functions', '4.inverse', '4.composite', '5.features', '5.transformations', '6.forms', '6.equations', '6.discriminant', '7.rational', '7.explog', '7.solving'],
     'found': ['B4', 'B5', 'B6', 'B7', 'B8'], 'cap': 7, 'keys': ['x2', 'pow', 'sqrt', 'frac', 'exp', 'ln', 'abs', 'br', 'le', 'ge', 'pm']},
    {'id': 'geo', 'name': 'Geometry and trigonometry',
     'skills': ['H8.reciprocal', 'H8.compound', 'H9.basics', 'H9.scalar', 'H10.equations', 'H10.relationships', 'H11.vector', 'H11.planes', 'H11.intersections'],
     'core': ['8.distance', '8.volume', '8.rightangled', '9.sine', '9.cosine', '9.radians', '10.unitcircle', '10.identities', '11.graphs', '11.modelling', '11.analytic'],
     'found': ['B9'], 'cap': 8, 'keys': ['x2', 'sqrt', 'frac', 'pi', 'sin', 'cos', 'tan', 'vec3', 'lam', 'br', 'pm']},
    {'id': 'stat', 'name': 'Statistics and probability',
     'skills': ['H12.bayes', 'H12.discrete', 'H12.continuous'],
     'core': ['12.boxplots', '12.cumfreq', '13.averages', '13.regression', '14.samplespace', '14.combined', '14.conditional', '15.drv', '15.binomial', '16.probabilities', '16.inverse', '16.unknown'],
     'found': ['B10'], 'cap': 6, 'keys': ['frac', 'sqrt', 'x2', 'pow', 'br', 'le', 'ge']},
    {'id': 'calc', 'name': 'Calculus',
     'skills': ['H13.limits', 'H13.implicit', 'H13.rates', 'H14.standard', 'H14.partial', 'H14.substitution', 'H14.parts', 'H15.xvolumes', 'H15.yvolumes',
                'H16.euler', 'H16.separable', 'H16.homogeneous', 'H16.integrating', 'H17.finding', 'H17.standard'],
     'core': ['17.differentiating', '17.increasing', '17.tangents', '18.standard', '18.chain', '18.productquotient', '18.second', '19.maxmin', '19.inflexion', '19.optimisation',
              '20.indefinite', '20.inspection', '20.definite', '21.differentiating', '21.integrating', '21.distance'],
     'found': [], 'cap': 11, 'keys': ['x2', 'pow', 'sqrt', 'frac', 'exp', 'ln', 'sin', 'cos', 'tan', 'arctan', 'pi', 'br', 'abs', 'C']},
]


def I(skill, calc, q, part, type=None, **chk):
    it = {'skill': skill, 'calc': calc, 'q': q, 'part': part}
    if type:
        it['type'] = type
    it.update(chk)
    return it


def gbin(n, k):
    """Generalised binomial coefficient n(n−1)…(n−k+1)/k!"""
    c = 1.0
    for j in range(k):
        c *= (n - j) / (j + 1)
    return c


def euler(f, x, y, h, n):
    for _ in range(n):
        y += h * f(x, y)
        x += h
    return y


def rk4(f, x, y, x1, n=400):
    """Numerical solution of dy/dx = f(x, y) from (x, y) to x1."""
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


# independent values used below
_roots3 = np.roots([2, -5, 3, 7])
_recip = sum(1 / r for r in _roots3).real
_prod4 = np.prod(np.roots([3, -2, 0, 5, -9])).real
_sys = np.linalg.solve([[1, 1, 1], [2, -1, 3], [1, 2, -1]], [6, 9, 2])
_ang9 = math.degrees(math.acos(dot([2, 1, -2], [1, 3, 1]) / (mag([2, 1, -2]) * mag([1, 3, 1]))))
_w10 = [3 - 1, 1 - 0, 4 - 0]
_d10 = mag(cross(_w10, [1, 2, 2])) / mag([1, 2, 2])
_area11 = mag(cross([2, 1, -1], [-1, 2, 2])) / 2
_ang11 = math.degrees(math.asin(abs(dot([1, 2, 2], [2, -1, 2])) / (mag([1, 2, 2]) * mag([2, -1, 2]))))
_bayes = 0.02 * 0.95 / (0.02 * 0.95 + 0.98 * 0.10)
_med = root(lambda m: integrate(lambda x: 3 * x * x / 8, 0, m, 4000) - 0.5, 0.5, 2)
_vol15 = math.pi * integrate(lambda x: 1 / (1 + x * x) ** 2, 0, 1)
_voly15 = math.pi * integrate(lambda y: math.exp(2 * y), 0, 2)
_ff = lambda k, x: (lambda y: (2 * y + 3) / (y - k))((2 * x + 3) / (x - k))
_selfinv = next(k / 100 for k in range(-500, 500) if k / 100 not in (1.7, 3.3) and abs(_ff(k / 100, 1.7) - 1.7) < 1e-9 and abs(_ff(k / 100, 3.3) - 3.3) < 1e-9)
_e1 = euler(lambda x, y: x + y, 0, 1, 0.1, 3)
_e2 = euler(lambda x, y: x * y, 1, 2, 0.25, 4)
_g = lambda x: math.exp(math.sin(x))
_mc = [_g(0), deriv(_g, 0), (_g(1e-4) - 2 * _g(0) + _g(-1e-4)) / 1e-8 / 2]

ITEMS = [
    # ---------------- H1 Counting, binomial, partial fractions
    I('H1.counting', False, 'Four boys and three girls stand in a line. Find the number of possible arrangements if the three girls must stand next to each other.',
      {'t': 'num', 'a': '720', 'wrong': [{'v': '5040', 'msg': 'that counts every arrangement: treat the three girls as one block'}, {'v': '120', 'msg': 'the girls can also be arranged within their block'}]},
      chk=math.factorial(5) * math.factorial(3)),
    I('H1.counting', True, 'A committee of 4 people is chosen from 6 teachers and 5 students. Find the number of committees that contain at least one student.',
      {'t': 'num', 'a': '315', 'wrong': [{'v': '330', 'msg': 'that counts every committee: subtract those with no students'}]},
      chk=math.comb(11, 4) - math.comb(6, 4)),
    I('H1.binomial', False, 'Find the first three terms in the expansion of $(1+2x)^{-\\frac12}$, in ascending powers of $x$.',
      {'t': 'expr', 'a': '1-x+3x^2/2', 'hints': [{'e': '1-x+3x^2/8', 'msg': 'square the 2 as well: the third term uses (2x)²'}]}, FX,
      fx=lambda x: sum(gbin(-0.5, k) * (2 * x) ** k for k in range(3))),
    I('H1.binomial', False, 'Find the coefficient of $x^2$ in the expansion of $(3-x)^{-2}$ in ascending powers of $x$.',
      {'t': 'num', 'a': '1/27', 'wrong': [{'v': '3', 'msg': 'take out 3⁻² first: (3 − x)⁻² = (1/9)(1 − x/3)⁻²'}]},
      chk=gbin(-2, 2) * (-1 / 3) ** 2 / 9),
    I('H1.partial', False, 'Express $\\dfrac{5x+1}{(x-1)(x+2)}$ in partial fractions.',
      {'t': 'expr', 'a': '2/(x-1)+3/(x+2)', 'form': PF, 'dom': [1.5, 3]}, 'Type fractions like 2/(x − 1) + 3/(x + 2).',
      fx=lambda x: (5 * x + 1) / ((x - 1) * (x + 2))),
    I('H1.partial', False, 'Express $\\dfrac{x+7}{x^2-x-6}$ in partial fractions.',
      {'t': 'expr', 'a': '2/(x-3)-1/(x+2)', 'form': PF, 'dom': [3.5, 5]}, 'Type fractions like 2/(x − 1) + 3/(x + 2).',
      fx=lambda x: (x + 7) / (x * x - x - 6)),
    # ---------------- H2 Complex numbers: Cartesian form
    I('H2.arithmetic', False, 'Let $z=3-2i$ and $w=1+i$. Find $\\dfrac{z}{w}$ in the form $a+bi$.',
      {'t': 'cplx', 'a': '1/2-5i/2', 'form': 'cart'}, CART, chk=(3 - 2j) / (1 + 1j)),
    I('H2.arithmetic', False, 'Find $(2+i)^3$ in the form $a+bi$.',
      {'t': 'cplx', 'a': '2+11i', 'form': 'cart'}, CART, chk=(2 + 1j) ** 3),
    I('H2.equations', False, 'Solve $z^2-4z+13=0$.',
      {'t': 'cplx', 'a': ['2+3i', '2-3i'], 'form': 'cart'}, LIST + ' ' + CART, chk=[2 + 3j, 2 - 3j]),
    I('H2.equations', False, 'Find the complex number $z$ such that $2z+3iz^*=8+7i$. Give your answer in the form $a+bi$.',
      {'t': 'cplx', 'a': '1+2i', 'form': 'cart'}, CART,
      chk=complex(*np.linalg.solve([[2, 3], [3, 2]], [8, 7]))),
    I('H2.argand', False, 'The complex numbers $z_1=1+2i$ and $z_2=4-2i$ are represented by points $A$ and $B$ on an Argand diagram. Find the distance $AB$.',
      {'t': 'num', 'a': '5'}, chk=abs((4 - 2j) - (1 + 2j))),
    I('H2.argand', False, 'The complex number $z$ satisfies $|z-(3-4i)|=2$. Find the least possible value of $|z|$.',
      {'t': 'num', 'a': '3', 'wrong': [{'v': '7', 'msg': 'that is the greatest value'}]},
      chk=min(abs((3 - 4j) + 2 * cmath.exp(1j * t / 1000)) for t in range(6284))),
    # ---------------- H3 Polar form and De Moivre
    I('H3.polar', False, 'Write $z=-1+\\sqrt3\\,i$ in the form $r\\operatorname{cis}\\theta$, where $r>0$ and $-\\pi<\\theta\\leqslant\\pi$.',
      {'t': 'cplx', 'a': '2cis(2pi/3)', 'form': 'polar', 'principal': True, 'exact': True,
       'wrong': [{'v': '2cis(-pi/3)', 'msg': 'check the quadrant: −1 + √3i is in the second quadrant'}]}, POLAR, chk=-1 + math.sqrt(3) * 1j),
    I('H3.polar', False, 'Write $\\dfrac{4\\operatorname{cis}\\frac{5\\pi}{6}}{2\\operatorname{cis}\\frac{\\pi}{3}}$ in the form $a+bi$.',
      {'t': 'cplx', 'a': '2i', 'form': 'cart'}, CART, chk=4 * cmath.exp(5j * math.pi / 6) / (2 * cmath.exp(1j * math.pi / 3))),
    I('H3.demoivre', False, 'Use De Moivre\'s theorem to find $(1+i)^8$.',
      {'t': 'cplx', 'a': '16'}, CART, chk=(1 + 1j) ** 8),
    I('H3.demoivre', False, 'Solve $z^3=8i$, giving your answers in the form $r\\operatorname{cis}\\theta$, where $r>0$ and $-\\pi<\\theta\\leqslant\\pi$.',
      {'t': 'cplx', 'a': ['2cis(pi/6)', '2cis(5pi/6)', '2cis(-pi/2)'], 'form': 'polar', 'principal': True, 'exact': True}, LIST + ' ' + POLAR,
      chk=list(np.roots([1, 0, 0, -8j]))),
    I('H3.conjugate', False, 'One root of $z^3-5z^2+17z-13=0$ is $2+3i$. Find the other two roots.',
      {'t': 'cplx', 'a': ['2-3i', '1']}, LIST + ' ' + CART, chk=[r for r in np.roots([1, -5, 17, -13]) if abs(r - (2 + 3j)) > 1e-6]),
    I('H3.conjugate', False, 'A quartic polynomial $p(z)$ has real coefficients and leading coefficient 1. Two of its roots are $i$ and $1-2i$. Write $p(z)$ as a product of two quadratic factors with real coefficients.',
      {'t': 'expr', 'a': '(z^2+1)(z^2-2z+5)', 'vars': ['z'], 'noX': True, 'form': PRODUCT}, 'Type brackets, e.g. (z² + 4)(z² − z + 1).',
      vx={'z': 1.3}, chk=float(np.real(np.prod([1.3 - r for r in (1j, -1j, 1 - 2j, 1 + 2j)])))),
    # ---------------- H4 Systems of equations
    I('H4.systems', True, 'Solve the system of equations\n$x+y+z=6$, $\\ 2x-y+3z=9$, $\\ x+2y-z=2$.',
      {'t': 'point3', 'a': '(1,2,3)'}, 'Type your answer as (x, y, z).', pchk=list(_sys)),
    I('H4.systems', False, 'The system of equations $x+2y-z=3$, $\\ 2x+y+z=4$, $\\ 4x+5y-z=k$ has infinitely many solutions. Find the value of $k$.',
      {'t': 'num', 'a': '10'}, chk=2 * 3 + 4),
    # ---------------- H5 Polynomials
    I('H5.factor', False, 'Let $f(x)=2x^3+ax^2+bx-6$. $(x-2)$ is a factor of $f(x)$, and when $f(x)$ is divided by $(x+1)$ the remainder is $-12$. Find the value of $a$ and the value of $b$.',
      {'t': 'point', 'a': '(-3,1)'}, 'Type your answer as (a, b).', pchk=list(np.linalg.solve([[4, 2], [1, -1]], [-10, -4]))),
    I('H5.factor', False, 'Factorise $x^3-2x^2-5x+6$ fully.',
      {'t': 'expr', 'a': '(x-1)(x-3)(x+2)', 'form': FACT}, 'Type brackets, e.g. (x + 1)(x − 2)(x − 4).', fx=lambda x: x ** 3 - 2 * x * x - 5 * x + 6),
    I('H5.roots', False, 'The equation $2x^3-5x^2+3x+7=0$ has roots $\\alpha$, $\\beta$ and $\\gamma$. Find the value of $\\dfrac1\\alpha+\\dfrac1\\beta+\\dfrac1\\gamma$.',
      {'t': 'num', 'a': '-3/7', 'wrong': [{'v': '3/7', 'msg': 'check the sign of αβγ: for a cubic it is −d/a'}]}, chk=_recip),
    I('H5.roots', False, 'The equation $3x^4-2x^3+5x-9=0$ has roots $\\alpha$, $\\beta$, $\\gamma$ and $\\delta$. Find the value of $\\alpha\\beta\\gamma\\delta$.',
      {'t': 'num', 'a': '-3', 'wrong': [{'v': '3', 'msg': 'for a quartic the product of the roots is +e/a'}]}, chk=_prod4),
    I('H5.graphs', False, 'Write down the coordinates of the point where the graph of $y=(x+1)^2(x-3)$ touches the $x$-axis.',
      {'t': 'point', 'a': '(-1,0)', 'wrong': [{'v': '(3,0)', 'msg': 'the graph crosses the x-axis there; it touches at the repeated root'}]}, 'Type a point as (x, y).', pchk=[-1, 0]),
    I('H5.graphs', False, 'The graph of a cubic $y=f(x)$ touches the $x$-axis at $x=2$, crosses it at $x=-1$, and passes through $(0,\\,8)$. Find $f(x)$.',
      {'t': 'expr', 'a': '2(x-2)^2(x+1)'}, FX, fx=lambda x: 8 / ((0 - 2) ** 2 * (0 + 1)) * (x - 2) ** 2 * (x + 1)),
    # ---------------- H6 Rational functions and further graphs
    I('H6.rational', False, 'Find the equation of the oblique asymptote of the graph of $y=\\dfrac{2x^2+3x-1}{x+2}$.',
      {'t': 'eqn', 'a': 'y=2x-1', 'through': [0, -1]}, 'Type an equation, e.g. y = 3x + 2.'),
    I('H6.rational', False, 'Find the equations of the vertical asymptotes of the graph of $y=\\dfrac{x^2-4}{x^2-2x-3}$.',
      {'t': 'list', 'a': ['3', '-1'], 'wrong': [{'v': '2', 'msg': 'x = ±2 are the x-intercepts: asymptotes come from the denominator'}]}, 'Type the x-values, separated by commas, e.g. 2, −5.',
      chk=sorted(np.roots([1, -2, -3]).real, reverse=True)),
    I('H6.symmetry', False, 'The function $f(x)=x^3+ax^2+bx+c$ is an odd function, and $f(1)=4$. Find $f(x)$.',
      {'t': 'expr', 'a': 'x^3+3x'}, FX, fx=lambda x: x ** 3 + (4 - 1) * x),
    I('H6.symmetry', False, 'The function $f(x)=\\dfrac{2x+3}{x-k}$, $x\\neq k$, is self-inverse. Find the value of $k$.',
      {'t': 'num', 'a': '2'}, chk=_selfinv),
    I('H6.transformations', False, 'Let $f(x)=x^2-4x+3$. Find the equations of the vertical asymptotes of the graph of $y=\\dfrac{1}{f(x)}$.',
      {'t': 'list', 'a': ['1', '3']}, 'Type the x-values, separated by commas, e.g. 2, −5.', chk=[1, 3]),
    I('H6.transformations', False, 'The graph of $y=x^2+2x+5$ has a minimum point at $(-1,\\,4)$. Write down the coordinates of the maximum point of the graph of $y=\\dfrac{1}{x^2+2x+5}$.',
      {'t': 'point', 'a': '(-1,1/4)', 'wrong': [{'v': '(-1,4)', 'msg': 'the y-coordinate becomes its reciprocal'}]}, 'Type a point as (x, y).', pchk=[-1, 1 / 4]),
    # ---------------- H7 Inequalities and modulus
    I('H7.modulus', False, 'Solve $|2x-3|=x+3$.',
      {'t': 'list', 'a': ['0', '6']}, LIST, chk=[r for r in (6, 0) if abs(abs(2 * r - 3) - (r + 3)) < 1e-12]),
    I('H7.modulus', False, 'Solve the inequality $|x-2|<2x+1$.',
      {'t': 'ineq', 'a': 'x>1/3'}, INEQ),
    # ---------------- H8 Further trigonometry
    I('H8.reciprocal', False, 'Given that $\\tan\\theta=\\dfrac34$ and $\\pi<\\theta<\\dfrac{3\\pi}{2}$, find the exact value of $\\sec\\theta$.',
      {'t': 'num', 'a': '-5/4', 'wrong': [{'v': '5/4', 'msg': 'cos θ, and so sec θ, is negative in the third quadrant'}]}, chk=1 / math.cos(math.pi + math.atan(0.75))),
    I('H8.reciprocal', False, 'Find the exact value of $\\sin\\left(\\arccos\\dfrac23\\right)$.',
      {'t': 'num', 'a': 'sqrt(5)/3', 'exact': True}, ROOT, chk=math.sin(math.acos(2 / 3))),
    I('H8.compound', False, 'Find the exact value of $\\cos15^\\circ$.',
      {'t': 'num', 'a': '(sqrt(6)+sqrt(2))/4', 'exact': True, 'wrong': [{'v': '(sqrt(6)-sqrt(2))/4', 'msg': 'that is sin 15°: check the sign in cos(A − B)'}]}, ROOT, chk=math.cos(15 * D)),
    I('H8.compound', False, 'Given that $\\sin A=\\dfrac35$ and $\\cos B=\\dfrac{5}{13}$, where $A$ and $B$ are acute, find the exact value of $\\sin(A+B)$.',
      {'t': 'num', 'a': '63/65', 'wrong': [{'v': '33/65', 'msg': 'sin(A + B) = sin A cos B + cos A sin B: both terms are added'}]}, chk=math.sin(math.asin(0.6) + math.acos(5 / 13))),
    # ---------------- H9 Vectors
    I('H9.basics', False, 'The points $A(1,\\,-2,\\,4)$ and $B(7,\\,1,\\,-2)$ are joined. $P$ lies on $[AB]$ with $AP:PB=1:2$. Find the coordinates of $P$.',
      {'t': 'point3', 'a': '(3,-1,2)'}, PT3, pchk=[1 + (7 - 1) / 3, -2 + 3 / 3, 4 - 6 / 3]),
    I('H9.basics', False, 'Find the unit vector in the direction of $2\\boldsymbol i-\\boldsymbol j+2\\boldsymbol k$.',
      {'t': 'vec', 'a': '(1/3)(2,-1,2)', 'exact': True, 'par': 'Right direction. Now divide by the magnitude to make its length 1.'}, VEC,
      chk=[c / 3 for c in (2, -1, 2)]),
    I('H9.scalar', True, 'Find the angle between the vectors $\\begin{pmatrix}2\\\\1\\\\-2\\end{pmatrix}$ and $\\begin{pmatrix}1\\\\3\\\\1\\end{pmatrix}$.',
      {'t': 'num', 'a': num(_ang9)}, DEG, chk=_ang9),
    I('H9.scalar', False, 'The vectors $\\begin{pmatrix}p\\\\2\\\\-1\\end{pmatrix}$ and $\\begin{pmatrix}3\\\\p\\\\4\\end{pmatrix}$ are perpendicular. Find the value of $p$.',
      {'t': 'num', 'a': '4/5'}, chk=root(lambda p: 3 * p + 2 * p - 4, -5, 5)),
    # ---------------- H10 Lines
    I('H10.equations', False, 'Find a vector equation of the line through $A(2,\\,-1,\\,3)$ and $B(5,\\,1,\\,2)$.',
      {'t': 'vline', 'a': '(2,-1,3)+λ(3,2,-1)', 'form': VEC_FORM}, LINE),
    I('H10.equations', False, 'The line $L$ has Cartesian equation $\\dfrac{x-1}{2}=\\dfrac{y+3}{-1}=\\dfrac{z}{4}$. Write down a vector equation of $L$.',
      {'t': 'vline', 'a': '(1,-3,0)+λ(2,-1,4)', 'form': VEC_FORM}, LINE),
    I('H10.relationships', False, 'Find the point of intersection of the lines $\\boldsymbol r=\\begin{pmatrix}1\\\\0\\\\2\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\1\\\\-1\\end{pmatrix}$ and $\\boldsymbol r=\\begin{pmatrix}2\\\\4\\\\-1\\end{pmatrix}+\\mu\\begin{pmatrix}1\\\\-2\\\\1\\end{pmatrix}$.',
      {'t': 'point3', 'a': '(3,2,0)'}, PT3,
      pchk=(lambda lm: [1 + lm[0], lm[0], 2 - lm[0]])(np.linalg.solve([[1, -1], [1, 2]], [1, 4]))),
    I('H10.relationships', True, 'Find the shortest distance from the point $P(3,\\,1,\\,4)$ to the line $\\boldsymbol r=\\begin{pmatrix}1\\\\0\\\\0\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\2\\\\2\\end{pmatrix}$.',
      {'t': 'num', 'a': 'sqrt(5)'}, SF3, chk=_d10),
    # ---------------- H11 Vector product and planes
    I('H11.vector', False, 'Find $\\begin{pmatrix}1\\\\2\\\\-1\\end{pmatrix}\\times\\begin{pmatrix}3\\\\0\\\\2\\end{pmatrix}$.',
      {'t': 'vec', 'a': '(4,-5,-6)'}, VEC, chk=cross([1, 2, -1], [3, 0, 2])),
    I('H11.vector', True, 'Find the area of the triangle with vertices $A(1,\\,0,\\,1)$, $B(3,\\,1,\\,0)$ and $C(0,\\,2,\\,3)$.',
      {'t': 'num', 'a': num(_area11), 'wrong': [{'v': num(2 * _area11), 'sf': True, 'msg': 'that is the area of the parallelogram: halve it'}]}, SF3, chk=_area11),
    I('H11.planes', False, 'Find the Cartesian equation of the plane through $A(1,\\,1,\\,0)$, $B(2,\\,0,\\,1)$ and $C(0,\\,1,\\,3)$.',
      {'t': 'plane', 'a': '3x+4y+z=7'}, PLANE),
    I('H11.planes', False, 'Find the Cartesian equation of the plane that contains the line $\\boldsymbol r=\\begin{pmatrix}1\\\\2\\\\0\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\0\\\\1\\end{pmatrix}$ and the point $(2,\\,3,\\,4)$.',
      {'t': 'plane', 'a': 'x+3y-z=7'}, PLANE),
    I('H11.intersections', False, 'Find the coordinates of the point where the line $\\boldsymbol r=\\begin{pmatrix}1\\\\-2\\\\3\\end{pmatrix}+\\lambda\\begin{pmatrix}2\\\\1\\\\-1\\end{pmatrix}$ meets the plane $x+y+z=6$.',
      {'t': 'point3', 'a': '(5,0,1)'}, PT3, pchk=(lambda l: [1 + 2 * l, -2 + l, 3 - l])(root(lambda l: (1 + 2 * l) + (-2 + l) + (3 - l) - 6, -10, 10))),
    I('H11.intersections', True, 'Find the acute angle between the line $\\boldsymbol r=\\begin{pmatrix}0\\\\1\\\\2\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\2\\\\2\\end{pmatrix}$ and the plane $2x-y+2z=5$.',
      {'t': 'num', 'a': num(_ang11), 'wrong': [{'v': num(90 - _ang11), 'sf': True, 'msg': 'that is the angle with the normal: subtract it from 90°'}]}, DEG, chk=_ang11),
    # ---------------- H12 Bayes and random variables
    I('H12.bayes', True, '2% of a population have a disease. A test is positive for 95% of people with the disease and for 10% of people without it. A person tests positive. Find the probability that they have the disease.',
      {'t': 'num', 'a': num(_bayes), 'wrong': [{'v': '0.95', 'msg': 'that is P(positive | disease): reverse it with Bayes\' theorem'}]}, SF3, chk=_bayes),
    I('H12.bayes', False, 'Bag A holds 3 red and 2 blue balls; bag B holds 1 red and 4 blue balls. A fair coin is tossed to choose a bag, and a ball is taken from it. Given that the ball is red, find the probability that it came from bag A.',
      {'t': 'num', 'a': '3/4'}, chk=(0.5 * 3 / 5) / (0.5 * 3 / 5 + 0.5 * 1 / 5)),
    I('H12.discrete', False, 'A random variable $X$ has $E(X)=4$ and $\\operatorname{Var}(X)=3$. Find $\\operatorname{Var}(5-2X)$.',
      {'t': 'num', 'a': '12', 'wrong': [{'v': '-6', 'msg': 'Var(aX + b) = a²Var(X): square the −2'}, {'v': '6', 'msg': 'Var(aX + b) = a²Var(X): square the −2'}]}, chk=(-2) ** 2 * 3),
    I('H12.discrete', False, '$X$ takes the values 1, 2 and 3 with probabilities 0.2, 0.5 and 0.3. Find $\\operatorname{Var}(X)$.',
      {'t': 'num', 'a': '0.49'}, chk=sum(p * (x - 2.1) ** 2 for x, p in ((1, .2), (2, .5), (3, .3)))),
    I('H12.continuous', False, 'A continuous random variable $X$ has probability density function $f(x)=kx(4-x)$ for $0\\leqslant x\\leqslant4$, and $f(x)=0$ otherwise. Find the value of $k$.',
      {'t': 'num', 'a': '3/32'}, chk=1 / integrate(lambda x: x * (4 - x), 0, 4)),
    I('H12.continuous', True, 'A continuous random variable $X$ has probability density function $f(x)=\\frac38x^2$ for $0\\leqslant x\\leqslant2$, and $f(x)=0$ otherwise. Find the median of $X$.',
      {'t': 'num', 'a': num(4 ** (1 / 3))}, SF3, chk=_med),
    # ---------------- H13 Limits, implicit differentiation, related rates
    I('H13.limits', False, 'Find $\\displaystyle\\lim_{x\\to0}\\frac{e^{2x}-1-2x}{x^2}$.',
      {'t': 'num', 'a': '2'}, chk=(math.exp(2e-4) - 1 - 2e-4) / 1e-8, rel=1e-3),
    I('H13.limits', False, 'Find $\\displaystyle\\lim_{x\\to1}\\frac{\\ln x}{x^2-1}$.',
      {'t': 'num', 'a': '1/2'}, chk=math.log(1 + 1e-7) / ((1 + 1e-7) ** 2 - 1), rel=1e-5),
    I('H13.implicit', False, 'A curve has equation $x^2+xy+y^3=7$. Find the gradient of the curve at the point $(2,\\,1)$.',
      {'t': 'num', 'a': '-1'}, chk=-(2 * 2 + 1) / (2 + 3 * 1 ** 2)),
    I('H13.implicit', False, 'A curve has equation $y^2=x^3+3xy+1$. Find the gradient of the curve at the point $(0,\\,1)$.',
      {'t': 'num', 'a': '3/2'}, chk=(3 * 0 ** 2 + 3 * 1) / (2 * 1 - 3 * 0)),
    I('H13.rates', False, 'The radius of a circle increases at a constant rate of $0.5\\text{ cm s}^{-1}$. Find the rate at which its area is increasing when the radius is 4 cm.',
      {'t': 'num', 'a': '4pi'}, 'Type π as pi, e.g. 3pi. Units are not needed.', chk=deriv(lambda r: math.pi * r * r, 4) * 0.5),
    I('H13.rates', True, 'A 5 m ladder leans against a vertical wall. Its foot slides away from the wall at $0.3\\text{ m s}^{-1}$. Find the speed at which the top of the ladder slides down the wall when the foot is 3 m from the wall.',
      {'t': 'num', 'a': '0.225'}, SF3 + ' Units are not needed.', chk=-deriv(lambda x: math.sqrt(25 - x * x), 3) * 0.3),
    # ---------------- H14 Further calculus
    I('H14.standard', False, 'Find $f\'(x)$ for $f(x)=\\arctan(2x)$.',
      {'t': 'expr', 'a': '2/(1+4x^2)', 'hints': [{'e': '1/(1+4x^2)', 'msg': 'multiply by 2, the derivative of the inside'}]}, FX, dchk=lambda x: math.atan(2 * x)),
    I('H14.standard', False, 'Find $\\displaystyle\\int\\frac{1}{\\sqrt{9-x^2}}\\,\\mathrm{d}x$.',
      {'t': 'expr', 'a': 'arcsin(x/3)', 'plusC': True, 'dom': [0.5, 2.6]}, PLUSC, ichk=lambda x: 1 / math.sqrt(9 - x * x)),
    I('H14.partial', False, 'Find $\\displaystyle\\int\\frac{5x+1}{(x-1)(x+2)}\\,\\mathrm{d}x$, for $x>1$.',
      {'t': 'expr', 'a': '2ln(x-1)+3ln(x+2)', 'plusC': True, 'dom': [1.5, 3]}, PLUSC + ' ' + LN, ichk=lambda x: (5 * x + 1) / ((x - 1) * (x + 2))),
    I('H14.partial', False, 'Find the exact value of $\\displaystyle\\int_2^4\\frac{2}{x^2-1}\\,\\mathrm{d}x$. Give your answer as a single logarithm.',
      {'t': 'num', 'a': 'ln(9/5)', 'exact': True}, LN, chk=integrate(lambda x: 2 / (x * x - 1), 2, 4)),
    I('H14.substitution', False, 'Use the substitution $u=x+1$ to find $\\displaystyle\\int x\\sqrt{x+1}\\,\\mathrm{d}x$.',
      {'t': 'expr', 'a': '(2/5)(x+1)^(5/2)-(2/3)(x+1)^(3/2)', 'plusC': True}, PLUSC + ' Give your answer in terms of x.', ichk=lambda x: x * math.sqrt(x + 1)),
    I('H14.substitution', False, 'Use the substitution $u=x+1$ to find the exact value of $\\displaystyle\\int_0^3\\frac{x}{\\sqrt{x+1}}\\,\\mathrm{d}x$.',
      {'t': 'num', 'a': '8/3'}, chk=integrate(lambda x: x / math.sqrt(x + 1), 0, 3)),
    I('H14.parts', False, 'Find $\\displaystyle\\int xe^{2x}\\,\\mathrm{d}x$.',
      {'t': 'expr', 'a': 'x*e^(2x)/2-e^(2x)/4', 'plusC': True, 'dom': [0.2, 1.5]}, PLUSC, ichk=lambda x: x * math.exp(2 * x)),
    I('H14.parts', False, 'Find the exact value of $\\displaystyle\\int_1^e x\\ln x\\,\\mathrm{d}x$.',
      {'t': 'num', 'a': '(e^2+1)/4', 'exact': True}, 'Type e for the number e, e.g. (e^2 − 1)/2.', chk=integrate(lambda x: x * math.log(x), 1, math.e)),
    # ---------------- H15 Volumes of revolution
    I('H15.xvolumes', False, 'The region enclosed by $y=\\sqrt x$, the $x$-axis and the line $x=4$ is rotated through $2\\pi$ about the $x$-axis. Find the volume of the solid formed.',
      {'t': 'num', 'a': '8pi', 'exact': True}, PI, chk=math.pi * integrate(lambda x: x, 0, 4)),
    I('H15.xvolumes', True, 'The region enclosed by $y=\\dfrac{1}{1+x^2}$, the $x$-axis, the $y$-axis and the line $x=1$ is rotated through $2\\pi$ about the $x$-axis. Find the volume of the solid formed.',
      {'t': 'num', 'a': num(_vol15)}, SF3, chk=_vol15),
    I('H15.yvolumes', False, 'The region enclosed by $y=x^2$ for $x\\geqslant0$, the $y$-axis and the lines $y=1$ and $y=4$ is rotated through $2\\pi$ about the $y$-axis. Find the volume of the solid formed.',
      {'t': 'num', 'a': '15pi/2', 'exact': True}, PI, chk=math.pi * integrate(lambda y: y, 1, 4)),
    I('H15.yvolumes', True, 'The region enclosed by $y=\\ln x$, the $y$-axis, the $x$-axis and the line $y=2$ is rotated through $2\\pi$ about the $y$-axis. Find the volume of the solid formed.',
      {'t': 'num', 'a': num(_voly15)}, SF3, chk=_voly15),
    # ---------------- H16 Differential equations
    I('H16.euler', True, '$\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=x+y$, and $y=1$ when $x=0$. Use Euler\'s method with a step length of 0.1 to find an approximate value of $y$ when $x=0.3$.',
      {'t': 'num', 'a': '1.362'}, 'Give your answer correct to 4 significant figures.', chk=_e1),
    I('H16.euler', True, '$\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=xy$, and $y=2$ when $x=1$. Use Euler\'s method with a step length of 0.25 to find an approximate value of $y$ when $x=2$.',
      {'t': 'num', 'a': num(_e2)}, SF3, chk=_e2),
    I('H16.separable', False, 'Solve $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=2xy$, given that $y=3$ when $x=0$. Give $y$ in terms of $x$.',
      {'t': 'expr', 'a': '3e^(x^2)', 'dom': [0.2, 1.5]}, YX, fx=lambda x: rk4(lambda t, y: 2 * t * y, 0, 3, x)),
    I('H16.separable', False, 'Find the general solution of $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=x(1+y^2)$.',
      {'t': 'ode', 'f': 'x*(1+y^2)', 'a': 'y=tan(x^2/2+C)', 'dom': [0.3, 1.2], 'ydom': [-0.8, 0.8]}, GENERAL),
    I('H16.homogeneous', False, 'Use the substitution $y=vx$ to find the general solution of $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=\\dfrac{x+y}{x}$, for $x>0$.',
      {'t': 'ode', 'f': '(x+y)/x', 'a': 'y=x*ln(x)+C*x'}, GENERAL),
    I('H16.homogeneous', False, 'Use the substitution $y=vx$ to solve $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}=\\dfrac{y}{x}+\\dfrac{x}{y}$, for $x,y>0$, given that $y=2$ when $x=1$. Give $y$ in terms of $x$.',
      {'t': 'expr', 'a': 'x*sqrt(2ln(x)+4)', 'dom': [1, 2.6]}, YX,
      fx=lambda x: rk4(lambda t, y: y / t + t / y, 1, 2, x)),
    I('H16.integrating', False, 'Solve $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}+\\dfrac{2}{x}y=4x$, for $x>0$, given that $y=3$ when $x=1$. Give $y$ in terms of $x$.',
      {'t': 'expr', 'a': 'x^2+2/x^2', 'dom': [1, 2.6]}, YX,
      fx=lambda x: rk4(lambda t, y: 4 * t - 2 * y / t, 1, 3, x)),
    I('H16.integrating', False, 'Find the general solution of $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}-y=e^{2x}$.',
      {'t': 'ode', 'f': 'y+e^(2x)', 'a': 'y=e^(2x)+C*e^x'}, GENERAL),
    # ---------------- H17 Maclaurin series
    I('H17.finding', False, 'Find the Maclaurin series for $f(x)=e^{\\sin x}$, up to and including the term in $x^2$.',
      {'t': 'expr', 'a': '1+x+x^2/2'}, FX, fx=lambda x: _mc[0] + _mc[1] * x + _mc[2] * x * x, rel=1e-4),
    I('H17.finding', False, 'A function $f$ has $f(0)=2$, $f\'(0)=-1$, $f\'\'(0)=6$ and $f\'\'\'(0)=-12$. Write down the Maclaurin series for $f(x)$, up to and including the term in $x^3$.',
      {'t': 'expr', 'a': '2-x+3x^2-2x^3', 'hints': [{'e': '2-x+6x^2-12x^3', 'msg': 'divide each derivative by n!'}]}, FX,
      fx=lambda x: sum(c * x ** n / math.factorial(n) for n, c in enumerate([2, -1, 6, -12]))),
    I('H17.standard', False, 'Use the Maclaurin series for $e^x$ to find the Maclaurin series for $xe^{-x^2}$, up to and including the term in $x^5$.',
      {'t': 'expr', 'a': 'x-x^3+x^5/2'}, FX, fx=lambda x: x * sum((-x * x) ** n / math.factorial(n) for n in range(3))),
    I('H17.standard', False, 'Use Maclaurin series to find $\\displaystyle\\lim_{x\\to0}\\frac{\\sin x-x}{x^3}$.',
      {'t': 'num', 'a': '-1/6'}, chk=(math.sin(1e-3) - 1e-3) / 1e-9, rel=1e-5),
]
