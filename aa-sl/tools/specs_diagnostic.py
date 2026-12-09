"""AA SL diagnostic question bank, version A: two items per skill in aa-sl/diagnostic/skill-map.json.
New questions in the style of the IB papers (not copied). build_assess.py checks every answer against an
independent value: 'chk' (a number or list), 'fx' (the answer's value as a function of x), 'dchk' (the answer
is the derivative of this function) or 'ichk' (the derivative of the answer is this function).
Angles in degrees are typed as plain numbers. Answers worked out with a GDC are given to 12 s.f. and
accepted to 3 s.f. by the engine."""
import math
from assess_maths import ncdf, normcdf, invnorm, binpdf, bincdf, root, integrate, num, D

LIST = 'Type all the solutions, separated by commas.'
PTS = 'Type a point as (x, y).'
INEQ = 'Type < or >, and <= or >= for ⩽ and ⩾.'
ROOT = 'Type a root like 2sqrt3 or 2√3.'
LINE = 'Type an equation, e.g. y = 2x − 5.'
SF3 = 'Give your answer correct to 3 significant figures.'
DEG = 'Give your answer in degrees, correct to 3 significant figures (type the number only).'
PLUSC = 'Remember + C.'
LN = 'Type ln for natural log, e.g. ln(5)/2.'
PI = 'Type π as pi, e.g. 2pi/3.'
SF = 'Type a power of 10 like 3.2*10^5.'
YX = 'Type y = ... in terms of x.'
FX = 'Type your answer in terms of x.'

SECTIONS = [
    {'id': 'num', 'name': 'Number and algebra', 'skills': ['1.exponents', '1.logs', '1.equations', '2.arithmetic', '2.geometric', '2.infinity', '2.finance', '3.terms'],
     'found': ['B1', 'B2', 'B3'], 'cap': 6, 'keys': ['x2', 'pow', 'sqrt', 'frac', 'exp', 'ln', 'log', 'logb', 'br', 'pm']},
    {'id': 'fun', 'name': 'Functions', 'skills': ['4.lines', '4.functions', '4.inverse', '4.composite', '5.features', '5.transformations', '6.forms', '6.equations', '6.discriminant', '7.rational', '7.explog', '7.solving'],
     'found': ['B4', 'B5', 'B6', 'B7', 'B8'], 'cap': 9, 'keys': ['x2', 'pow', 'sqrt', 'frac', 'exp', 'ln', 'br', 'le', 'ge', 'pm']},
    {'id': 'geo', 'name': 'Geometry and trigonometry', 'skills': ['8.distance', '8.volume', '8.rightangled', '9.sine', '9.cosine', '9.radians', '10.unitcircle', '10.identities', '11.graphs', '11.modelling', '11.analytic'],
     'found': ['B9'], 'cap': 7, 'keys': ['x2', 'sqrt', 'frac', 'pi', 'sin', 'cos', 'tan', 'br', 'pm']},
    {'id': 'stat', 'name': 'Statistics and probability', 'skills': ['12.boxplots', '12.cumfreq', '13.averages', '13.regression', '14.samplespace', '14.combined', '14.conditional', '15.drv', '15.binomial', '16.probabilities', '16.inverse', '16.unknown'],
     'found': ['B10'], 'cap': 7, 'keys': ['frac', 'sqrt', 'x2', 'br', 'le', 'ge']},
    {'id': 'calc', 'name': 'Calculus', 'skills': ['17.differentiating', '17.increasing', '17.tangents', '18.standard', '18.chain', '18.productquotient', '18.second', '19.maxmin', '19.inflexion', '19.optimisation', '20.indefinite', '20.inspection', '20.definite', '21.differentiating', '21.integrating', '21.distance'],
     'found': [], 'cap': 9, 'keys': ['x2', 'pow', 'sqrt', 'frac', 'exp', 'ln', 'sin', 'cos', 'pi', 'br', 'c']},
]

PRODUCT = {'re': '^\\([^()]+\\)\\([^()]+\\)$', 'msg': 'not written as a product of two brackets'}


def I(skill, calc, q, part, type=None, **chk):
    it = {'skill': skill, 'calc': calc, 'q': q, 'part': part}
    if type:
        it['type'] = type
    it.update(chk)
    return it


# GDC values used below
_c1 = 4000 * (1 + 0.035 / 12) ** 72
_dep = 28000 * 0.85 ** 5
_g10 = 5 * (1.5 ** 10 - 1) / 0.5
_r5 = root(lambda x: math.exp(x) - x - 3, 0.5, 3)
_r7 = root(lambda x: 2 ** x - x - 3, 1, 4)
_b9a = 7 * math.tan(35 * D)
_sinR = math.asin(10 * math.sin(38 * D) / 7) / D
_cos9 = math.sqrt(49 + 81 - 126 * math.cos(52 * D))
_harb = math.acos(2 / 3) / 0.5
_reg_r = 20 / math.sqrt(10 * 40.8)
_dist2 = integrate(lambda t: abs(2 * math.sin(t) - 1), 0, 4, 40000)

ITEMS = [
    # ---------------- Foundations: number and algebra
    I('B1', False, 'Write $0.003\\,05$ in the form $a\\times10^{k}$, where $1\\leqslant a<10$ and $k\\in\\mathbb{Z}$.',
      {'t': 'num', 'a': '3.05*10^(-3)', 'form': {'re': '10\\^', 'msg': 'not written in the form a × 10^k'}}, SF, chk=0.00305),
    I('B1', False, 'The exact length of a rod is 25 cm. Mia measures it as 24.2 cm. Find the percentage error in her measurement.',
      {'t': 'num', 'a': '3.2', 'wrong': [{'v': '0.8', 'msg': 'found the difference, not the percentage error'}]}, 'Type the number only, without the % sign.', chk=0.8 / 25 * 100),
    I('B2', False, 'Find the value of $27^{-\\frac{2}{3}}$.',
      {'t': 'num', 'a': '1/9', 'wrong': [{'v': '9', 'msg': 'ignored the negative power'}, {'v': '-9', 'msg': 'a negative power gives a reciprocal, not a negative number'}]}, chk=27 ** (-2 / 3)),
    I('B2', False, 'Write $\\dfrac{4}{\\sqrt5-1}$ in the form $a+\\sqrt{b}$, where $a,b\\in\\mathbb{Z}$.',
      {'t': 'num', 'a': '1+sqrt(5)', 'exact': True}, ROOT, chk=4 / (math.sqrt(5) - 1)),
    I('B3', False, 'Factorise $6x^2-x-2$.',
      {'t': 'expr', 'a': '(2x+1)(3x-2)', 'form': PRODUCT}, 'Type brackets, e.g. (x + 1)(2x − 3).', fx=lambda x: 6 * x * x - x - 2),
    I('B3', False, 'Write $\\dfrac{2}{x-1}-\\dfrac{1}{x+1}$ as a single fraction in its simplest form.',
      {'t': 'expr', 'a': '(x+3)/((x-1)(x+1))', 'form': {'re': '^[^/]*/[^/]*$', 'msg': 'not written as a single fraction'}, 'dom': [2, 5]}, 'Type a fraction like (x+3)/((x−1)(x+1)).',
      fx=lambda x: 2 / (x - 1) - 1 / (x + 1)),
    # ---------------- Foundations: functions
    I('B4', False, 'Make $r$ the subject of $V=\\tfrac13\\pi r^2h$, where $r>0$.',
      {'t': 'expr', 'a': 'sqrt(3*V/(pi*h))', 'vars': ['V', 'h'], 'dom': [1, 4], 'noX': True}, 'Type r = ... in terms of V and h.',
      vx={'V': 2.3, 'h': 1.7}, chk=math.sqrt(3 * 2.3 / (math.pi * 1.7))),
    I('B4', False, 'Use the formula $s=ut+\\tfrac12at^2$ to find $a$ when $s=40$, $u=3$ and $t=4$.',
      {'t': 'num', 'a': '7/2'}, chk=(40 - 12) / 8),
    I('B5', False, 'Solve the simultaneous equations $3x+2y=7$ and $5x-3y=37$.',
      {'t': 'point', 'a': '(5,-4)'}, 'Type your answer as (x, y), e.g. (2, −1).', pchk=[(7 * -3 - 2 * 37) / (3 * -3 - 2 * 5), (3 * 37 - 5 * 7) / (3 * -3 - 2 * 5)]),
    I('B5', False, 'Solve $5-2x>3(x-5)$.',
      {'t': 'ineq', 'a': 'x<4'}, INEQ),
    I('B6', False, 'Solve $2x^2+5x-3=0$.',
      {'t': 'list', 'a': ['1/2', '-3']}, LIST, chk=[0.5, -3]),
    I('B6', False, 'Solve $x^2-6x+4=0$, giving your answers in exact form.',
      {'t': 'list', 'a': ['3+sqrt(5)', '3-sqrt(5)'], 'exact': True}, LIST + ' ' + ROOT, chk=[3 + math.sqrt(5), 3 - math.sqrt(5)]),
    I('B7', False, 'Find the gradient of the line through $(-2,\\,5)$ and $(4,\\,-7)$.',
      {'t': 'num', 'a': '-2', 'wrong': [{'v': '-1/2', 'msg': 'divided the change in x by the change in y'}]}, chk=(-7 - 5) / (4 + 2)),
    I('B7', False, 'Find the equation of the line through $(1,\\,4)$ that is perpendicular to $y=2x-3$.',
      {'t': 'eqn', 'a': 'y=-x/2+9/2', 'through': [1, 4]}, LINE),
    I('B8', False, 'Given $f(x)=x^2-3x$, solve $f(x)=10$.',
      {'t': 'list', 'a': ['5', '-2']}, LIST, chk=[5, -2]),
    I('B8', False, 'The graph of $y=x^2$ is translated 3 units to the right and 2 units down. Write down the equation of the new graph.',
      {'t': 'expr', 'a': '(x-3)^2-2', 'hints': [{'e': '(x+3)^2-2', 'msg': 'moved it left, not right'}]}, YX, fx=lambda x: (x - 3) ** 2 - 2),
    # ---------------- Foundations: geometry, statistics
    I('B9', True, 'In triangle $ABC$, angle $C=90^\\circ$, $AC=7$ cm and angle $A=35^\\circ$. Find $BC$.',
      {'t': 'num', 'a': num(_b9a)}, SF3, chk=_b9a),
    I('B9', True, 'A cylinder has radius 4 cm and height 10 cm. Find its volume.',
      {'t': 'num', 'a': '160pi'}, SF3, chk=math.pi * 16 * 10),
    I('B10', False, 'The mean of five numbers is 12. Four of the numbers are 8, 10, 15 and 9. Find the fifth number.',
      {'t': 'num', 'a': '18'}, chk=60 - 42),
    I('B10', False, 'A bag holds 4 red and 6 blue counters. Two counters are taken at random, without replacement. Find the probability that both are red.',
      {'t': 'num', 'a': '2/15', 'wrong': [{'v': '4/25', 'msg': 'the first counter is not put back'}]}, chk=4 / 10 * 3 / 9),

    # ---------------- 1 Exponents and logs
    I('1.exponents', False, 'Simplify $\\dfrac{(2x^3)^2}{8x^{-1}}$.',
      {'t': 'expr', 'a': 'x^7/2', 'form': {'re': 'x\\^\\(?7\\)?', 'msg': 'not fully simplified'}, 'dom': [0.5, 2]}, FX, fx=lambda x: (2 * x ** 3) ** 2 / (8 / x)),
    I('1.exponents', True, 'Calculate $\\dfrac{3.6\\times10^{5}}{4.8\\times10^{-2}}$, giving your answer in the form $a\\times10^{k}$, where $1\\leqslant a<10$ and $k\\in\\mathbb{Z}$.',
      {'t': 'num', 'a': '7.5*10^6', 'form': {'re': '10\\^', 'msg': 'not written in the form a × 10^k'}}, SF, chk=3.6e5 / 4.8e-2),
    I('1.logs', False, 'Given that $\\log_2 x=a$, write $\\log_2(8x^3)$ in terms of $a$.',
      {'t': 'expr', 'a': '3+3a', 'vars': ['a'], 'noX': True}, 'Type your answer in terms of a.', vx={'a': 1.7}, chk=3 + 3 * 1.7),
    I('1.logs', False, 'Write $2\\ln3+\\ln4-\\ln6$ as a single logarithm.',
      {'t': 'num', 'a': 'ln(6)', 'exact': True, 'form': {'re': '^ln', 'msg': 'not written as a single logarithm'}}, LN, chk=2 * math.log(3) + math.log(4) - math.log(6)),
    I('1.equations', False, 'Solve $\\log_2(x+3)+\\log_2(x-3)=4$.',
      {'t': 'list', 'a': ['5'], 'reject': {'-5': 'x = −5 makes x − 3 negative, so reject it'}}, LIST, chk=[5]),
    I('1.equations', False, 'Solve $e^{2x}=7$, giving your answer in exact form.',
      {'t': 'list', 'a': ['ln(7)/2'], 'exact': True}, LN, chk=[math.log(7) / 2]),
    # ---------------- 2 Sequences and series
    I('2.arithmetic', False, 'An arithmetic sequence has $u_3=11$ and $u_8=31$. Find $u_{20}$.',
      {'t': 'num', 'a': '79'}, chk=11 + 17 * (31 - 11) / 5),
    I('2.arithmetic', False, 'Find the sum of the arithmetic series $7+11+15+\\dots+107$.',
      {'t': 'num', 'a': '1482'}, chk=sum(range(7, 108, 4))),
    I('2.geometric', False, 'A geometric sequence has $u_2=12$ and $u_5=-96$. Find the common ratio.',
      {'t': 'num', 'a': '-2', 'wrong': [{'v': '2', 'msg': 'the cube root of −8 is negative'}]}, chk=-(8 ** (1 / 3))),
    I('2.geometric', True, 'Find the sum of the first 10 terms of the geometric series $5+7.5+11.25+\\dots$',
      {'t': 'num', 'a': num(_g10)}, SF3, chk=sum(5 * 1.5 ** k for k in range(10))),
    I('2.infinity', False, 'Find the sum to infinity of the geometric series $24-12+6-3+\\dots$',
      {'t': 'num', 'a': '16', 'wrong': [{'v': '48', 'msg': 'used r = 1/2 instead of r = −1/2'}]}, chk=24 / (1 + 0.5)),
    I('2.infinity', False, 'A geometric series has first term 10 and sum to infinity 40. Find the common ratio.',
      {'t': 'num', 'a': '3/4'}, chk=1 - 10 / 40),
    I('2.finance', True, '$\\$4000$ is invested at an interest rate of 3.5% per year, compounded monthly. Find the value of the investment after 6 years, to the nearest dollar.',
      {'t': 'num', 'a': num(_c1), 'within': 0.6}, 'Type the number only.', chk=_c1),
    I('2.finance', True, 'A car bought for $\\$28\\,000$ loses 15% of its value each year. Find its value after 5 years, to the nearest dollar.',
      {'t': 'num', 'a': num(_dep), 'within': 0.6, 'wrong': [{'v': '7000', 'msg': 'used simple (straight-line) depreciation'}]}, 'Type the number only.', chk=_dep),
    # ---------------- 3 Binomial
    I('3.terms', False, 'Find the coefficient of $x^3$ in the expansion of $(2+x)^6$.',
      {'t': 'num', 'a': '160', 'wrong': [{'v': '20', 'msg': 'left out the power of 2'}]}, chk=math.comb(6, 3) * 2 ** 3),
    I('3.terms', False, 'Find the constant term in the expansion of $\\left(x^2-\\dfrac{2}{x}\\right)^6$.',
      {'t': 'num', 'a': '240'}, chk=math.comb(6, 4) * (-2) ** 4),

    # ---------------- 4 Lines and functions
    I('4.lines', False, 'Find the equation of the line through $(2,\\,-1)$ and $(6,\\,7)$. Give your answer in the form $y=mx+c$.',
      {'t': 'eqn', 'a': 'y=2x-5'}, LINE),
    I('4.lines', False, 'The line $L_1$ has equation $3x-4y=12$. Find the equation of the line through $(3,\\,2)$ that is parallel to $L_1$.',
      {'t': 'eqn', 'a': 'y=3x/4-1/4', 'through': [3, 2]}, LINE),
    I('4.functions', False, 'Find the largest possible domain of $f(x)=\\sqrt{8-2x}$.',
      {'t': 'ineq', 'a': 'x<=4'}, INEQ),
    I('4.functions', False, 'The function $f(x)=x^2-6x+11$ has domain $x\\geqslant0$. Find the range of $f$.',
      {'t': 'ineq', 'a': 'f(x)>=2'}, 'Type an inequality, e.g. f(x) >= 3.'),
    I('4.inverse', False, 'The function $f$ is defined by $f(x)=\\dfrac{4x-1}{3}$. Find $f^{-1}(x)$.',
      {'t': 'expr', 'a': '(3x+1)/4', 'hints': [{'e': '3/(4x-1)', 'msg': 'gave the reciprocal, not the inverse'}]}, FX, fx=lambda x: (3 * x + 1) / 4),
    I('4.inverse', False, 'The function $f$ is defined by $f(x)=2+\\ln(x-1)$ for $x>1$. Find $f^{-1}(x)$.',
      {'t': 'expr', 'a': '1+e^(x-2)'}, 'Type e^(…) for powers of e.', fx=lambda x: 1 + math.exp(x - 2)),
    I('4.composite', False, 'Let $f(x)=3x-2$ and $g(x)=x^2+1$. Find $(g\\circ f)(x)$.',
      {'t': 'expr', 'a': '(3x-2)^2+1', 'hints': [{'e': '3x^2+1', 'msg': 'found (f ∘ g)(x) instead: g ∘ f means do f first'}]}, FX, fx=lambda x: (3 * x - 2) ** 2 + 1),
    I('4.composite', False, 'Let $f(x)=2x+1$ and $g(x)=\\dfrac{3}{x-1}$, $x\\neq1$. Solve $(f\\circ g)(x)=7$.',
      {'t': 'list', 'a': ['2']}, LIST, chk=[1 + 3 / ((7 - 1) / 2)]),
    # ---------------- 5 Graphs
    I('5.features', True, 'Find the coordinates of the local minimum point of $y=x^3-4x+1$.',
      {'t': 'point', 'a': '(' + num(2 / math.sqrt(3)) + ',' + num((2 / math.sqrt(3)) ** 3 - 8 / math.sqrt(3) + 1) + ')'}, PTS + ' ' + SF3),
    I('5.features', True, 'Find the $x$-coordinate of the point where the graphs of $y=e^{x}$ and $y=x+3$ meet, for $x>0$.',
      {'t': 'num', 'a': num(_r5)}, SF3, chk=_r5),
    I('5.transformations', False, 'The graph of $y=f(x)$ is stretched vertically by scale factor 3, then translated 2 units down. The point $(4,\\,5)$ on $y=f(x)$ moves to the point $P$. Find the coordinates of $P$.',
      {'t': 'point', 'a': '(4,13)', 'wrong': [{'v': '(4,9)', 'msg': 'translated before stretching'}]}, PTS),
    I('5.transformations', False, 'The graph of $y=x^2$ is reflected in the $x$-axis and then translated 4 units to the left. Write down the equation of the new graph.',
      {'t': 'expr', 'a': '-(x+4)^2', 'hints': [{'e': '-(x-4)^2', 'msg': 'moved it right, not left'}]}, YX, fx=lambda x: -(x + 4) ** 2),
    # ---------------- 6 Quadratics
    I('6.forms', False, 'Write $x^2-8x+13$ in the form $(x-h)^2+k$.',
      {'t': 'expr', 'a': '(x-4)^2-3', 'form': {'re': '^\\(x-4\\)\\^\\(?2\\)?-3$', 'msg': 'not in the form (x − h)² + k'}}, 'Type it like (x−1)^2+5.', fx=lambda x: x * x - 8 * x + 13),
    I('6.forms', False, 'Find the coordinates of the vertex of $y=2x^2+12x+7$.',
      {'t': 'point', 'a': '(-3,-11)'}, PTS),
    I('6.equations', False, 'Solve $x^2-2x-15<0$.',
      {'t': 'ineq', 'a': '-3<x<5'}, INEQ),
    I('6.equations', False, 'Solve $3x^2+2x-2=0$, giving your answers in exact form.',
      {'t': 'list', 'a': ['(-1+sqrt(7))/3', '(-1-sqrt(7))/3'], 'exact': True}, LIST + ' ' + ROOT,
      chk=[(-2 + math.sqrt(28)) / 6, (-2 - math.sqrt(28)) / 6]),
    I('6.discriminant', False, 'Find the values of $k$ for which $x^2+kx+9=0$ has equal roots.',
      {'t': 'list', 'a': ['6', '-6']}, LIST, chk=[6, -6]),
    I('6.discriminant', False, 'Find the set of values of $k$ for which $2x^2-4x+k=0$ has no real roots.',
      {'t': 'ineq', 'a': 'k>2'}, 'Type an inequality in k, e.g. k > 3.'),
    # ---------------- 7 Rational, exp and log functions
    I('7.rational', False, 'Write down the equation of the vertical asymptote of the graph of $y=\\dfrac{3x+1}{x-2}$.',
      {'t': 'line', 'a': 'x=2'}, 'Type an equation, e.g. x = 4.'),
    I('7.rational', False, 'Write down the equation of the horizontal asymptote of the graph of $y=\\dfrac{6x-5}{2x+3}$.',
      {'t': 'line', 'a': 'y=3'}, 'Type an equation, e.g. y = 4.'),
    I('7.explog', False, 'Write down the equation of the horizontal asymptote of the graph of $y=2e^{x}-5$.',
      {'t': 'line', 'a': 'y=-5'}, 'Type an equation, e.g. y = 4.'),
    I('7.explog', False, 'The graph of $y=\\ln(x-3)+1$ meets the $x$-axis at $A$. Find the exact $x$-coordinate of $A$.',
      {'t': 'num', 'a': '3+e^(-1)', 'exact': True}, 'Type e^(−1) or 1/e.', chk=3 + math.exp(-1)),
    I('7.solving', True, 'Solve $2^{x}=x+3$ for $x>0$.',
      {'t': 'list', 'a': [num(_r7)]}, SF3, chk=[_r7]),
    I('7.solving', True, 'A population is modelled by $P=500e^{0.04t}$, where $t$ is the time in years. Find the time it takes for the population to reach 1200.',
      {'t': 'num', 'a': num(math.log(2.4) / 0.04)}, SF3, chk=math.log(1200 / 500) / 0.04),

    # ---------------- 8 3D geometry
    I('8.distance', False, 'Find the distance between $A(1,\\,-2,\\,4)$ and $B(5,\\,2,\\,-3)$.',
      {'t': 'num', 'a': '9'}, chk=math.dist((1, -2, 4), (5, 2, -3))),
    I('8.distance', False, 'The point $P(k,\\,2,\\,-1)$ is 7 units from $Q(1,\\,-4,\\,1)$. Find the possible values of $k$.',
      {'t': 'list', 'a': ['4', '-2']}, LIST, chk=[1 + 3, 1 - 3]),
    I('8.volume', True, 'A solid cone has base radius 6 cm and height 8 cm. Find its total surface area.',
      {'t': 'num', 'a': '96pi', 'wrong': [{'v': '60pi', 'msg': 'left out the base'}]}, SF3, chk=math.pi * 6 * 10 + math.pi * 36),
    I('8.volume', False, 'A sphere has volume $288\\pi\\text{ cm}^3$. Find its radius.',
      {'t': 'num', 'a': '6'}, chk=(288 * 3 / 4) ** (1 / 3)),
    I('8.rightangled', True, 'From a point 40 m from the foot of a vertical tower, the angle of elevation of the top of the tower is $32^\\circ$. Find the height of the tower.',
      {'t': 'num', 'a': num(40 * math.tan(32 * D))}, SF3, chk=40 * math.tan(32 * D)),
    I('8.rightangled', True, 'A cuboid measures 8 cm by 6 cm by 5 cm. Find the angle between a diagonal of the cuboid (from a bottom corner to the opposite top corner) and the base.',
      {'t': 'num', 'a': num(math.atan(5 / 10) / D)}, DEG, chk=math.atan2(5, math.hypot(8, 6)) / D),
    # ---------------- 9 Triangles and radians
    I('9.sine', True, 'In triangle $ABC$, angle $A=40^\\circ$, angle $B=75^\\circ$ and $BC=12$ cm. Find $AC$.',
      {'t': 'num', 'a': num(12 * math.sin(75 * D) / math.sin(40 * D))}, SF3, chk=12 * math.sin(75 * D) / math.sin(40 * D)),
    I('9.sine', True, 'In triangle $PQR$, $PQ=10$ cm, $QR=7$ cm and angle $QPR=38^\\circ$. Find the two possible sizes of angle $PRQ$.',
      {'t': 'list', 'a': [num(_sinR), num(180 - _sinR)]}, LIST + ' ' + DEG, chk=[_sinR, 180 - _sinR]),
    I('9.cosine', True, 'In triangle $ABC$, $AB=7$ cm, $AC=9$ cm and angle $BAC=52^\\circ$. Find $BC$.',
      {'t': 'num', 'a': num(_cos9)}, SF3, chk=_cos9),
    I('9.cosine', False, 'A triangle has sides of 5 cm and 8 cm, with an angle of $120^\\circ$ between them. Find the exact area of the triangle.',
      {'t': 'num', 'a': '10sqrt(3)', 'exact': True}, ROOT, chk=0.5 * 5 * 8 * math.sin(120 * D)),
    I('9.radians', False, 'A sector of a circle has radius 6 cm and angle $\\dfrac{2\\pi}{3}$. Find the exact length of its arc.',
      {'t': 'num', 'a': '4pi', 'exact': True}, PI, chk=6 * 2 * math.pi / 3),
    I('9.radians', False, 'A sector of a circle has radius 5 cm and area 30 cm². Find the angle of the sector, in radians.',
      {'t': 'num', 'a': '2.4'}, chk=2 * 30 / 25),
    # ---------------- 10 Unit circle and identities
    I('10.unitcircle', False, 'Find the exact value of $\\cos\\dfrac{5\\pi}{6}$.',
      {'t': 'num', 'a': '-sqrt(3)/2', 'exact': True, 'wrong': [{'v': 'sqrt(3)/2', 'msg': 'cosine is negative in the second quadrant'}]}, ROOT, chk=math.cos(5 * math.pi / 6)),
    I('10.unitcircle', False, 'Given that $\\sin\\theta=\\dfrac35$ and $\\dfrac{\\pi}{2}<\\theta<\\pi$, find the value of $\\cos\\theta$.',
      {'t': 'num', 'a': '-4/5', 'wrong': [{'v': '4/5', 'msg': 'cosine is negative in the second quadrant'}]}, chk=math.cos(math.pi - math.asin(0.6))),
    I('10.identities', False, 'Given that $\\cos\\theta=\\dfrac13$ and $0<\\theta<\\dfrac{\\pi}{2}$, find the exact value of $\\sin2\\theta$.',
      {'t': 'num', 'a': '4sqrt(2)/9', 'exact': True}, ROOT, chk=math.sin(2 * math.acos(1 / 3))),
    I('10.identities', False, 'Given that $\\sin x=\\dfrac23$, find the exact value of $\\cos2x$.',
      {'t': 'num', 'a': '1/9'}, chk=math.cos(2 * math.asin(2 / 3))),
    # ---------------- 11 Trig functions
    I('11.graphs', False, 'Write down the period of $y=4\\sin(3x)-1$.',
      {'t': 'num', 'a': '2pi/3', 'exact': True, 'wrong': [{'v': '3', 'msg': 'the period is 2π divided by 3'}]}, PI, chk=2 * math.pi / 3),
    I('11.graphs', False, 'The graph of $y=a\\cos x+d$, where $a>0$, has a maximum value of 7 and a minimum value of $-3$. Find the value of $a$.',
      {'t': 'num', 'a': '5', 'wrong': [{'v': '10', 'msg': 'the amplitude is half the distance from the minimum to the maximum'}]}, chk=(7 + 3) / 2),
    I('11.modelling', True, 'The depth of water in a harbour is modelled by $D(t)=3\\cos(0.5t)+8$ metres, where $t$ is the time in hours after midnight. Find the depth at 05:00.',
      {'t': 'num', 'a': num(3 * math.cos(2.5) + 8)}, SF3 + ' Use radians.', chk=3 * math.cos(0.5 * 5) + 8),
    I('11.modelling', True, 'The depth of water in a harbour is modelled by $D(t)=3\\cos(0.5t)+8$ metres, where $t$ is the time in hours after midnight. Find the first time after midnight when the depth is 10 m. Give your answer in hours.',
      {'t': 'num', 'a': num(_harb)}, SF3 + ' Use radians.', chk=_harb),
    I('11.analytic', False, 'Solve $2\\sin x=1$ for $0\\leqslant x\\leqslant2\\pi$.',
      {'t': 'list', 'a': ['pi/6', '5pi/6'], 'exact': True}, LIST + ' ' + PI, chk=[math.pi / 6, 5 * math.pi / 6]),
    I('11.analytic', False, 'Solve $2\\cos^2x-\\cos x-1=0$ for $0\\leqslant x\\leqslant2\\pi$.',
      {'t': 'list', 'a': ['0', '2pi/3', '4pi/3', '2pi'], 'exact': True}, LIST + ' ' + PI, chk=[0, 2 * math.pi / 3, 4 * math.pi / 3, 2 * math.pi]),

    # ---------------- 12 Data
    I('12.boxplots', False, 'Find the interquartile range of the data $3,\\ 5,\\ 6,\\ 8,\\ 9,\\ 11,\\ 12,\\ 15,\\ 20$.',
      {'t': 'num', 'a': '8'}, chk=(12 + 15) / 2 - (5 + 6) / 2),
    I('12.boxplots', False, 'A data set has lower quartile 14 and upper quartile 22. Find the value above which a data value is an outlier.',
      {'t': 'num', 'a': '34'}, chk=22 + 1.5 * 8),
    I('12.cumfreq', False, 'The marks of 80 students are summarised as cumulative frequencies: 8 scored 20 or less, 30 scored 40 or less, 62 scored 60 or less, 76 scored 80 or less and all 80 scored 100 or less. How many students scored more than 60?',
      {'t': 'num', 'a': '18'}, chk=80 - 62),
    I('12.cumfreq', False, 'The marks of 80 students are summarised as cumulative frequencies: 8 scored 20 or less, 30 scored 40 or less, 62 scored 60 or less, 76 scored 80 or less and all 80 scored 100 or less. Assuming the marks are spread evenly within each interval, estimate the median mark.',
      {'t': 'num', 'a': '46.25', 'within': 1.3}, chk=40 + 20 * (40 - 30) / 32),
    I('13.averages', True, 'In 20 football matches, a team scored 0 goals in 4 matches, 1 goal in 7 matches, 2 goals in 5 matches and 3 goals in 4 matches. Find the mean number of goals per match.',
      {'t': 'num', 'a': '1.45', 'wrong': [{'v': '1.5', 'msg': 'found the mean of 0, 1, 2 and 3, not the mean per match'}]}, chk=(7 + 10 + 12) / 20),
    I('13.averages', False, 'A set of data has mean 12 and standard deviation 3. Every value is multiplied by 2 and then 5 is added. Find the new standard deviation.',
      {'t': 'num', 'a': '6', 'wrong': [{'v': '11', 'msg': 'adding 5 to every value does not change the spread'}]}, chk=2 * 3),
    I('13.regression', True, 'For the data $x$: 1, 2, 3, 4, 5 and $y$: 3, 5, 6, 9, 11, find the equation of the regression line of $y$ on $x$.',
      {'t': 'eqn', 'a': 'y=2x+0.8'}, LINE),
    I('13.regression', True, 'For the data $x$: 1, 2, 3, 4, 5 and $y$: 3, 5, 6, 9, 11, find Pearson\'s product-moment correlation coefficient, $r$.',
      {'t': 'num', 'a': num(_reg_r)}, SF3, chk=_reg_r),
    # ---------------- 14 Probability
    I('14.samplespace', False, 'Two fair six-sided dice are rolled. Find the probability that the total score is 9.',
      {'t': 'num', 'a': '1/9'}, chk=sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == 9) / 36),
    I('14.samplespace', False, 'For two events $A$ and $B$, $P(A)=0.5$, $P(B)=0.4$ and $P(A\\cup B)=0.7$. Find $P(A\\cap B)$.',
      {'t': 'num', 'a': '0.2'}, chk=0.5 + 0.4 - 0.7),
    I('14.combined', False, 'Events $A$ and $B$ are independent, with $P(A)=0.3$ and $P(B)=0.6$. Find $P(A\\cup B)$.',
      {'t': 'num', 'a': '0.72', 'wrong': [{'v': '0.9', 'msg': 'A and B are not mutually exclusive: subtract P(A ∩ B)'}]}, chk=0.3 + 0.6 - 0.18),
    I('14.combined', False, 'On any day, the probability that Leo\'s bus is late is 0.2, independently of other days. Find the probability that it is late on exactly one of two days.',
      {'t': 'num', 'a': '0.32', 'wrong': [{'v': '0.16', 'msg': 'the late day could be the first or the second'}]}, chk=2 * 0.2 * 0.8),
    I('14.conditional', False, 'For two events, $P(A)=0.4$, $P(B)=0.5$ and $P(A\\cap B)=0.15$. Find $P(A\\mid B)$.',
      {'t': 'num', 'a': '0.3', 'wrong': [{'v': '0.375', 'msg': 'divided by P(A) instead of P(B)'}]}, chk=0.15 / 0.5),
    I('14.conditional', False, 'In a school, 60% of students study French. Of those who study French, 30% also study Spanish. Of those who do not study French, 50% study Spanish. A student who studies Spanish is chosen at random. Find the probability that they study French.',
      {'t': 'num', 'a': '9/19'}, chk=0.18 / (0.18 + 0.2)),
    # ---------------- 15 DRVs and binomial
    I('15.drv', False, 'A discrete random variable $X$ takes the values 1, 2, 3 and 4 with probabilities 0.1, 0.3, $k$ and 0.2. Find the value of $k$.',
      {'t': 'num', 'a': '0.4'}, chk=1 - 0.1 - 0.3 - 0.2),
    I('15.drv', False, 'A discrete random variable $X$ has $P(X=0)=0.2$, $P(X=1)=0.5$ and $P(X=2)=0.3$. Find $E(X)$.',
      {'t': 'num', 'a': '1.1'}, chk=0.5 + 2 * 0.3),
    I('15.binomial', True, '$X\\sim B(10,\\,0.3)$. Find $P(X=4)$.',
      {'t': 'num', 'a': num(binpdf(10, 0.3, 4))}, SF3, chk=binpdf(10, 0.3, 4)),
    I('15.binomial', True, '$X\\sim B(12,\\,0.25)$. Find $P(X\\geqslant4)$.',
      {'t': 'num', 'a': num(1 - bincdf(12, 0.25, 3)), 'wrong': [{'v': num(1 - bincdf(12, 0.25, 4)), 'sf': True, 'msg': 'found P(X > 4): P(X ⩾ 4) = 1 − P(X ⩽ 3)'}]}, SF3, chk=1 - bincdf(12, 0.25, 3)),
    # ---------------- 16 Normal
    I('16.probabilities', True, '$X\\sim N(50,\\,8^2)$. Find $P(X<60)$.',
      {'t': 'num', 'a': num(normcdf(60, 50, 8))}, SF3, chk=ncdf(1.25)),
    I('16.probabilities', True, '$X\\sim N(20,\\,3^2)$. Find $P(17<X<26)$.',
      {'t': 'num', 'a': num(normcdf(26, 20, 3) - normcdf(17, 20, 3))}, SF3, chk=ncdf(2) - ncdf(-1)),
    I('16.inverse', True, '$X\\sim N(70,\\,5^2)$. Find the value of $k$ for which $P(X<k)=0.9$.',
      {'t': 'num', 'a': num(70 + 5 * invnorm(0.9))}, SF3, chk=70 + 5 * 1.2815515655),
    I('16.inverse', True, 'The heights of some plants are normally distributed with mean 30 cm and standard deviation 4 cm. Find the height that is exceeded by 15% of the plants.',
      {'t': 'num', 'a': num(30 + 4 * invnorm(0.85)), 'wrong': [{'v': num(30 + 4 * invnorm(0.15)), 'sf': True, 'msg': 'found the height that 15% are below'}]}, SF3, chk=30 + 4 * 1.0364333895),
    I('16.unknown', True, '$X\\sim N(\\mu,\\,6^2)$ and $P(X>40)=0.2$. Find $\\mu$.',
      {'t': 'num', 'a': num(40 - 6 * invnorm(0.8))}, SF3, chk=40 - 6 * 0.8416212336),
    I('16.unknown', True, '$X\\sim N(25,\\,\\sigma^2)$ and $P(X<22)=0.3$. Find $\\sigma$.',
      {'t': 'num', 'a': num(-3 / invnorm(0.3))}, SF3, chk=3 / 0.5244005127),

    # ---------------- 17 Differentiation
    I('17.differentiating', False, 'Find $f\'(x)$ for $f(x)=4x^3-\\dfrac{2}{x^2}+5$.',
      {'t': 'expr', 'a': '12x^2+4x^(-3)', 'dom': [0.5, 3]}, FX, dchk=lambda x: 4 * x ** 3 - 2 / x ** 2 + 5),
    I('17.differentiating', False, 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ for $y=\\dfrac{x^2+3}{\\sqrt{x}}$.',
      {'t': 'expr', 'a': '(3/2)x^(1/2)-(3/2)x^(-3/2)', 'dom': [0.5, 3]}, FX, dchk=lambda x: (x * x + 3) / math.sqrt(x)),
    I('17.increasing', False, 'Let $f(x)=x^3-12x$. Find the set of values of $x$ for which $f\'(x)<0$.',
      {'t': 'ineq', 'a': '-2<x<2'}, 'Type an inequality, e.g. −1 < x < 3.'),
    I('17.increasing', False, 'Let $f(x)=x^3-6x^2+5$. Find the set of values of $x$ for which $f\'(x)<0$.',
      {'t': 'ineq', 'a': '0<x<4'}, 'Type an inequality, e.g. −1 < x < 3.'),
    I('17.tangents', False, 'Find the equation of the tangent to $y=x^3-2x$ at the point where $x=2$.',
      {'t': 'eqn', 'a': 'y=10x-16', 'through': [2, 4]}, LINE),
    I('17.tangents', False, 'Find the equation of the normal to $y=x^2+1$ at the point $(1,\\,2)$.',
      {'t': 'eqn', 'a': 'y=-x/2+5/2', 'through': [1, 2]}, LINE),
    I('18.standard', False, 'Find $f\'(x)$ for $f(x)=3e^x-4\\sin x+2\\ln x$.',
      {'t': 'expr', 'a': '3e^x-4cos(x)+2/x', 'dom': [0.5, 3]}, FX, dchk=lambda x: 3 * math.exp(x) - 4 * math.sin(x) + 2 * math.log(x)),
    I('18.standard', False, 'Find the gradient of the curve $y=5\\cos x+x$ at the point where $x=\\dfrac{\\pi}{6}$.',
      {'t': 'num', 'a': '-3/2'}, chk=-5 * math.sin(math.pi / 6) + 1),
    I('18.chain', False, 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ for $y=(3x^2-1)^5$.',
      {'t': 'expr', 'a': '30x(3x^2-1)^4', 'hints': [{'e': '5(3x^2-1)^4', 'msg': 'multiply by the derivative of the inside, 6x'}]}, FX, dchk=lambda x: (3 * x * x - 1) ** 5),
    I('18.chain', False, 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ for $y=\\ln(x^2+5)$.',
      {'t': 'expr', 'a': '2x/(x^2+5)', 'hints': [{'e': '1/(x^2+5)', 'msg': 'multiply by the derivative of the inside, 2x'}]}, FX, dchk=lambda x: math.log(x * x + 5)),
    I('18.productquotient', False, 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ for $y=x^2e^{3x}$.',
      {'t': 'expr', 'a': '2x*e^(3x)+3x^2*e^(3x)', 'dom': [0.2, 1.5]}, FX, dchk=lambda x: x * x * math.exp(3 * x)),
    I('18.productquotient', False, 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ for $y=\\dfrac{x}{x^2+1}$.',
      {'t': 'expr', 'a': '(1-x^2)/(x^2+1)^2'}, FX, dchk=lambda x: x / (x * x + 1)),
    I('18.second', False, 'Find $f\'\'(x)$ for $f(x)=x^4-3x^2+\\ln x$.',
      {'t': 'expr', 'a': '12x^2-6-1/x^2', 'dom': [0.5, 3]}, FX, fx=lambda x: 12 * x * x - 6 - 1 / x ** 2),
    I('18.second', False, 'Find $f\'\'(0)$ for $f(x)=e^{2x}+\\sin x$.',
      {'t': 'num', 'a': '4'}, chk=4 * math.exp(0) - math.sin(0)),
    I('19.maxmin', False, 'Find the coordinates of the local maximum point of the curve $y=x^3-3x^2-9x+2$.',
      {'t': 'point', 'a': '(-1,7)', 'wrong': [{'v': '(3,-25)', 'msg': 'that is the local minimum'}]}, PTS),
    I('19.maxmin', False, 'Find the $x$-coordinate of the stationary point of the curve $y=xe^{-x}$.',
      {'t': 'num', 'a': '1'}, chk=1),
    I('19.inflexion', False, 'Find the $x$-coordinate of the point of inflexion of the curve $y=x^3-6x^2+4x$.',
      {'t': 'num', 'a': '2'}, chk=12 / 6),
    I('19.inflexion', False, 'The graph of $f(x)=x^4-6x^2$ is concave down where $f\'\'(x)<0$. Find the set of values of $x$ for which this happens.',
      {'t': 'ineq', 'a': '-1<x<1'}, 'Type an inequality, e.g. −1 < x < 3.'),
    I('19.optimisation', False, 'A rectangle has a perimeter of 40 cm. Find the greatest possible area of the rectangle.',
      {'t': 'num', 'a': '100'}, chk=max(x * (20 - x) for x in [i / 100 for i in range(2001)])),
    I('19.optimisation', False, 'An open box has a square base of side $x$ cm and a volume of 32 cm³. Its surface area is $S=x^2+\\dfrac{128}{x}$. Find the value of $x$ that makes $S$ a minimum.',
      {'t': 'num', 'a': '4'}, chk=root(lambda x: 2 * x - 128 / x ** 2, 1, 10)),
    # ---------------- 20 Integration
    I('20.indefinite', False, 'Find $\\displaystyle\\int(6x^2-4x+3)\\,\\mathrm{d}x$.',
      {'t': 'expr', 'a': '2x^3-2x^2+3x', 'plusC': True}, PLUSC, ichk=lambda x: 6 * x * x - 4 * x + 3),
    I('20.indefinite', False, 'Given that $f\'(x)=4x-3$ and $f(1)=5$, find $f(x)$.',
      {'t': 'expr', 'a': '2x^2-3x+6', 'hints': [{'e': '2x^2-3x', 'msg': 'use f(1) = 5 to find the constant'}]}, FX, ichk=lambda x: 4 * x - 3, fx1=(1, 5)),
    I('20.inspection', False, 'Find $\\displaystyle\\int(2x+1)^4\\,\\mathrm{d}x$.',
      {'t': 'expr', 'a': '(2x+1)^5/10', 'plusC': True, 'hints': [{'e': '(2x+1)^5/5', 'msg': 'divide by 2 as well, the derivative of 2x + 1'}]}, PLUSC, ichk=lambda x: (2 * x + 1) ** 4),
    I('20.inspection', False, 'Find $\\displaystyle\\int\\frac{x}{x^2+4}\\,\\mathrm{d}x$.',
      {'t': 'expr', 'a': 'ln(x^2+4)/2', 'plusC': True}, PLUSC + ' ' + LN, ichk=lambda x: x / (x * x + 4)),
    I('20.definite', False, 'Find the value of $\\displaystyle\\int_1^3(3x^2-2x)\\,\\mathrm{d}x$.',
      {'t': 'num', 'a': '18'}, chk=integrate(lambda x: 3 * x * x - 2 * x, 1, 3)),
    I('20.definite', False, 'Find the area of the region enclosed by the curve $y=4x-x^2$ and the $x$-axis.',
      {'t': 'num', 'a': '32/3'}, chk=integrate(lambda x: 4 * x - x * x, 0, 4)),
    # ---------------- 21 Kinematics
    I('21.differentiating', False, 'A particle moves in a straight line. Its displacement after $t$ seconds is $s=t^3-9t^2+24t$ metres. Find the times when the particle is at rest.',
      {'t': 'list', 'a': ['2', '4'], 'wrong': [{'v': '0', 'msg': 'found when s = 0, not when v = 0'}]}, LIST, chk=[2, 4]),
    I('21.differentiating', False, 'A particle has velocity $v=4e^{-0.5t}\\text{ m s}^{-1}$. Find its acceleration when $t=0$.',
      {'t': 'num', 'a': '-2'}, chk=-0.5 * 4),
    I('21.integrating', False, 'A particle has velocity $v=6t^2-4t\\text{ m s}^{-1}$. Its displacement is 3 m when $t=0$. Find its displacement $s$ in terms of $t$.',
      {'t': 'expr', 'a': '2t^3-2t^2+3', 'vars': ['t'], 'noX': True, 'hints': [{'e': '2t^3-2t^2', 'msg': 'use s = 3 when t = 0 to find the constant'}]}, 'Type s = ... in terms of t.',
      vx={'t': 1.3}, chk=2 * 1.3 ** 3 - 2 * 1.3 ** 2 + 3),
    I('21.integrating', False, 'A particle starts from rest. Its acceleration is $a=6t+2\\text{ m s}^{-2}$. Find its velocity when $t=3$.',
      {'t': 'num', 'a': '33'}, chk=integrate(lambda t: 6 * t + 2, 0, 3)),
    I('21.distance', False, 'A particle has velocity $v=t^2-4\\text{ m s}^{-1}$ for $0\\leqslant t\\leqslant3$. Find the total distance it travels.',
      {'t': 'num', 'a': '23/3', 'wrong': [{'v': '-3', 'msg': 'found the displacement, not the distance'}]}, chk=integrate(lambda t: abs(t * t - 4), 0, 3, 60000)),
    I('21.distance', True, 'A particle has velocity $v=2\\sin t-1\\text{ m s}^{-1}$ for $0\\leqslant t\\leqslant4$. Find the total distance it travels.',
      {'t': 'num', 'a': num(_dist2)}, SF3 + ' Use radians.', chk=_dist2),
]
