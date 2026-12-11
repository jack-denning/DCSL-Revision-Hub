"""0606 challenge questions: one per topic, harder than the Exam style questions and drawing on other topics."""
import itertools
import math

from common import P, Q, C
from assess_maths import root, integrate, deriv

E = math.e
_k = [(5 + 3 * math.sqrt(5)) / 8, (5 - 3 * math.sqrt(5)) / 8]
_A = lambda t: (2 + 6 * t, 3 + 8 * t)  # noqa: E731
_B = lambda t: (20 - 3 * t, -5 + 10 * t)  # noqa: E731
_d2 = lambda t: (_A(t)[0] - _B(t)[0]) ** 2 + (_A(t)[1] - _B(t)[1]) ** 2  # noqa: E731
_tmin = 356 / 170
_v = lambda t: 6 * math.exp(-0.5 * t) - 2  # noqa: E731
_trest = 2 * math.log(3)

CHALLENGES = {
    '01': C('Functions', Q(
        'The function $f$ is defined by $f(x)=e^{2x}-4e^x+7$ for $x\\geqslant\\ln2$.', [
            P('a', 'Write $f(x)$ in the form $\\left(e^x-a\\right)^2+b$.', 'fill', None, 'f(x)=\\left(e^x-2\\right)^2+3',
              pieces=[{'tex': 'f(x)=\\left(e^x-'}, {'s': 0}, {'tex': '\\right)^2+'}, {'s': 1}], slots=[{'a': '2'}, {'a': '3'}], chk=[4 / 2, 7 - (4 / 2) ** 2]),
            P('b', 'Find the range of $f$.', 'ineq', 'f(x)>=3', 'f(x)\\geqslant3'),
            P('c', 'Find $f^{-1}(x)$.', 'expr', 'ln(2+sqrt(x-3))', 'f^{-1}(x)=\\ln\\left(2+\\sqrt{x-3}\\right)', dom=[3.5, 8],
              fx=lambda x: root(lambda t: math.exp(2 * t) - 4 * math.exp(t) + 7 - x, math.log(2), 5)),
            P('d', 'The function $g$ is defined by $g(x)=\\ln(x+1)$ for $x\\geqslant1$. Solve $fg(x)=7$.', 'list', ['3'], 'x=3',
              reject={'-1': 'x = −1 is not in the domain of g'}, chk=[root(lambda x: (x - 1) ** 2 + 3 - 7, 1, 10)])],
        False, 'For (a), let $u=e^x$ and complete the square. For (d), $e^{\\ln(x+1)}=x+1$.'), 'quadratics and logarithms'),
    '02': C('Quadratic functions', Q(
        'This question is about the curve $y=2x^2-8x+3$.', [
            P('a', 'Find the set of values of $m$ for which the line $y=mx-5$ does not meet the curve.', 'ineq', '-16<m<0', '-16<m<0'),
            P('b', 'The line $y=-16x-5$ is a tangent to the curve. Find the coordinates of the point where it touches the curve.', 'point', '(-2,27)', '(-2,\\,27)', pchk=[-2, 27]),
            P('c', 'Solve $\\left|2x^2-8x+3\\right|=3$.', 'list', ['0', '1', '3', '4'], 'x=0,\\ 1,\\ 3,\\ 4', chk=[0, 1, 3, 4]),
            P('d', 'Find the value of $k$ for which the equation $\\left|2x^2-8x+3\\right|=k$ has exactly three solutions.', 'num', '5', 'k=5', chk=abs(2 * 4 - 16 + 3))],
        False, 'For (a), the discriminant of $2x^2-(8+m)x+8=0$ is negative. For (d), sketch the modulus graph: where can a horizontal line meet it three times?'),
        'the discriminant and modulus graphs'),
    '03': C('Factors of polynomials', Q(
        '$p(x)=2x^3+ax^2+bx-6$, where $a$ and $b$ are constants. $2x-1$ is a factor of $p(x)$. When $p(x)$ is divided by $x+1$ the remainder is $-12$.', [
            P('a', 'Find the values of $a$ and $b$.', 'fill', None, 'a=5,\\ b=9',
              pieces=[{'tex': 'a='}, {'s': 0}, {'tex': ',\\quad b='}, {'s': 1}], slots=[{'a': '5'}, {'a': '9'}], chk=list(__import__('numpy').linalg.solve([[0.25, 0.5], [1, -1]], [6 - 0.25, -12 + 2 + 6]))),
            P('b', 'Show that the equation $p(x)=0$ has only one real root.', 'self', None,
              '$p(x)=(2x-1)(x^2+3x+6)$. For $x^2+3x+6$, the discriminant is $9-24=-15<0$, so the only real root is $x=\\tfrac12$.'),
            P('c', 'Solve the inequality $p(x)>0$.', 'ineq', 'x>1/2', 'x>\\tfrac12'),
            P('d', 'Hence solve $2e^{3y}+5e^{2y}+9e^y-6=0$.', 'num', '-ln(2)', 'y=\\ln\\tfrac12=-\\ln2', exact=True,
              chk=root(lambda y: 2 * math.exp(3 * y) + 5 * math.exp(2 * y) + 9 * math.exp(y) - 6, -3, 1))],
        False, 'For (d), let $x=e^y$: the equation becomes $p(x)=0$.'), 'the discriminant and exponentials'),
    '04': C('Equations, inequalities and graphs', Q(None, [
            P('a', 'Solve $|x-3|=2|x+1|$.', 'list', ['-5', '1/3'], 'x=-5,\\ x=\\tfrac13', chk=[-5, 1 / 3]),
            P('b', 'Hence solve $|x-3|>2|x+1|$.', 'ineq', '-5<x<1/3', '-5<x<\\tfrac13'),
            P('c', 'Solve $(x+2)(x-1)(x-4)\\geqslant0$.', 'ineqs', ['-2<=x<=1', 'x>=4'], '-2\\leqslant x\\leqslant1,\\ x\\geqslant4'),
            P('d', 'Solve $x-5\\sqrt x+4=0$.', 'list', ['1', '16'], 'x=1,\\ x=16', chk=[1, 16])],
        False, 'For (b), sketch both graphs: where is $|x-3|$ above $2|x+1|$? For (d), let $u=\\sqrt x$.'), 'graph sketching and quadratics'),
    '05': C('Simultaneous equations', Q(
        'The line $2x+y=10$ meets the curve $x^2+xy+y^2=28$ at the points $A$ and $B$.', [
            P('a', 'Find the coordinates of $A$ and $B$.', 'points', ['(4,2)', '(6,-2)'], '(4,\\,2),\\ (6,\\,-2)'),
            P('b', 'Find the equation of the perpendicular bisector of $AB$.', 'eqn', 'y=x/2-5/2', 'y=\\tfrac12x-\\tfrac52'),
            P('c', 'Find the area of triangle $OAB$, where $O$ is the origin.', 'num', '10', '10', chk=abs(4 * -2 - 6 * 2) / 2),
            P('d', 'Solve the simultaneous equations $\\lg x+\\lg y=1$ and $x+y=7$.', 'points', ['(2,5)', '(5,2)'], 'x=2,\\ y=5\\ \\text{or}\\ x=5,\\ y=2')],
        False, 'For (d), $\\lg x+\\lg y=\\lg(xy)$, so $xy=10$.'), 'straight lines and logarithms'),
    '06': C('Logarithmic and exponential functions', Q(None, [
            P('a', 'Solve $2\\log_3x-\\log_3(x+4)=1$.', 'num', '(3+sqrt(57))/2', 'x=\\dfrac{3+\\sqrt{57}}{2}', exact=True,
              chk=root(lambda x: 2 * math.log(x, 3) - math.log(x + 4, 3) - 1, 0.5, 20)),
            P('b', 'Solve $3^{2x+1}-10\\left(3^x\\right)+3=0$.', 'list', ['1', '-1'], 'x=\\pm1', chk=[1, -1]),
            P('c', 'Solve $\\log_2x+\\log_x8=4$.', 'list', ['2', '8'], 'x=2,\\ x=8', chk=[2, 8]),
            P('d', 'The curve $y=2+\\ln(3x-1)$ meets the line $y=1$ at $P$. Find the exact $x$-coordinate of $P$.', 'num', '(1+e^(-1))/3', 'x=\\dfrac{1+e^{-1}}{3}', exact=True,
              chk=root(lambda x: 2 + math.log(3 * x - 1) - 1, 0.34, 2))],
        False, 'For (c), use $\\log_x8=\\dfrac{3}{\\log_2x}$ and let $u=\\log_2x$.'), 'quadratics and change of base'),
    '07': C('Straight-line graphs', Q(
        '$A$ is the point $(-2,\\,3)$ and $B$ is the point $(6,\\,7)$.', [
            P('a', 'Find the equation of the perpendicular bisector of $AB$.', 'eqn', 'y=-2x+9', 'y=-2x+9'),
            P('b', 'The perpendicular bisector meets the $x$-axis at $C$. Find the coordinates of $C$.', 'point', '(4.5,0)', '(4.5,\\,0)', pchk=[4.5, 0]),
            P('c', 'Find the area of triangle $ABC$.', 'num', '25', '25', chk=abs(-2 * (7 - 0) + 6 * (0 - 3) + 4.5 * (3 - 7)) / 2),
            P('d', 'The variables $x$ and $y$ are related by $y=ax^n$. When $\\lg y$ is plotted against $\\lg x$, a straight line passes through $(1,\\,3)$ and $(3,\\,7)$. Find $a$ and $n$.', 'fill', None, 'a=10,\\ n=2',
              pieces=[{'tex': 'a='}, {'s': 0}, {'tex': ',\\quad n='}, {'s': 1}], slots=[{'a': '10'}, {'a': '2'}], chk=[10 ** (3 - (7 - 3) / 2 * 1), (7 - 3) / (3 - 1)]),
            P('e', 'Use your answer to (d) to find $y$ when $x=5$.', 'num', '250', '250', chk=10 * 25)],
        False, 'For (d), $\\lg y=n\\lg x+\\lg a$: the gradient is $n$ and the intercept is $\\lg a$.'), 'coordinate geometry and logarithms'),
    '08': C('Coordinate geometry of the circle', Q(
        'The line $y=kx$ is a tangent to the circle $(x-5)^2+(y-2)^2=9$.', [
            P('a', 'Show that $16k^2-20k-5=0$.', 'self', None,
              'Substituting: $(1+k^2)x^2-(10+4k)x+20=0$. For a tangent the discriminant is 0: $(10+4k)^2-80(1+k^2)=0$, so $-64k^2+80k+20=0$, which gives $16k^2-20k-5=0$.'),
            P('b', 'Find the two exact values of $k$.', 'list', ['(5+3sqrt(5))/8', '(5-3sqrt(5))/8'], 'k=\\dfrac{5\\pm3\\sqrt5}{8}', exact=True, chk=_k),
            P('c', '$O$ is the origin and $C$ is the centre of the circle. The two tangents from $O$ touch the circle at $P$ and $Q$. Find the exact area of the quadrilateral $OPCQ$.', 'num', '6sqrt(5)', '6\\sqrt5', exact=True,
              chk=2 * 0.5 * 3 * math.sqrt(29 - 9)),
            P('d', 'Find the exact value of $\\tan\\theta$, where $\\theta$ is the acute angle between the two tangents.', 'num', '12sqrt(5)/11', '\\dfrac{12\\sqrt5}{11}', exact=True,
              chk=abs(_k[0] - _k[1]) / (1 + _k[0] * _k[1]))],
        False, 'For (c), a radius is perpendicular to a tangent, so $OPC$ is right-angled. For (d), $\\tan(A-B)=\\dfrac{\\tan A-\\tan B}{1+\\tan A\\tan B}$.'),
        'the discriminant and trigonometry'),
    '09': C('Circular measure', Q(
        'A sector $OAB$ of a circle has centre $O$, radius $r$ cm and angle $\\theta$ radians, where $0<\\theta<\\pi$. Its perimeter is 20 cm and its area is $16\\text{ cm}^2$.', [
            P('a', 'Find $r$ and $\\theta$.', 'fill', None, 'r=8,\\ \\theta=0.5\\ (r=2\\text{ gives }\\theta=8,\\text{ too big})',
              pieces=[{'tex': 'r='}, {'s': 0}, {'tex': ',\\quad\\theta='}, {'s': 1}], slots=[{'a': '8'}, {'a': '0.5'}], chk=[max(r for r in (2, 8) if r * r - 10 * r + 16 == 0 and (20 - 2 * r) / r < math.pi), (20 - 16) / 8]),
            P('b', 'Find the length of the chord $AB$.', 'num', str(16 * math.sin(0.25)), f'{16 * math.sin(0.25):.3g}\\text{{ cm}}', chk=math.sqrt(128 - 128 * math.cos(0.5))),
            P('c', 'The tangent to the circle at $A$ meets the line $OB$, extended, at $T$. Find the area of the region bounded by $AT$, $TB$ and the arc $AB$.', 'num',
              str(0.5 * 8 * 8 * math.tan(0.5) - 16), f'{0.5 * 8 * 8 * math.tan(0.5) - 16:.3g}\\text{{ cm}}^2', chk=0.5 * 8 * (8 * math.tan(0.5)) - 0.5 * 64 * 0.5)],
        True, 'For (a), write $r\\theta=20-2r$ and substitute into $\\tfrac12r^2\\theta=16$. For (c), triangle $OAT$ has a right angle at $A$.'),
        'quadratics and trigonometry'),
    '10': C('Trigonometry', Q(None, [
            P('a', 'Show that $\\dfrac{1+\\cos x}{\\sin x}+\\dfrac{\\sin x}{1+\\cos x}=2\\operatorname{cosec}x$.', 'self', None,
              'Over a common denominator: $\\dfrac{(1+\\cos x)^2+\\sin^2x}{\\sin x(1+\\cos x)}=\\dfrac{2+2\\cos x}{\\sin x(1+\\cos x)}=\\dfrac{2}{\\sin x}=2\\operatorname{cosec}x$.'),
            P('b', 'Hence solve $\\dfrac{1+\\cos x}{\\sin x}+\\dfrac{\\sin x}{1+\\cos x}=4$ for $0<x<2\\pi$, giving exact answers.', 'list', ['pi/6', '5pi/6'], 'x=\\tfrac{\\pi}{6},\\ \\tfrac{5\\pi}{6}', exact=True,
              chk=[math.pi / 6, 5 * math.pi / 6]),
            P('c', 'Solve $3\\sec^2y+5\\tan y=5$ for $0^\\circ\\leqslant y\\leqslant180^\\circ$.', 'list', [str(math.degrees(math.atan(1 / 3))), str(180 - math.degrees(math.atan(2)))],
              f'y={math.degrees(math.atan(1 / 3)):.1f}^\\circ,\\ {180 - math.degrees(math.atan(2)):.1f}^\\circ', letter='y',
              chk=[math.degrees(math.atan(1 / 3)), 180 - math.degrees(math.atan(2))]),
            P('d', 'Find the greatest and least values of $\\dfrac{1}{5-3\\sin x}$.', 'fill', None, '\\text{greatest }\\tfrac12,\\ \\text{least }\\tfrac18',
              pieces=[{'tex': '\\text{greatest}='}, {'s': 0}, {'tex': ',\\quad\\text{least}='}, {'s': 1}], slots=[{'a': '1/2'}, {'a': '1/8'}], chk=[max(1 / (5 - 3 * math.sin(i / 100)) for i in range(629)), min(1 / (5 - 3 * math.sin(i / 100)) for i in range(629))], rel=1e-4)],
        True, 'For (c), use $\\sec^2y=1+\\tan^2y$ to get a quadratic in $\\tan y$. For (d), think about the greatest and least values of $5-3\\sin x$.'),
        'quadratics and identities'),
    '11': C('Permutations and combinations', Q(None, [
            P('a', 'Five-digit numbers are made from the digits 1, 2, 3, 4, 5, 6 and 7, with no digit used more than once. Find how many of these numbers are even and greater than 40\\,000.', 'num', '600', '2\\times2\\times60+2\\times3\\times60=600',
              chk=sum(1 for p in itertools.permutations(range(1, 8), 5) if p[0] >= 4 and p[4] % 2 == 0)),
            P('b', 'A committee of 5 is chosen from 6 women and 4 men. It must include at least 2 men, and Mrs Ali refuses to serve on a committee with Mr Brown. Find the number of possible committees.', 'num', '140', '140',
              chk=sum(1 for s in itertools.combinations(['W%d' % i for i in range(6)] + ['M%d' % i for i in range(4)], 5)
                      if sum(x[0] == 'M' for x in s) >= 2 and not ('W0' in s and 'M0' in s))),
            P('c', 'Find $n$, given that ${}^nP_3=20\\times{}^nC_2$.', 'num', '12', 'n=12', chk=next(n for n in range(3, 50) if math.perm(n, 3) == 20 * math.comb(n, 2))),
            P('d', 'Eight people stand in a line. Find the number of arrangements in which three particular people are not all next to each other.', 'num', '36000', '8!-6!\\times3!=36\\,000',
              chk=sum(1 for p in itertools.permutations(range(8)) if max(p.index(0), p.index(1), p.index(2)) - min(p.index(0), p.index(1), p.index(2)) != 2))],
        True, 'For (a), split into cases: is the first digit even or odd? For (b), count the committees with at least 2 men, then subtract those with both Mrs Ali and Mr Brown.'),
        'factorial algebra'),
    '12': C('Series', Q(None, [
            P('a', 'Find the term independent of $x$ in the expansion of $\\left(x^2-\\dfrac2x\\right)^6$.', 'num', '240', '\\binom64(-2)^4=240', chk=math.comb(6, 4) * (-2) ** 4),
            P('b', 'A geometric progression has second term 6, and its sum to infinity is three times its first term. Find the smallest number of terms for which the sum is more than 26.9.', 'num', '14', 'n=14',
              chk=next(n for n in range(1, 100) if 9 * (1 - (2 / 3) ** n) / (1 / 3) > 26.9)),
            P('c', 'The sum of the first $n$ terms of an arithmetic progression is $3n^2+2n$. Find the 10th term.', 'num', '59', 'S_{10}-S_9=59', chk=(3 * 100 + 20) - (3 * 81 + 18)),
            P('d', 'The first, third and seventh terms of a different arithmetic progression, with non-zero common difference, are the first three terms of a geometric progression. Find the common ratio of the geometric progression.', 'num', '2', '2',
              chk=(2 + 2 * 1) / 2)],
        True, 'For (b), find $r$ first, then use logarithms. For (d), with first term $a$ and difference $d$: $(a+2d)^2=a(a+6d)$.'), 'logarithms and algebra'),
    '13': C('Vectors in two dimensions', Q(
        'At 12:00, ship $A$ is at the point with position vector $(2\\mathbf i+3\\mathbf j)$ km and moves with velocity $(6\\mathbf i+8\\mathbf j)\\text{ km h}^{-1}$. At the same time, ship $B$ is at $(20\\mathbf i-5\\mathbf j)$ km and moves with velocity $(-3\\mathbf i+10\\mathbf j)\\text{ km h}^{-1}$.', [
            P('a', 'Find the bearing on which ship $A$ is sailing.', 'num', str(math.degrees(math.atan2(6, 8))), f'{math.degrees(math.atan2(6, 8)):.1f}^\\circ', chk=90 - math.degrees(math.atan2(8, 6))),
            P('b', 'Find the number of hours after 12:00 when ship $B$ is due south of ship $A$.', 'num', '2', 't=2\\ (14:00)', chk=root(lambda t: _A(t)[0] - _B(t)[0], 0, 5)),
            P('c', 'Find the distance between the ships at that time.', 'num', '4', '4\\text{ km}', chk=math.sqrt(_d2(2))),
            P('d', 'Show that the square of the distance between the ships after $t$ hours is $85t^2-356t+388$. Hence find the least distance between the ships.', 'num', str(math.sqrt(388 - 356 ** 2 / 340)), f'{math.sqrt(388 - 356 ** 2 / 340):.3g}\\text{{ km}}',
              chk=min(math.sqrt(_d2(i / 10000)) for i in range(50001)), rel=1e-6)],
        True, 'Write the position of each ship after $t$ hours. For (d), complete the square, or find the vertex of the quadratic.'), 'quadratics and bearings'),
    '14a': C('Differentiation', Q(None, [
            P('a', 'Differentiate $x^2e^{3x}$ with respect to $x$.', 'expr', 'e^(3x)(2x+3x^2)', 'e^{3x}\\left(3x^2+2x\\right)', dchk=lambda x: x * x * math.exp(3 * x)),
            P('b', 'Differentiate $\\dfrac{\\ln x}{x^2}$ with respect to $x$.', 'expr', '(1-2ln(x))/x^3', '\\dfrac{1-2\\ln x}{x^3}', dom=[0.5, 3], dchk=lambda x: math.log(x) / x ** 2),
            P('c', 'The curve $y=e^{2x}\\sin x$ has a stationary point for $0<x<\\pi$. Find its $x$-coordinate.', 'num', str(math.pi - math.atan(0.5)), f'x={math.pi - math.atan(0.5):.3g}',
              chk=root(lambda x: deriv(lambda t: math.exp(2 * t) * math.sin(t), x), 2, 3)),
            P('d', 'Find the exact value of $\\dfrac{\\mathrm d^2y}{\\mathrm dx^2}$ for $y=x\\ln x$ when $x=e$.', 'num', '1/e', '\\dfrac1e', exact=True,
              chk=deriv(lambda x: deriv(lambda t: t * math.log(t), x, 1e-4), E, 1e-3), rel=1e-5)],
        True, 'For (c), $e^{2x}$ is never zero, so the other factor must be. Which quadrant is $x$ in?'), 'logarithms, exponentials and trigonometry'),
    '14b': C('Applications of differentiation', Q(
        'A sector of a circle has radius $r$ cm and a perimeter of 20 cm. Its area is $A\\text{ cm}^2$.', [
            P('a', 'Show that $A=10r-r^2$.', 'self', None, 'The arc is $20-2r$, so $A=\\tfrac12r(20-2r)=10r-r^2$.'),
            P('b', 'Find the value of $r$ for which $A$ is greatest.', 'num', '5', 'r=5', chk=root(lambda r: 10 - 2 * r, 0, 10)),
            P('c', 'Find the greatest area, and the angle of the sector, in radians, that gives it.', 'fill', None, 'A=25,\\ \\theta=2',
              pieces=[{'tex': 'A='}, {'s': 0}, {'tex': ',\\quad\\theta='}, {'s': 1}], slots=[{'a': '25'}, {'a': '2'}], chk=[10 * 5 - 25, (20 - 10) / 5]),
            P('d', 'Use differentiation to find an approximate expression, in terms of $p$, for the change in $A$ when $r$ increases from 4 to $4+p$, where $p$ is small.', 'expr', '2p', '2p', vars=['p'], noX=True,
              vx={'p': 1.3}, chk=1.3 * deriv(lambda r: 10 * r - r * r, 4)),
            P('e', 'The radius increases at $0.1\\text{ cm s}^{-1}$. Find the rate at which the area increases when $r=4$.', 'num', '0.2', '0.2\\text{ cm}^2\\text{ s}^{-1}', chk=0.1 * (10 - 8))],
        False, 'The arc length is the perimeter minus the two radii. For (c), use the arc length $r\\theta$.'), 'circular measure'),
    '14c': C('Integration', Q(None, [
            P('a', 'Find $\\displaystyle\\int\\left(e^{2x}+1\\right)^2\\mathrm dx$.', 'expr', 'e^(4x)/4+e^(2x)+x', '\\tfrac14e^{4x}+e^{2x}+x+c', plusC=True, ichk=lambda x: (math.exp(2 * x) + 1) ** 2),
            P('b', 'Find the exact value of $\\displaystyle\\int_0^{\\pi/4}\\left(\\sec^2x+\\sin2x\\right)\\mathrm dx$.', 'num', '3/2', '\\tfrac32', chk=integrate(lambda x: 1 / math.cos(x) ** 2 + math.sin(2 * x), 0, math.pi / 4)),
            P('c', 'Find the area of the region enclosed by the curve $y=4-x^2$ and the line $y=x+2$.', 'num', '9/2', '\\tfrac92', chk=integrate(lambda x: 4 - x * x - x - 2, -2, 1)),
            P('d', 'Given that $\\dfrac{\\mathrm d}{\\mathrm dx}(x\\ln x)=\\ln x+1$, find the exact value of $\\displaystyle\\int_1^e\\ln x\\,\\mathrm dx$.', 'num', '1', '1', chk=integrate(math.log, 1, E))],
        False, 'For (a), expand first. For (d), integrate both sides of the given result.'), 'trigonometry, logarithms and simultaneous equations'),
    '14d': C('Kinematics', Q(
        'A particle moves in a straight line so that, $t$ seconds after passing through a fixed point $O$, its velocity is $v=6e^{-0.5t}-2\\text{ m s}^{-1}$.', [
            P('a', 'Find the initial acceleration of the particle.', 'num', '-3', '-3\\text{ m s}^{-2}', chk=deriv(_v, 0)),
            P('b', 'Find the exact time at which the particle is at rest.', 'num', '2ln(3)', 't=2\\ln3', exact=True, chk=root(_v, 0, 5)),
            P('c', 'Find the exact distance of the particle from $O$ at that time.', 'num', '8-4ln(3)', '8-4\\ln3\\text{ m}', exact=True, chk=integrate(_v, 0, _trest)),
            P('d', 'Find the exact total distance travelled in the first 4 seconds.', 'num', '12-8ln(3)+12e^(-2)', '12-8\\ln3+12e^{-2}\\text{ m}', exact=True,
              chk=integrate(lambda t: abs(_v(t)), 0, 4, 80000), rel=1e-6)],
        False, 'The particle changes direction when it is at rest, so split the distance in (d) at that time.'), 'exponentials and logarithms'),
}
