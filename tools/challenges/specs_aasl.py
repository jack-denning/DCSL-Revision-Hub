"""AA SL challenge questions: one per topic (4B shares topic 4's), harder than the Exam style questions and drawing
on other topics. Calculator questions expect the TI-Nspire; answers to 3 s.f. unless exact."""
import itertools
import math

from common import P, Q, C, roots_in
from assess_maths import normcdf, invnorm, binpdf, bincdf, root, integrate, deriv, num

D = math.pi / 180
_f7 = lambda x: 3 - 2 * math.exp(-x)  # noqa: E731
_f7r = roots_in(lambda x: _f7(x) - x, -3, 5)
_sd13 = math.sqrt((10 * (9 + 144) + 100 + 400) / 12 - 12.5 ** 2)
_p15 = 1 - bincdf(10, 0.4, 4)
_z1, _z2 = invnorm(0.1), invnorm(0.8)
_s16 = (60 - 48) / (_z2 - _z1)
_m16 = 48 - _s16 * _z1
_v21 = lambda t: math.exp(0.5 * t) - 3  # noqa: E731
_s21 = lambda t: 2 * math.exp(0.5 * t) - 3 * t - 2  # noqa: E731
_back21 = roots_in(_s21, 0.5, 4)[0]
_r9 = math.sqrt(10 * math.sqrt(3) / 0.6)
_R9 = math.asin(10 * math.sin(35 * D) / 7) / D

CHALLENGES = {
    '1': C('Exponents, logarithms and standard form', Q(None, [
            P('a', 'Solve $\\log_2(x+1)=3-\\log_2(x-1)$.', 'list', ['3'], 'x=3', reject={'-3': 'x = −3 must be rejected: log₂(−2) is not defined'},
              chk=[root(lambda x: math.log2(x + 1) + math.log2(x - 1) - 3, 1.01, 10)]),
            P('b', 'Solve $9^x=3^{x+1}+18$, giving your answer in the form $\\dfrac{\\ln a}{\\ln b}$.', 'num', 'ln(6)/ln(3)', 'x=\\log_36=\\dfrac{\\ln6}{\\ln3}', exact=True,
              chk=root(lambda x: 9 ** x - 3 ** (x + 1) - 18, 0, 3)),
            P('c', 'Given that $\\log_ab=3$, find the value of $\\log_b\\left(a^2b\\right)$.', 'num', '5/3', '\\tfrac53', chk=math.log(2 ** 2 * 8, 8)),
            P('d', 'Solve $e^{2x}-5e^x+6=0$.', 'list', ['ln(2)', 'ln(3)'], 'x=\\ln2,\\ \\ln3', exact=True, chk=[math.log(2), math.log(3)])],
        False, 'For (b) and (d), write the equation as a quadratic in $3^x$ or $e^x$. For (c), $\\log_ba=\\tfrac13$.'), 'quadratics'),
    '2': C('Sequences, series and financial applications', Q(
        'The first three terms of a geometric sequence are $x+1$, $x-1$ and $x-2$.', [
            P('a', 'Find the value of $x$.', 'num', '3', 'x=3', chk=root(lambda x: (x - 1) ** 2 - (x + 1) * (x - 2), 0, 10)),
            P('b', 'Find $S_\\infty$.', 'num', '8', 'S_\\infty=\\dfrac{4}{1-\\frac12}=8', chk=4 / (1 - 0.5)),
            P('c', 'Show that $\\log_2u_n$, for $n=1,2,3,\\dots$, forms an arithmetic sequence. Find the sum of its first 20 terms.', 'num', '-150', '\\log_2u_n=3-n;\\ \\text{sum}=-150',
              chk=sum(math.log2(4 * 0.5 ** (n - 1)) for n in range(1, 21))),
            P('d', 'Find the least value of $n$ for which $S_\\infty-S_n<0.001$.', 'num', '13', 'n=13', chk=next(n for n in range(1, 60) if 8 - 4 * (1 - 0.5 ** n) / 0.5 < 0.001))],
        False, 'For (a), use $\\dfrac{u_2}{u_1}=\\dfrac{u_3}{u_2}$. For (d), $S_\\infty-S_n=8\\left(\\tfrac12\\right)^n$.'), 'logarithms and algebra'),
    '3': C('The binomial theorem and proof', Q(None, [
            P('a', 'In the expansion of $(1+ax)^n$, the coefficient of $x$ is 12 and the coefficient of $x^2$ is 60. Find $a$ and $n$.', 'fill', None, 'a=2,\\ n=6',
              pieces=[{'tex': 'a='}, {'s': 0}, {'tex': ',\\quad n='}, {'s': 1}], slots=[{'a': '2'}, {'a': '6'}],
              chk=[12 / 6, next(n for n in range(2, 30) if abs(n * (n - 1) / 2 * (12 / n) ** 2 - 60) < 1e-9)]),
            P('b', 'Find the term independent of $x$ in the expansion of $\\left(2x-\\dfrac{1}{x^2}\\right)^6$.', 'num', '240', '\\binom62(2)^4(-1)^2=240', chk=math.comb(6, 2) * 2 ** 4),
            P('c', 'Find the coefficient of $x^3$ in the expansion of $(1+2x)^5(1-x)^2$.', 'num', '10', '10', chk=sum(math.comb(5, k) * 2 ** k * c for k, c in [(3, 1), (2, -2), (1, 1)])),
            P('d', 'Prove that the sum of the squares of any three consecutive integers is never a multiple of 3.', 'self', None,
              '$(n-1)^2+n^2+(n+1)^2=3n^2+2$. This is 2 more than a multiple of 3, so it is never a multiple of 3.')],
        False, 'For (a), divide the two equations to remove $a$. For (c), the $x^3$ term comes from three pairs of terms.'), 'algebra and proof'),
    '4': C('Straight lines and functions', Q(
        'Let $f(x)=\\dfrac{2x+3}{x-1}$, for $x\\neq1$, and $g(x)=x^2+k$, for $x\\in\\mathbb R$.', [
            P('a', 'Find $f^{-1}(x)$.', 'expr', '(x+3)/(x-2)', 'f^{-1}(x)=\\dfrac{x+3}{x-2}', dom=[2.5, 6], fx=lambda x: root(lambda t: (2 * t + 3) / (t - 1) - x, 1.0001, 1e6)),
            P('b', 'Given that $(f\\circ g)(1)=3$, find $k$.', 'num', '5', 'k=5', chk=root(lambda k: (2 * (1 + k) + 3) / (1 + k - 1) - 3, 1, 20)),
            P('c', 'For this value of $k$, solve $(g\\circ f)(x)=14$.', 'list', ['0', '6'], 'x=0,\\ x=6', chk=roots_in(lambda x: ((2 * x + 3) / (x - 1)) ** 2 + 5 - 14, -5, 0.99) + roots_in(lambda x: ((2 * x + 3) / (x - 1)) ** 2 + 5 - 14, 1.01, 20)),
            P('d', 'The line $L$ is perpendicular to $y=2x+1$ and passes through the point where the asymptotes of the graph of $f$ meet. Find the equation of $L$.', 'eqn', 'y=-x/2+5/2', 'y=-\\tfrac12x+\\tfrac52', through=[1, 2])],
        False, 'For (c), $(g\\circ f)(x)=14$ means $\\big(f(x)\\big)^2=9$: solve $f(x)=3$ and $f(x)=-3$.'), 'rational functions and quadratics'),
    '5': C('Graphs, key features and transformations', Q(
        'Let $f(x)=x^2-4x+1$. The graph of $y=f(x)$ is transformed to the graph of $y=g(x)$, where $g(x)=2f(x-1)+3$.', [
            P('a', 'Write down the coordinates of the vertex of the graph of $f$.', 'point', '(2,-3)', '(2,\\,-3)', pchk=[2, -3]),
            P('b', 'Find the coordinates of the vertex of the graph of $g$.', 'point', '(3,-3)', '(3,\\,-3)', pchk=[2 + 1, 2 * -3 + 3]),
            P('c', 'Write $g(x)$ in the form $ax^2+bx+c$.', 'expr', '2x^2-12x+15', '2x^2-12x+15', fx=lambda x: 2 * ((x - 1) ** 2 - 4 * (x - 1) + 1) + 3),
            P('d', 'The graph of $f$ is reflected in the $y$-axis, then translated 2 units up. Find the $x$-intercepts of the new graph.', 'list', ['-1', '-3'], 'x=-1,\\ x=-3', chk=roots_in(lambda x: x * x + 4 * x + 1 + 2, -5, 1))],
        False, 'For (b), apply the transformations to the vertex in order: right 1, then stretch by 2, then up 3.'), 'quadratics'),
    '6': C('Quadratic functions', Q(None, [
            P('a', 'Find the set of values of $k$ for which the line $y=2x+k$ meets the curve $y=x^2-4x+10$ at two distinct points.', 'ineq', 'k>1', 'k>1'),
            P('b', 'For $k=1$, the line is a tangent. Find the point of contact.', 'point', '(3,7)', '(3,\\,7)', pchk=[3, 7]),
            P('c', 'Solve $x^2-4x+10>2x+5$.', 'ineqs', ['x<1', 'x>5'], 'x<1\\ \\text{or}\\ x>5'),
            P('d', 'A quadratic function has vertex $(2,\\,-8)$ and its graph passes through $(0,\\,4)$. Find the exact $x$-intercepts of its graph.', 'list', ['2+2sqrt(6)/3', '2-2sqrt(6)/3'], 'x=2\\pm\\dfrac{2\\sqrt6}{3}', exact=True,
              chk=roots_in(lambda x: 3 * (x - 2) ** 2 - 8, -2, 6))],
        False, 'For (a), set the two equal and use the discriminant. For (d), start from $y=a(x-2)^2-8$.'), 'straight lines and inequalities'),
    '7': C('Rational, exponential and logarithmic functions', Q(
        'Let $f(x)=3-2e^{-x}$, for $x\\in\\mathbb R$.', [
            P('a', 'Write down the equation of the horizontal asymptote of the graph of $f$.', 'line', 'y=3', 'y=3'),
            P('b', 'Find $f^{-1}(x)$.', 'expr', 'ln(2/(3-x))', 'f^{-1}(x)=\\ln\\left(\\dfrac{2}{3-x}\\right)', dom=[1.5, 2.8], fx=lambda x: root(lambda t: _f7(t) - x, -5, 10)),
            P('c', 'Find the range of $f$ for $x\\geqslant0$.', 'ineq', '1<=f(x)<3', '1\\leqslant f(x)<3'),
            P('d', 'Solve $f(x)=x$.', 'list', [num(r) for r in _f7r], ',\\ '.join(f'{r:.3g}' for r in _f7r), chk=_f7r),
            P('e', 'The graphs of $y=f(x)$ and $y=f^{-1}(x)$ meet at two points. Write down the $y$-coordinate of the point with the larger $x$-coordinate.', 'num', num(_f7r[1]), f'{_f7r[1]:.3g}', chk=_f7(_f7r[1]))],
        True, 'For (e), a function and its inverse meet on the line $y=x$.'), 'inverse functions and technology'),
    '8': C('3D geometry and right-angled trigonometry', Q(
        'A cuboid $ABCDEFGH$ has $AB=6$ cm, $BC=4$ cm and $AE=3$ cm. Its space diagonals $AG$ and $EC$ meet at $M$.', [
            P('a', 'Find the length of $AG$.', 'num', num(math.sqrt(61)), f'\\sqrt{{61}}\\approx{math.sqrt(61):.3g}\\text{{ cm}}', chk=math.sqrt(36 + 16 + 9)),
            P('b', 'Find the angle between $AG$ and the base $ABCD$.', 'num', num(math.atan(3 / math.sqrt(52)) / D), f'{math.atan(3 / math.sqrt(52)) / D:.3g}^\\circ', chk=math.asin(3 / math.sqrt(61)) / D),
            P('c', 'Find the acute angle $AME$.', 'num', num(math.acos((61 / 2 - 9) / (61 / 2)) / D), f'{math.acos((61 / 2 - 9) / (61 / 2)) / D:.3g}^\\circ',
              chk=2 * math.atan(1.5 / (math.sqrt(52) / 2)) / D),
            P('d', 'A solid cone with base radius 3 cm has the same volume as a sphere of radius 3 cm. Find the curved surface area of the cone.', 'num', num(math.pi * 3 * math.sqrt(153)), f'{math.pi * 3 * math.sqrt(153):.4g}\\text{{ cm}}^2',
              chk=math.pi * 3 * math.hypot(3, 4 / 3 * math.pi * 27 / (math.pi * 9 / 3)))],
        True, 'For (c), use the cosine rule in triangle $AME$: $AM=EM=\\tfrac12AG$. For (d), find the height of the cone first.'), 'the cosine rule'),
    '9': C('Sine and cosine rules, radians, arcs and sectors', Q(
        'In triangle $ABC$, $AB=8$ cm, $AC=x$ cm, $BC=(x+2)$ cm and angle $BAC=60^\\circ$.', [
            P('a', 'Find $x$.', 'num', '5', 'x=5', chk=root(lambda x: 64 + x * x - 8 * x - (x + 2) ** 2, 0, 20)),
            P('b', 'Find the exact area of triangle $ABC$.', 'num', '10sqrt(3)', '10\\sqrt3\\text{ cm}^2', exact=True, chk=0.5 * 8 * 5 * math.sin(60 * D)),
            P('c', 'A sector with angle 1.2 radians has the same area as triangle $ABC$. Find its radius.', 'num', num(_r9), f'{_r9:.3g}\\text{{ cm}}', chk=math.sqrt(2 * 10 * math.sqrt(3) / 1.2)),
            P('d', 'In a different triangle $PQR$, $PQ=10$ cm, $QR=7$ cm and angle $QPR=35^\\circ$. Find the two possible values of angle $PRQ$.', 'list', [num(_R9), num(180 - _R9)], f'{_R9:.3g}^\\circ,\\ {180 - _R9:.4g}^\\circ',
              chk=[_R9, 180 - _R9])],
        True, 'For (a), the cosine rule gives an equation in $x$; the $x^2$ terms cancel. For (d), the sine rule gives two angles with the same sine.'), 'algebra'),
    '10': C('Unit circle, exact values and identities', Q(None, [
            P('a', 'Given that $\\sin\\theta=\\tfrac23$ and $\\theta$ is obtuse, find the exact value of $\\tan\\theta$.', 'num', '-2/sqrt(5)', '-\\dfrac{2}{\\sqrt5}', exact=True, chk=math.tan(math.pi - math.asin(2 / 3))),
            P('b', 'Show that the equation $\\cos2x+\\sin x=0$ can be written as $2\\sin^2x-\\sin x-1=0$.', 'self', None, '$\\cos2x=1-2\\sin^2x$, so $1-2\\sin^2x+\\sin x=0$, which gives $2\\sin^2x-\\sin x-1=0$.'),
            P('c', 'Hence solve $\\cos2x+\\sin x=0$ for $0\\leqslant x\\leqslant2\\pi$.', 'list', ['pi/2', '7pi/6', '11pi/6'], 'x=\\tfrac{\\pi}{2},\\ \\tfrac{7\\pi}{6},\\ \\tfrac{11\\pi}{6}', exact=True,
              chk=roots_in(lambda x: math.cos(2 * x) + math.sin(x), 0, 1.5) + [math.pi / 2] + roots_in(lambda x: math.cos(2 * x) + math.sin(x), 1.6, 2 * math.pi)),
            P('d', 'Use a double angle identity to find the exact value of $\\sin^2\\dfrac{\\pi}{12}$.', 'num', '(2-sqrt(3))/4', '\\dfrac{2-\\sqrt3}{4}', exact=True, chk=math.sin(math.pi / 12) ** 2)],
        False, 'For (c), factorise the quadratic in $\\sin x$. For (d), $\\cos\\dfrac{\\pi}{6}=1-2\\sin^2\\dfrac{\\pi}{12}$.'), 'quadratic equations'),
    '11': C('Trigonometric functions and equations', Q(
        'The function $f(x)=a\\sin\\big(b(x-c)\\big)+d$, where $a,b>0$, has a maximum value of 7 when $x=1$, and its next minimum value is $-1$, when $x=4$.', [
            P('a', 'Find $a$, $b$ and $d$.', 'fill', None, 'a=4,\\ b=\\tfrac{\\pi}{3},\\ d=3',
              pieces=[{'tex': 'a='}, {'s': 0}, {'tex': ',\\quad b='}, {'s': 1}, {'tex': ',\\quad d='}, {'s': 2}], slots=[{'a': '4'}, {'a': 'pi/3'}, {'a': '3'}],
              chk=[(7 + 1) / 2, 2 * math.pi / (2 * (4 - 1)), (7 - 1) / 2]),
            P('b', 'Find the smallest positive value of $c$.', 'num', '11/2', 'c=\\tfrac{11}{2}', chk=next(c for c in [i / 2 for i in range(1, 20)] if abs(4 * math.sin(math.pi / 3 * (1 - c)) + 3 - 7) < 1e-9)),
            P('c', 'Solve $f(x)=5$ for $0\\leqslant x\\leqslant6$.', 'list', ['0', '2', '6'], 'x=0,\\ 2,\\ 6',
              chk=[0, 2, 6] if all(abs(4 * math.sin(math.pi / 3 * (x - 5.5)) + 3 - 5) < 1e-9 for x in (0, 2, 6)) else None),
            P('d', 'Find the total length of the interval $0\\leqslant x\\leqslant6$ for which $f(x)>5$.', 'num', '2', '2', chk=sum(0.0001 for i in range(60000) if 4 * math.sin(math.pi / 3 * (i * 0.0001 + 0.00005 - 5.5)) + 3 > 5), rel=1e-3)],
        True, 'The period is twice the distance from a maximum to the next minimum. For (b), $\\sin$ is 1 when its angle is $\\tfrac{\\pi}{2}$, $-\\tfrac{3\\pi}{2}$, …'), 'graphs and transformations'),
    '12': C('Sampling and presenting data', Q(
        'Eleven values, in order, are 3, 5, 6, 8, 9, 11, 12, 14, 15, 18 and $x$, where $x>18$.', [
            P('a', 'Find the median.', 'num', '11', '11', chk=11),
            P('b', 'Find the interquartile range.', 'num', '9', 'Q_3-Q_1=15-6=9', chk=15 - 6),
            P('c', 'Find the least integer value of $x$ for which $x$ is an outlier.', 'num', '29', 'x>15+1.5\\times9=28.5,\\ \\text{so }29', chk=math.floor(15 + 1.5 * 9) + 1),
            P('d', 'Given that $x=40$, find the mean of the eleven values.', 'num', num(141 / 11), f'{141 / 11:.3g}', chk=(3 + 5 + 6 + 8 + 9 + 11 + 12 + 14 + 15 + 18 + 40) / 11),
            P('e', 'One more value, 7, is added to the data with $x=40$. Find the new interquartile range.', 'num', '8.5', 'Q_3-Q_1=14.5-6=8.5', chk=14.5 - 6)],
        True, 'For (b), the lower half is the five values below the median. For (e), there are now 12 values: each half has 6.'), 'averages'),
    '13': C('Averages, spread, correlation and regression', Q(
        'Ten values have mean 12 and standard deviation 3.', [
            P('a', 'Two more values, 10 and 20, are added. Find the new mean.', 'num', '12.5', '12.5', chk=(120 + 30) / 12),
            P('b', 'Find the new standard deviation.', 'num', num(_sd13), f'{_sd13:.3g}', chk=_sd13),
            P('c', 'Instead, each of the original ten values is doubled and then 5 is subtracted. Find the new mean and standard deviation.', 'fill', None, '\\bar x=19,\\ \\sigma=6',
              pieces=[{'tex': '\\text{mean}='}, {'s': 0}, {'tex': ',\\quad\\text{s.d.}='}, {'s': 1}], slots=[{'a': '19'}, {'a': '6'}], chk=[2 * 12 - 5, 2 * 3]),
            P('d', 'For some bivariate data, $\\bar x=5$, $\\bar y=20$ and the regression line of $y$ on $x$ is $y=3x+b$. Find $b$.', 'num', '5', 'b=5', chk=20 - 3 * 5)],
        True, 'For (b), use $\\sigma^2=\\dfrac{\\sum x^2}{n}-\\bar x^2$ to find $\\sum x^2$ for the first ten values. For (d), the regression line passes through $(\\bar x,\\bar y)$.'),
        'algebra'),
    '14': C('Probability', Q(
        'A bag contains 4 red balls and $n$ blue balls. Two balls are taken at random, without replacement. The probability that they are different colours is $\\tfrac{8}{15}$.', [
            P('a', 'Find the two possible values of $n$.', 'list', ['2', '6'], 'n=2,\\ n=6', chk=[n for n in range(1, 50) if abs(2 * 4 * n / ((n + 4) * (n + 3)) - 8 / 15) < 1e-12]),
            P('b', 'For $n=6$, given that the two balls are the same colour, find the probability that they are both blue.', 'num', '5/7', '\\dfrac{30}{42}=\\dfrac57', chk=(6 * 5) / (6 * 5 + 4 * 3)),
            P('c', 'For $n=6$, balls are now taken one at a time, without replacement, until a red ball is taken. Find the probability that this happens on the third draw.', 'num', '1/6', '\\tfrac{6}{10}\\times\\tfrac59\\times\\tfrac48=\\tfrac16', chk=6 / 10 * 5 / 9 * 4 / 8),
            P('d', 'For $n=6$, find the probability that more than three draws are needed.', 'num', '1/6', '\\tfrac{6}{10}\\times\\tfrac59\\times\\tfrac48\\times1=\\dots=\\tfrac16',
              chk=sum(1 for p in itertools.permutations(['R'] * 4 + ['B'] * 6) if 'R' not in p[:3]) / sum(1 for p in itertools.permutations(['R'] * 4 + ['B'] * 6)))],
        False, 'For (a), form an equation in $n$ and solve the quadratic. For (d), more than three draws means the first three are all blue.'), 'quadratic equations'),
    '15': C('Discrete random variables and the binomial distribution', Q(
        'The random variable $X\\sim B(n,\\,p)$ has $E(X)=4$ and $\\operatorname{Var}(X)=2.4$.', [
            P('a', 'Find $n$ and $p$.', 'fill', None, 'n=10,\\ p=0.4', pieces=[{'tex': 'n='}, {'s': 0}, {'tex': ',\\quad p='}, {'s': 1}], slots=[{'a': '10'}, {'a': '0.4'}],
              chk=[4 / (1 - 2.4 / 4), 1 - 2.4 / 4]),
            P('b', 'Find $P(X\\geqslant5)$.', 'num', num(_p15), f'{_p15:.3g}', chk=sum(binpdf(10, 0.4, k) for k in range(5, 11))),
            P('c', 'Two independent values of $X$ are taken. Find the probability that exactly one of them is at least 5.', 'num', num(2 * _p15 * (1 - _p15)), f'{2 * _p15 * (1 - _p15):.3g}', chk=2 * _p15 * (1 - _p15)),
            P('d', 'The random variable $Y$ has $P(Y=y)=ky$ for $y=1,2,3,4$. Find $E(Y)$.', 'num', '3', 'k=\\tfrac1{10},\\ E(Y)=3', chk=sum(y * y / 10 for y in range(1, 5))),
            P('e', 'In a game, a player pays \\$3 and receives \\$$Y$. Is the game fair?', 'choice', 1, '\\text{Yes: } E(\\text{gain})=E(Y)-3=0',
              opts=['No, because the player wins only some of the time', 'Yes, because the expected gain is $E(Y)-3=0$', 'No, because $P(Y=4)>P(Y=1)$'])],
        True, 'For (a), $\\operatorname{Var}(X)=np(1-p)$ and $E(X)=np$: divide them.'), 'probability and algebra'),
    '16': C('The normal distribution', Q(
        'The mass of a bag of flour, $X$ g, is normally distributed. 10% of bags weigh less than 48 g and 20% weigh more than 60 g.', [
            P('a', 'Find the mean and standard deviation of $X$.', 'fill', None, f'\\mu={_m16:.3g},\\ \\sigma={_s16:.3g}',
              pieces=[{'tex': '\\mu='}, {'s': 0}, {'tex': ',\\quad\\sigma='}, {'s': 1}], slots=[{'a': num(_m16), 'approx': True}, {'a': num(_s16), 'approx': True}],
              chk=[_m16, _s16]),
            P('b', 'Find $P(50<X<58)$.', 'num', num(normcdf(58, _m16, _s16) - normcdf(50, _m16, _s16)), f'{normcdf(58, _m16, _s16) - normcdf(50, _m16, _s16):.3g}', chk=normcdf(58, _m16, _s16) - normcdf(50, _m16, _s16)),
            P('c', 'Given that a bag weighs more than 50 g, find the probability that it weighs more than 58 g.', 'num', num((1 - normcdf(58, _m16, _s16)) / (1 - normcdf(50, _m16, _s16))),
              f'{(1 - normcdf(58, _m16, _s16)) / (1 - normcdf(50, _m16, _s16)):.3g}', chk=(1 - normcdf(58, _m16, _s16)) / (1 - normcdf(50, _m16, _s16))),
            P('d', 'Eight bags are chosen at random. Find the probability that at least seven of them weigh more than 48 g.', 'num', num(1 - bincdf(8, 0.9, 6)), f'{1 - bincdf(8, 0.9, 6):.3g}', chk=binpdf(8, 0.9, 7) + binpdf(8, 0.9, 8))],
        True, 'For (a), $\\mu+z\\sigma$ gives two simultaneous equations, using inverse normal for each $z$.'), 'conditional probability and the binomial distribution'),
    '17': C('Introduction to differentiation', Q(None, [
            P('a', 'Find the gradient of the curve $y=\\dfrac{x^2-4}{\\sqrt x}$ when $x=4$.', 'num', '13/4', '\\tfrac{13}{4}', chk=deriv(lambda x: (x * x - 4) / math.sqrt(x), 4)),
            P('b', 'Two tangents to the curve $y=x^2+3$ pass through the origin. Find their gradients.', 'list', ['2sqrt(3)', '-2sqrt(3)'], '\\pm2\\sqrt3', exact=True,
              chk=[2 * a for a in roots_in(lambda a: a * a - 3, -5, 5)]),
            P('c', 'Find the coordinates of the point on the curve $y=x^3-6x^2+9x+1$ where the tangent is parallel to the line $y=-3x+2$.', 'point', '(2,3)', '(2,\\,3)',
              pchk=[root(lambda x: 3 * x * x - 12 * x + 9 + 3 - 1e-12, 1.5, 2.0000001), 8 - 24 + 18 + 1]),
            P('d', 'The tangent at that point meets the $y$-axis at $Q$. Find the coordinates of $Q$.', 'point', '(0,9)', '(0,\\,9)', pchk=[0, 3 + 3 * 2])],
        False, 'For (a), write $y=x^{3/2}-4x^{-1/2}$. For (b), the tangent at $x=a$ is $y=2ax-a^2+3$: it passes through $(0,0)$.'), 'straight lines and quadratics'),
    '18': C('Chain, product and quotient rules', Q(None, [
            P('a', 'Differentiate $xe^{-2x}$.', 'expr', 'e^(-2x)(1-2x)', 'e^{-2x}(1-2x)', dchk=lambda x: x * math.exp(-2 * x)),
            P('b', 'Differentiate $\\sin^2(3x)$.', 'expr', '6sin(3x)cos(3x)', '6\\sin3x\\cos3x=3\\sin6x', dchk=lambda x: math.sin(3 * x) ** 2),
            P('c', 'Let $f(x)=\\dfrac{x}{x^2+4}$. Find $f\'(x)$.', 'expr', '(4-x^2)/(x^2+4)^2', '\\dfrac{4-x^2}{(x^2+4)^2}', dchk=lambda x: x / (x * x + 4)),
            P('d', 'Let $g(x)=f\\left(e^x\\right)$. Find $g\'(0)$.', 'num', '3/25', '\\tfrac{3}{25}', chk=deriv(lambda x: math.exp(x) / (math.exp(2 * x) + 4), 0)),
            P('e', 'Find the exact $x$-coordinate of the stationary point of the graph of $g$.', 'num', 'ln(2)', 'x=\\ln2', exact=True, chk=root(lambda x: deriv(lambda t: math.exp(t) / (math.exp(2 * t) + 4), x), 0, 2))],
        False, 'For (d), use the chain rule: $g\'(x)=f\'\\left(e^x\\right)e^x$. For (e), $f\'=0$ when $e^x=2$.'), 'exponentials and trigonometry'),
    '19': C('Stationary points, inflexion and optimisation', Q(
        'Let $f(x)=x^4-6x^2+5$.', [
            P('a', 'Find the exact coordinates of the two local minimum points of the graph of $f$.', 'points', ['(sqrt(3),-4)', '(-sqrt(3),-4)'], '\\left(\\pm\\sqrt3,\\,-4\\right)', exact=True),
            P('b', 'Find the set of values of $x$ for which the graph of $f$ is concave down.', 'ineq', '-1<x<1', '-1<x<1'),
            P('c', 'A rectangle has two vertices on the curve $y=12-x^2$ and two on the curve $y=x^2-6$, with its sides parallel to the axes and symmetrical about the $y$-axis. Find the exact maximum area of the rectangle.', 'num', '24sqrt(3)', '24\\sqrt3', exact=True,
              chk=max(2 * (i / 10000) * (18 - 2 * (i / 10000) ** 2) for i in range(30001)), rel=1e-7)],
        False, 'For (c), a rectangle of width $2x$ has height $(12-x^2)-(x^2-6)$.'), 'concavity and algebra'),
    '20': C('Integration and areas', Q(None, [
            P('a', 'Find $\\displaystyle\\int(3x-2)^4\\,\\mathrm dx$.', 'expr', '(3x-2)^5/15', '\\dfrac{(3x-2)^5}{15}+C', plusC=True, ichk=lambda x: (3 * x - 2) ** 4),
            P('b', 'Find the area of the region enclosed by the curves $y=x^2$ and $y=4x-x^2$.', 'num', '8/3', '\\tfrac83', chk=integrate(lambda x: 4 * x - 2 * x * x, 0, 2)),
            P('c', 'Find the exact value of $\\displaystyle\\int_0^{\\pi/2}\\sin x\\cos^2x\\,\\mathrm dx$.', 'num', '1/3', '\\tfrac13', chk=integrate(lambda x: math.sin(x) * math.cos(x) ** 2, 0, math.pi / 2)),
            P('d', 'Given that $\\displaystyle\\int_1^k(2x-1)\\,\\mathrm dx=12$ and $k>1$, find $k$.', 'num', '4', 'k=4', chk=root(lambda k: integrate(lambda x: 2 * x - 1, 1, k) - 12, 1, 10))],
        False, 'For (c), integrate by inspection: what do you differentiate to get $\\sin x\\cos^2x$? For (d), you get a quadratic in $k$.'), 'quadratics and trigonometry'),
    '21': C('Kinematics', Q(
        'A particle moves in a straight line from a fixed point $O$. Its velocity after $t$ seconds is $v(t)=e^{0.5t}-3\\text{ m s}^{-1}$, for $0\\leqslant t\\leqslant4$.', [
            P('a', 'Find the exact time at which the particle is at rest.', 'num', '2ln(3)', 't=2\\ln3', exact=True, chk=root(_v21, 0, 4)),
            P('b', 'Find the acceleration at that time.', 'num', '1.5', '1.5\\text{ m s}^{-2}', chk=deriv(_v21, 2 * math.log(3))),
            P('c', 'Find the displacement of the particle from $O$ when $t=4$.', 'num', num(2 * math.e ** 2 - 14), f'{2 * math.e ** 2 - 14:.3g}\\text{{ m}}', chk=integrate(_v21, 0, 4)),
            P('d', 'Find the total distance travelled.', 'num', num(integrate(lambda t: abs(_v21(t)), 0, 4, 80000)), f'{integrate(lambda t: abs(_v21(t)), 0, 4, 80000):.3g}\\text{{ m}}',
              chk=-integrate(_v21, 0, 2 * math.log(3)) + integrate(_v21, 2 * math.log(3), 4)),
            P('e', 'Find the time at which the particle passes back through $O$.', 'num', num(_back21), f't={_back21:.3g}', chk=root(lambda t: integrate(_v21, 0, t, 4000), 3, 4))],
        True, 'For (e), find the displacement $s(t)$ as an integral and solve $s(t)=0$ for $t>0$.'), 'integration and logarithms'),
}
