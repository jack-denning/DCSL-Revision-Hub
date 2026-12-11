"""0580 Extended challenge questions: one per topic, harder than the Exam style questions and drawing on other topics."""
import itertools
import math
import pathlib
import sys

from common import P, Q, C, roots_in
from assess_maths import root, deriv, num

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / '0580' / 'tools'))
from figs_assess import pol, mid, vec_tri, grid_with  # noqa: E402
from svgfig import Fig  # noqa: E402

D = math.pi / 180


def _fig_circle():
    O = (0, 0); r = 2
    A, Cc = pol(O, r, 180), pol(O, r, 0)
    B, Dd = pol(O, r, 64), pol(O, r, -82)
    T = (r, 2 * r * math.tan(32 * D))
    f = Fig(-r - 0.4, r + 0.9, -r - 0.4, T[1] + 0.4, scale=40)
    f.circle(O, r); f.dot(O, 2.4)
    f.line(A, Cc); f.line(A, T); f.line(A, Dd); f.line(B, Cc); f.line(Cc, Dd)
    f.line((r, -1.2), (r, T[1] + 0.2))
    for p, n, d in [(A, 'A', 180), (B, 'B', 110), (Cc, 'C', 320), (Dd, 'D', 270), (O, 'O', 270), (T, 'T', 0)]:
        f.label(p, n, d, 14)
    return f.svg()


def _fig_vec():
    O, A, B = (0, 0), (5.4, 0.4), (1.8, 3.4)
    Pp, M = mid(O, A, 2 / 3), mid(A, B)
    return vec_tri(O, A, B, ('O', 'A', 'B'), 'a', 'b', marks=[(Pp, 'P', 270), (M, 'M', 45)], extra_lines=[(O, M), (B, Pp)], at=0.3).svg()


def _fig_grid():
    return grid_with([([(1, 1), (3, 1), (1, 2)], 'T', (1.6, 1.3))], -7, 7, -5, 5).svg()


_lb = 245 / 32.45
_ci = next(n for n in range(1, 60) if 1.025 ** n > 1.5)
_r23 = 30 / (2 + 0.4 * math.pi)
_seg23 = 0.5 * _r23 ** 2 * (72 * D - math.sin(72 * D))
_q10 = roots_in(lambda x: 2 * x * x - 8 * x + 5, -5, 10)
_f17 = roots_in(lambda x: 2 * x * x - 12 * x + 11, -5, 10)
_h17 = roots_in(lambda x: 3 / (x + 1) - (x + 3) / 2, -10, -1.001) + roots_in(lambda x: 3 / (x + 1) - (x + 3) / 2, -0.999, 10)
_x16 = 1.5 ** (1 / 3)

CHALLENGES = {
    '1': C('Types of number and sets', Q(None, [
            P('a', 'Find the smallest positive integer $n$ for which $84n$ is a square number.', 'num', '21', '84=2^2\\times3\\times7,\\ n=21', chk=next(n for n in range(1, 100) if math.isqrt(84 * n) ** 2 == 84 * n)),
            P('b', 'Two numbers have a highest common factor of 12 and a lowest common multiple of 360. One of the numbers is 72. Find the other.', 'num', '60', '\\dfrac{12\\times360}{72}=60',
              chk=next(m for m in range(1, 400) if math.gcd(72, m) == 12 and 72 * m // 12 == 360)),
            P('c', '$648=2^a\\times3^b$. Find $a$ and $b$.', 'fill', None, 'a=3,\\ b=4', pieces=[{'tex': 'a='}, {'s': 0}, {'tex': ',\\quad b='}, {'s': 1}], slots=[{'a': '3'}, {'a': '4'}],
              chk=[next(a for a in range(10) if 648 % 2 ** a == 0 and 648 % 2 ** (a + 1)), next(b for b in range(10) if 648 % 3 ** b == 0 and 648 % 3 ** (b + 1))]),
            P('d', 'In a group of 40 students, 22 study art, 18 study music and 7 study neither. A student who studies music is chosen at random. Find the probability that this student also studies art.', 'num', '7/18', 'n(A\\cap B)=7;\\ \\tfrac{7}{18}',
              chk=(22 + 18 - (40 - 7)) / 18)],
        False, 'For (a), write 84 as a product of primes: which primes have an odd power? For (d), draw a Venn diagram.'), 'prime factors and probability'),
    '2': C('Powers, indices and standard form', Q(None, [
            P('a', 'Solve $8^{x+1}=4^{2x}$.', 'num', '3', 'x=3', chk=root(lambda x: 3 * (x + 1) - 4 * x, 0, 10)),
            P('b', 'Simplify $\\left(27x^6y^{-3}\\right)^{-\\frac23}$.', 'expr', 'y^2/(9x^4)', '\\dfrac{y^2}{9x^4}', vars=['x', 'y'], dom=[0.5, 2], vx={'x': 1.1, 'y': 0.9}, chk=(27 * 1.1 ** 6 * 0.9 ** -3) ** (-2 / 3)),
            P('c', 'Solve $5^x\\times25^{x-1}=125$.', 'num', '5/3', 'x=\\tfrac53', chk=root(lambda x: x + 2 * (x - 1) - 3, 0, 5)),
            P('d', 'Light travels at $3\\times10^5$ km per second. The Sun is $1.5\\times10^8$ km from the Earth. Find the time, in seconds, that light takes to travel from the Sun to the Earth. Give your answer in standard form.', 'num', '5*10^2', '5\\times10^2\\text{ s}',
              form={'re': r'^-?[1-9](\.\d+)?\*10\^', 'msg': 'Right value. Now write it in standard form.'}, chk=1.5e8 / 3e5)],
        False, 'For (a) and (c), write both sides as powers of the same prime, then compare the powers.'), 'linear equations'),
    '3': C('Fractions, decimals and ordering', Q(None, [
            P('a', 'Write $0.\\dot1\\dot2+0.\\dot2$ as a fraction in its simplest form.', 'num', '34/99', '\\tfrac{12}{99}+\\tfrac{22}{99}=\\tfrac{34}{99}', exact=True, simplest=True, chk=12 / 99 + 2 / 9),
            P('b', 'Work out $\\left(2\\tfrac13-1\\tfrac45\\right)\\div2\\tfrac23$. Give your answer as a fraction in its simplest form.', 'num', '1/5', '\\tfrac15', exact=True, simplest=True, chk=(7 / 3 - 9 / 5) / (8 / 3)),
            P('c', 'Find the fraction exactly halfway between $\\tfrac37$ and $\\tfrac59$. Give it in its simplest form.', 'num', '31/63', '\\tfrac{31}{63}', exact=True, simplest=True, chk=(3 / 7 + 5 / 9) / 2),
            P('d', 'Write $1.2\\dot3$ as a fraction in its simplest form.', 'num', '37/30', '\\tfrac{37}{30}', exact=True, simplest=True, chk=1.2 + 3 / 90)],
        False, 'For (d), let $x=1.2333\\dots$, then compare $10x$ and $100x$.'), 'algebra'),
    '4': C('Estimation and limits of accuracy', Q(None, [
            P('a', 'A rectangle measures 12.4 cm by 8.6 cm, each correct to the nearest millimetre. Find the upper bound of its perimeter.', 'num', '42.2', '2(12.45+8.65)=42.2\\text{ cm}', exact=True, chk=2 * (12.45 + 8.65)),
            P('b', 'A runner covers 250 m, correct to the nearest 10 m, in 32.4 s, correct to the nearest 0.1 s. Find the lower bound of the average speed.', 'num', num(_lb), f'\\dfrac{{245}}{{32.45}}={_lb:.4g}\\text{{ m/s}}', chk=_lb),
            P('c', 'The area of a square is $50\\text{ cm}^2$, correct to the nearest $\\text{cm}^2$. Find the upper bound of its side length.', 'num', num(math.sqrt(50.5)), f'\\sqrt{{50.5}}={math.sqrt(50.5):.4g}\\text{{ cm}}', chk=math.sqrt(50.5)),
            P('d', 'By rounding each number to 1 significant figure, estimate $\\dfrac{6.12\\times39.8}{0.198}$.', 'num', '1200', '\\dfrac{6\\times40}{0.2}=1200', chk=6 * 40 / 0.2)],
        True, 'For the lowest speed, divide the lowest distance by the highest time. For (c), find the upper bound of the area first.'), 'mensuration and rates'),
    '5': C('Ratio, rates, time and money', Q(None, [
            P('a', 'A map has a scale of $1:25\\,000$. A lake has an area of $12\\text{ cm}^2$ on the map. Find its real area in $\\text{km}^2$.', 'num', '0.75', '0.75\\text{ km}^2', chk=12 * 25000 ** 2 / 1e10),
            P('b', 'Three identical pumps fill a tank in 8 hours. Find how many minutes five of these pumps take to fill the tank.', 'num', '288', '\\dfrac{3\\times8}{5}\\text{ h}=288\\text{ min}', chk=3 * 8 / 5 * 60),
            P('c', 'A car uses 6.5 litres of fuel per 100 km. Fuel costs \\$1.62 per litre. Find the cost of the fuel for a 340 km journey.', 'num', '35.80', '\\$35.80', within=0.006, chk=340 / 100 * 6.5 * 1.62, rel=2e-4),
            P('d', '$a:b=3:4$ and $b:c=6:5$. Given that $a+b+c=155$, find $c$.', 'num', '50', 'a:b:c=9:12:10,\\ c=50', chk=155 * 10 / 31)],
        True, 'For (a), the area scale factor is the square of the length scale factor. For (d), make the two values of $b$ the same.'), 'area scale factors'),
    '6': C('Percentages and exponential growth', Q(None, [
            P('a', 'Money is invested at 2.5% per year compound interest. Find the least number of whole years after which it is worth more than 1.5 times the amount invested.', 'num', str(_ci), f'{_ci}\\text{{ years}}', chk=math.ceil(math.log(1.5) / math.log(1.025))),
            P('b', 'A price increases by 20% and then decreases by 15%. Find the overall percentage change. Give an increase as a positive number.', 'num', '2', '1.2\\times0.85=1.02:\\ 2\\%\\text{ increase}', chk=(1.2 * 0.85 - 1) * 100),
            P('c', 'A machine loses 8% of its value each year. After 3 years it is worth \\$12\\,459.01. Find its value when new.', 'num', '16000', '\\$16\\,000', within=0.5, chk=12459.01 / 0.92 ** 3, rel=1e-6),
            P('d', 'A population grows exponentially from 4500 to 5200 in 3 years. Find the annual percentage rate of growth.', 'num', num(((5200 / 4500) ** (1 / 3) - 1) * 100), f'{((5200 / 4500) ** (1 / 3) - 1) * 100:.3g}\\%', chk=root(lambda r: 4500 * (1 + r / 100) ** 3 - 5200, 0, 20))],
        True, 'For (d), if the rate is $r\\%$, then $4500\\left(1+\\tfrac{r}{100}\\right)^3=5200$.'), 'indices'),
    '7': C('Surds', Q(None, [
            P('a', 'Rationalise the denominator and simplify $\\dfrac{3+\\sqrt2}{3-\\sqrt2}$.', 'num', '(11+6sqrt(2))/7', '\\dfrac{11+6\\sqrt2}{7}', exact=True,
              form={'re': r'^(?!.*/\s*\(?[^)]*sqrt).*$', 'msg': 'Right value. Now rationalise the denominator.'}, chk=(3 + math.sqrt(2)) / (3 - math.sqrt(2))),
            P('b', 'A right-angled triangle has shorter sides $(\\sqrt5+1)$ cm and $(\\sqrt5-1)$ cm. Find the exact length of the hypotenuse.', 'num', '2sqrt(3)', '\\sqrt{12}=2\\sqrt3\\text{ cm}', exact=True, chk=math.hypot(math.sqrt(5) + 1, math.sqrt(5) - 1)),
            P('c', 'Find the area of this triangle.', 'num', '2', '\\tfrac12(5-1)=2\\text{ cm}^2', chk=0.5 * (math.sqrt(5) + 1) * (math.sqrt(5) - 1)),
            P('d', 'Solve $x\\sqrt3+2=x+4$, giving your answer in the form $a+\\sqrt b$.', 'num', '1+sqrt(3)', 'x=\\dfrac{2}{\\sqrt3-1}=1+\\sqrt3', exact=True, chk=root(lambda x: x * math.sqrt(3) + 2 - x - 4, 0, 10))],
        False, 'For (b), use Pythagoras: the $\\sqrt5$ terms cancel when you add the squares.'), 'Pythagoras and equations'),
    '8': C('Algebraic manipulation', Q(None, [
            P('a', 'Simplify $\\dfrac{2x^2+5x-3}{4x^2-1}$.', 'expr', '(x+3)/(2x+1)', '\\dfrac{x+3}{2x+1}', dom=[1, 3], form={'re': r'^[^/^]*/[^/^]*$', 'msg': 'Right expression. Now factorise and cancel.'},
              fx=lambda x: (2 * x * x + 5 * x - 3) / (4 * x * x - 1)),
            P('b', 'Write $\\dfrac{3}{x-2}-\\dfrac{2}{x+1}-\\dfrac{9}{(x-2)(x+1)}$ as a single fraction in its simplest form.', 'expr', '1/(x+1)', '\\dfrac{1}{x+1}', dom=[2.5, 5], form={'re': r'^[^/^]*/[^/^]*$', 'msg': 'Right expression. Now simplify fully.'},
              fx=lambda x: 3 / (x - 2) - 2 / (x + 1) - 9 / ((x - 2) * (x + 1))),
            P('c', 'Expand and simplify $(x+2)^3-(x-2)^3$.', 'expr', '12x^2+16', '12x^2+16', form={'re': r'^(?:[^(]|\^\()*$', 'msg': 'Right expression. Now expand the brackets and simplify.'}, fx=lambda x: (x + 2) ** 3 - (x - 2) ** 3),
            P('d', 'Factorise $ax+by-bx-ay$.', 'expr', '(a-b)(x-y)', '(a-b)(x-y)', vars=['a', 'b', 'x', 'y'], dom=[0.5, 2], form={'re': r'^-?[0-9]*\([^()]+\)\([^()]+\)$', 'msg': 'Right expression, but not written as a product of two brackets.'},
              vx={'a': 1.3, 'b': 0.4, 'x': 1.7, 'y': 0.6}, chk=1.3 * 1.7 + 0.4 * 0.6 - 0.4 * 1.7 - 1.3 * 0.6)],
        False, 'For (b), put everything over $(x-2)(x+1)$: the numerator factorises.'), 'factorising'),
    '9': C('Linear equations and formulas', Q(None, [
            P('a', 'Make $t$ the subject of $s=\\sqrt{\\dfrac{t+k}{t-1}}$.', 'expr', '(s^2+k)/(s^2-1)', 't=\\dfrac{s^2+k}{s^2-1}', vars=['s', 'k'], noX=True, dom=[1.5, 3], vx={'s': 1.8, 'k': 2.2},
              chk=root(lambda t: math.sqrt((t + 2.2) / (t - 1)) - 1.8, 1.0001, 1000)),
            P('b', 'Solve $\\dfrac{x+1}{3}-\\dfrac{2x-1}{4}=\\dfrac16$.', 'num', '5/2', 'x=\\tfrac52', chk=root(lambda x: (x + 1) / 3 - (2 * x - 1) / 4 - 1 / 6, -10, 10)),
            P('c', 'Solve the simultaneous equations $\\dfrac x2+\\dfrac y3=4$ and $x-y=3$.', 'point', '(6,3)', 'x=6,\\ y=3', pchk=[6, 3]),
            P('d', 'Adult tickets cost \\$$a$ and child tickets cost \\$$(a-4)$. Three adult and five child tickets cost \\$84. Find $a$.', 'num', '13', 'a=13', chk=root(lambda a: 3 * a + 5 * (a - 4) - 84, 0, 50))],
        False, 'For (a), square both sides first, then collect the $t$ terms.'), 'algebraic fractions'),
    '10': C('Quadratic equations', Q(None, [
            P('a', 'Solve $\\dfrac{x+1}{x-2}=2x-3$. Give your answers correct to 2 decimal places.', 'list', [f'{r:.2f}' for r in _q10], ',\\ '.join(f'{r:.2f}' for r in _q10), exact=True, chk=[round(r, 2) for r in _q10]),
            P('b', 'By completing the square, find the minimum value of $2x^2-12x+7$.', 'num', '-11', '2(x-3)^2-11:\\ -11', chk=min(2 * x * x - 12 * x + 7 for x in [i / 1000 for i in range(6001)])),
            P('c', 'A rectangular garden is 20 m by 12 m. A path of width $x$ m goes all the way round it. The total area of the garden and path is $384\\text{ m}^2$. Find $x$.', 'num', '2', 'x=2', reject={'-18': 'reject x = −18: a width cannot be negative'},
              chk=root(lambda x: (20 + 2 * x) * (12 + 2 * x) - 384, 0, 10)),
            P('d', 'Solve the simultaneous equations $x^2+y^2=25$ and $x-2y=2$.', 'points', ['(4.8,1.4)', '(-4,-3)'], '(4.8,\\,1.4),\\ (-4,\\,-3)')],
        True, 'For (a), multiply both sides by $x-2$ first. For (d), substitute $x=2y+2$.'), 'algebraic fractions and simultaneous equations'),
    '11': C('Inequalities', Q(None, [
            P('a', 'List the integers $n$ that satisfy both $3n-2>7$ and $2n+1\\leqslant17$.', 'list', ['4', '5', '6', '7', '8'], '4,\\,5,\\,6,\\,7,\\,8', chk=[n for n in range(-20, 20) if 3 * n - 2 > 7 and 2 * n + 1 <= 17]),
            P('b', 'Solve $5-2x\\leqslant3x+20<2x+23$.', 'ineq', '-3<=x<3', '-3\\leqslant x<3'),
            P('c', 'The region $R$ is defined by $y\\geqslant1$, $x+y\\leqslant6$ and $y\\leqslant2x$. Find the greatest value of $2x+3y$ for points in $R$ with integer coordinates.', 'num', '16', '(2,\\,4):\\ 16',
              chk=max(2 * x + 3 * y for x in range(-5, 10) for y in range(-5, 10) if y >= 1 and x + y <= 6 and y <= 2 * x))],
        False, 'For (c), sketch the region and list the points with integer coordinates.'), 'straight-line graphs'),
    '12': C('Sequences', Q(None, [
            P('a', 'Find the $n$th term of the sequence $3,\\ 10,\\ 21,\\ 36,\\ 55,\\ \\dots$', 'expr', '2n^2+n', '2n^2+n', vars=['n'], noX=True, vx={'n': 2.3}, chk=2 * 2.3 ** 2 + 2.3),
            P('b', 'Which term of this sequence is 1081?', 'num', '23', 'n=23', chk=next(n for n in range(1, 100) if 2 * n * n + n == 1081)),
            P('c', 'Find the first term of the sequence $2,\\ 6,\\ 18,\\ 54,\\ \\dots$ that is greater than 10\\,000.', 'num', '13122', '2\\times3^8=13\\,122', chk=next(2 * 3 ** (n - 1) for n in range(1, 30) if 2 * 3 ** (n - 1) > 10000)),
            P('d', 'Find the $n$th term of the sequence $2,\\ 9,\\ 28,\\ 65,\\ \\dots$', 'expr', 'n^3+1', 'n^3+1', vars=['n'], noX=True, vx={'n': 2.3}, chk=2.3 ** 3 + 1)],
        False, 'For (a), the second differences are 4, so the $n$th term starts $2n^2$. For (b), solve a quadratic equation.'), 'quadratic equations'),
    '13': C('Proportion', Q(None, [
            P('a', '$y$ is proportional to $x^2$. Find the percentage increase in $y$ when $x$ increases by 20%.', 'num', '44', '1.2^2=1.44:\\ 44\\%', chk=(1.2 ** 2 - 1) * 100),
            P('b', '$y$ is inversely proportional to $(x+1)^2$. When $x=2$, $y=3$. Find $x$ when $y=\\tfrac13$, where $x>0$.', 'num', '8', 'x=8', chk=root(lambda x: 27 / (x + 1) ** 2 - 1 / 3, 0, 50)),
            P('c', 'The intensity of light is inversely proportional to the square of the distance from the source. Find the factor by which the intensity is multiplied when the distance is halved.', 'num', '4', '4', chk=1 / 0.5 ** 2)],
        False, 'For (a), compare $(1.2x)^2$ with $x^2$.'), 'percentages and equations'),
    '14': C('Graphs in practical situations', Q(
        'A train starts from rest and accelerates uniformly to $V$ m/s in 20 seconds. It travels at $V$ m/s for 40 seconds, then decelerates uniformly to rest in 15 seconds. It travels 1725 m altogether.', [
            P('a', 'Find $V$.', 'num', '30', 'V=30', chk=root(lambda v: 0.5 * 20 * v + 40 * v + 0.5 * 15 * v - 1725, 0, 100)),
            P('b', 'Find the deceleration.', 'num', '2', '2\\text{ m/s}^2', chk=30 / 15),
            P('c', 'Find the average speed for the whole journey.', 'num', '23', '23\\text{ m/s}', chk=1725 / 75),
            P('d', 'Find the time at which the train has travelled 600 m.', 'num', '30', 't=30\\text{ s}', chk=20 + (600 - 0.5 * 20 * 30) / 30)],
        True, 'Sketch the speed–time graph. The distance is the area under it: write it in terms of $V$.'), 'linear equations'),
    '15': C('Graphs of functions', Q(
        'This question is about the graph of $y=\\dfrac{3}{x-2}+1$.', [
            P('a', 'Write down the equation of the vertical asymptote.', 'line', 'x=2', 'x=2'),
            P('b', 'Write down the equation of the horizontal asymptote.', 'line', 'y=1', 'y=1'),
            P('c', 'Find the coordinates of the points where the graph crosses the axes.', 'points', ['(-1,0)', '(0,-0.5)'], '(-1,\\,0),\\ (0,\\,-\\tfrac12)'),
            P('d', 'The graph of $y=x^3-3x$ is drawn. Find the equation of the straight line that you should draw on it to solve $x^3-5x+2=0$.', 'eqn', 'y=2x-2', 'y=2x-2')],
        True, 'For (d), rearrange $x^3-5x+2=0$ so that $x^3-3x$ is on one side.'), 'transformations and equations'),
    '16': C('Differentiation', Q(
        'This question is about the curve $y=x^3-6x^2+9x+2$.', [
            P('a', 'Find the coordinates of the two turning points.', 'points', ['(1,6)', '(3,2)'], '(1,\\,6),\\ (3,\\,2)'),
            P('b', 'Find the equation of the tangent to the curve at the point where $x=4$.', 'eqn', 'y=9x-30', 'y=9x-30', through=[4, 6]),
            P('c', 'This tangent meets the $x$-axis at $Q$. Find the $x$-coordinate of $Q$.', 'num', '10/3', '\\tfrac{10}{3}', chk=4 - 6 / 9),
            P('d', 'For a different curve, $y=x^2+\\dfrac3x$, find the minimum value of $y$ for $x>0$.', 'num', num(_x16 ** 2 + 3 / _x16), f'{_x16 ** 2 + 3 / _x16:.4g}', chk=min(x * x + 3 / x for x in [0.5 + i / 100000 for i in range(150000)]), rel=1e-6)],
        True, 'For (d), write $y=x^2+3x^{-1}$ and set the gradient to zero.'), 'straight lines'),
    '17': C('Functions', Q(
        '$f(x)=2x-3$, $g(x)=x^2+1$ and $h(x)=\\dfrac{3}{x+1}$, for $x\\neq-1$.', [
            P('a', 'Solve $fg(x)=gf(x)$. Give your answers correct to 2 decimal places.', 'list', [f'{r:.2f}' for r in _f17], ',\\ '.join(f'{r:.2f}' for r in _f17), exact=True, chk=[round(r, 2) for r in _f17]),
            P('b', 'Find $h^{-1}(x)$.', 'expr', '3/x-1', 'h^{-1}(x)=\\dfrac3x-1', dom=[0.5, 3], fx=lambda x: 3 / x - 1),
            P('c', 'Solve $h(x)=f^{-1}(x)$. Give your answers correct to 2 decimal places.', 'list', [f'{r:.2f}' for r in _h17], ',\\ '.join(f'{r:.2f}' for r in _h17), exact=True, chk=[round(r, 2) for r in _h17]),
            P('d', 'Solve $ff(x)=f(x)$.', 'num', '3', 'x=3', chk=root(lambda x: 2 * (2 * x - 3) - 3 - (2 * x - 3), -10, 10))],
        True, 'For (a), $fg(x)=2(x^2+1)-3$ and $gf(x)=(2x-3)^2+1$. Both (a) and (c) lead to quadratic equations.'), 'quadratic equations'),
    '18': C('Coordinate geometry', Q(
        '$A$ is the point $(-3,\\,2)$, $B$ is the point $(5,\\,6)$ and $C$ is the point $(7,\\,2)$.', [
            P('a', 'Find the equation of the perpendicular bisector of $AB$.', 'eqn', 'y=-2x+6', 'y=-2x+6'),
            P('b', 'The perpendicular bisector meets the line through $C$ parallel to $AB$ at $D$. Find the coordinates of $D$.', 'point', '(3,0)', '(3,\\,0)', pchk=[root(lambda x: -2 * x + 6 - (0.5 * x - 1.5), -10, 10), 0]),
            P('c', 'Find the area of triangle $ABD$.', 'num', '20', '20', chk=abs(-3 * (6 - 0) + 5 * (0 - 2) + 3 * (2 - 6)) / 2),
            P('d', 'Find the exact length of $AD$.', 'num', '2sqrt(10)', '\\sqrt{40}=2\\sqrt{10}', exact=True, chk=math.hypot(6, 2))],
        False, 'For (c), $D$ is on the perpendicular bisector, so triangle $ABD$ is isosceles: use the midpoint of $AB$.'), 'simultaneous equations and surds'),
    '19': C('Geometrical terms, constructions and bearings', Q(
        'A ship sails 8 km from $A$ to $B$ on a bearing of $060^\\circ$, then 6 km from $B$ to $C$ on a bearing of $150^\\circ$.', [
            P('a', 'Find the distance $AC$.', 'num', '10', '10\\text{ km}', chk=math.hypot(8 * math.sin(60 * D) + 6 * math.sin(150 * D), 8 * math.cos(60 * D) + 6 * math.cos(150 * D))),
            P('b', 'Find the bearing of $C$ from $A$.', 'num', num(60 + math.atan(6 / 8) / D), f'{60 + math.atan(6 / 8) / D:.1f}^\\circ',
              chk=(math.atan2(8 * math.sin(60 * D) + 6 * math.sin(150 * D), 8 * math.cos(60 * D) + 6 * math.cos(150 * D)) / D) % 360),
            P('c', 'Find the bearing of $A$ from $C$.', 'num', num(240 + math.atan(6 / 8) / D), f'{240 + math.atan(6 / 8) / D:.1f}^\\circ', chk=60 + math.atan(6 / 8) / D + 180),
            P('d', 'Find the shortest distance from $B$ to the line $AC$.', 'num', '4.8', '\\dfrac{8\\times6}{10}=4.8\\text{ km}', chk=8 * math.sin(math.atan(6 / 8)))],
        True, 'Draw a diagram with north lines at $A$ and $B$. Show that angle $ABC=90^\\circ$.'), 'Pythagoras and trigonometry'),
    '20': C('Similarity', Q(None, [
            P('a', 'Two mathematically similar cylinders have surface areas $80\\text{ cm}^2$ and $180\\text{ cm}^2$. The volume of the larger cylinder is $540\\text{ cm}^3$. Find the volume of the smaller cylinder.', 'num', '160', '540\\times\\left(\\tfrac23\\right)^3=160\\text{ cm}^3', chk=540 * (80 / 180) ** 1.5),
            P('b', 'In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, with $DE$ parallel to $BC$ and $AD:DB=2:3$. The area of triangle $ADE$ is $12\\text{ cm}^2$. Find the area of $DBCE$.', 'num', '63', '12\\times\\left(\\tfrac52\\right)^2-12=63\\text{ cm}^2', chk=12 * (5 / 2) ** 2 - 12),
            P('c', 'A model of a water tank is made to a scale of $1:50$. The model holds 0.6 litres. Find how many cubic metres the real tank holds.', 'num', '75', '0.6\\times50^3\\text{ litres}=75\\text{ m}^3', chk=0.6 * 50 ** 3 / 1000)],
        True, 'Length, area and volume scale factors are $k$, $k^2$ and $k^3$. For (a), find $k$ from the areas.'), 'area and volume'),
    '21': C('Angles and polygons', Q(None, [
            P('a', 'Each interior angle of a regular polygon is 5 times each exterior angle. Find the number of sides.', 'num', '12', '12', chk=360 / (180 / 6)),
            P('b', 'The angles of a pentagon are $x^\\circ$, $2x^\\circ$, $2x^\\circ$, $(3x-30)^\\circ$ and $(x+30)^\\circ$. Find the largest angle.', 'num', '150', '9x=540,\\ x=60:\\ 150^\\circ', chk=3 * root(lambda x: 9 * x - 540, 0, 200) - 30),
            P('c', 'A regular hexagon and a square share a side. Find the size of the reflex angle between the other sides at the shared vertex, outside both shapes.', 'num', '150', '360-120-90=150^\\circ', chk=360 - 120 - 90),
            P('d', 'The interior angles of a polygon add up to $2700^\\circ$. Find the number of sides.', 'num', '17', '17', chk=2700 / 180 + 2)],
        False, 'For (a), interior + exterior = $180^\\circ$. For (c), the angles round a point add up to $360^\\circ$.'), 'linear equations'),
    '22': C('Circle theorems', Q(
        '$A$, $B$, $C$ and $D$ lie on a circle with centre $O$. $AC$ is a diameter. $TC$ is the tangent at $C$, and $T$ is on $AB$ extended. Angle $BAC=32^\\circ$ and angle $CAD=41^\\circ$. The diagram is not to scale.', [
            P('a', 'Find angle $BCD$.', 'num', '107', '180-73=107^\\circ', chk=180 - (32 + 41)),
            P('b', 'Find angle $ABD$.', 'num', '49', '\\angle ACD=90-41=49^\\circ', chk=90 - 41),
            P('c', 'Find angle $BOC$.', 'num', '64', '2\\times32=64^\\circ', chk=2 * 32),
            P('d', 'Find angle $ATC$.', 'num', '58', '180-90-32=58^\\circ', chk=180 - 90 - 32)],
        False, 'Use: the angle in a semicircle is $90^\\circ$; opposite angles of a cyclic quadrilateral add up to $180^\\circ$; angles in the same segment are equal; a tangent is perpendicular to the radius.',
        fig=_fig_circle()), 'angles in triangles'),
    '23': C('Area, perimeter and circles', Q(
        'A sector of a circle has angle $72^\\circ$ and a perimeter of 30 cm.', [
            P('a', 'Find the radius of the sector.', 'num', num(_r23), f'{_r23:.3g}\\text{{ cm}}', chk=root(lambda r: 2 * r + 72 / 360 * 2 * math.pi * r - 30, 1, 20)),
            P('b', 'Find the area of the sector.', 'num', num(0.5 * _r23 ** 2 * 72 * D), f'{0.5 * _r23 ** 2 * 72 * D:.3g}\\text{{ cm}}^2', chk=72 / 360 * math.pi * _r23 ** 2),
            P('c', 'Find the area of the segment cut off by the chord joining the ends of the arc.', 'num', num(_seg23), f'{_seg23:.3g}\\text{{ cm}}^2', chk=72 / 360 * math.pi * _r23 ** 2 - 0.5 * _r23 ** 2 * math.sin(72 * D)),
            P('d', 'A circle fits exactly inside a square of side 10 cm. Find the exact area of the square outside the circle, in terms of $\\pi$.', 'num', '100-25pi', '100-25\\pi\\text{ cm}^2', exact=True, chk=100 - 25 * math.pi)],
        True, 'For (a), the perimeter is two radii plus the arc: form an equation in $r$. For (c), subtract the area of the triangle, $\\tfrac12r^2\\sin72^\\circ$.'), 'equations and trigonometry'),
    '24': C('Surface area and volume', Q(None, [
            P('a', 'A metal sphere of radius 6 cm is melted down and made into cylinders of radius 2 cm and height 3 cm. Find how many cylinders can be made.', 'num', '24', '\\dfrac{288\\pi}{12\\pi}=24', chk=(4 / 3 * math.pi * 216) / (math.pi * 4 * 3)),
            P('b', 'A cone has volume $100\\pi\\text{ cm}^3$ and height 12 cm. Find its total surface area, in terms of $\\pi$.', 'num', '90pi', 'r=5,\\ l=13:\\ 90\\pi\\text{ cm}^2', exact=True,
              chk=(lambda r: math.pi * r * math.hypot(r, 12) + math.pi * r * r)(math.sqrt(300 / 12))),
            P('c', 'A cylinder of radius 10 cm contains water. A sphere of radius 6 cm is placed in it and is completely covered. Find the rise in the water level.', 'num', '2.88', '\\dfrac{288\\pi}{100\\pi}=2.88\\text{ cm}', chk=(4 / 3 * math.pi * 216) / (math.pi * 100))],
        True, 'Volume is unchanged when a solid is melted down or when water is displaced.'), 'equations'),
    '25': C('Pythagoras and right-angled trigonometry', Q(None, [
            P('a', 'From a point 20 m from the foot of a vertical tower, the angle of elevation of the top is $35^\\circ$. Find the angle of elevation of the top from a point 15 m further away.', 'num', num(math.atan(20 * math.tan(35 * D) / 35) / D), f'{math.atan(20 * math.tan(35 * D) / 35) / D:.1f}^\\circ',
              chk=math.atan2(20 * math.tan(35 * D), 35) / D),
            P('b', 'A right-angled triangle has a hypotenuse of 13 cm and a perimeter of 30 cm. Find the lengths of the other two sides.', 'list', ['5', '12'], '5\\text{ cm and }12\\text{ cm}', chk=roots_in(lambda a: a * a + (17 - a) ** 2 - 169, 0, 8.4) + roots_in(lambda a: a * a + (17 - a) ** 2 - 169, 8.6, 17)),
            P('c', 'A ladder reaches 6 m up a wall when its foot is 2.5 m from the wall. The foot is moved 1 m further from the wall. Find how far the top slides down the wall.', 'num', num(6 - math.sqrt(6.5 ** 2 - 3.5 ** 2)), f'{6 - math.sqrt(6.5 ** 2 - 3.5 ** 2):.3g}\\text{{ m}}', chk=6 - math.sqrt(6.5 ** 2 - 3.5 ** 2))],
        True, 'For (a), find the height of the tower first. For (b), call the sides $a$ and $17-a$, and form a quadratic.'), 'quadratic equations'),
    '26': C('Trigonometric graphs, sine and cosine rules', Q(None, [
            P('a', 'A triangle has sides 9 cm, 7 cm and 12 cm. Find its largest angle.', 'num', num(math.acos(-14 / 126) / D), f'{math.acos(-14 / 126) / D:.1f}^\\circ', chk=math.acos((81 + 49 - 144) / (2 * 9 * 7)) / D),
            P('b', 'Find the area of this triangle.', 'num', num(0.5 * 9 * 7 * math.sin(math.acos(-14 / 126))), f'{0.5 * 9 * 7 * math.sin(math.acos(-14 / 126)):.3g}\\text{{ cm}}^2',
              chk=math.sqrt(14 * (14 - 9) * (14 - 7) * (14 - 12))),
            P('c', 'In triangle $PQR$, $PQ=12$ cm, $QR=9$ cm and angle $QPR=40^\\circ$. Find the two possible values of angle $PRQ$.', 'list', [num(math.asin(12 * math.sin(40 * D) / 9) / D), num(180 - math.asin(12 * math.sin(40 * D) / 9) / D)],
              f'{math.asin(12 * math.sin(40 * D) / 9) / D:.1f}^\\circ,\\ {180 - math.asin(12 * math.sin(40 * D) / 9) / D:.1f}^\\circ', chk=[math.asin(12 * math.sin(40 * D) / 9) / D, 180 - math.asin(12 * math.sin(40 * D) / 9) / D]),
            P('d', 'Solve $2\\sin^2x=\\sin x+1$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.', 'list', ['90', '210', '330'], '90^\\circ,\\ 210^\\circ,\\ 330^\\circ', chk=[90, 210, 330])],
        True, 'For (c), the sine rule gives an acute angle and an obtuse angle with the same sine. For (d), factorise a quadratic in $\\sin x$.'), 'quadratic equations'),
    '27': C('Pythagoras and trigonometry in 3D', Q(
        'A pyramid has a rectangular base $ABCD$, with $AB=8$ cm and $BC=6$ cm. Its vertex $V$ is vertically above the centre of the base, and each sloping edge is 13 cm long.', [
            P('a', 'Find the height of the pyramid.', 'num', '12', '\\sqrt{13^2-5^2}=12\\text{ cm}', chk=math.sqrt(169 - (math.hypot(8, 6) / 2) ** 2)),
            P('b', 'Find the angle between a sloping edge and the base.', 'num', num(math.atan(12 / 5) / D), f'{math.atan(12 / 5) / D:.1f}^\\circ', chk=math.acos(5 / 13) / D),
            P('c', 'Find the angle between the triangular face $VAB$ and the base.', 'num', num(math.atan(4) / D), f'{math.atan(4) / D:.1f}^\\circ', chk=math.atan2(12, 3) / D),
            P('d', 'Find the volume of the pyramid.', 'num', '192', '192\\text{ cm}^3', chk=8 * 6 * 12 / 3)],
        True, 'For (c), the line from $V$ to the midpoint of $AB$ is perpendicular to $AB$; its foot on the base is 3 cm from the centre.'), 'volume'),
    '28': C('Transformations', Q(
        'Triangle $T$ has vertices $(1,\\,1)$, $(3,\\,1)$ and $(1,\\,2)$.', [
            P('a', 'Triangle $T$ is enlarged with scale factor $-2$ and centre $(0,\\,0)$. Find the coordinates of the vertices of the image.', 'points', ['(-2,-2)', '(-6,-2)', '(-2,-4)'], '(-2,-2),\\ (-6,-2),\\ (-2,-4)'),
            P('b', 'Find the area of this image.', 'num', '4', '4\\times1=4', chk=(-2) ** 2 * 0.5 * 2 * 1),
            P('c', 'Triangle $T$ is reflected in the line $y=x$, and the image is then rotated $90^\\circ$ clockwise about $(0,\\,0)$. Describe fully the single transformation that has the same effect.', 'choice', 1, '\\text{Reflection in the }x\\text{-axis}',
              opts=['Rotation of $180^\\circ$ about $(0,\\,0)$', 'Reflection in the $x$-axis', 'Reflection in the $y$-axis', 'Reflection in the line $y=-x$']),
            P('d', 'Triangle $T$ is translated by $\\begin{pmatrix}a\\\\b\\end{pmatrix}$ and then reflected in the $x$-axis. The image has vertices $(4,\\,-3)$, $(6,\\,-3)$ and $(4,\\,-4)$. Find $a$ and $b$.', 'fill', None, 'a=3,\\ b=2',
              pieces=[{'tex': 'a='}, {'s': 0}, {'tex': ',\\quad b='}, {'s': 1}], slots=[{'a': '3'}, {'a': '2'}], chk=[4 - 1, 3 - 1])],
        False, 'For (b), an enlargement with scale factor $k$ multiplies areas by $k^2$. For (c), follow one vertex through both transformations.', fig=_fig_grid()), 'area scale factors'),
    '29': C('Vectors', Q(
        '$\\overrightarrow{OA}=\\mathbf a$ and $\\overrightarrow{OB}=\\mathbf b$. $P$ is the point on $OA$ with $OP:PA=2:1$, and $M$ is the midpoint of $AB$. The lines $OM$ and $BP$ meet at $X$. The diagram is not to scale.', [
            P('a', 'Find $\\overrightarrow{BP}$ in terms of $\\mathbf a$ and $\\mathbf b$.', 'expr', '2a/3-b', '\\tfrac23\\mathbf a-\\mathbf b', vars=['a', 'b'], noX=True, vx={'a': 1.3, 'b': 0.4}, chk=2 / 3 * 1.3 - 0.4),
            P('b', 'Find $\\overrightarrow{OX}$ in terms of $\\mathbf a$ and $\\mathbf b$.', 'expr', '2a/5+2b/5', '\\tfrac25(\\mathbf a+\\mathbf b)', vars=['a', 'b'], noX=True, vx={'a': 1.3, 'b': 0.4}, chk=0.4 * 1.7),
            P('c', 'Find the ratio $OX:XM$ in the form $n:1$.', 'num', '4', '4:1', chk=(4 / 5) / (1 - 4 / 5)),
            P('d', 'Given that $\\mathbf a=\\begin{pmatrix}6\\\\0\\end{pmatrix}$ and $\\mathbf b=\\begin{pmatrix}0\\\\3\\end{pmatrix}$, find $|\\overrightarrow{OX}|$.', 'num', num(0.4 * math.hypot(6, 3)), f'{0.4 * math.hypot(6, 3):.3g}', chk=math.hypot(0.4 * 6, 0.4 * 3))],
        True, 'Write $\\overrightarrow{OX}=\\lambda\\overrightarrow{OM}$ and $\\overrightarrow{OX}=\\overrightarrow{OB}+\\mu\\overrightarrow{BP}$, then compare the coefficients of $\\mathbf a$ and $\\mathbf b$.', fig=_fig_vec()),
        'simultaneous equations and Pythagoras'),
    '30': C('Probability', Q(
        'A bag contains $x$ red balls and 3 blue balls. Two balls are taken at random, without replacement. The probability that both are red is $\\tfrac{5}{12}$.', [
            P('a', 'Find $x$.', 'num', '6', 'x=6', chk=next(x for x in range(2, 50) if abs(x * (x - 1) / ((x + 3) * (x + 2)) - 5 / 12) < 1e-12)),
            P('b', 'Find the probability that at least one ball is blue.', 'num', '7/12', '1-\\tfrac{5}{12}=\\tfrac{7}{12}', chk=1 - 5 / 12),
            P('c', 'Given that at least one ball is blue, find the probability that exactly one ball is blue.', 'num', '6/7', '\\dfrac{1/2}{7/12}=\\dfrac67', chk=(2 * 6 / 9 * 3 / 8) / (7 / 12)),
            P('d', 'Instead, three balls are taken without replacement. Find the probability that they are all the same colour.', 'num', '1/4', '\\dfrac{120+6}{504}=\\dfrac14',
              chk=sum(1 for c in itertools.permutations(range(9), 3) if all(i < 6 for i in c) or all(i >= 6 for i in c)) / (9 * 8 * 7))],
        False, 'For (a), $\\dfrac{x}{x+3}\\times\\dfrac{x-1}{x+2}=\\dfrac{5}{12}$ gives a quadratic.'), 'quadratic equations'),
    '31': C('Averages, charts and scatter diagrams', Q(
        'Five positive integers have a mean of 12, a median of 11, a mode of 9 and a range of 10.', [
            P('a', 'The numbers in order are 9, 9, 11, $p$ and $q$. Find $p$ and $q$.', 'fill', None, 'p=12,\\ q=19', pieces=[{'tex': 'p='}, {'s': 0}, {'tex': ',\\quad q='}, {'s': 1}], slots=[{'a': '12'}, {'a': '19'}],
              chk=[60 - 9 - 9 - 11 - 19, 9 + 10]),
            P('b', 'A sixth number is added and the mean becomes 13. Find the sixth number.', 'num', '18', '78-60=18', chk=6 * 13 - 5 * 12),
            P('c', 'Find the median of the six numbers.', 'num', '11.5', '\\tfrac{11+12}{2}=11.5', chk=(11 + 12) / 2)],
        False, 'Use the range to find the largest number first.'), 'equations'),
    '32': C('Cumulative frequency and histograms', Q(
        'A histogram shows the times, $t$ minutes, that some people spent in a shop. The frequency densities are 1.2 for $0<t\\leqslant10$, 3.6 for $10<t\\leqslant15$, 2.4 for $15<t\\leqslant25$ and 0.6 for $25<t\\leqslant45$.', [
            P('a', 'Find the total number of people.', 'num', '66', '12+18+24+12=66', chk=1.2 * 10 + 3.6 * 5 + 2.4 * 10 + 0.6 * 20),
            P('b', 'Estimate the number of people who spent more than 20 minutes in the shop.', 'num', '24', '12+12=24', chk=2.4 * 5 + 0.6 * 20),
            P('c', 'Calculate an estimate of the mean time.', 'num', num(1185 / 66), f'{1185 / 66:.3g}\\text{{ min}}', chk=(5 * 12 + 12.5 * 18 + 20 * 24 + 35 * 12) / 66),
            P('d', 'Two of the people are chosen at random. Find the probability that both spent more than 25 minutes in the shop.', 'num', '2/65', '\\tfrac{12}{66}\\times\\tfrac{11}{65}=\\tfrac{2}{65}', chk=12 / 66 * 11 / 65)],
        True, 'Frequency = frequency density × class width.'), 'averages and probability'),
}
