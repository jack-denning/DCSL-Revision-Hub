"""AA HL Mock Exam Practice papers, version A: M1A (Paper 1), M2A (Paper 2) and M3A (Paper 3), in the same format as
P1A, P2A and P3A. They cover the department scheme of work's Units 1 to 9 only: the last two units, HL ODEs and
limits (l'Hôpital's rule, differential equations, Maclaurin series: AHL 5.13, 5.18, 5.19) and HL vectors
(AHL 3.12–3.18) are left out. The other topics share the marks roughly in proportion to their marks on the real papers.
Imported by specs_exam.py."""
import cmath
import itertools
import math

import numpy as np

from specs_exam import P, roots_in, fmin, shoelace, gbin  # noqa: F401
from assess_maths import normcdf, invnorm, binpdf, bincdf, root, integrate, deriv, num, D  # noqa: F401

LEFT_OUT = 'vectors, differential equations, Maclaurin series and l\'Hôpital\'s rule'
FACT = {'re': '^-?\\d*(\\([^()^]+\\)(\\^\\d)?)+$', 'msg': 'Right expression. Now write it fully factorised.'}

# ================================================================ M1A: Paper 1 (no technology)
f12 = lambda x: math.log(x) / x  # noqa: E731
f13 = lambda x: (x * x + 3) / (x - 1)  # noqa: E731
_p11 = np.roots([1, -5, 9, -5])

M1 = {
    'id': 'M1A', 'set': 'mock', 'paper': 1, 'version': 'A', 'calc': False, 'title': 'Paper 1', 'time': '120 minutes', 'minutes': 120, 'total': 110,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'A geometric sequence has $u_2=6$ and $u_5=-48$.', 'parts': [
            P('a', 'Find the common ratio.', 2, '2.geometric', {'t': 'num', 'a': '-2'}, 'r=-2', chk=-(48 / 6) ** (1 / 3)),
            P('b', 'Find $S_{10}$, the sum of the first 10 terms.', 3, '2.geometric', {'t': 'num', 'a': '1023'}, 'S_{10}=1023', chk=sum(-3 * (-2) ** k for k in range(10)))]},
        {'n': 2, 'section': 'A', 'parts': [
            P('a', 'Solve $4^x-6\\times2^x+8=0$.', 3, '1.equations', {'t': 'list', 'a': ['1', '2']}, 'x=1,\\ 2', 'list', chk=roots_in(lambda x: 4 ** x - 6 * 2 ** x + 8, 0, 3)),
            P('b', 'Solve $\\log_3(2x+1)-\\log_3(x-1)=2$.', 3, '1.equations', {'t': 'num', 'a': '10/7'}, 'x=\\tfrac{10}{7}', chk=root(lambda x: math.log((2 * x + 1) / (x - 1), 3) - 2, 1.01, 5))]},
        {'n': 3, 'section': 'A', 'parts': [
            P('a', 'Express $\\dfrac{4x+5}{(x+2)(x-1)}$ in partial fractions.', 3, 'H1.partial', {'t': 'expr', 'a': '1/(x+2)+3/(x-1)', 'dom': [1.5, 3], 'form': {'re': '^(?!.*\\)\\().*/.*/', 'msg': 'Right expression. Now split it into partial fractions.'}}, '\\dfrac{1}{x+2}+\\dfrac{3}{x-1}', 'x',
              fx=lambda x: (4 * x + 5) / ((x + 2) * (x - 1))),
            P('b', 'Hence find the exact value of $\\displaystyle\\int_2^4\\frac{4x+5}{(x+2)(x-1)}\\,\\mathrm{d}x$, giving your answer as a single logarithm.', 3, 'H14.partial', {'t': 'num', 'a': 'ln(81/2)', 'exact': True}, '\\ln\\tfrac{81}{2}', 'exact',
              chk=integrate(lambda x: (4 * x + 5) / ((x + 2) * (x - 1)), 2, 4))]},
        {'n': 4, 'section': 'A', 'stem': 'Consider the equation $x^2+(k-2)x+k+1=0$.', 'parts': [
            P('a', 'Find the set of values of $k$ for which the equation has no real roots.', 4, '6.discriminant', {'t': 'ineq', 'a': '0<k<8'}, '0<k<8', 'ineq'),
            P('b', 'For $k=8$, solve the equation.', 2, '6.equations', {'t': 'list', 'a': ['-3']}, 'x=-3', 'list', chk=[-6 / 2])]},
        {'n': 5, 'section': 'A', 'stem': 'Let $z=1-\\sqrt3\\,i$ and $w=2+2i$.', 'parts': [
            P('a', 'Write $z$ in the form $r\\operatorname{cis}\\theta$, where $r>0$ and $-\\pi<\\theta\\leqslant\\pi$.', 3, 'H3.polar', {'t': 'cplx', 'a': '2cis(-pi/3)', 'form': 'polar', 'principal': True, 'exact': True}, '2\\operatorname{cis}\\left(-\\dfrac{\\pi}{3}\\right)', 'polar', chk=1 - math.sqrt(3) * 1j),
            P('b', 'Find $\\dfrac{z}{w}$ in the form $r\\operatorname{cis}\\theta$, where $r>0$ and $-\\pi<\\theta\\leqslant\\pi$.', 2, 'H3.polar', {'t': 'cplx', 'a': '(sqrt(2)/2)cis(-7pi/12)', 'form': 'polar', 'principal': True, 'exact': True}, '\\dfrac{\\sqrt2}{2}\\operatorname{cis}\\left(-\\dfrac{7\\pi}{12}\\right)', 'polar',
              chk=(1 - math.sqrt(3) * 1j) / (2 + 2j)),
            P('c', 'Find $z^6$.', 2, 'H3.demoivre', {'t': 'cplx', 'a': '64'}, 'z^6=64', 'cart', chk=(1 - math.sqrt(3) * 1j) ** 6)]},
        {'n': 6, 'section': 'A', 'parts': [
            P('a', 'Given that $\\tan A=2$ and $\\tan B=\\frac13$, find the value of $\\tan(A-B)$.', 2, 'H8.compound', {'t': 'num', 'a': '1'}, '1', chk=math.tan(math.atan(2) - math.atan(1 / 3))),
            P('b', 'Solve $3\\operatorname{cosec}x-\\sin x=2$ for $0<x<2\\pi$.', 4, 'H8.reciprocal', {'t': 'list', 'a': ['pi/2'], 'exact': True}, 'x=\\dfrac{\\pi}{2}', 'pilist',
              chk=[fmin(lambda x: abs(3 / math.sin(x) - math.sin(x) - 2), 0.5, 2.5)])]},
        {'n': 7, 'section': 'A', 'stem': 'One root of the equation $x^3-4x^2+kx-6=0$ is 3.', 'parts': [
            P('a', 'Find the value of $k$.', 2, 'H5.factor', {'t': 'num', 'a': '5'}, 'k=5', chk=root(lambda k: 27 - 36 + 3 * k - 6, -10, 10)),
            P('b', 'Find the other two roots.', 4, 'H5.roots', {'t': 'cplx', 'a': ['(1+sqrt(7)i)/2', '(1-sqrt(7)i)/2'], 'exact': True}, '\\dfrac{1\\pm\\sqrt7\\,i}{2}', 'cart',
              chk=[r for r in np.roots([1, -4, 5, -6]) if abs(r - 3) > 1e-6])]},
        {'n': 8, 'section': 'A', 'stem': 'Let $f(x)=2x^3+3x^2-12x+1$.', 'parts': [
            P('a', 'Find the coordinates of the local maximum point of the graph of $f$.', 3, '19.maxmin', {'t': 'point', 'a': '(-2,21)', 'wrong': [{'v': '(1,-6)', 'msg': 'that is the local minimum'}]}, '(-2,\\,21)', 'point',
              pchk=[-2, 2 * (-8) + 12 + 24 + 1]),
            P('b', 'Find the values of $x$ for which $f$ is decreasing.', 3, '17.increasing', {'t': 'ineq', 'a': '-2<x<1'}, '-2<x<1', 'ineq')]},
        {'n': 9, 'section': 'A', 'stem': 'For events $A$ and $B$, $P(A)=0.6$, $P(B\\mid A)=0.3$ and $P(B\\mid A\')=0.5$.', 'parts': [
            P('a', 'Find $P(B)$.', 2, '14.combined', {'t': 'num', 'a': '0.38'}, '0.38', chk=0.6 * 0.3 + 0.4 * 0.5),
            P('b', 'Find $P(A\\mid B)$.', 3, 'H12.bayes', {'t': 'num', 'a': '9/19'}, '\\tfrac{9}{19}', chk=0.18 / 0.38)]},
        {'n': 10, 'section': 'A', 'parts': [
            P('', 'A curve has equation $x^2y+y^3=10$. Find the equation of the normal to the curve at the point $(1,\\,2)$.', 5, 'H13.implicit', {'t': 'eqn', 'a': 'y=13x/4-5/4', 'through': [1, 2]}, 'y=\\dfrac{13}{4}x-\\dfrac54', 'line')]},
        # ---------------- Section B
        {'n': 11, 'section': 'B', 'stem': 'Let $p(z)=z^3-5z^2+9z-5$. One root of $p(z)=0$ is $2+i$.', 'parts': [
            P('a', 'Write down a second root.', 1, 'H3.conjugate', {'t': 'cplx', 'a': '2-i'}, '2-i', 'cart', chk=[r for r in _p11 if abs(r - (2 - 1j)) < 1e-6][0]),
            P('b', 'Find the third root.', 3, 'H5.roots', {'t': 'cplx', 'a': '1'}, '1', 'cart', chk=[r for r in _p11 if abs(r.imag) < 1e-9][0].real),
            P('c', 'Solve $z^3=-8i$, giving your answers in the form $re^{i\\theta}$, where $r>0$ and $-\\pi<\\theta\\leqslant\\pi$.', 5, 'H3.demoivre',
              {'t': 'cplx', 'a': ['2e^(-i*pi/6)', '2e^(i*pi/2)', '2e^(-5i*pi/6)'], 'form': 'euler', 'principal': True, 'exact': True}, '2e^{-i\\pi/6},\\ 2e^{i\\pi/2},\\ 2e^{-5i\\pi/6}', 'cplxlist',
              chk=list(np.roots([1, 0, 0, 8j]))),
            P('d', 'The roots of $z^3=-8i$ are the vertices of a triangle on an Argand diagram. Find the exact perimeter of the triangle.', 3, 'H2.argand', {'t': 'num', 'a': '6sqrt(3)', 'exact': True}, '6\\sqrt3', 'exact',
              chk=(lambda r: sum(abs(r[i] - r[i - 1]) for i in range(3)))(list(np.roots([1, 0, 0, 8j])))),
            P('e', 'Use De Moivre\'s theorem to express $\\cos3\\theta$ in terms of $c$, where $c=\\cos\\theta$.', 4, 'H3.demoivre', {'t': 'expr', 'a': '4c^3-3c', 'vars': ['c'], 'noX': True}, '4c^3-3c', 'c',
              vx={'c': math.cos(0.4)}, chk=math.cos(1.2)),
            P('f', 'Hence find the exact solutions of $8x^3-6x-1=0$.', 2, 'H8.compound', {'t': 'list', 'a': ['cos(pi/9)', 'cos(5pi/9)', 'cos(7pi/9)'], 'exact': True}, 'x=\\cos\\dfrac{\\pi}{9},\\ \\cos\\dfrac{5\\pi}{9},\\ \\cos\\dfrac{7\\pi}{9}', 'list',
              chk=list(np.roots([8, 0, -6, -1]).real))]},
        {'n': 12, 'section': 'B', 'stem': 'Let $f(x)=\\dfrac{\\ln x}{x}$, for $x>0$.', 'parts': [
            P('a', 'Find $f\'(x)$.', 2, '18.productquotient', {'t': 'expr', 'a': '(1-ln(x))/x^2', 'dom': [0.5, 3]}, '\\dfrac{1-\\ln x}{x^2}', 'x', dchk=f12),
            P('b', 'Find the exact coordinates of the maximum point of the graph of $f$.', 3, '19.maxmin', {'t': 'point', 'a': '(e,1/e)', 'exact': True}, '\\left(e,\\,\\dfrac1e\\right)', 'point',
              pchk=[root(lambda x: deriv(f12, x), 2, 3), f12(math.e)]),
            P('c', 'Find $f\'\'(x)$.', 3, '18.second', {'t': 'expr', 'a': '(2ln(x)-3)/x^3', 'dom': [0.5, 3]}, '\\dfrac{2\\ln x-3}{x^3}', 'x', dchk=lambda x: (1 - math.log(x)) / x ** 2),
            P('d', 'Find the exact $x$-coordinate of the point of inflexion of the graph of $f$.', 2, '19.inflexion', {'t': 'num', 'a': 'e^(3/2)', 'exact': True}, 'x=e^{3/2}', 'exact', chk=root(lambda x: 2 * math.log(x) - 3, 2, 8)),
            P('e', 'Use the substitution $u=\\ln x$ to find $\\displaystyle\\int\\frac{\\ln x}{x}\\,\\mathrm{d}x$.', 2, 'H14.substitution', {'t': 'expr', 'a': '(ln(x))^2/2', 'plusC': True, 'dom': [0.5, 3]}, '\\tfrac12(\\ln x)^2+C', 'plusc', ichk=f12),
            P('f', 'Find the area of the region enclosed by the graph of $f$, the $x$-axis and the line $x=e^2$.', 2, '20.definite', {'t': 'num', 'a': '2'}, '2', chk=integrate(f12, 1, math.e ** 2)),
            P('g', 'The region enclosed by the graph of $y=\\ln x$, the $x$-axis and the line $x=e$ is rotated through $2\\pi$ about the $x$-axis. Find the exact volume of the solid formed.', 3, 'H15.xvolumes', {'t': 'num', 'a': 'pi*(e-2)', 'exact': True}, '\\pi(e-2)', 'pi',
              chk=math.pi * integrate(lambda x: math.log(x) ** 2, 1, math.e))]},
        {'n': 13, 'section': 'B', 'stem': 'Let $f(x)=\\dfrac{x^2+3}{x-1}$, for $x\\neq1$.', 'parts': [
            P('a', 'Find the equation of the oblique asymptote of the graph of $f$.', 2, 'H6.rational', {'t': 'eqn', 'a': 'y=x+1', 'through': [0, 1]}, 'y=x+1', 'line'),
            P('b', 'Write down the equation of the vertical asymptote of the graph of $f$.', 1, 'H6.rational', {'t': 'line', 'a': 'x=1'}, 'x=1'),
            P('c', 'Find the coordinates of the two stationary points of the graph of $f$.', 4, '19.maxmin', {'t': 'points', 'a': ['(3,6)', '(-1,-2)']}, '(3,\\,6),\\ (-1,\\,-2)', 'list'),
            P('d', 'Write down the range of $f$.', 2, 'H6.rational', {'t': 'ineqs', 'a': ['y<=-2', 'y>=6']}, 'f(x)\\leqslant-2\\ \\text{or}\\ f(x)\\geqslant6', 'ineq'),
            P('e', 'Find the values of $k$ for which the equation $f(x)=k$ has no solutions.', 2, 'H6.rational', {'t': 'ineq', 'a': '-2<k<6'}, '-2<k<6', 'ineq'),
            P('f', 'Solve the inequality $f(x)>2x$.', 4, 'H7.modulus', {'t': 'ineqs', 'a': ['x<-1', '1<x<3']}, 'x<-1\\ \\text{or}\\ 1<x<3', 'ineq'),
            P('g', 'Find the exact value of $\\displaystyle\\int_2^3 f(x)\\,\\mathrm{d}x$.', 2, 'H14.standard', {'t': 'num', 'a': '7/2+4ln(2)', 'exact': True}, '\\tfrac72+4\\ln2', 'exact', chk=integrate(f13, 2, 3))]},
    ]}

# ================================================================ M2A: Paper 2 (GDC)
_chord = 20 * math.sin(0.9)
_seg = 0.5 * 100 * (1.8 - math.sin(1.8))
_i = 0.06 / 12
_pay = 25000 * _i / (1 - (1 + _i) ** -60)
_bal = 25000.0
for _ in range(60):
    _bal = _bal * (1 + _i) - _pay
_int = 60 * _pay - 25000


def _owed(pay):
    b = 25000.0
    for _ in range(60):
        b = b * (1 + _i) - pay
    return b

_rx, _ry = [1, 2, 3, 4, 5, 6], [3.1, 4.9, 7.2, 8.8, 11.1, 12.9]
_mx, _my = sum(_rx) / 6, sum(_ry) / 6
_sxy = sum((x - _mx) * (y - _my) for x, y in zip(_rx, _ry))
_sxx = sum((x - _mx) ** 2 for x in _rx)
_syy = sum((y - _my) ** 2 for y in _ry)
_r = _sxy / math.sqrt(_sxx * _syy)
_y45 = _my + _sxy / _sxx * (4.5 - _mx)
_n80 = 1 - normcdf(80, 70, 8)
_k90 = 70 + 8 * invnorm(0.9)
_b12 = 1 - bincdf(12, _n80, 2)
_codes = sum(1 for c in itertools.permutations(range(10), 4) if c[0] != 0)
_sel = sum(1 for c in itertools.combinations(range(13), 6) if sum(1 for i in c if i >= 8) > 3)
_dS = deriv(lambda r: 4 * math.pi * r * r, 6) * 50 / deriv(lambda r: 4 / 3 * math.pi * r ** 3, 6)
_sys = np.linalg.solve([[2, 1, -1], [1, -3, 2], [3, 2, 1]], [3, 3, 10])
_pd = 0.5 * 0.02 + 0.3 * 0.03 + 0.2 * 0.05
_pc = 0.2 * 0.05 / _pd
g9 = lambda x: (x - 1) * (5 - x)  # noqa: E731
_k9 = 1 / integrate(g9, 1, 5)
_E9 = _k9 * integrate(lambda x: x * g9(x), 1, 5)
_V9 = _k9 * integrate(lambda x: x * x * g9(x), 1, 5) - _E9 ** 2
_P2 = _k9 * integrate(g9, 1, 2)
_P42 = _k9 * integrate(g9, 2, 4) / (_k9 * integrate(g9, 2, 5))
_b5 = binpdf(5, _P2, 2)
v10 = lambda t: 5 * math.cos(0.8 * t) + t - 2  # noqa: E731
_rest = roots_in(v10, 0, 8)
_acc3 = deriv(v10, 3)
_vmax = max(abs(v10(8 * i / 80000)) for i in range(80001))
_disp = integrate(v10, 0, 8)
_dist = integrate(lambda t: abs(v10(t)), 0, 8, 80000)
_a0 = roots_in(lambda t: deriv(v10, t), 0.01, 8)[0]
h11 = lambda t: 30 - 25 * math.cos(math.pi * t / 10)  # noqa: E731
_h40 = roots_in(lambda t: h11(t) - 40, 0, 20)
_above = _h40[1] - _h40[0]
_dh4 = deriv(h11, 4)
_maxrate = max(deriv(h11, 20 * i / 20000) for i in range(20001))
h11b = lambda t: 20 - 18 * math.cos(math.pi * (t - 3) / 12)  # noqa: E731
_meet = roots_in(lambda t: h11(t) - h11b(t), 0.01, 30)[0]
f12m = lambda x: x * math.exp(-x / 2)  # noqa: E731
_A12 = integrate(f12m, 0, 6)
_V12 = math.pi * integrate(lambda x: f12m(x) ** 2, 0, 6)
_xint = 4 - f12m(4) / deriv(f12m, 4)
_c12 = roots_in(lambda x: f12m(x) - x / 4, 0.01, 10)[0]
_A12b = integrate(lambda x: f12m(x) - x / 4, 0, _c12)

M2 = {
    'id': 'M2A', 'set': 'mock', 'paper': 2, 'version': 'A', 'calc': True, 'title': 'Paper 2', 'time': '120 minutes', 'minutes': 120, 'total': 110,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'Points $A$ and $B$ lie on a circle with centre $O$ and radius 10 cm. Angle $AOB=1.8$ radians.', 'parts': [
            P('a', 'Find the length of the chord $[AB]$.', 2, '9.cosine', {'t': 'num', 'a': num(_chord)}, f'{_chord:.3g}\\text{{ cm}}', 'sf', chk=math.sqrt(200 - 200 * math.cos(1.8))),
            P('b', 'Find the area of the minor segment cut off by the chord $[AB]$.', 4, '9.radians', {'t': 'num', 'a': num(_seg)}, f'{_seg:.3g}\\text{{ cm}}^2', 'sf', chk=0.5 * 100 * 1.8 - 0.5 * 100 * math.sin(1.8))]},
        {'n': 2, 'section': 'A', 'stem': 'Mia borrows 25\\,000 dollars at a nominal annual interest rate of 6%, compounded monthly. She repays the loan with equal monthly payments over 5 years, starting one month after the loan.', 'parts': [
            P('a', 'Find the monthly payment, to the nearest cent.', 3, '2.finance', {'t': 'num', 'a': num(_pay), 'within': 0.006}, f'\\${_pay:,.2f}'.replace(',', '\\,'), 'money',
              chk=root(_owed, 100, 1000)),
            P('b', 'Find the total amount of interest she pays.', 3, '2.finance', {'t': 'num', 'a': num(_int), 'within': 0.6}, f'\\${_int:,.2f}'.replace(',', '\\,'), 'money', chk=_int)]},
        {'n': 3, 'section': 'A', 'parts': [
            P('a', 'Ten values have mean 14 and standard deviation 3. Each value is doubled and then 5 is added. Write down the new mean.', 1, '13.averages', {'t': 'num', 'a': '33'}, '33', chk=2 * 14 + 5),
            P('b', 'Write down the new standard deviation.', 1, '13.averages', {'t': 'num', 'a': '6'}, '6', chk=2 * 3),
            P('c', 'For the data $(1,\\,3.1)$, $(2,\\,4.9)$, $(3,\\,7.2)$, $(4,\\,8.8)$, $(5,\\,11.1)$ and $(6,\\,12.9)$, find Pearson\'s product-moment correlation coefficient, $r$.', 2, '13.regression', {'t': 'num', 'a': num(_r)}, f'r={_r:.3g}', 'sf', chk=_r),
            P('d', 'Use the regression line of $y$ on $x$ to estimate $y$ when $x=4.5$.', 2, '13.regression', {'t': 'num', 'a': num(_y45)}, f'{_y45:.3g}', 'sf', chk=_y45)]},
        {'n': 4, 'section': 'A', 'stem': 'The random variable $X$ is normally distributed with mean 70 and standard deviation 8.', 'parts': [
            P('a', 'Find $P(X>80)$.', 2, '16.probabilities', {'t': 'num', 'a': num(_n80)}, f'{_n80:.3g}', 'sf', chk=_n80),
            P('b', 'Find $k$ such that $P(X<k)=0.9$.', 2, '16.inverse', {'t': 'num', 'a': num(_k90)}, f'k={_k90:.3g}', 'sf', chk=_k90),
            P('c', 'Twelve independent values of $X$ are taken. Find the probability that more than two of them are greater than 80.', 2, '15.binomial', {'t': 'num', 'a': num(_b12)}, f'{_b12:.3g}', 'sf', chk=_b12)]},
        {'n': 5, 'section': 'A', 'parts': [
            P('a', 'Find the number of four-digit codes that can be made from the digits 0 to 9 if no digit is repeated and the first digit is not 0.', 2, 'H1.counting', {'t': 'num', 'a': '4536'}, '9\\times9\\times8\\times7=4536', chk=_codes),
            P('b', 'A team of 6 is chosen from 8 boys and 5 girls. Find the number of teams with more girls than boys.', 4, 'H1.counting', {'t': 'num', 'a': '148'}, '148', chk=_sel)]},
        {'n': 6, 'section': 'A', 'parts': [
            P('', 'A spherical balloon is inflated at a constant rate of $50\\text{ cm}^3\\text{ s}^{-1}$. Find the rate at which its surface area is increasing when its radius is 6 cm.', 6, 'H13.rates',
              {'t': 'num', 'a': num(100 / 6)}, '\\dfrac{50}{3}\\approx16.7\\text{ cm}^2\\text{ s}^{-1}', 'sf', chk=_dS)]},
        {'n': 7, 'section': 'A', 'stem': 'Let $f(x)=\\dfrac{3x-2}{x+1}$, for $x\\neq-1$.', 'parts': [
            P('a', 'Write down the equation of the vertical asymptote of the graph of $f$.', 1, '7.rational', {'t': 'line', 'a': 'x=-1'}, 'x=-1'),
            P('b', 'Write down the equation of the horizontal asymptote of the graph of $f$.', 1, '7.rational', {'t': 'line', 'a': 'y=3'}, 'y=3'),
            P('c', 'Find $f^{-1}(x)$.', 2, '4.inverse', {'t': 'expr', 'a': '(x+2)/(3-x)', 'dom': [0.5, 2.6]}, 'f^{-1}(x)=\\dfrac{x+2}{3-x}', 'x',
              fx=lambda x: root(lambda t: (3 * t - 2) / (t + 1) - x, -0.99, 1000)),
            P('d', 'Solve $|f(x)|<2$.', 2, 'H7.modulus', {'t': 'ineq', 'a': '0<x<4'}, '0<x<4', 'ineq')]},
        {'n': 8, 'section': 'A', 'parts': [
            P('a', 'Solve the system of equations $2x+y-z=3$, $\\ x-3y+2z=3$, $\\ 3x+2y+z=10$. Type your answer as $(x,\\,y,\\,z)$.', 3, 'H4.systems', {'t': 'point3', 'a': '(2,1,2)'}, '(2,\\,1,\\,2)', pchk=list(_sys)),
            P('b', 'Find $(1+2i)^5$ in the form $a+bi$.', 2, 'H2.arithmetic', {'t': 'cplx', 'a': '41-38i'}, '41-38i', 'cart', chk=(1 + 2j) ** 5)]},
        # ---------------- Section B
        {'n': 9, 'section': 'B', 'stem': 'A factory has three machines, $A$, $B$ and $C$. They make 50%, 30% and 20% of its components, and 2%, 3% and 5% of the components they make are faulty.', 'parts': [
            P('a', 'A component is chosen at random. Find the probability that it is faulty.', 2, '14.combined', {'t': 'num', 'a': '0.029'}, '0.029', chk=_pd),
            P('b', 'Given that a component is faulty, find the probability that it was made by machine $C$.', 3, 'H12.bayes', {'t': 'num', 'a': num(_pc)}, f'{_pc:.3g}', 'sf', chk=_pc),
            P('c', 'The lifetime of a component, $X$ years, has probability density function $f(x)=k(x-1)(5-x)$ for $1\\leqslant x\\leqslant5$, and $f(x)=0$ otherwise. Find the value of $k$.', 2, 'H12.continuous', {'t': 'num', 'a': '3/32'}, 'k=\\tfrac{3}{32}', chk=_k9),
            P('d', 'Write down $E(X)$.', 1, 'H12.continuous', {'t': 'num', 'a': '3'}, '3', chk=_E9),
            P('e', 'Find $\\operatorname{Var}(X)$.', 3, 'H12.continuous', {'t': 'num', 'a': '0.8'}, '0.8', chk=_V9),
            P('f', 'Find $P(X<2)$.', 2, 'H12.continuous', {'t': 'num', 'a': '5/32'}, '\\tfrac{5}{32}=0.15625', chk=_P2),
            P('g', 'Find $\\operatorname{Var}(3X-2)$.', 2, 'H12.discrete', {'t': 'num', 'a': '7.2', 'wrong': [{'v': '2.4', 'msg': 'Var(aX + b) = a²Var(X): square the 3'}]}, '9\\times0.8=7.2', chk=9 * _V9),
            P('h', 'Given that a component lasts more than 2 years, find the probability that it lasts less than 4 years.', 3, '14.conditional', {'t': 'num', 'a': '22/27'}, '\\tfrac{22}{27}\\approx0.815', 'sf', chk=_P42),
            P('i', 'Five components are chosen at random. Find the probability that exactly two of them last less than 2 years.', 2, '15.binomial', {'t': 'num', 'a': num(_b5)}, f'{_b5:.3g}', 'sf', chk=_b5)]},
        {'n': 10, 'section': 'B', 'stem': 'A particle moves in a straight line. Its velocity after $t$ seconds is $v(t)=5\\cos(0.8t)+t-2\\ \\text{m s}^{-1}$, for $0\\leqslant t\\leqslant8$.', 'parts': [
            P('a', 'Write down the initial velocity of the particle.', 1, 'B4', {'t': 'num', 'a': '3'}, '3\\text{ m s}^{-1}', chk=v10(0)),
            P('b', 'Find the times at which the particle is at rest.', 3, '7.solving', {'t': 'list', 'a': [num(r) for r in _rest]}, ',\\ '.join(f'{r:.3g}' for r in _rest) + '\\text{ s}', 'list', chk=_rest),
            P('c', 'Find the acceleration of the particle when $t=3$.', 2, '21.differentiating', {'t': 'num', 'a': num(_acc3)}, f'{_acc3:.3g}\\text{{ m s}}^{{-2}}', 'sf', chk=-4 * math.sin(2.4) + 1),
            P('d', 'Find the maximum speed of the particle.', 2, '21.differentiating', {'t': 'num', 'a': num(_vmax)}, f'{_vmax:.3g}\\text{{ m s}}^{{-1}}', 'sf', chk=_vmax),
            P('e', 'Find the displacement of the particle from its initial position when $t=8$.', 2, '21.integrating', {'t': 'num', 'a': num(_disp)}, f'{_disp:.3g}\\text{{ m}}', 'sf', chk=6.25 * math.sin(6.4) + 32 - 16),
            P('f', 'Find the total distance travelled by the particle.', 3, '21.distance', {'t': 'num', 'a': num(_dist)}, f'{_dist:.3g}\\text{{ m}}', 'sf', chk=_dist),
            P('g', 'Find the first time at which the acceleration of the particle is zero.', 3, '21.differentiating', {'t': 'num', 'a': num(_a0)}, f'{_a0:.3g}\\text{{ s}}', 'sf', chk=math.asin(0.25) / 0.8)]},
        {'n': 11, 'section': 'B', 'stem': 'The height above the ground of a seat on a Ferris wheel is modelled by $h(t)=30-25\\cos\\left(\\dfrac{\\pi t}{10}\\right)$ metres, where $t$ is the time in minutes after the seat passes its lowest point.', 'parts': [
            P('a', 'Write down the maximum height of the seat.', 1, '11.modelling', {'t': 'num', 'a': '55'}, '55\\text{ m}', chk=30 + 25),
            P('b', 'Write down the time taken for one revolution.', 1, '11.graphs', {'t': 'num', 'a': '20'}, '20\\text{ minutes}', chk=2 * math.pi / (math.pi / 10)),
            P('c', 'Find the first time at which the seat is 40 m above the ground.', 2, '11.analytic', {'t': 'num', 'a': num(_h40[0])}, f'{_h40[0]:.3g}\\text{{ min}}', 'sf', chk=10 / math.pi * math.acos(-10 / 25)),
            P('d', 'Find the length of time, in each revolution, for which the seat is more than 40 m above the ground.', 3, '11.analytic', {'t': 'num', 'a': num(_above)}, f'{_above:.3g}\\text{{ min}}', 'sf', chk=_above),
            P('e', 'Find the rate of change of the height when $t=4$.', 2, '18.chain', {'t': 'num', 'a': num(_dh4)}, f'{_dh4:.3g}\\text{{ m min}}^{{-1}}', 'sf', chk=25 * math.pi / 10 * math.sin(0.4 * math.pi)),
            P('f', 'Find the greatest rate at which the seat rises.', 2, '19.optimisation', {'t': 'num', 'a': num(2.5 * math.pi)}, '2.5\\pi\\approx7.85\\text{ m min}^{-1}', 'sf', chk=_maxrate),
            P('g', 'A seat on a second wheel has height $h_2(t)=20-18\\cos\\left(\\dfrac{\\pi(t-3)}{12}\\right)$ metres. Find the first time, for $t>0$, at which the two seats are at the same height.', 3, '7.solving', {'t': 'num', 'a': num(_meet)}, f'{_meet:.3g}\\text{{ min}}', 'sf', chk=_meet)]},
        {'n': 12, 'section': 'B', 'stem': 'Let $f(x)=xe^{-x/2}$, for $x\\geqslant0$.', 'parts': [
            P('a', 'Find the $x$-coordinate of the maximum point of the graph of $f$.', 2, '19.maxmin', {'t': 'num', 'a': '2'}, 'x=2', chk=root(lambda x: deriv(f12m, x), 1, 3)),
            P('b', 'Find the area of the region enclosed by the graph of $f$, the $x$-axis and the line $x=6$.', 2, '20.definite', {'t': 'num', 'a': num(_A12)}, f'{_A12:.3g}', 'sf', chk=4 - 16 * math.exp(-3)),
            P('c', 'This region is rotated through $2\\pi$ about the $x$-axis. Find the volume of the solid formed.', 3, 'H15.xvolumes', {'t': 'num', 'a': num(_V12)}, f'{_V12:.3g}', 'sf', chk=_V12),
            P('d', 'The tangent to the graph of $f$ at the point where $x=4$ meets the $x$-axis at $P$. Find the $x$-coordinate of $P$.', 3, '17.tangents', {'t': 'num', 'a': '8'}, '8', chk=_xint),
            P('e', 'Find the area of the region enclosed by the graph of $f$ and the line $y=\\dfrac{x}{4}$.', 3, '20.definite', {'t': 'num', 'a': num(_A12b)}, f'{_A12b:.3g}', 'sf', chk=_A12b)]},
    ]}

# ================================================================ M3A: Paper 3 (GDC)
T = [0, 1, 2]
for _n in range(3, 40):
    T.append(T[-1] + T[-2])
_T6 = next(n for n in range(1, 40) if T[n] > 10 ** 6)
_ways3 = sum(1 for s in itertools.product([1, 2], repeat=7) if sum(s) == 10 and s.count(2) == 3)
_ways6 = sum(1 for s in itertools.product([1, 2], repeat=6) if sum(s) == 10)
p = [1.0, 0.5]
for _n in range(2, 30):
    p.append(0.5 * p[-1] + 0.5 * p[-2])
_pn = next(n for n in range(1, 30) if abs(p[n] - 2 / 3) < 0.001)
fk = lambda x, k: x ** 3 - 3 * k * k * x + 2  # noqa: E731
_rr = [r.real for r in np.roots([1, 0, -0.75, 2]) if abs(r.imag) < 1e-9][0]
_cx = [r for r in np.roots([1, 0, -0.75, 2]) if abs(r.imag) > 1e-9]
_vol = math.pi * integrate(lambda x: fk(x, 1) ** 2, -2, 1)

M3 = {
    'id': 'M3A', 'set': 'mock', 'paper': 3, 'version': 'A', 'calc': True, 'title': 'Paper 3', 'time': '60 minutes', 'minutes': 60, 'total': 55,
    'questions': [
        {'n': 1, 'stem': 'A staircase has $n$ stairs. Tom climbs it taking either one stair or two stairs with each step. Let $T_n$ be the number of different ways he can climb $n$ stairs, so $T_1=1$, $T_2=2$ and $T_3=3$.', 'parts': [
            P('a', 'Find $T_5$.', 1, 'H1.counting', {'t': 'num', 'a': '8'}, 'T_5=8', chk=T[5]),
            P('b', 'Find $T_6$.', 1, 'H1.counting', {'t': 'num', 'a': '13'}, 'T_6=13', chk=T[6]),
            P('c', 'Find the number of ways to climb 10 stairs using exactly three two-stair steps.', 2, 'H1.counting', {'t': 'num', 'a': '35'}, '\\binom73=35', chk=_ways3),
            P('d', 'Hence, or otherwise, find $T_{10}$.', 3, 'H1.counting', {'t': 'num', 'a': '89'}, 'T_{10}=89', chk=T[10]),
            P('e', 'For $n\\geqslant3$, $T_n=T_{n-1}+T_{n-2}$. Find the exact solutions of $x^2=x+1$.', 2, '6.equations', {'t': 'list', 'a': ['(1+sqrt(5))/2', '(1-sqrt(5))/2'], 'exact': True}, 'x=\\dfrac{1\\pm\\sqrt5}{2}', 'list', chk=list(np.roots([1, -1, -1]))),
            P('f', 'Find the exact value of $\\displaystyle\\lim_{n\\to\\infty}\\frac{T_{n+1}}{T_n}$.', 2, '2.infinity', {'t': 'num', 'a': '(1+sqrt(5))/2', 'exact': True}, '\\dfrac{1+\\sqrt5}{2}', 'exact', chk=T[31] / T[30]),
            P('g', 'Find the smallest value of $n$ for which $T_n>10^6$.', 3, '7.solving', {'t': 'num', 'a': str(_T6)}, f'n={_T6}', chk=_T6),
            P('h', 'Find the number of ways to climb 10 stairs in exactly 6 steps.', 2, 'H1.counting', {'t': 'num', 'a': '15'}, '\\binom64=15', chk=_ways6),
            P('i', 'Find $T_{20}$.', 2, 'B4', {'t': 'num', 'a': str(T[20])}, f'T_{{20}}={T[20]}', chk=T[20]),
            P('j', 'On another staircase, Ana chooses each step at random: one stair or two stairs, each with probability $\\frac12$. Let $p_n$ be the probability that she steps on stair $n$, so $p_1=\\frac12$ and $p_2=\\frac34$. Find $p_4$.', 3, '14.combined', {'t': 'num', 'a': '11/16'}, 'p_4=\\tfrac{11}{16}', chk=p[4]),
            P('k', 'It can be shown that $p_n=\\frac23+\\frac13\\left(-\\frac12\\right)^n$. Write down $\\displaystyle\\lim_{n\\to\\infty}p_n$.', 2, '2.infinity', {'t': 'num', 'a': '2/3'}, '\\tfrac23', chk=p[29]),
            P('l', 'Find $p_{10}$, giving your answer as a fraction.', 2, 'B4', {'t': 'num', 'a': '683/1024'}, 'p_{10}=\\tfrac{683}{1024}', chk=p[10]),
            P('m', 'Find the smallest value of $n$ for which $p_n$ is within 0.001 of $\\frac23$.', 3, '7.solving', {'t': 'num', 'a': str(_pn)}, f'n={_pn}', chk=_pn)]},
        {'n': 2, 'stem': 'This question looks at the family of cubic functions $f_k(x)=x^3-3k^2x+2$, where $k>0$.', 'parts': [
            P('a', 'Find, in terms of $k$, the $x$-coordinate of the local maximum point of the graph of $f_k$.', 2, '19.maxmin', {'t': 'expr', 'a': '-k', 'vars': ['k'], 'noX': True}, 'x=-k', 'k',
              vx={'k': 1.3}, chk=root(lambda x: deriv(lambda t: fk(t, 1.3), x), -3, 0)),
            P('b', 'Find, in terms of $k$, the minimum value of $f_k(x)$ at its local minimum point.', 2, '19.maxmin', {'t': 'expr', 'a': '2-2k^3', 'vars': ['k'], 'noX': True}, '2-2k^3', 'k',
              vx={'k': 1.3}, chk=fk(fmin(lambda t: fk(t, 1.3), 0, 3), 1.3)),
            P('c', 'Find the values of $k$ for which the equation $f_k(x)=0$ has three distinct real roots.', 3, '6.discriminant', {'t': 'ineq', 'a': 'k>1'}, 'k>1', 'ineq'),
            P('d', 'For $k=1$, solve $f_1(x)=0$.', 2, 'H5.factor', {'t': 'list', 'a': ['1', '-2']}, 'x=1,\\ -2', 'list', chk=sorted(set(round(r.real, 6) for r in np.roots([1, 0, -3, 2])))),
            P('e', 'Find the area of the region enclosed by the graph of $f_1$ and the $x$-axis.', 3, '20.definite', {'t': 'num', 'a': '27/4'}, '\\tfrac{27}{4}', chk=integrate(lambda x: fk(x, 1), -2, 1)),
            P('f', 'For $k=\\frac12$, the equation $f_k(x)=0$ has one real root, $r$. Find $r$.', 2, '7.solving', {'t': 'num', 'a': num(_rr)}, f'r={_rr:.3g}', 'sf', chk=root(lambda x: fk(x, 0.5), -3, 0)),
            P('g', 'Find the sum of the other two roots.', 2, 'H5.roots', {'t': 'num', 'a': num(-_rr)}, f'-r\\approx{-_rr:.3g}', 'sf', chk=(_cx[0] + _cx[1]).real),
            P('h', 'Find the product of the other two roots.', 2, 'H5.roots', {'t': 'num', 'a': num(-2 / _rr)}, f'-\\tfrac{{2}}{{r}}\\approx{-2 / _rr:.3g}', 'sf', chk=(_cx[0] * _cx[1]).real),
            P('i', 'The tangent to the graph of $f_1$ at the point where $x=a$, $a\\neq0$, meets the graph again where $x=b$. Find $b$ in terms of $a$.', 3, '17.tangents', {'t': 'expr', 'a': '-2a', 'vars': ['a'], 'noX': True}, 'b=-2a', 'a',
              vx={'a': 1.3}, chk=[x for x in roots_in(lambda x: fk(x, 1) - (fk(1.3, 1) + deriv(lambda t: fk(t, 1), 1.3) * (x - 1.3)), -5, 5) if abs(x - 1.3) > 1e-3][0]),
            P('j', 'A point moves along the graph of $y=f_1(x)$ so that $\\dfrac{\\mathrm{d}x}{\\mathrm{d}t}=2$. Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}t}$ when $x=3$.', 2, 'H13.rates', {'t': 'num', 'a': '48'}, '48', chk=deriv(lambda t: fk(t, 1), 3) * 2),
            P('k', 'The region in part (e) is rotated through $2\\pi$ about the $x$-axis. Find the volume of the solid formed.', 4, 'H15.xvolumes', {'t': 'num', 'a': num(_vol)}, f'{_vol:.4g}', 'sf', chk=_vol)]},
    ]}


# ================================================================ Version B (same scope as version A: Units 1 to 9)
# ---------------------------------------------------------------- M1B: Paper 1 (no technology)
_q1d = next(n for n in range(1, 100) if 5 + 3 * (n - 1) > 100)
_hp = lambda x: x ** 3 - x * x - 8 * x + 12  # noqa: E731
_cub = np.roots([2, -5, 3, 7])
fb12 = lambda x: x * x * math.log(x)  # noqa: E731
fb13 = lambda x: (x * x - 4 * x + 7) / (x - 2)  # noqa: E731
_r3 = math.sqrt(3)

M1B = {
    'id': 'M1B', 'set': 'mock', 'paper': 1, 'version': 'B', 'calc': False, 'title': 'Paper 1', 'time': '120 minutes', 'minutes': 120, 'total': 110,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'An arithmetic sequence has $u_3=11$. The sum of its first 10 terms is 185.', 'parts': [
            P('a', 'Find the first term and the common difference.', 3, '2.arithmetic',
              {'t': 'fill', 'pieces': [{'tex': 'u_1='}, {'s': 0}, {'tex': ',\\quad d='}, {'s': 1}], 'slots': [{'a': '5'}, {'a': '3'}]}, 'u_1=5,\\ d=3'),
            P('b', 'Find the least value of $n$ for which $u_n>100$.', 2, '2.arithmetic', {'t': 'num', 'a': str(_q1d)}, f'n={_q1d}', chk=_q1d)]},
        {'n': 2, 'section': 'A', 'parts': [
            P('a', 'Find the value of $16^{\\frac34}$.', 1, '1.exponents', {'t': 'num', 'a': '8'}, '8', chk=16 ** 0.75),
            P('b', 'Solve $\\log_2x+\\log_2(x-6)=4$.', 3, '1.equations', {'t': 'list', 'a': ['8'], 'reject': {'-2': 'x = −2 must be rejected: log₂(−2) is not defined'}}, 'x=8', 'list', chk=[root(lambda x: math.log2(x) + math.log2(x - 6) - 4, 6.01, 20)]),
            P('c', 'Given that $\\log_b3=p$, write $\\log_b\\left(27b^2\\right)$ in terms of $p$.', 2, '1.logs', {'t': 'expr', 'a': '3p+2', 'vars': ['p'], 'noX': True}, '3p+2', 'p', vx={'p': math.log(3, 1.7)}, chk=math.log(27 * 1.7 ** 2, 1.7))]},
        {'n': 3, 'section': 'A', 'parts': [
            P('', 'Find the first three terms in the expansion of $\\sqrt{1-4x}$ in ascending powers of $x$.', 3, 'H1.binomial', {'t': 'expr', 'a': '1-2x-2x^2'}, '1-2x-2x^2', 'x',
              fx=lambda x: 1 + gbin(0.5, 1) * (-4 * x) + gbin(0.5, 2) * (-4 * x) ** 2)]},
        {'n': 4, 'section': 'A', 'parts': [
            P('a', 'The line $y=mx-1$ is a tangent to the curve $y=x^2+3$. Find the possible values of $m$.', 3, '6.discriminant', {'t': 'list', 'a': ['4', '-4']}, 'm=\\pm4', 'list', chk=[4, -4]),
            P('b', 'For $m=4$, find the coordinates of the point of contact.', 1, '6.discriminant', {'t': 'point', 'a': '(2,7)'}, '(2,\\,7)', 'point', pchk=[2, 4 * 2 - 1]),
            P('c', 'Solve $x^2-5x-14<0$.', 2, '6.equations', {'t': 'ineq', 'a': '-2<x<7'}, '-2<x<7', 'ineq')]},
        {'n': 5, 'section': 'A', 'stem': 'Let $z=-2+2\\sqrt3\\,i$.', 'parts': [
            P('a', 'Write $z$ in the form $r\\operatorname{cis}\\theta$, where $r>0$ and $-\\pi<\\theta\\leqslant\\pi$.', 3, 'H3.polar', {'t': 'cplx', 'a': '4cis(2pi/3)', 'form': 'polar', 'principal': True, 'exact': True}, '4\\operatorname{cis}\\dfrac{2\\pi}{3}', 'polar', chk=-2 + 2 * _r3 * 1j),
            P('b', 'Find $z^3$.', 2, 'H3.demoivre', {'t': 'cplx', 'a': '64'}, 'z^3=64', 'cart', chk=(-2 + 2 * _r3 * 1j) ** 3),
            P('c', 'Find the two square roots of $z$, in the form $a+bi$.', 3, 'H2.equations', {'t': 'cplx', 'a': ['1+sqrt(3)i', '-1-sqrt(3)i'], 'exact': True}, '\\pm\\left(1+\\sqrt3\\,i\\right)', 'cart',
              chk=list(np.roots([1, 0, 2 - 2 * _r3 * 1j])))]},
        {'n': 6, 'section': 'A', 'parts': [
            P('a', 'The angles $A$ and $B$ are acute, with $\\sin A=\\frac35$ and $\\cos B=\\frac{5}{13}$. Find the value of $\\sin(A+B)$.', 3, 'H8.compound', {'t': 'num', 'a': '63/65'}, '\\tfrac{63}{65}', chk=math.sin(math.asin(0.6) + math.acos(5 / 13))),
            P('b', 'Solve $2\\sec^2x-3\\tan x-1=0$ for $0\\leqslant x<\\pi$.', 5, 'H8.reciprocal', {'t': 'list', 'a': ['pi/4', 'arctan(1/2)'], 'exact': True}, 'x=\\dfrac{\\pi}{4},\\ \\arctan\\dfrac12', 'list',
              chk=roots_in(lambda x: 2 / math.cos(x) ** 2 - 3 * math.tan(x) - 1, 0, 1.5))]},
        {'n': 7, 'section': 'A', 'stem': 'The polynomial $p(x)=x^3+ax^2+bx+12$ has a factor $x-2$. When $p(x)$ is divided by $x+2$ the remainder is 16.', 'parts': [
            P('a', 'Find the values of $a$ and $b$.', 3, 'H5.factor',
              {'t': 'fill', 'pieces': [{'tex': 'a='}, {'s': 0}, {'tex': ',\\quad b='}, {'s': 1}], 'slots': [{'a': '-1'}, {'a': '-8'}]}, 'a=-1,\\ b=-8'),
            P('b', 'Solve $p(x)=0$.', 2, 'H5.factor', {'t': 'list', 'a': ['2', '-3']}, 'x=2,\\ x=-3', 'list', chk=sorted(set(round(r.real, 6) for r in np.roots([1, -1, -8, 12]))))]},
        {'n': 8, 'section': 'A', 'stem': 'The equation $2x^3-5x^2+3x+7=0$ has roots $\\alpha$, $\\beta$ and $\\gamma$.', 'parts': [
            P('a', 'Write down the value of $\\alpha+\\beta+\\gamma$.', 1, 'H5.roots', {'t': 'num', 'a': '5/2'}, '\\tfrac52', chk=sum(_cub).real),
            P('b', 'Find the value of $\\alpha^2+\\beta^2+\\gamma^2$.', 3, 'H5.roots', {'t': 'num', 'a': '13/4'}, '\\tfrac{25}{4}-2\\times\\tfrac32=\\tfrac{13}{4}', chk=sum(r * r for r in _cub).real)]},
        {'n': 9, 'section': 'A', 'parts': [
            P('', 'A curve has equation $x^3+y^3=6xy$. Find the equation of the tangent to the curve at the point $(3,\\,3)$.', 5, 'H13.implicit', {'t': 'eqn', 'a': 'y=-x+6', 'through': [3, 3]}, 'y=-x+6', 'line')]},
        {'n': 10, 'section': 'A', 'stem': '30% of the emails a company receives are spam. A filter flags 90% of spam emails, and it also flags 5% of the emails that are not spam.', 'parts': [
            P('a', 'Find the probability that an email chosen at random is flagged.', 2, '14.combined', {'t': 'num', 'a': '0.305'}, '0.305', chk=0.3 * 0.9 + 0.7 * 0.05),
            P('b', 'Given that an email is flagged, find the probability that it is spam.', 3, 'H12.bayes', {'t': 'num', 'a': '54/61'}, '\\tfrac{0.27}{0.305}=\\tfrac{54}{61}', chk=0.27 / 0.305)]},
        # ---------------- Section B
        {'n': 11, 'section': 'B', 'parts': [
            P('a', 'Solve $z^4=-16$, giving your answers in the form $a+bi$.', 4, 'H3.demoivre', {'t': 'cplx', 'a': ['sqrt(2)+sqrt(2)i', 'sqrt(2)-sqrt(2)i', '-sqrt(2)+sqrt(2)i', '-sqrt(2)-sqrt(2)i'], 'exact': True},
              '\\pm\\sqrt2\\pm\\sqrt2\\,i', 'cart', chk=list(np.roots([1, 0, 0, 0, 16]))),
            P('b', 'The roots of $z^4=-16$ are the vertices of a square on an Argand diagram. Find the area of the square.', 2, 'H2.argand', {'t': 'num', 'a': '8'}, '8',
              chk=shoelace(sorted(np.roots([1, 0, 0, 0, 16]), key=cmath.phase))),
            P('c', 'Use De Moivre\'s theorem to express $\\sin3\\theta$ in terms of $s$, where $s=\\sin\\theta$.', 4, 'H3.demoivre', {'t': 'expr', 'a': '3s-4s^3', 'vars': ['s'], 'noX': True}, '3s-4s^3', 's',
              vx={'s': math.sin(0.4)}, chk=math.sin(1.2)),
            P('d', 'Let $z=\\cos\\theta+i\\sin\\theta$. It can be shown that $\\cos^4\\theta=\\dfrac18\\left(\\cos4\\theta+4\\cos2\\theta+3\\right)$. Use this to find the exact value of $\\displaystyle\\int_0^{\\pi/2}\\cos^4\\theta\\,\\mathrm{d}\\theta$.', 4, 'H3.demoivre', {'t': 'num', 'a': '3pi/16', 'exact': True}, '\\dfrac{3\\pi}{16}', 'pi',
              chk=integrate(lambda t: math.cos(t) ** 4, 0, math.pi / 2))]},
        {'n': 12, 'section': 'B', 'stem': 'Let $f(x)=x^2\\ln x$, for $x>0$.', 'parts': [
            P('a', 'Find $f\'(x)$.', 2, '18.productquotient', {'t': 'expr', 'a': '2x*ln(x)+x', 'dom': [0.5, 3]}, 'f\'(x)=2x\\ln x+x', 'x', dchk=fb12),
            P('b', 'Find the exact coordinates of the minimum point of the graph of $f$.', 3, '19.maxmin', {'t': 'point', 'a': '(e^(-1/2),-1/(2e))', 'exact': True}, '\\left(e^{-1/2},\\,-\\dfrac{1}{2e}\\right)', 'point',
              pchk=[root(lambda x: deriv(fb12, x), 0.3, 1), fb12(math.exp(-0.5))]),
            P('c', 'Find $f\'\'(x)$.', 2, '18.second', {'t': 'expr', 'a': '2ln(x)+3', 'dom': [0.5, 3]}, 'f\'\'(x)=2\\ln x+3', 'x', dchk=lambda x: 2 * x * math.log(x) + x),
            P('d', 'Find the exact $x$-coordinate of the point of inflexion of the graph of $f$.', 2, '19.inflexion', {'t': 'num', 'a': 'e^(-3/2)', 'exact': True}, 'x=e^{-3/2}', 'exact', chk=root(lambda x: 2 * math.log(x) + 3, 0.05, 1)),
            P('e', 'Use integration by parts to find $\\displaystyle\\int x^2\\ln x\\,\\mathrm{d}x$.', 3, 'H14.parts', {'t': 'expr', 'a': 'x^3*ln(x)/3-x^3/9', 'plusC': True, 'dom': [0.5, 3]}, '\\dfrac{x^3}{3}\\ln x-\\dfrac{x^3}{9}+C', 'plusc', ichk=fb12),
            P('f', 'Find the exact area of the region enclosed by the graph of $f$, the $x$-axis and the line $x=e$.', 2, 'H14.parts', {'t': 'num', 'a': '(2e^3+1)/9', 'exact': True}, '\\dfrac{2e^3+1}{9}', 'exact', chk=integrate(fb12, 1, math.e))]},
        {'n': 13, 'section': 'B', 'stem': 'Let $f(x)=\\dfrac{x^2-4x+7}{x-2}$, for $x\\neq2$.', 'parts': [
            P('a', 'Find the equation of the oblique asymptote of the graph of $f$.', 2, 'H6.rational', {'t': 'eqn', 'a': 'y=x-2', 'through': [0, -2]}, 'y=x-2', 'line'),
            P('b', 'Write down the equation of the vertical asymptote of the graph of $f$.', 1, 'H6.rational', {'t': 'line', 'a': 'x=2'}, 'x=2'),
            P('c', 'Find the exact coordinates of the two stationary points of the graph of $f$.', 4, '19.maxmin', {'t': 'points', 'a': ['(2+sqrt(3),2sqrt(3))', '(2-sqrt(3),-2sqrt(3))'], 'exact': True},
              '\\left(2+\\sqrt3,\\,2\\sqrt3\\right),\\ \\left(2-\\sqrt3,\\,-2\\sqrt3\\right)', 'list'),
            P('d', 'Write down the range of $f$.', 2, 'H6.rational', {'t': 'ineqs', 'a': ['y<=-2sqrt(3)', 'y>=2sqrt(3)']}, 'f(x)\\leqslant-2\\sqrt3\\ \\text{or}\\ f(x)\\geqslant2\\sqrt3', 'ineq'),
            P('e', 'Solve the inequality $f(x)>x$.', 3, 'H7.modulus', {'t': 'ineq', 'a': '2<x<7/2'}, '2<x<\\tfrac72', 'ineq'),
            P('f', 'Find the equation of the tangent to the graph of $f$ at the point where $x=3$.', 3, '17.tangents', {'t': 'eqn', 'a': 'y=-2x+10', 'through': [3, fb13(3)]}, 'y=-2x+10', 'line'),
            P('g', 'Find the exact value of $\\displaystyle\\int_3^5 f(x)\\,\\mathrm{d}x$.', 2, 'H14.standard', {'t': 'num', 'a': '4+3ln(3)', 'exact': True}, '4+3\\ln3', 'exact', chk=integrate(fb13, 3, 5))]},
        {'n': 14, 'section': 'B', 'parts': [
            P('a', 'The region enclosed by the graph of $y=\\dfrac{1}{x+1}$, the coordinate axes and the line $x=2$ is rotated through $2\\pi$ about the $x$-axis. Find the exact volume of the solid formed.', 3, 'H15.xvolumes', {'t': 'num', 'a': '2pi/3', 'exact': True}, '\\dfrac{2\\pi}{3}', 'pi',
              chk=math.pi * integrate(lambda x: 1 / (x + 1) ** 2, 0, 2)),
            P('b', 'Find the exact area of this region.', 2, '20.definite', {'t': 'num', 'a': 'ln(3)', 'exact': True}, '\\ln3', 'exact', chk=integrate(lambda x: 1 / (x + 1), 0, 2)),
            P('c', 'The region enclosed by the graph of $y=\\ln x$, the $y$-axis, the $x$-axis and the line $y=1$ is rotated through $2\\pi$ about the $y$-axis. Find the exact volume of the solid formed.', 3, 'H15.yvolumes', {'t': 'num', 'a': 'pi*(e^2-1)/2', 'exact': True}, '\\dfrac{\\pi\\left(e^2-1\\right)}{2}', 'pi',
              chk=math.pi * integrate(lambda y: math.exp(2 * y), 0, 1)),
            P('d', 'Use the substitution $u=x^2+1$ to find the exact value of $\\displaystyle\\int_0^{\\sqrt3}\\frac{x}{x^2+1}\\,\\mathrm{d}x$.', 2, 'H14.substitution', {'t': 'num', 'a': 'ln(2)', 'exact': True}, '\\tfrac12\\ln4=\\ln2', 'exact', chk=integrate(lambda x: x / (x * x + 1), 0, math.sqrt(3)))]},
    ]}

# ---------------------------------------------------------------- M2B: Paper 2 (GDC)
_bC1 = math.asin(10 * math.sin(40 * D) / 7) / D
_bC2 = 180 - _bC1
_bAmin = min(0.5 * 10 * 7 * math.sin((140 - c) * D) for c in (_bC1, _bC2))
_bi = 0.042 / 12
_bpay = 180000 * _bi / (1 - (1 + _bi) ** -300)


def _bowed(pay, months):
    b = 180000.0
    for _ in range(months):
        b = b * (1 + _bi) - pay
    return b

_bbal = _bowed(_bpay, 120)
_bd = [12, 15, 9, 20, 17, 14, 11, 18]
_bmean = sum(_bd) / 8
_bsd = math.sqrt(sum((x - _bmean) ** 2 for x in _bd) / 8)
_bmu = 50 + 6 * invnorm(0.8)
_bp60 = 1 - normcdf(60, _bmu, 6)
_bb2 = bincdf(15, _bp60, 2)
_bmod = roots_in(lambda x: abs(x ** 3 - 4 * x) - 2, -3, 3)
_bg = lambda x: math.exp(x) - 3 * x  # noqa: E731
_bgr = roots_in(_bg, -2, 4)
_bpdf = lambda x: 4 / 27 * x * x * (3 - x)  # noqa: E731
_bmed = root(lambda m: integrate(_bpdf, 0, m, 4000) - 0.5, 0.5, 3)
_vb = lambda t: 3 * math.sin(1.2 * t) + 0.5 * t - 1  # noqa: E731
_vrest = roots_in(_vb, 0, 6)
_vdisp = integrate(_vb, 0, 6)
_vdist = integrate(lambda t: abs(_vb(t)), 0, 6, 60000)
_vmax = max(_vb(i * 6e-4) for i in range(10001))
_va0 = roots_in(lambda t: deriv(_vb, t), 0, 6)[0]
_fc = lambda x: 3 * math.cos(2 * x) + 1  # noqa: E731
_fcx = roots_in(lambda x: _fc(x) - x, 0, math.pi)
_fz1, _fz2 = roots_in(_fc, 0, math.pi)
_fcarea = -integrate(_fc, _fz1, _fz2)
_fcvol = math.pi * integrate(lambda x: _fc(x) ** 2, 0, _fz1)
_PL = lambda t: 500 / (1 + 9 * math.exp(-0.4 * t))  # noqa: E731
_QL = lambda t: 40 * 1.25 ** t  # noqa: E731
_PL250 = root(lambda t: _PL(t) - 250, 0, 20)
_PLd3 = deriv(_PL, 3)
_PLmax = fmin(lambda t: -deriv(_PL, t), 0, 15)
_QLx = root(lambda t: _QL(t) - _PL(t), 5, 20)
_QLsum = sum(_QL(k) for k in range(10))

M2B = {
    'id': 'M2B', 'set': 'mock', 'paper': 2, 'version': 'B', 'calc': True, 'title': 'Paper 2', 'time': '120 minutes', 'minutes': 120, 'total': 110,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'In triangle $ABC$, $AB=10$ cm, $BC=7$ cm and angle $BAC=40^\\circ$.', 'parts': [
            P('a', 'Find the two possible values of angle $ACB$.', 3, '9.sine', {'t': 'list', 'a': [num(_bC1), num(_bC2)]}, f'{_bC1:.3g}^\\circ,\\ {_bC2:.4g}^\\circ', 'list', chk=[_bC1, _bC2]),
            P('b', 'Find the smallest possible area of triangle $ABC$.', 3, '9.cosine', {'t': 'num', 'a': num(_bAmin)}, f'{_bAmin:.3g}\\text{{ cm}}^2', 'sf',
              chk=min(0.5 * 10 * c * math.sin(40 * D) for c in roots_in(lambda c: 100 + c * c - 20 * c * math.cos(40 * D) - 49, 0, 20)))]},
        {'n': 2, 'section': 'A', 'stem': 'Leo borrows 180\\,000 dollars at a nominal annual interest rate of 4.2%, compounded monthly. He repays the loan with equal monthly payments over 25 years, starting one month after the loan.', 'parts': [
            P('a', 'Find the monthly payment, to the nearest cent.', 3, '2.finance', {'t': 'num', 'a': num(_bpay), 'within': 0.006}, f'\\${_bpay:,.2f}'.replace(',', '\\,'), 'money', chk=root(lambda p: _bowed(p, 300), 100, 5000)),
            P('b', 'Find the amount Leo still owes after 10 years, to the nearest dollar.', 3, '2.finance', {'t': 'num', 'a': str(round(_bbal)), 'within': 0.6}, f'\\${round(_bbal):,}'.replace(',', '\\,'),
              chk=_bpay * (1 - (1 + _bi) ** -180) / _bi, rel=1e-5)]},
        {'n': 3, 'section': 'A', 'stem': 'The masses, in kg, of eight parcels are 12, 15, 9, 20, 17, 14, 11 and 18.', 'parts': [
            P('a', 'Find the mean mass.', 1, '13.averages', {'t': 'num', 'a': '14.5'}, '14.5\\text{ kg}', chk=_bmean),
            P('b', 'Find the standard deviation of the masses.', 2, '13.averages', {'t': 'num', 'a': num(_bsd)}, f'{_bsd:.3g}\\text{{ kg}}', 'sf', chk=math.sqrt(sum(x * x for x in _bd) / 8 - _bmean ** 2)),
            P('c', 'Two more parcels, of masses $m$ kg and $2m$ kg, are added. The mean mass of the ten parcels is 14.6 kg. Find $m$.', 3, '13.averages', {'t': 'num', 'a': '10'}, 'm=10', chk=root(lambda m: (sum(_bd) + 3 * m) / 10 - 14.6, 0, 50))]},
        {'n': 4, 'section': 'A', 'stem': 'The random variable $X$ is normally distributed with mean $\\mu$ and standard deviation 6. $P(X<50)=0.2$.', 'parts': [
            P('a', 'Find $\\mu$.', 3, '16.unknown', {'t': 'num', 'a': num(_bmu)}, f'\\mu={_bmu:.4g}', 'sf', chk=root(lambda m: normcdf(50, m, 6) - 0.2, 40, 70)),
            P('b', 'Find $P(X>60)$.', 1, '16.probabilities', {'t': 'num', 'a': num(_bp60)}, f'{_bp60:.3g}', 'sf', chk=_bp60),
            P('c', 'Fifteen independent values of $X$ are taken. Find the probability that at most two of them are greater than 60.', 2, '15.binomial', {'t': 'num', 'a': num(_bb2)}, f'{_bb2:.3g}', 'sf',
              chk=sum(binpdf(15, _bp60, k) for k in range(3))),
            P('d', 'Find the expected number of these values that are greater than 60.', 2, '15.binomial', {'t': 'num', 'a': num(15 * _bp60)}, f'{15 * _bp60:.3g}', 'sf', chk=sum(k * binpdf(15, _bp60, k) for k in range(16)))]},
        {'n': 5, 'section': 'A', 'parts': [
            P('a', 'Find the number of different arrangements of the 9 letters of the word COMMITTEE.', 2, 'H1.counting', {'t': 'num', 'a': '45360'}, '\\dfrac{9!}{2!\\,2!\\,2!}=45\\,360', chk=math.factorial(9) // 8),
            P('b', 'Find the number of these arrangements in which the two letters M are next to each other.', 2, 'H1.counting', {'t': 'num', 'a': '10080'}, '\\dfrac{8!}{2!\\,2!}=10\\,080', chk=math.factorial(8) // 4),
            P('c', 'Find the coefficient of $x^4$ in the expansion of $(1+x)^{-3}$.', 2, 'H1.binomial', {'t': 'num', 'a': '15'}, '15', chk=gbin(-3, 4))]},
        {'n': 6, 'section': 'A', 'parts': [
            P('', 'Water is pumped into a tank at a constant rate of $0.5\\text{ m}^3$ per minute. The tank is a cone with its vertex at the bottom; its radius is 3 m at the top and its height is 6 m. Find the rate at which the depth of the water is increasing when the depth is 2 m.', 6, 'H13.rates',
              {'t': 'num', 'a': num(0.5 / math.pi)}, '\\dfrac{1}{2\\pi}\\approx0.159\\text{ m per minute}', 'sf', chk=0.5 / deriv(lambda h: math.pi * h ** 3 / 12, 2))]},
        {'n': 7, 'section': 'A', 'parts': [
            P('a', 'Solve the system of equations $x+2y-z=1$, $\\ 2x-y+3z=12$, $\\ x+y+z=6$. Type your answer as $(x,\\,y,\\,z)$.', 3, 'H4.systems', {'t': 'point3', 'a': '(2,1,3)'}, '(2,\\,1,\\,3)',
              pchk=list(np.linalg.solve([[1, 2, -1], [2, -1, 3], [1, 1, 1]], [1, 12, 6]))),
            P('b', 'Let $z=\\dfrac{3+4i}{1-2i}$. Find $\\arg z$.', 2, 'H2.argand', {'t': 'num', 'a': num(cmath.phase((3 + 4j) / (1 - 2j)))}, f'{cmath.phase((3 + 4j) / (1 - 2j)):.3g}', 'sf', chk=math.pi - math.atan(2))]},
        {'n': 8, 'section': 'A', 'parts': [
            P('a', 'Solve $|x^3-4x|=2$.', 3, 'H7.modulus', {'t': 'list', 'a': [num(r) for r in _bmod]}, ',\\ '.join(f'{r:.3g}' for r in _bmod), 'list', chk=_bmod),
            P('b', 'Let $g(x)=e^x-3x$, for $x\\in\\mathbb{R}$. Find the range of $g$.', 2, '4.functions', {'t': 'ineq', 'a': f'g(x)>={num(3 - 3 * math.log(3))}', 'approx': True}, f'g(x)\\geqslant{3 - 3 * math.log(3):.3g}', 'ineq'),
            P('c', 'Solve $g(x)=0$.', 2, '7.solving', {'t': 'list', 'a': [num(r) for r in _bgr]}, ',\\ '.join(f'{r:.3g}' for r in _bgr), 'list', chk=_bgr)]},
        {'n': 9, 'section': 'A', 'stem': 'For two events $A$ and $B$, $P(A)=0.5$, $P(B)=0.35$ and $P(A\\mid B)=0.4$.', 'parts': [
            P('a', 'Find $P(A\\cup B)$.', 2, '14.combined', {'t': 'num', 'a': '0.71'}, '0.71', chk=0.5 + 0.35 - 0.4 * 0.35),
            P('b', 'Find $P(B\\mid A\')$.', 2, '14.conditional', {'t': 'num', 'a': '0.42'}, '\\dfrac{0.35-0.14}{0.5}=0.42', chk=(0.35 - 0.14) / 0.5),
            P('c', 'Are $A$ and $B$ independent?', 1, '14.combined', {'t': 'choice', 'a': 0, 'opts': ['No, because $P(A\\mid B)\\neq P(A)$', 'Yes, because $P(A\\cap B)\\neq0$', 'Yes, because $P(A)+P(B)<1$']}, '\\text{No: } P(A\\mid B)=0.4\\neq0.5')]},
        # ---------------- Section B
        {'n': 10, 'section': 'B', 'stem': 'The time, $X$ hours, that a battery lasts has probability density function $f(x)=kx^2(3-x)$ for $0\\leqslant x\\leqslant3$, and $f(x)=0$ otherwise.', 'parts': [
            P('a', 'Find the value of $k$.', 2, 'H12.continuous', {'t': 'num', 'a': '4/27'}, 'k=\\tfrac{4}{27}', chk=1 / integrate(lambda x: x * x * (3 - x), 0, 3)),
            P('b', 'Find the mode of $X$.', 2, 'H12.continuous', {'t': 'num', 'a': '2'}, '2', chk=fmin(lambda x: -_bpdf(x), 0, 3)),
            P('c', 'Find $E(X)$.', 2, 'H12.continuous', {'t': 'num', 'a': '1.8'}, '1.8', chk=integrate(lambda x: x * _bpdf(x), 0, 3)),
            P('d', 'Find the median of $X$.', 3, 'H12.continuous', {'t': 'num', 'a': num(_bmed)}, f'{_bmed:.3g}', 'sf', chk=_bmed),
            P('e', 'Find $\\operatorname{Var}(X)$.', 2, 'H12.continuous', {'t': 'num', 'a': '0.36'}, '0.36', chk=integrate(lambda x: x * x * _bpdf(x), 0, 3) - 1.8 ** 2),
            P('f', 'A second random variable $Y$ takes the values 1, 2, 3 and 4 with probabilities 0.1, 0.3, $a$ and 0.2. Find $a$.', 1, '15.drv', {'t': 'num', 'a': '0.4'}, 'a=0.4', chk=1 - 0.1 - 0.3 - 0.2),
            P('g', 'Find $\\operatorname{Var}(2Y-3)$.', 2, 'H12.discrete', {'t': 'num', 'a': '3.24', 'wrong': [{'v': '1.62', 'msg': 'Var(aY + b) = a²Var(Y): square the 2'}]}, '4\\times0.81=3.24',
              chk=4 * (sum(y * y * p for y, p in zip([1, 2, 3, 4], [0.1, 0.3, 0.4, 0.2])) - sum(y * p for y, p in zip([1, 2, 3, 4], [0.1, 0.3, 0.4, 0.2])) ** 2))]},
        {'n': 11, 'section': 'B', 'stem': 'A particle moves in a straight line. Its velocity after $t$ seconds is $v(t)=3\\sin(1.2t)+0.5t-1\\ \\text{m s}^{-1}$, for $0\\leqslant t\\leqslant6$.', 'parts': [
            P('a', 'Find the initial acceleration of the particle.', 2, '21.differentiating', {'t': 'num', 'a': '4.1'}, '4.1\\text{ m s}^{-2}', chk=deriv(_vb, 0)),
            P('b', 'Find the times at which the particle is at rest.', 3, '21.differentiating', {'t': 'list', 'a': [num(r) for r in _vrest]}, ',\\ '.join(f'{r:.3g}' for r in _vrest) + '\\text{ s}', 'list', chk=_vrest),
            P('c', 'Find the displacement of the particle from its initial position when $t=6$.', 2, '21.integrating', {'t': 'num', 'a': num(_vdisp)}, f'{_vdisp:.3g}\\text{{ m}}', 'sf', chk=-2.5 * math.cos(7.2) + 2.5 + 9 - 6),
            P('d', 'Find the total distance travelled by the particle.', 3, '21.distance', {'t': 'num', 'a': num(_vdist)}, f'{_vdist:.3g}\\text{{ m}}', 'sf', chk=sum(abs(integrate(_vb, a, b)) for a, b in zip([0] + _vrest, _vrest + [6])), rel=1e-4),
            P('e', 'Find the maximum velocity of the particle.', 2, '19.optimisation', {'t': 'num', 'a': num(_vmax)}, f'{_vmax:.3g}\\text{{ m s}}^{{-1}}', 'sf', chk=_vb(fmin(lambda t: -_vb(t), 0, 6))),
            P('f', 'Find the first time at which the acceleration of the particle is zero.', 2, '21.differentiating', {'t': 'num', 'a': num(_va0)}, f'{_va0:.3g}\\text{{ s}}', 'sf', chk=math.acos(-0.5 / 3.6) / 1.2)]},
        {'n': 12, 'section': 'B', 'stem': 'Let $f(x)=3\\cos2x+1$, for $0\\leqslant x\\leqslant\\pi$.', 'parts': [
            P('a', 'Solve $f(x)=2.5$.', 2, '11.analytic', {'t': 'list', 'a': ['pi/6', '5pi/6']}, 'x=\\dfrac{\\pi}{6},\\ \\dfrac{5\\pi}{6}\\ (0.524,\\ 2.62)', 'list', chk=roots_in(lambda x: _fc(x) - 2.5, 0, math.pi)),
            P('b', 'Solve $f(x)=x$.', 2, '11.analytic', {'t': 'list', 'a': [num(r) for r in _fcx]}, ',\\ '.join(f'{r:.3g}' for r in _fcx), 'list', chk=_fcx),
            P('c', 'The graph of $f$ crosses the $x$-axis at $x=p$ and $x=q$, where $p<q$. Find the area of the region enclosed by the graph of $f$ and the $x$-axis between $p$ and $q$.', 3, '20.definite', {'t': 'num', 'a': num(_fcarea)}, f'{_fcarea:.3g}', 'sf',
              chk=-(1.5 * math.sin(2 * _fz2) + _fz2 - 1.5 * math.sin(2 * _fz1) - _fz1)),
            P('d', 'The region enclosed by the graph of $f$, the $y$-axis and the $x$-axis, for $0\\leqslant x\\leqslant p$, is rotated through $2\\pi$ about the $x$-axis. Find the volume of the solid formed.', 3, 'H15.xvolumes', {'t': 'num', 'a': num(_fcvol)}, f'{_fcvol:.3g}', 'sf', chk=_fcvol),
            P('e', 'The tangent to the graph of $f$ at the point where $x=\\dfrac{\\pi}{4}$ meets the $x$-axis at $T$. Find the $x$-coordinate of $T$.', 3, '17.tangents', {'t': 'num', 'a': num((1 + 1.5 * math.pi) / 6)}, f'{(1 + 1.5 * math.pi) / 6:.3g}', 'sf',
              chk=math.pi / 4 - _fc(math.pi / 4) / deriv(_fc, math.pi / 4)),
            P('f', 'Find the greatest value of $f\'(x)$.', 2, '18.chain', {'t': 'num', 'a': '6'}, '6', chk=deriv(_fc, fmin(lambda x: -deriv(_fc, x), 0, math.pi)), rel=1e-5)]},
        {'n': 13, 'section': 'B', 'stem': 'The number of fish in a lake after $t$ years is modelled by $P(t)=\\dfrac{500}{1+9e^{-0.4t}}$, for $t\\geqslant0$.', 'parts': [
            P('a', 'Write down the number of fish when $t=0$.', 1, 'B4', {'t': 'num', 'a': '50'}, '50', chk=_PL(0)),
            P('b', 'Find the time when there are 250 fish in the lake.', 2, '7.solving', {'t': 'num', 'a': num(_PL250)}, f't={_PL250:.3g}', 'sf', chk=math.log(9) / 0.4),
            P('c', 'Write down the number of fish that the model predicts in the long term.', 1, '7.explog', {'t': 'num', 'a': '500'}, '500', chk=_PL(200)),
            P('d', 'Find the rate at which the number of fish is increasing when $t=3$.', 2, '18.chain', {'t': 'num', 'a': num(_PLd3)}, f'{_PLd3:.3g}\\text{{ fish per year}}', 'sf', chk=500 * 9 * 0.4 * math.exp(-1.2) / (1 + 9 * math.exp(-1.2)) ** 2),
            P('e', 'Find the time at which the number of fish is increasing fastest.', 2, '19.optimisation', {'t': 'num', 'a': num(_PLmax)}, f't={_PLmax:.3g}', 'sf', chk=math.log(9) / 0.4, rel=1e-4),
            P('f', 'In a second lake, the number of fish is modelled by $Q(t)=40\\times1.25^t$. Find the time when the two lakes first have the same number of fish.', 2, '7.solving', {'t': 'num', 'a': num(_QLx)}, f't={_QLx:.3g}', 'sf', chk=_QLx),
            P('g', 'Find $Q(0)+Q(1)+Q(2)+\\dots+Q(9)$.', 2, '2.geometric', {'t': 'num', 'a': num(_QLsum)}, f'{_QLsum:.4g}', 'sf', chk=40 * (1.25 ** 10 - 1) / 0.25)]},
    ]}

# ---------------------------------------------------------------- M3B: Paper 3 (GDC)
Dn = [1, 0]
for _n in range(2, 16):
    Dn.append((_n - 1) * (Dn[-1] + Dn[-2]))
_perm_fixed = {}
for _pp in itertools.permutations(range(4)):
    _k = sum(1 for i in range(4) if _pp[i] == i)
    _perm_fixed[_k] = _perm_fixed.get(_k, 0) + 1
_EX = sum(k * c for k, c in _perm_fixed.items()) / 24
_VX = sum(k * k * c for k, c in _perm_fixed.items()) / 24 - _EX ** 2
_Dsmall = next(n for n in range(2, 20) if abs(Dn[n] / math.factorial(n) - Dn[n - 1] / math.factorial(n - 1)) < 0.001)
fn = lambda x, n: x ** n * (1 - x)  # noqa: E731
_An = lambda n: integrate(lambda x: fn(x, n), 0, 1)  # noqa: E731
_nA = next(n for n in range(1, 100) if 1 / ((n + 1) * (n + 2)) < 0.001)
_g2 = lambda x: 12 * x * x * (1 - x)  # noqa: E731
_g2med = root(lambda m: integrate(_g2, 0, m, 4000) - 0.5, 0.2, 0.95)

M3B = {
    'id': 'M3B', 'set': 'mock', 'paper': 3, 'version': 'B', 'calc': True, 'title': 'Paper 3', 'time': '60 minutes', 'minutes': 60, 'total': 55,
    'questions': [
        {'n': 1, 'stem': 'A derangement is an arrangement of $n$ objects in which no object is in its original position. For example, if $n$ letters are put into $n$ addressed envelopes at random, a derangement means no letter is in its correct envelope. Let $D_n$ be the number of derangements of $n$ objects, so $D_1=0$ and $D_2=1$.', 'parts': [
            P('a', 'Find $D_3$.', 1, 'H1.counting', {'t': 'num', 'a': '2'}, 'D_3=2', chk=sum(1 for q in itertools.permutations(range(3)) if all(q[i] != i for i in range(3)))),
            P('b', 'Find $D_4$.', 2, 'H1.counting', {'t': 'num', 'a': '9'}, 'D_4=9', chk=sum(1 for q in itertools.permutations(range(4)) if all(q[i] != i for i in range(4)))),
            P('c', 'Four letters are put into their four envelopes at random. Find the number of ways in which exactly one letter is in its correct envelope.', 2, 'H1.counting', {'t': 'num', 'a': '8'}, '4\\times D_3=8', chk=_perm_fixed[1]),
            P('d', 'For $n\\geqslant3$, $D_n=(n-1)\\left(D_{n-1}+D_{n-2}\\right)$. Find $D_5$ and $D_6$.', 3, 'B4',
              {'t': 'fill', 'pieces': [{'tex': 'D_5='}, {'s': 0}, {'tex': ',\\quad D_6='}, {'s': 1}], 'slots': [{'a': '44'}, {'a': '265'}]}, 'D_5=44,\\ D_6=265'),
            P('e', 'Six letters are put into their six envelopes at random. Find the probability that no letter is in its correct envelope, giving your answer as a fraction.', 2, '14.combined', {'t': 'num', 'a': '53/144'}, '\\dfrac{265}{720}=\\dfrac{53}{144}',
              chk=sum(1 for q in itertools.permutations(range(6)) if all(q[i] != i for i in range(6))) / 720),
            P('f', 'It can also be shown that $D_n=nD_{n-1}+(-1)^n$. Use this to find $D_7$.', 2, 'B4', {'t': 'num', 'a': '1854'}, 'D_7=7\\times265-1=1854', chk=Dn[7]),
            P('g', 'Ten students each write their name on a card. The cards are shuffled and each student takes one at random. Find the probability that no student takes their own card, correct to 3 significant figures.', 2, '14.combined', {'t': 'num', 'a': num(Dn[10] / math.factorial(10))}, f'\\dfrac{{{Dn[10]}}}{{10!}}\\approx{Dn[10] / math.factorial(10):.3g}', 'sf', chk=Dn[10] / math.factorial(10)),
            P('h', 'The probability $\\dfrac{D_n}{n!}$ tends to a limit as $n\\to\\infty$. Use your answers to suggest the exact value of this limit.', 2, '2.infinity', {'t': 'num', 'a': 'e^(-1)', 'exact': True}, '\\dfrac1e', 'exact', chk=Dn[15] / math.factorial(15)),
            P('i', 'Find the smallest value of $n$ for which $\\dfrac{D_n}{n!}$ and $\\dfrac{D_{n-1}}{(n-1)!}$ differ by less than 0.001.', 2, '7.solving', {'t': 'num', 'a': str(_Dsmall)}, f'n={_Dsmall}', chk=_Dsmall),
            P('j', 'Let $X$ be the number of letters in their correct envelopes when four letters are put into their four envelopes at random. Find $P(X=2)$.', 2, 'H1.counting', {'t': 'num', 'a': '1/4'}, '\\dfrac{6}{24}=\\dfrac14', chk=_perm_fixed[2] / 24),
            P('k', 'Find $E(X)$.', 2, 'H12.discrete', {'t': 'num', 'a': '1'}, '1', chk=_EX),
            P('l', 'Find $\\operatorname{Var}(X)$.', 3, 'H12.discrete', {'t': 'num', 'a': '1'}, '1', chk=_VX)]},
        {'n': 2, 'stem': 'This question looks at the family of functions $f_n(x)=x^n(1-x)$, for $0\\leqslant x\\leqslant1$, where $n$ is a positive integer.', 'parts': [
            P('a', 'Find the coordinates of the maximum point of the graph of $f_1$.', 2, '19.maxmin', {'t': 'point', 'a': '(0.5,0.25)'}, '(0.5,\\,0.25)', 'point', pchk=[fmin(lambda x: -fn(x, 1), 0, 1), fn(fmin(lambda x: -fn(x, 1), 0, 1), 1)]),
            P('b', 'Find, in terms of $n$, the $x$-coordinate of the maximum point of the graph of $f_n$.', 3, '19.maxmin', {'t': 'expr', 'a': 'n/(n+1)', 'vars': ['n'], 'noX': True}, 'x=\\dfrac{n}{n+1}', 'n',
              vx={'n': 2.6}, chk=fmin(lambda x: -fn(x, 2.6), 0, 1)),
            P('c', 'Find the maximum value of $f_2$.', 2, '19.maxmin', {'t': 'num', 'a': '4/27'}, '\\tfrac{4}{27}', chk=fn(fmin(lambda x: -fn(x, 2), 0, 1), 2)),
            P('d', 'Find the $x$-coordinate of the point of inflexion of the graph of $f_2$.', 2, '19.inflexion', {'t': 'num', 'a': '1/3'}, 'x=\\tfrac13', chk=root(lambda x: 2 - 6 * x, 0, 1)),
            P('e', 'Let $A_n=\\displaystyle\\int_0^1f_n(x)\\,\\mathrm{d}x$. Find $A_2$.', 2, '20.definite', {'t': 'num', 'a': '1/12'}, '\\tfrac{1}{12}', chk=_An(2)),
            P('f', 'Find an expression for $A_n$ in terms of $n$, as a single fraction.', 3, '20.definite', {'t': 'expr', 'a': '1/((n+1)(n+2))', 'vars': ['n'], 'noX': True}, 'A_n=\\dfrac{1}{(n+1)(n+2)}', 'n', vx={'n': 2.6}, chk=_An(2.6)),
            P('g', 'Express $\\dfrac{1}{(n+1)(n+2)}$ in partial fractions.', 2, 'H1.partial', {'t': 'expr', 'a': '1/(n+1)-1/(n+2)', 'vars': ['n'], 'noX': True, 'form': {'re': '^(?!.*\\)\\().*/.*/', 'msg': 'Right expression. Now split it into partial fractions.'}},
              '\\dfrac{1}{n+1}-\\dfrac{1}{n+2}', 'n', vx={'n': 2.6}, chk=1 / (3.6 * 4.6)),
            P('h', 'Hence find the exact value of $A_1+A_2+A_3+\\dots$', 2, '2.infinity', {'t': 'num', 'a': '1/2'}, '\\tfrac12', chk=sum(1 / ((n + 1) * (n + 2)) for n in range(1, 200000)), rel=1e-4),
            P('i', 'Find the smallest value of $n$ for which $A_n<0.001$.', 2, '7.solving', {'t': 'num', 'a': str(_nA)}, f'n={_nA}', chk=next(n for n in range(1, 100) if _An(n) < 0.001)),
            P('j', 'The region enclosed by the graph of $f_1$ and the $x$-axis is rotated through $2\\pi$ about the $x$-axis. Find the exact volume of the solid formed.', 3, 'H15.xvolumes', {'t': 'num', 'a': 'pi/30', 'exact': True}, '\\dfrac{\\pi}{30}', 'pi', chk=math.pi * integrate(lambda x: fn(x, 1) ** 2, 0, 1)),
            P('k', 'The function $g(x)=(n+1)(n+2)f_n(x)$, for $0\\leqslant x\\leqslant1$, is a probability density function. For $n=2$, find $E(X)$.', 2, 'H12.continuous', {'t': 'num', 'a': '3/5'}, '\\tfrac35', chk=integrate(lambda x: x * _g2(x), 0, 1)),
            P('l', 'For $n=2$, find $P\\left(X<\\frac12\\right)$.', 2, 'H12.continuous', {'t': 'num', 'a': '5/16'}, '\\tfrac{5}{16}', chk=integrate(_g2, 0, 0.5)),
            P('m', 'For $n=2$, find the median of $X$.', 3, 'H12.continuous', {'t': 'num', 'a': num(_g2med)}, f'{_g2med:.3g}', 'sf', chk=_g2med)]},
    ]}
