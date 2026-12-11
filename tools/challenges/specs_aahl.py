"""AA HL challenge questions: one per HL booklet (H1-H17), harder than the Exam style questions and drawing on other
topics. The SL-core booklets show the AA SL challenges."""
import cmath
import itertools
import math

import numpy as np

from common import P, Q, C, roots_in
from assess_maths import root, integrate, deriv, num

D = math.pi / 180


def cross(u, v):
    return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def mag(u):
    return math.sqrt(dot(u, u))


_AB, _AC = [3, -2, 2], [1, -3, -2]
_n10 = cross([1, 2, -1], [2, -1, 1])
_pdf12 = lambda x: 3 / 16 * (4 - x * x)  # noqa: E731
_med12 = root(lambda m: integrate(_pdf12, 0, m, 4000) - 0.5, 0, 2)
_p1 = integrate(_pdf12, 0, 1)
_bayes = _p1 * 0.9 / (_p1 * 0.9 + (1 - _p1) * 0.6)


def _rk4(f, x, y, x1, n=4000):
    h = (x1 - x) / n
    for _ in range(n):
        k1 = f(x, y); k2 = f(x + h / 2, y + h * k1 / 2); k3 = f(x + h / 2, y + h * k2 / 2); k4 = f(x + h, y + h * k3)
        y += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6; x += h
    return y


def _euler(h=0.1, n=3):
    x, y = 0.0, 1.0
    for _ in range(n):
        y += h * (x + y); x += h
    return y


CHALLENGES = {
    'H1': C('Counting, extended binomial theorem and partial fractions', Q(None, [
            P('a', 'Find the first three terms of the expansion of $\\sqrt{4-x}$ in ascending powers of $x$.', 'expr', '2-x/4-x^2/64', '2-\\dfrac x4-\\dfrac{x^2}{64}', dom=[0.1, 1],
              fx=lambda x: 2 * (1 - 0.5 * x / 4 - 0.125 * (x / 4) ** 2)),
            P('b', 'Use your expansion to find an approximation for $\\sqrt{3.96}$, giving all the decimal places.', 'num', '1.989975', '1.989975', exact=True, chk=2 - 0.04 / 4 - 0.04 ** 2 / 64),
            P('c', 'Express $\\dfrac{5x+1}{(x-1)(x+2)}$ in partial fractions.', 'expr', '2/(x-1)+3/(x+2)', '\\dfrac{2}{x-1}+\\dfrac{3}{x+2}', dom=[1.5, 3],
              form={'re': '^(?!.*\\)\\().*/.*/', 'msg': 'Right expression. Now split it into partial fractions.'}, fx=lambda x: (5 * x + 1) / ((x - 1) * (x + 2))),
            P('d', 'Find the number of different arrangements of the letters of the word PARALLEL.', 'num', '3360', '\\dfrac{8!}{2!\\,3!}=3360', chk=len(set(itertools.permutations('PARALLEL')))),
            P('e', 'Find the number of these arrangements in which the three letters L are together.', 'num', '360', '\\dfrac{6!}{2!}=360', chk=sum(1 for p in set(itertools.permutations('PARALLEL')) if 'LLL' in ''.join(p)))],
        False, 'For (a), take out the 4 first: $\\sqrt{4-x}=2\\left(1-\\tfrac x4\\right)^{1/2}$. For (b), $3.96=4-0.04$.'), 'surds and arrangements'),
    'H2': C('Complex numbers: Cartesian form', Q(None, [
            P('a', 'Solve $z^2-(3+2i)z+1+3i=0$.', 'cplx', ['2+i', '1+i'], 'z=2+i,\\ 1+i', chk=list(np.roots([1, -(3 + 2j), 1 + 3j]))),
            P('b', 'Find the two square roots of $-5+12i$.', 'cplx', ['2+3i', '-2-3i'], '\\pm(2+3i)', chk=list(np.roots([1, 0, 5 - 12j]))),
            P('c', 'Find the complex number $z$ for which $|z|=|z-4|$ and $|z-2i|=2$.', 'cplx', '2+2i', 'z=2+2i', chk=2 + 2j),
            P('d', 'Find the complex number $z$ for which $z+2z^*=6-3i$.', 'cplx', '2+3i', 'z=2+3i', chk=complex(*np.linalg.solve([[3, 0], [0, -1]], [6, -3])))],
        False, 'For (a), the discriminant is a perfect square. For (c), $|z|=|z-4|$ means $z$ is on the perpendicular bisector of 0 and 4. For (d), let $z=a+bi$.'),
        'quadratics and loci'),
    'H3': C('Complex numbers: polar form and De Moivre\'s theorem', Q(
        'Let $z=\\cos\\theta+i\\sin\\theta$.', [
            P('a', 'Write down the sum to infinity of $1+\\dfrac z2+\\dfrac{z^2}{4}+\\dots$ in terms of $z$.', 'expr', '2/(2-z)', '\\dfrac{1}{1-\\frac z2}=\\dfrac{2}{2-z}', vars=['z'], noX=True, vx={'z': 0.7}, chk=1 / (1 - 0.35)),
            P('b', 'Hence show that $\\displaystyle\\sum_{k=0}^{\\infty}\\frac{\\cos k\\theta}{2^k}=\\frac{4-2\\cos\\theta}{5-4\\cos\\theta}$.', 'self', None,
              'Multiply top and bottom by $2-z^*$: $\\dfrac{2(2-z^*)}{(2-z)(2-z^*)}=\\dfrac{4-2\\cos\\theta+2i\\sin\\theta}{5-4\\cos\\theta}$. The required sum is the real part.'),
            P('c', 'Find the exact value of $\\displaystyle\\sum_{k=0}^{\\infty}\\frac{1}{2^k}\\cos\\frac{k\\pi}{3}$.', 'num', '1', '1', chk=sum(math.cos(k * math.pi / 3) / 2 ** k for k in range(200))),
            P('d', 'By considering $g(c)=\\dfrac{4-2c}{5-4c}$, find the greatest value of $\\displaystyle\\sum_{k=0}^{\\infty}\\frac{\\cos k\\theta}{2^k}$ as $\\theta$ varies.', 'num', '2', '2\\ \\text{(when }\\theta=0)',
              chk=max(sum(math.cos(k * t / 100) / 2 ** k for k in range(80)) for t in range(0, 629, 7))),
            P('e', 'Solve $z^3=4\\sqrt2(1+i)$, giving your answers in the form $r\\operatorname{cis}\\theta$, where $-\\pi<\\theta\\leqslant\\pi$.', 'cplx', ['2cis(pi/12)', '2cis(3pi/4)', '2cis(-7pi/12)'],
              '2\\operatorname{cis}\\dfrac{\\pi}{12},\\ 2\\operatorname{cis}\\dfrac{3\\pi}{4},\\ 2\\operatorname{cis}\\left(-\\dfrac{7\\pi}{12}\\right)', form='polar', principal=True, exact=True,
              chk=list(np.roots([1, 0, 0, -4 * math.sqrt(2) * (1 + 1j)])))],
        False, 'For (b), use $zz^*=1$ and $z+z^*=2\\cos\\theta$. For (d), is $g$ increasing or decreasing for $-1\\leqslant c\\leqslant1$?'), 'geometric series and calculus'),
    'H4': C('Proof and systems of linear equations', Q(
        'Consider the system $x+y+z=2$, $\\ 2x-y+3z=1$, $\\ 4x+y+kz=5$.', [
            P('a', 'Find the value of $k$ for which the system does not have a unique solution.', 'num', '5', 'k=5', chk=root(lambda k: np.linalg.det([[1, 1, 1], [2, -1, 3], [4, 1, k]]), -20, 20)),
            P('b', 'For this value of $k$, find the general solution of the system.', 'vline', '(1,1,0)+λ(-4,1,3)', '\\boldsymbol r=\\begin{pmatrix}1\\\\1\\\\0\\end{pmatrix}+\\lambda\\begin{pmatrix}-4\\\\1\\\\3\\end{pmatrix}'),
            P('c', 'For this value of $k$, the right-hand side of the third equation is changed from 5 to 6. How many solutions does the system have now?', 'choice', 0, '\\text{None: } 2\\times(1)+(2)\\text{ gives }4x+y+5z=5\\neq6',
              opts=['None', 'Exactly one', 'Infinitely many']),
            P('d', 'Prove by induction that $\\displaystyle\\sum_{r=1}^{n}r\\cdot r!=(n+1)!-1$ for all positive integers $n$.', 'self', None,
              '$n=1$: $1\\cdot1!=1=2!-1$. Assume true for $n=k$. Then $\\sum_{r=1}^{k+1}r\\cdot r!=(k+1)!-1+(k+1)(k+1)!=(k+1)!(k+2)-1=(k+2)!-1$, which is the result for $n=k+1$. True for $n=1$, and true for $k$ implies true for $k+1$, so true for all $n\\geqslant1$.')],
        False, 'For (a), set the determinant to zero, or find when the third equation is a combination of the first two. For (b), let $z=3\\lambda$.'), 'vectors and factorials'),
    'H5': C('Polynomial functions', Q(
        'The roots of $x^3-6x^2+kx-6=0$ form an arithmetic sequence.', [
            P('a', 'Find the middle root.', 'num', '2', '\\tfrac63=2', chk=6 / 3),
            P('b', 'Find $k$.', 'num', '11', 'k=11', chk=root(lambda k: 8 - 24 + 2 * k - 6, 0, 20)),
            P('c', 'Find the three roots.', 'list', ['1', '2', '3'], 'x=1,\\ 2,\\ 3', chk=sorted(r.real for r in np.roots([1, -6, 11, -6]))),
            P('d', 'Find the value of $\\dfrac1{\\alpha^2}+\\dfrac1{\\beta^2}+\\dfrac1{\\gamma^2}$, where $\\alpha$, $\\beta$ and $\\gamma$ are the roots.', 'num', '49/36', '\\tfrac{49}{36}', chk=sum(1 / r.real ** 2 for r in np.roots([1, -6, 11, -6]))),
            P('e', 'Solve $x^3-6x^2+11x-6>0$.', 'ineqs', ['1<x<2', 'x>3'], '1<x<2\\ \\text{or}\\ x>3')],
        False, 'For (a), call the roots $a-d$, $a$ and $a+d$, and use the sum of the roots.'), 'sequences and inequalities'),
    'H6': C('Rational functions and further graphs', Q(
        'Let $f(x)=\\dfrac{x^2+x-2}{x-2}$, for $x\\neq2$.', [
            P('a', 'Find the equation of the oblique asymptote of the graph of $f$.', 'eqn', 'y=x+3', 'y=x+3', through=[0, 3]),
            P('b', 'Find the coordinates of the two stationary points.', 'points', ['(0,1)', '(4,9)'], '(0,\\,1),\\ (4,\\,9)'),
            P('c', 'Write down the range of $f$.', 'ineqs', ['y<=1', 'y>=9'], 'f(x)\\leqslant1\\ \\text{or}\\ f(x)\\geqslant9'),
            P('d', 'Write down the equations of the vertical asymptotes of the graph of $y=\\dfrac{1}{f(x)}$, as a list of $x$-values.', 'list', ['1', '-2'], 'x=1,\\ x=-2', chk=roots_in(lambda x: x * x + x - 2, -5, 5)),
            P('e', 'Find the number of solutions of $f(|x|)=10$.', 'num', '4', '4', chk=len(roots_in(lambda x: (x * x + abs(x) - 2) / (abs(x) - 2) - 10, -30, -2.001) + roots_in(lambda x: (x * x + abs(x) - 2) / (abs(x) - 2) - 10, -1.999, 1.999) + roots_in(lambda x: (x * x + abs(x) - 2) / (abs(x) - 2) - 10, 2.001, 30)))],
        False, 'Write $f(x)=x+3+\\dfrac{4}{x-2}$. For (e), the graph of $f(|x|)$ is the right half of $f$ reflected in the $y$-axis.'), 'differentiation'),
    'H7': C('Inequalities and modulus equations', Q(None, [
            P('a', 'Solve $|2x-3|<|x+1|$.', 'ineq', '2/3<x<4', '\\tfrac23<x<4'),
            P('b', 'Solve $\\dfrac{x+3}{x-1}\\geqslant2$.', 'ineq', '1<x<=5', '1<x\\leqslant5'),
            P('c', 'Solve $|x^2-4|=3x$.', 'list', ['1', '4'], 'x=1,\\ x=4', reject={'-1': 'x = −1 gives 3x < 0, so it is not a solution', '-4': 'x = −4 gives 3x < 0, so it is not a solution'},
              chk=roots_in(lambda x: abs(x * x - 4) - 3 * x, -6, 6)),
            P('d', 'Find the value of $k$ for which $|x^2-4|=k$ has exactly three solutions.', 'num', '4', 'k=4', chk=abs(0 - 4))],
        False, 'For (a), both sides are positive, so square them. For (b), move everything to one side first; do not multiply by $x-1$.'), 'quadratics and graphs'),
    'H8': C('Further trigonometry', Q(None, [
            P('a', 'Find the exact value of $\\tan\\dfrac{\\pi}{12}$.', 'num', '2-sqrt(3)', '2-\\sqrt3', exact=True, chk=math.tan(math.pi / 12)),
            P('b', 'Solve $\\sin2x=\\tan x$ for $0\\leqslant x<\\pi$.', 'list', ['0', 'pi/4', '3pi/4'], 'x=0,\\ \\tfrac{\\pi}{4},\\ \\tfrac{3\\pi}{4}', exact=True,
              chk=[0, math.pi / 4, 3 * math.pi / 4] if all(abs(math.sin(2 * x) - math.tan(x)) < 1e-12 for x in (0, math.pi / 4, 3 * math.pi / 4)) else None),
            P('c', 'Find the exact value of $\\sin\\left(\\arcsin\\dfrac35+\\arcsin\\dfrac5{13}\\right)$.', 'num', '56/65', '\\tfrac{56}{65}', chk=math.sin(math.asin(0.6) + math.asin(5 / 13))),
            P('d', 'Solve $2\\cot^2x+3\\operatorname{cosec}x=0$ for $0<x<2\\pi$.', 'list', ['7pi/6', '11pi/6'], 'x=\\tfrac{7\\pi}{6},\\ \\tfrac{11\\pi}{6}', exact=True,
              chk=roots_in(lambda x: 2 / math.tan(x) ** 2 + 3 / math.sin(x), 3.2, 6.2))],
        False, 'For (b), write $\\sin2x=2\\sin x\\cos x$ and $\\tan x=\\dfrac{\\sin x}{\\cos x}$, then factorise. For (d), use $\\cot^2x=\\operatorname{cosec}^2x-1$.'), 'quadratics'),
    'H9': C('Vectors and the scalar product', Q(
        '$A$, $B$ and $C$ are the points $(1,\\,2,\\,3)$, $(4,\\,0,\\,5)$ and $(2,\\,-1,\\,1)$.', [
            P('a', 'Find angle $BAC$.', 'num', num(math.acos(dot(_AB, _AC) / (mag(_AB) * mag(_AC))) / D), f'{math.acos(5 / math.sqrt(238)) / D:.3g}^\\circ', chk=math.acos(5 / math.sqrt(17 * 14)) / D),
            P('b', 'Find the area of triangle $ABC$.', 'num', num(mag(cross(_AB, _AC)) / 2), f'{mag(cross(_AB, _AC)) / 2:.3g}', chk=0.5 * mag(_AB) * mag(_AC) * math.sin(math.acos(5 / math.sqrt(238)))),
            P('c', '$ABCD$ is a parallelogram. Find the coordinates of $D$.', 'point3', '(-1,1,-1)', '(-1,\\,1,\\,-1)', pchk=[1 + 2 - 4, 2 - 1 - 0, 3 + 1 - 5]),
            P('d', 'Find $p$ so that the vector $p\\mathbf i+\\mathbf j+2\\mathbf k$ is perpendicular to $\\overrightarrow{AB}$.', 'num', '-2/3', 'p=-\\tfrac23', chk=root(lambda p: dot([p, 1, 2], _AB), -5, 5))],
        True, 'For (c), $\\overrightarrow{AD}=\\overrightarrow{BC}$.'), 'trigonometry and areas'),
    'H10': C('Vector equations of lines', Q(
        'The lines $L_1$ and $L_2$ have equations $\\boldsymbol r=\\begin{pmatrix}1\\\\0\\\\2\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\2\\\\-1\\end{pmatrix}$ and $\\boldsymbol r=\\begin{pmatrix}3\\\\1\\\\-1\\end{pmatrix}+\\mu\\begin{pmatrix}2\\\\-1\\\\1\\end{pmatrix}$.', [
            P('a', 'How are the lines related?', 'choice', 2, '\\text{Skew: not parallel, and the equations have no solution}', opts=['They intersect', 'They are parallel', 'They are skew']),
            P('b', 'Find the acute angle between the lines.', 'num', num(math.acos(1 / 6) / D), f'{math.acos(1 / 6) / D:.3g}^\\circ', chk=math.acos(abs(dot([1, 2, -1], [2, -1, 1])) / 6) / D),
            P('c', 'Find the shortest distance between the lines.', 'num', num(14 / math.sqrt(35)), f'\\dfrac{{14}}{{\\sqrt{{35}}}}\\approx{14 / math.sqrt(35):.3g}', chk=abs(dot([2, 1, -3], _n10)) / mag(_n10)),
            P('d', 'Find the coordinates of the point on $L_1$ that is closest to the origin.', 'point3', '(7/6,1/3,11/6)', '\\left(\\tfrac76,\\,\\tfrac13,\\,\\tfrac{11}{6}\\right)',
              pchk=(lambda l: [1 + l, 2 * l, 2 - l])(root(lambda l: dot([1 + l, 2 * l, 2 - l], [1, 2, -1]), -5, 5)))],
        True, 'For (c), the common perpendicular is in the direction of the vector product of the two directions. For (d), the closest point makes the position vector perpendicular to $L_1$.'),
        'the vector product and quadratics'),
    'H11': C('Vector product and planes', Q(
        'The planes $\\Pi_1$ and $\\Pi_2$ have equations $x+2y-z=4$ and $2x-y+3z=3$.', [
            P('a', 'Find the acute angle between the planes.', 'num', num(math.acos(3 / math.sqrt(84)) / D), f'{math.acos(3 / math.sqrt(84)) / D:.3g}^\\circ', chk=math.acos(abs(dot([1, 2, -1], [2, -1, 3])) / (mag([1, 2, -1]) * mag([2, -1, 3]))) / D),
            P('b', 'Find a vector equation of the line of intersection of the planes.', 'vline', '(2,1,0)+λ(1,-1,-1)', '\\boldsymbol r=\\begin{pmatrix}2\\\\1\\\\0\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\-1\\\\-1\\end{pmatrix}'),
            P('c', 'Find the exact distance from the point $P(1,\\,1,\\,5)$ to $\\Pi_1$.', 'num', 'sqrt(6)', '\\sqrt6', exact=True, chk=abs(1 + 2 - 5 - 4) / math.sqrt(6)),
            P('d', 'Find the coordinates of the foot of the perpendicular from $P$ to $\\Pi_1$.', 'point3', '(2,3,4)', '(2,\\,3,\\,4)',
              pchk=(lambda t: [1 + t, 1 + 2 * t, 5 - t])(root(lambda t: (1 + t) + 2 * (1 + 2 * t) - (5 - t) - 4, -5, 5))),
            P('e', 'Find the Cartesian equation of the plane through $P$ that contains the line of intersection.', 'plane', '5x+4y+z=14', '5x+4y+z=14')],
        True, 'For (e), the plane contains the line, so it contains $(2,1,0)$ and the direction $(1,-1,-1)$; use a vector product for its normal.'), 'lines and distances'),
    'H12': C('Bayes\' theorem and continuous random variables', Q(
        'The lifetime, $X$ years, of a machine part has probability density function $f(x)=k\\left(4-x^2\\right)$ for $0\\leqslant x\\leqslant2$, and $f(x)=0$ otherwise.', [
            P('a', 'Find $k$.', 'num', '3/16', 'k=\\tfrac{3}{16}', chk=1 / integrate(lambda x: 4 - x * x, 0, 2)),
            P('b', 'Find $E(X)$.', 'num', '3/4', '\\tfrac34', chk=integrate(lambda x: x * _pdf12(x), 0, 2)),
            P('c', 'Find the median lifetime.', 'num', num(_med12), f'{_med12:.3g}\\text{{ years}}', chk=[r.real for r in np.roots([1, 0, -12, 8]) if 0 < r.real < 2][0]),
            P('d', 'A part that lasts less than 1 year passes a quality test with probability 0.9; a part that lasts longer passes with probability 0.6. Given that a part passes the test, find the probability that it lasts less than 1 year.', 'num', num(_bayes), f'{_bayes:.3g}', chk=(11 / 16 * 0.9) / (11 / 16 * 0.9 + 5 / 16 * 0.6))],
        True, 'For (c), solving $\\int_0^mf(x)\\,\\mathrm dx=\\tfrac12$ gives a cubic. For (d), first find $P(X<1)$.'), 'integration and conditional probability'),
    'H13': C('Limits, implicit differentiation and related rates', Q(None, [
            P('a', 'Find $\\displaystyle\\lim_{x\\to0}\\frac{e^{2x}-1-2x}{x^2}$.', 'num', '2', '2', chk=(math.exp(2e-4) - 1 - 2e-4) / 1e-8, rel=1e-3),
            P('b', 'The curve $x^2+xy+y^2=7$ passes through $(1,\\,2)$. Find the equation of the normal to the curve at this point.', 'eqn', 'y=5x/4+3/4', 'y=\\tfrac54x+\\tfrac34', through=[1, 2]),
            P('c', 'Find the exact $x$-coordinates of the points on the curve where the tangent is horizontal.', 'list', ['sqrt(21)/3', '-sqrt(21)/3'], 'x=\\pm\\dfrac{\\sqrt{21}}{3}', exact=True, chk=roots_in(lambda x: x * x - 2 * x * x + 4 * x * x - 7, -3, 3)),
            P('d', 'A ladder 5 m long leans against a vertical wall. Its foot slides away from the wall at $0.3\\text{ m s}^{-1}$. Find the speed at which the top slides down the wall when the foot is 3 m from the wall.', 'num', '0.225', '0.225\\text{ m s}^{-1}', chk=3 * 0.3 / 4)],
        False, 'For (a), use l\'Hôpital\'s rule twice. For (c), $\\dfrac{\\mathrm dy}{\\mathrm dx}=0$ when $2x+y=0$: substitute $y=-2x$ into the curve.'), 'tangents and Pythagoras'),
    'H14': C('Further differentiation and integration', Q(None, [
            P('a', 'Find $\\displaystyle\\int xe^{2x}\\,\\mathrm dx$.', 'expr', 'e^(2x)(x/2-1/4)', 'e^{2x}\\left(\\dfrac x2-\\dfrac14\\right)+C', plusC=True, ichk=lambda x: x * math.exp(2 * x)),
            P('b', 'Use the substitution $u=x+1$ to find the exact value of $\\displaystyle\\int_0^3x\\sqrt{x+1}\\,\\mathrm dx$.', 'num', '116/15', '\\tfrac{116}{15}', chk=integrate(lambda x: x * math.sqrt(x + 1), 0, 3)),
            P('c', 'Find the exact value of $\\displaystyle\\int_0^{1/2}\\frac{1}{1+4x^2}\\,\\mathrm dx$.', 'num', 'pi/8', '\\tfrac{\\pi}{8}', exact=True, chk=integrate(lambda x: 1 / (1 + 4 * x * x), 0, 0.5)),
            P('d', 'Find $\\displaystyle\\int e^x\\sin x\\,\\mathrm dx$.', 'expr', 'e^x(sin(x)-cos(x))/2', '\\tfrac12e^x(\\sin x-\\cos x)+C', plusC=True, ichk=lambda x: math.exp(x) * math.sin(x)),
            P('e', 'Find the exact $x$-coordinate of the minimum point of the graph of $y=x^x$, for $x>0$.', 'num', '1/e', 'x=\\dfrac1e', exact=True, chk=root(lambda x: deriv(lambda t: t ** t, x), 0.1, 1))],
        False, 'For (d), integrate by parts twice and you get back to the integral you started with. For (e), write $x^x=e^{x\\ln x}$.'), 'logarithms and inverse trigonometry'),
    'H15': C('Areas and volumes of revolution', Q(
        'The region $R$ is enclosed by the curve $y=\\sqrt x$ and the line $y=\\dfrac x2$.', [
            P('a', 'Find the area of $R$.', 'num', '4/3', '\\tfrac43', chk=integrate(lambda x: math.sqrt(x) - x / 2, 0, 4)),
            P('b', 'Find the exact volume of the solid formed when $R$ is rotated through $2\\pi$ about the $x$-axis.', 'num', '8pi/3', '\\dfrac{8\\pi}{3}', exact=True, chk=math.pi * integrate(lambda x: x - x * x / 4, 0, 4)),
            P('c', 'Find the exact volume of the solid formed when $R$ is rotated through $2\\pi$ about the $y$-axis.', 'num', '64pi/15', '\\dfrac{64\\pi}{15}', exact=True, chk=math.pi * integrate(lambda y: 4 * y * y - y ** 4, 0, 2)),
            P('d', 'Find the exact area of the region enclosed by the curve $y=e^x$, the $y$-axis and the line $y=e$.', 'num', '1', '1', chk=integrate(lambda y: math.log(y), 1, math.e))],
        False, 'For (c), write both boundaries as $x$ in terms of $y$: $x=y^2$ and $x=2y$. For (d), integrate with respect to $y$, or subtract from a rectangle.'), 'integration with respect to y'),
    'H16': C('Differential equations', Q(None, [
            P('a', 'Solve $\\dfrac{\\mathrm dy}{\\mathrm dx}=\\dfrac{xy}{1+x^2}$, given that $y=2$ when $x=0$. Type $y$ in terms of $x$.', 'expr', '2sqrt(1+x^2)', 'y=2\\sqrt{1+x^2}', fx=lambda x: 2 * math.sqrt(1 + x * x)),
            P('b', 'Solve $\\dfrac{\\mathrm dy}{\\mathrm dx}+\\dfrac yx=x^2$, for $x>0$, given that $y=1$ when $x=1$. Type $y$ in terms of $x$.', 'expr', 'x^3/4+3/(4x)', 'y=\\dfrac{x^3}{4}+\\dfrac{3}{4x}', dom=[0.5, 3], fx=lambda x: x ** 3 / 4 + 3 / (4 * x)),
            P('c', 'For $\\dfrac{\\mathrm dy}{\\mathrm dx}=x+y$ with $y=1$ when $x=0$, use Euler\'s method with step 0.1 to estimate $y$ when $x=0.3$.', 'num', '1.362', '1.362', chk=_euler()),
            P('d', 'Solve $\\dfrac{\\mathrm dy}{\\mathrm dx}=\\dfrac{x^2+y^2}{xy}$, for $x>0$, given that $y=2$ when $x=1$. Find the exact value of $y$ when $x=e$.', 'num', 'e*sqrt(6)', 'y=x\\sqrt{2\\ln x+4};\\ y(e)=e\\sqrt6', exact=True,
              chk=_rk4(lambda x, y: (x * x + y * y) / (x * y), 1, 2, math.e), rel=1e-6)],
        True, 'For (b), the integrating factor is $x$. For (d), let $y=vx$.'), 'integration and logarithms'),
    'H17': C('Maclaurin series', Q(None, [
            P('a', 'Find the Maclaurin series for $e^x\\cos x$ up to and including the term in $x^3$.', 'expr', '1+x-x^3/3', '1+x-\\dfrac{x^3}{3}', dom=[0.05, 0.3],
              fx=lambda x: 1 + x - x ** 3 / 3),
            P('b', 'Hence find $\\displaystyle\\lim_{x\\to0}\\frac{e^x\\cos x-1-x}{x^3}$.', 'num', '-1/3', '-\\tfrac13', chk=(math.exp(1e-3) * math.cos(1e-3) - 1 - 1e-3) / 1e-9, rel=1e-2),
            P('c', 'Find the Maclaurin series for $\\ln(1+2x)$ up to and including the term in $x^3$.', 'expr', '2x-2x^2+8x^3/3', '2x-2x^2+\\dfrac{8x^3}{3}', fx=lambda x: 2 * x - (2 * x) ** 2 / 2 + (2 * x) ** 3 / 3),
            P('d', 'Use the first three terms of $e^{-x^2}=1-x^2+\\dfrac{x^4}{2}-\\dots$ to estimate $\\displaystyle\\int_0^{0.5}e^{-x^2}\\,\\mathrm dx$, correct to 4 decimal places.', 'num', '0.4615', '0.5-\\tfrac{0.125}{3}+\\tfrac{0.03125}{10}\\approx0.4615', exact=True,
              chk=round(integrate(lambda x: 1 - x * x + x ** 4 / 2, 0, 0.5), 4))],
        False, 'For (a), multiply the series for $e^x$ and $\\cos x$, keeping terms up to $x^3$. For (d), integrate the polynomial term by term.'), 'limits and integration'),
}
