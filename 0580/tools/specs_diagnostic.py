"""0580 Extended diagnostic question bank, version A: two items per skill in 0580/diagnostic/skill-map.json.
New questions in the style of the Cambridge 0580 papers (not copied). build_assess.py checks every answer against
an independent value: 'chk' (a number or list), 'pchk' (a point), 'fx' (the answer's value as a function of x),
'dchk' (the answer is the derivative of this function) or 'vx' (values for other letters, with chk).
calc: True = calculator allowed (Paper 4 style), False = no calculator (Paper 2 style).
Answers worked out on a calculator are given to 12 s.f. and accepted to 3 s.f. by the engine."""
import math
from assess_maths import num, D
from common import PRIMES, SURDS, RAT, EXPANDED, COMPSQ, ONEFRAC

LIST = 'Type all the answers, separated by commas.'
PTS = 'Type a point as (x, y).'
INEQ = 'Type < or >, and <= or >= for ⩽ and ⩾.'
ROOT = 'Type a root like 2sqrt3 or 2√3.'
LINE = 'Type an equation, e.g. y = 2x − 5.'
SF3 = 'Give your answer correct to 3 significant figures.'
DEG = 'Give your answer correct to 1 decimal place (type the number only).'
PI = 'Type π as pi, e.g. 4pi.'
SF = 'Type a power of 10 like 3.2*10^5.'
FX = 'Type your answer in terms of x.'
NUM = 'Type the number only.'
VEC = 'Type a column vector as (x, y), e.g. (3, −4).'
AB = 'Type your answer in terms of a and b, e.g. 2a + b/3.'

SECTIONS = [
    {'id': 'num', 'name': 'Number', 'skills': ['1.types', '1.sets', '2.rules', '2.algebra', '2.standard', '3.fractions', '3.recurring', '4.calculator', '4.bounds',
                                               '5.ratio', '5.rates', '6.change', '6.reverse', '6.interest', '6.growth', '7.simplify', '7.rationalise'],
     'found': ['F1', 'F2'], 'cap': 9, 'keys': ['x2', 'pow', 'sqrt', 'frac', 'br']},
    {'id': 'alg', 'name': 'Algebra', 'skills': ['8.substitution', '8.expanding', '8.factorising', '8.fractions', '9.linear', '9.fractional', '9.simultaneous', '9.subject',
                                                '10.factorising', '10.square', '10.formula', '10.forming', '10.nonlinear', '11.numberline', '11.solving', '11.regions',
                                                '12.linear', '12.nonlinear', '13.direct'],
     'found': ['F3', 'F4'], 'cap': 10, 'keys': ['x2', 'pow', 'sqrt', 'frac', 'br', 'le', 'ge', 'pm']},
    {'id': 'gra', 'name': 'Graphs and functions', 'skills': ['14.speed', '15.tables', '15.sketching', '16.differentiating', '16.tangents', '16.turning',
                                                             '17.notation', '17.inverse', '17.composite', '18.gradient', '18.equations', '18.perpendicular'],
     'found': ['F5'], 'cap': 7, 'keys': ['x2', 'pow', 'sqrt', 'frac', 'br']},
    {'id': 'geo', 'name': 'Geometry and mensuration', 'skills': ['19.symmetry', '19.bearings', '20.similar', '20.areavolume', '21.facts', '21.polygons', '22.angles',
                                                                 '22.chords', '23.units', '23.area', '23.circles', '24.prisms', '24.cones', '24.compound'],
     'found': ['F6'], 'cap': 8, 'keys': ['x2', 'sqrt', 'frac', 'pi', 'br']},
    {'id': 'trig', 'name': 'Trigonometry, transformations and vectors', 'skills': ['25.pythagoras', '25.sohcahtoa', '25.exact', '25.problems', '26.graphs', '26.sine',
                                                                                  '26.cosine', '27.lengths', '27.angles', '28.images', '28.describing', '29.column', '29.geometry'],
     'found': [], 'cap': 7, 'keys': ['x2', 'sqrt', 'frac', 'sin', 'cos', 'tan', 'br']},
    {'id': 'stat', 'name': 'Probability and statistics', 'skills': ['30.single', '30.combined', '30.conditional', '31.averages', '31.scatter', '32.cumulative', '32.histograms'],
     'found': ['F7'], 'cap': 5, 'keys': ['frac', 'br']},
]

PRODUCT = {'re': r'^-?[0-9]*\([^()]+\)\([^()]+\)$', 'msg': 'Right expression, but not written as a product of two brackets.'}
EXPF = {'re': EXPANDED, 'msg': 'Right expression. Now expand the brackets and simplify.'}


def I(skill, calc, q, part, type=None, **chk):
    it = {'skill': skill, 'calc': calc, 'q': q, 'part': part}
    if type:
        it['type'] = type
    it.update(chk)
    return it


# Diagrams (drawn by figs_assess.py) for the n-th item of a skill
FIGS = {('14.speed', 1): 'd-speed', ('20.similar', 2): 'd-parallel', ('21.facts', 1): 'd-line', ('21.facts', 2): 'd-isosceles',
        ('22.angles', 1): 'd-centre', ('22.angles', 2): 'd-cyclic', ('22.chords', 1): 'd-tangent', ('22.chords', 2): 'd-chord',
        ('23.area', 1): 'd-trapezium', ('23.area', 2): 'd-semicircle', ('23.circles', 1): 'd-sector9', ('23.circles', 2): 'd-sector7',
        ('24.prisms', 2): 'd-prism', ('24.cones', 1): 'd-cone', ('24.compound', 1): 'd-cylhemi', ('24.compound', 2): 'd-frustum',
        ('25.sohcahtoa', 1): 'd-soh1', ('25.sohcahtoa', 2): 'd-soh2', ('25.exact', 2): 'd-exact', ('25.problems', 1): 'd-cliff', ('25.problems', 2): 'd-bearing',
        ('26.sine', 1): 'd-sine1', ('26.sine', 2): 'd-sine2', ('26.cosine', 1): 'd-cos1', ('26.cosine', 2): 'd-cos2',
        ('27.lengths', 1): 'd-cuboid', ('27.lengths', 2): 'd-pyramid', ('27.angles', 1): 'd-cuboid', ('27.angles', 2): 'd-pyramid',
        ('28.describing', 1): 'd-enlarge', ('29.geometry', 1): 'd-midpoint', ('29.geometry', 2): 'd-quarter'}


def tab(rows, head=None):
    """A small table in KaTeX: rows is a list of lists of strings."""
    cols = len(rows[0])
    body = r' \\ \hline '.join(' & '.join(r) for r in rows)
    return r'$\begin{array}{|' + 'c|' * cols + r'}\hline ' + body + r' \\ \hline\end{array}$'


# calculator values used below
_calc4 = math.sqrt(17.4 + 3.2 ** 2) / (4.1 - 0.83)
_ci = 2500 * 1.032 ** 6
_car = 18000 * 0.86 ** 4
_sph = (375 / math.pi) ** (1 / 3)
_frus = (36 * 12 - 4 * 4) * math.pi / 3
_lad = math.sqrt(36 - 1.8 ** 2)
_cliff = 45 / math.tan(28 * D)
_north = 12 * math.cos(40 * D)
_sinx = math.asin(0.4) / D
_sr1 = 9 * math.sin(71 * D) / math.sin(52 * D)
_sr2 = math.asin(11 * math.sin(40 * D) / 8) / D
_cr1 = math.acos((36 + 64 - 121) / 96) / D
_area = 0.5 * 8 * 11 * math.sin(35 * D)
_q1 = (7 + math.sqrt(73)) / 6
_q2 = (7 - math.sqrt(73)) / 6

ITEMS = [
    # ---------------- Foundations
    I('F1', False, 'Work out $-7-(-12)\\times2$.',
      {'t': 'num', 'a': '17', 'wrong': [{'v': '10', 'msg': 'worked left to right: multiply before you subtract'}]}, chk=-7 + 24),
    I('F1', False, 'Write $0.040\\,69$ correct to 2 significant figures.',
      {'t': 'num', 'a': '0.041', 'exact': True, 'wrong': [{'v': '0.04', 'msg': 'that is 1 significant figure: zeros at the start do not count'}]}, chk=0.041),
    I('F2', False, 'Work out $\\dfrac34-\\dfrac25$. Give your answer as a fraction.',
      {'t': 'num', 'a': '7/20', 'exact': True, 'wrong': [{'v': '1/1', 'msg': 'subtract after writing both fractions over a common denominator'}]}, chk=0.75 - 0.4),
    I('F2', False, 'Find 35% of 240.',
      {'t': 'num', 'a': '84'}, chk=0.35 * 240),
    I('F3', False, 'Expand and simplify $3(2x-5)-2(x-4)$.',
      {'t': 'expr', 'a': '4x-7', 'form': EXPF}, FX, fx=lambda x: 3 * (2 * x - 5) - 2 * (x - 4)),
    I('F3', False, 'Factorise completely $12x^2-8x$.',
      {'t': 'expr', 'a': '4x(3x-2)', 'form': {'re': r'^4x\(|\)\*?4x$|^-4x\(', 'msg': 'Right expression, but not fully factorised: take out the highest common factor.'}},
      'Type brackets, e.g. 3x(x − 2).', fx=lambda x: 12 * x * x - 8 * x),
    I('F4', False, 'Solve $5x+3=2x-9$.',
      {'t': 'num', 'a': '-4'}, chk=(-9 - 3) / 3),
    I('F4', False, 'Solve $4(x-3)=18$.',
      {'t': 'num', 'a': '15/2'}, chk=18 / 4 + 3),
    I('F5', False, 'Find the coordinates of the midpoint of the line joining $(-3,\\,8)$ and $(5,\\,2)$.',
      {'t': 'point', 'a': '(1,5)'}, PTS, pchk=[1, 5]),
    I('F5', False, 'Find the gradient of the line $2y=6x-5$.',
      {'t': 'num', 'a': '3', 'wrong': [{'v': '6', 'msg': 'divide by 2 first to get y on its own'}]}, chk=3),
    I('F6', False, 'An isosceles triangle has one angle of $40^\\circ$. The other two angles are equal. Find the size of one of the equal angles.',
      {'t': 'num', 'a': '70'}, NUM, chk=(180 - 40) / 2),
    I('F6', True, 'Find the area of a circle with diameter 12 cm.',
      {'t': 'num', 'a': '36pi', 'wrong': [{'v': '144pi', 'msg': 'use the radius, which is half the diameter', 'sf': True}]}, SF3, chk=math.pi * 36),
    I('F7', False, 'Find the median of $7,\\ 3,\\ 9,\\ 4,\\ 12,\\ 8$.',
      {'t': 'num', 'a': '7.5', 'wrong': [{'v': '6.5', 'msg': 'put the numbers in order first'}]}, chk=(7 + 8) / 2),
    I('F7', False, 'A spinner can land on red, blue or green. $P(\\text{red})=0.35$ and $P(\\text{blue})=0.4$. Find $P(\\text{green})$.',
      {'t': 'num', 'a': '0.25'}, chk=1 - 0.75),

    # ---------------- 1 Types of number and sets
    I('1.types', False, 'Write 360 as a product of its prime factors.',
      {'t': 'num', 'a': '2^3*3^2*5', 'form': {'re': PRIMES, 'msg': 'Right value. Now write it as a product of prime factors, e.g. 2^2 × 3.'}},
      'Type powers with ^, e.g. 2^2 × 3.', chk=360),
    I('1.types', False, 'Find the highest common factor (HCF) of 84 and 126.',
      {'t': 'num', 'a': '42', 'wrong': [{'v': '252', 'msg': 'that is the lowest common multiple'}]}, chk=math.gcd(84, 126)),
    I('1.sets', False, '$\\mathscr{E}=\\{1,2,3,\\dots,12\\}$, $A=\\{\\text{multiples of }3\\}$ and $B=\\{\\text{factors of }12\\}$. Find $n(A\\cap B)$.',
      {'t': 'num', 'a': '3'}, chk=len({3, 6, 9, 12} & {1, 2, 3, 4, 6, 12})),
    I('1.sets', False, 'In a class of 30 students, 18 study French, 15 study Spanish and 4 study neither. How many students study both?',
      {'t': 'num', 'a': '7'}, chk=18 + 15 - 26),

    # ---------------- 2 Powers, indices and standard form
    I('2.rules', False, 'Find the value of $\\left(\\dfrac{8}{27}\\right)^{-\\frac23}$.',
      {'t': 'num', 'a': '9/4', 'wrong': [{'v': '4/9', 'msg': 'a negative power means take the reciprocal'}]}, chk=(8 / 27) ** (-2 / 3)),
    I('2.rules', False, 'Find the value of $5^0+4^{-\\frac12}$.',
      {'t': 'num', 'a': '3/2', 'wrong': [{'v': '1/2', 'msg': '5 to the power 0 is 1, not 0'}]}, chk=1 + 4 ** -0.5),
    I('2.algebra', False, 'Simplify $\\left(3x^4y^{-2}\\right)^3$.',
      {'t': 'expr', 'a': '27x^12y^(-6)', 'vars': ['x', 'y'], 'dom': [0.6, 1.4], 'form': {'re': r'^27', 'msg': 'Right expression. Now simplify fully.'}},
      'Type powers with ^, e.g. 2x^5y^(-3) or 2x^5/y^3.', vx={'x': 1.1, 'y': 0.9}, chk=27 * 1.1 ** 12 * 0.9 ** -6),
    I('2.algebra', False, 'Solve $9^x=27$.',
      {'t': 'num', 'a': '3/2', 'wrong': [{'v': '3', 'msg': 'write both sides as powers of 3 first'}]}, chk=math.log(27) / math.log(9)),
    I('2.standard', False, 'Work out $(6\\times10^{5})\\times(4\\times10^{-2})$. Give your answer in standard form.',
      {'t': 'num', 'a': '2.4*10^4', 'form': {'re': r'^[1-9](\.\d+)?\*10\^', 'msg': 'Right value. Now write it in standard form.'}}, SF, chk=6e5 * 4e-2),
    I('2.standard', True, 'Work out $\\dfrac{5.6\\times10^{8}}{1.6\\times10^{-3}}$. Give your answer in standard form.',
      {'t': 'num', 'a': '3.5*10^11', 'form': {'re': r'^[1-9](\.\d+)?\*10\^', 'msg': 'Right value. Now write it in standard form.'}}, SF, chk=5.6e8 / 1.6e-3),

    # ---------------- 3 Fractions and recurring decimals
    I('3.fractions', False, 'Work out $2\\tfrac13\\div1\\tfrac34$. Give your answer as a mixed number in its simplest form.',
      {'t': 'num', 'a': '1 1/3', 'exact': True, 'simplest': True}, 'Type a mixed number like 2 1/5.', chk=(7 / 3) / (7 / 4)),
    I('3.fractions', False, 'Work out $\\dfrac56-\\dfrac14\\times\\dfrac23$. Give your answer as a fraction in its simplest form.',
      {'t': 'num', 'a': '2/3', 'exact': True, 'simplest': True, 'wrong': [{'v': '7/18', 'msg': 'multiply before you subtract'}]}, chk=5 / 6 - 1 / 6),
    I('3.recurring', False, 'Write $0.\\dot4\\dot5$ as a fraction in its simplest form.',
      {'t': 'num', 'a': '5/11', 'exact': True, 'simplest': True, 'wrong': [{'v': '9/20', 'msg': 'that is 0.45 exactly; the digits 45 repeat forever'}]}, chk=45 / 99),
    I('3.recurring', False, 'Write $0.2\\dot7$ as a fraction in its simplest form.',
      {'t': 'num', 'a': '5/18', 'exact': True, 'simplest': True}, chk=25 / 90),

    # ---------------- 4 Estimation and bounds
    I('4.calculator', True, 'Work out $\\dfrac{\\sqrt{17.4+3.2^2}}{4.1-0.83}$. Give your answer correct to 4 significant figures.',
      {'t': 'num', 'a': f'{_calc4:.4g}', 'exact': True}, NUM, chk=float(f'{_calc4:.4g}')),
    I('4.calculator', False, 'By rounding each number to 1 significant figure, estimate the value of $\\dfrac{61.3\\times0.48}{9.87}$.',
      {'t': 'num', 'a': '3'}, chk=60 * 0.5 / 10),
    I('4.bounds', False, 'The length of a pencil is 8.6 cm, correct to 1 decimal place. Write down the lower bound of its length.',
      {'t': 'num', 'a': '8.55', 'wrong': [{'v': '8.1', 'msg': 'to 1 decimal place the bound is half of 0.1 away'}, {'v': '8.5', 'msg': 'to 1 decimal place the bound is half of 0.1 away'}]}, NUM, chk=8.55),
    I('4.bounds', False, 'A rectangle measures 12 cm by 7 cm, both correct to the nearest centimetre. Find the upper bound of its area.',
      {'t': 'num', 'a': '93.75'}, NUM, chk=12.5 * 7.5),

    # ---------------- 5 Ratio and rates
    I('5.ratio', False, '\\$360 is shared in the ratio $2:3:7$. Find the largest share.',
      {'t': 'num', 'a': '210'}, NUM, chk=360 / 12 * 7),
    I('5.ratio', False, 'The ratio of boys to girls in a school club is $4:5$. There are 12 more girls than boys. How many students are in the club?',
      {'t': 'num', 'a': '108'}, chk=12 * 9),
    I('5.rates', False, 'A train travels 210 km in 1 hour 45 minutes. Find its average speed in km/h.',
      {'t': 'num', 'a': '120', 'wrong': [{'v': '144.8275862', 'msg': '1 hour 45 minutes is 1.75 hours, not 1.45', 'sf': True}]}, NUM, chk=210 / 1.75),
    I('5.rates', True, 'A metal block has mass 2.7 kg and volume $340\\text{ cm}^3$. Find its density in $\\text{g/cm}^3$.',
      {'t': 'num', 'a': num(2700 / 340), 'wrong': [{'v': num(2.7 / 340), 'msg': 'change kg to g first', 'sf': True}]}, SF3, chk=2700 / 340),

    # ---------------- 6 Percentages
    I('6.change', True, 'The price of a coat rises from \\$64 to \\$78.40. Find the percentage increase.',
      {'t': 'num', 'a': '22.5', 'wrong': [{'v': num(14.4 / 78.4 * 100), 'msg': 'divide by the original price, not the new one', 'sf': True}]}, NUM, chk=14.4 / 64 * 100),
    I('6.change', False, 'Decrease 480 by 15%.',
      {'t': 'num', 'a': '408', 'wrong': [{'v': '72', 'msg': 'that is the decrease; subtract it from 480'}]}, chk=480 * 0.85),
    I('6.reverse', True, 'In a sale, all prices are reduced by 12%. A jacket costs \\$61.60 in the sale. Find its price before the sale.',
      {'t': 'num', 'a': '70', 'wrong': [{'v': '68.992', 'msg': 'divide by 0.88; adding 12% of the sale price does not undo the decrease'}]}, NUM, chk=61.6 / 0.88),
    I('6.reverse', True, 'The population of a town increased by 8% to 5130. Find the population before the increase.',
      {'t': 'num', 'a': '4750', 'wrong': [{'v': '4719.6', 'msg': 'divide by 1.08 rather than taking 8% off'}]}, chk=5130 / 1.08),
    I('6.interest', True, 'Hana invests \\$2500 at a rate of 3.2% per year compound interest. Find the value of the investment after 6 years. Give your answer to the nearest cent.',
      {'t': 'num', 'a': f'{_ci:.2f}', 'within': 0.006, 'wrong': [{'v': '2980', 'msg': 'that is simple interest; compound interest multiplies by 1.032 each year'}]}, NUM, chk=_ci),
    I('6.interest', False, '\\$800 is invested at $r$% per year simple interest. After 5 years the total interest is \\$140. Find $r$.',
      {'t': 'num', 'a': '3.5'}, chk=140 / (800 * 5) * 100),
    I('6.growth', True, 'A car is worth \\$18 000. Its value decreases by 14% each year. Find its value after 4 years. Give your answer to the nearest dollar.',
      {'t': 'num', 'a': f'{_car:.0f}', 'within': 0.6, 'wrong': [{'v': '7920', 'msg': 'the decrease is 14% of the new value each year, so multiply by 0.86 four times'}]}, NUM, chk=round(_car)),
    I('6.growth', True, 'There are 500 bacteria at the start of an experiment. The number increases by 20% every hour. After how many complete hours will there first be more than 3000 bacteria?',
      {'t': 'num', 'a': '10'}, chk=math.ceil(math.log(6) / math.log(1.2))),

    # ---------------- 7 Surds
    I('7.simplify', False, 'Simplify $\\sqrt{75}+\\sqrt{12}$.',
      {'t': 'num', 'a': '7sqrt(3)', 'exact': True, 'form': {'re': r'^7\*?sqrt\(?3\)?$', 'msg': 'Right value. Now write it in the form k√3.'}}, ROOT, chk=math.sqrt(75) + math.sqrt(12)),
    I('7.simplify', False, 'Expand and simplify $(3+\\sqrt2)(5-\\sqrt2)$.',
      {'t': 'num', 'a': '13+2sqrt(2)', 'exact': True, 'form': {'re': SURDS, 'msg': 'Right value. Now expand and simplify fully.'}}, ROOT, chk=(3 + math.sqrt(2)) * (5 - math.sqrt(2))),
    I('7.rationalise', False, 'Write $\\dfrac{12}{\\sqrt6}$ in the form $k\\sqrt6$.',
      {'t': 'num', 'a': '2sqrt(6)', 'exact': True, 'form': {'re': RAT, 'msg': 'Right value. Now rationalise the denominator.'}}, ROOT, chk=12 / math.sqrt(6)),
    I('7.rationalise', False, 'Write $\\dfrac{4}{3-\\sqrt5}$ in the form $a+b\\sqrt5$.',
      {'t': 'num', 'a': '3+sqrt(5)', 'exact': True, 'form': {'re': RAT, 'msg': 'Right value. Now rationalise the denominator.'}}, ROOT, chk=4 / (3 - math.sqrt(5))),

    # ---------------- 8 Algebraic manipulation
    I('8.substitution', False, 'Find the value of $3a^2-2b$ when $a=-4$ and $b=-5$.',
      {'t': 'num', 'a': '58', 'wrong': [{'v': '-38', 'msg': '(−4)² is positive'}]}, chk=3 * 16 + 10),
    I('8.substitution', False, 'Simplify $5x^2y-3xy^2+2xy^2-x^2y$.',
      {'t': 'expr', 'a': '4x^2*y-x*y^2', 'vars': ['x', 'y']}, 'Type your answer in terms of x and y.', vx={'x': 1.3, 'y': 0.7}, chk=4 * 1.69 * 0.7 - 1.3 * 0.49),
    I('8.expanding', False, 'Expand and simplify $(2x-3)(x+5)$.',
      {'t': 'expr', 'a': '2x^2+7x-15', 'form': EXPF}, FX, fx=lambda x: (2 * x - 3) * (x + 5)),
    I('8.expanding', False, 'Expand and simplify $(x+2)(x-1)(x+3)$.',
      {'t': 'expr', 'a': 'x^3+4x^2+x-6', 'form': EXPF}, FX, fx=lambda x: (x + 2) * (x - 1) * (x + 3)),
    I('8.factorising', False, 'Factorise $3x^2-10x-8$.',
      {'t': 'expr', 'a': '(3x+2)(x-4)', 'form': PRODUCT}, 'Type brackets, e.g. (2x + 1)(x − 3).', fx=lambda x: 3 * x * x - 10 * x - 8),
    I('8.factorising', False, 'Factorise completely $2ax+6ay-bx-3by$.',
      {'t': 'expr', 'a': '(x+3y)(2a-b)', 'vars': ['a', 'b', 'x', 'y'], 'form': PRODUCT}, 'Type brackets, e.g. (a + b)(x − 2y).',
      vx={'a': 1.2, 'b': 0.7, 'x': 1.5, 'y': 0.4}, chk=(1.5 + 1.2) * (2.4 - 0.7)),
    I('8.fractions', False, 'Simplify $\\dfrac{x^2-9}{x^2+x-6}$.',
      {'t': 'expr', 'a': '(x-3)/(x-2)', 'dom': [3.5, 6]}, 'Type a fraction like (x+1)/(x−4).', fx=lambda x: (x * x - 9) / (x * x + x - 6)),
    I('8.fractions', False, 'Write $\\dfrac{3}{x+2}+\\dfrac{2}{x-1}$ as a single fraction in its simplest form.',
      {'t': 'expr', 'a': '(5x+1)/((x+2)(x-1))', 'dom': [2, 5], 'form': {'re': ONEFRAC, 'msg': 'Right expression. Now write it as a single fraction.'}},
      'Type a fraction like (x+3)/((x−1)(x+2)).', fx=lambda x: 3 / (x + 2) + 2 / (x - 1)),

    # ---------------- 9 Linear equations and formulas
    I('9.linear', False, 'Solve $7-3(2x-5)=4x+2$.',
      {'t': 'num', 'a': '2'}, chk=20 / 10),
    I('9.linear', False, 'Solve $5(x+1)=3(2x-4)$.',
      {'t': 'num', 'a': '17'}, chk=17),
    I('9.fractional', False, 'Solve $\\dfrac{2x+1}{3}-\\dfrac{x-2}{4}=2$.',
      {'t': 'num', 'a': '14/5'}, chk=14 / 5),
    I('9.fractional', False, 'Solve $\\dfrac{5}{x-1}=\\dfrac{3}{x+2}$.',
      {'t': 'num', 'a': '-13/2'}, chk=-6.5),
    I('9.simultaneous', False, 'Solve the simultaneous equations.', {'t': 'point', 'a': '(3,-5/2)'}, 'Type your answer as (x, y), e.g. (2, −1).',
      eqs=['3x+2y=4', '5x-4y=25'], pchk=[3, -2.5]),
    I('9.simultaneous', False, 'Solve the simultaneous equations.', {'t': 'point', 'a': '(2,-3)'}, 'Type your answer as (x, y), e.g. (2, −1).',
      eqs=['2x-3y=13', '4x+y=5'], pchk=[2, -3]),
    I('9.subject', False, 'Make $x$ the subject of $y=\\dfrac{3x-2}{5}$.',
      {'t': 'expr', 'a': '(5y+2)/3', 'vars': ['y'], 'noX': True}, 'Type x = ... in terms of y.', vx={'y': 1.7}, chk=(5 * 1.7 + 2) / 3),
    I('9.subject', False, 'Make $x$ the subject of $ax+3=bx-c$.',
      {'t': 'expr', 'a': '(c+3)/(b-a)', 'vars': ['a', 'b', 'c'], 'noX': True, 'dom': [0.5, 1.5]}, 'Type x = ... in terms of a, b and c.',
      vx={'a': 0.6, 'b': 1.4, 'c': 0.9}, chk=(0.9 + 3) / (1.4 - 0.6)),

    # ---------------- 10 Quadratic equations
    I('10.factorising', False, 'Solve $x^2-3x-28=0$.',
      {'t': 'list', 'a': ['7', '-4']}, LIST, chk=[7, -4]),
    I('10.factorising', False, 'Solve $2x^2+5x-12=0$.',
      {'t': 'list', 'a': ['3/2', '-4']}, LIST, chk=[1.5, -4]),
    I('10.square', False, 'Write $x^2-8x+5$ in the form $(x-a)^2-b$.',
      {'t': 'expr', 'a': '(x-4)^2-11', 'form': {'re': COMPSQ, 'msg': 'Right expression, but not in completed-square form.'}}, 'Type it like (x − 3)^2 − 7.', fx=lambda x: x * x - 8 * x + 5),
    I('10.square', False, 'By completing the square, solve $x^2+6x-2=0$. Give your answers in surd form.',
      {'t': 'list', 'a': ['-3+sqrt(11)', '-3-sqrt(11)'], 'exact': True}, LIST + ' ' + ROOT, chk=[-3 + math.sqrt(11), -3 - math.sqrt(11)]),
    I('10.formula', True, 'Solve $3x^2-7x-2=0$. Give your answers correct to 2 decimal places.',
      {'t': 'list', 'a': [f'{_q1:.2f}', f'{_q2:.2f}'], 'exact': True}, LIST, chk=[round(_q1, 2), round(_q2, 2)]),
    I('10.formula', False, 'Solve $x^2+4x-3=0$. Give your answers in surd form.',
      {'t': 'list', 'a': ['-2+sqrt(7)', '-2-sqrt(7)'], 'exact': True}, LIST + ' ' + ROOT, chk=[-2 + math.sqrt(7), -2 - math.sqrt(7)]),
    I('10.forming', False, 'A rectangle has length $(x+5)$ cm and width $(x-2)$ cm. Its area is $60\\text{ cm}^2$. Find the value of $x$.',
      {'t': 'num', 'a': '7', 'wrong': [{'v': '-10', 'msg': 'a width of −12 cm is impossible, so reject x = −10'}]}, chk=7),
    I('10.forming', False, 'The product of two consecutive positive odd numbers is 195. Find the smaller number.',
      {'t': 'num', 'a': '13'}, chk=13),
    I('10.nonlinear', False, 'Solve the simultaneous equations.', {'t': 'points', 'a': ['(3, 4)', '(-4, -3)']}, 'Type both points, e.g. (1, 2), (−3, 5).',
      eqs=['y=x+1', 'x^2+y^2=25']),
    I('10.nonlinear', False, 'The line $y=2x-1$ meets the curve $y=x^2-4x+8$. Find the coordinates of the point where they meet.',
      {'t': 'point', 'a': '(3,5)'}, PTS, pchk=[3, 5]),

    # ---------------- 11 Inequalities
    I('11.numberline', False, 'List all the integers $n$ that satisfy $-3<2n\\leqslant8$.',
      {'t': 'list', 'a': ['-1', '0', '1', '2', '3', '4']}, 'Type the integers, separated by commas.', chk=[-1, 0, 1, 2, 3, 4]),
    I('11.numberline', False, 'Find the largest integer $x$ that satisfies $5x-2<31$.',
      {'t': 'num', 'a': '6'}, chk=6),
    I('11.solving', False, 'Solve $3-2x\\geqslant11$.',
      {'t': 'ineq', 'a': 'x<=-4'}, INEQ),
    I('11.solving', False, 'Solve $\\dfrac{x}{3}+4>2x-1$.',
      {'t': 'ineq', 'a': 'x<3'}, INEQ),
    I('11.regions', False, 'The point $(x,\\,y)$ has integer coordinates and satisfies $y\\geqslant1$, $x\\geqslant0$ and $x+2y\\leqslant8$. Find the largest possible value of $x+y$.',
      {'t': 'num', 'a': '7'}, chk=max(x + y for x in range(0, 9) for y in range(1, 9) if x + 2 * y <= 8)),
    I('11.regions', False, 'The point $(k,\\,3)$ lies in the region $y<2x-5$. Find the smallest integer value of $k$.',
      {'t': 'num', 'a': '5', 'wrong': [{'v': '4', 'msg': 'at k = 4 the point is on the line, not in the region'}]}, chk=min(k for k in range(0, 20) if 3 < 2 * k - 5)),

    # ---------------- 12 Sequences
    I('12.linear', False, 'Find an expression for the $n$th term of the sequence $7,\\ 11,\\ 15,\\ 19,\\ \\dots$',
      {'t': 'expr', 'a': '4n+3', 'vars': ['n'], 'noX': True, 'hints': [{'e': 'n+4', 'msg': 'the term-to-term rule is +4, so the nth term starts 4n'}]}, 'Type your answer in terms of n.', vx={'n': 2.3}, chk=4 * 2.3 + 3),
    I('12.linear', False, 'Find an expression for the $n$th term of the sequence $20,\\ 17,\\ 14,\\ 11,\\ \\dots$',
      {'t': 'expr', 'a': '23-3n', 'vars': ['n'], 'noX': True}, 'Type your answer in terms of n.', vx={'n': 2.3}, chk=23 - 3 * 2.3),
    I('12.nonlinear', False, 'Find an expression for the $n$th term of the sequence $2,\\ 7,\\ 14,\\ 23,\\ 34,\\ \\dots$',
      {'t': 'expr', 'a': 'n^2+2n-1', 'vars': ['n'], 'noX': True}, 'Type your answer in terms of n.', vx={'n': 2.3}, chk=2.3 ** 2 + 4.6 - 1),
    I('12.nonlinear', False, 'Find an expression for the $n$th term of the sequence $3,\\ 6,\\ 12,\\ 24,\\ \\dots$',
      {'t': 'expr', 'a': '3*2^(n-1)', 'vars': ['n'], 'noX': True, 'hints': [{'e': '3n', 'msg': 'the terms double each time, so use a power of 2'}]}, 'Type your answer in terms of n, e.g. 5 × 3^(n−1).', vx={'n': 2.3}, chk=3 * 2 ** 1.3),

    # ---------------- 13 Proportion
    I('13.direct', False, '$y$ is directly proportional to the square of $x$. When $x=2$, $y=12$. Find $y$ when $x=5$.',
      {'t': 'num', 'a': '75', 'wrong': [{'v': '30', 'msg': 'y is proportional to x², not x'}]}, chk=3 * 25),
    I('13.direct', False, '$y$ is inversely proportional to the square root of $x$. When $x=4$, $y=6$. Find $y$ when $x=9$.',
      {'t': 'num', 'a': '4', 'wrong': [{'v': '9', 'msg': 'that is direct proportion; inverse means y = k/√x'}]}, chk=12 / 3),

    # ---------------- 14 Graphs in practical situations
    I('14.speed', False, 'The diagram shows the speed–time graph of a car for the first 20 seconds of its journey. Find the total distance travelled in these 20 seconds.',
      {'t': 'num', 'a': '384', 'wrong': [{'v': '480', 'msg': 'the car was speeding up for the first 8 seconds: use the area under the speed–time graph'}]}, 'Type the number of metres only.', chk=0.5 * 8 * 24 + 12 * 24),
    I('14.speed', False, 'A cyclist slows down at a constant rate from 15 m/s to 6 m/s in 3 seconds. Find the deceleration.',
      {'t': 'num', 'a': '3'}, 'Type the number of m/s² only.', chk=(15 - 6) / 3),

    # ---------------- 15 Graphs of functions
    I('15.tables', False, 'Find the value of $y=x^2-3x+1$ when $x=-2$.',
      {'t': 'num', 'a': '11', 'wrong': [{'v': '3', 'msg': '(−2)² is +4'}]}, chk=4 + 6 + 1),
    I('15.tables', False, 'The graph of $y=x^2-2x-3$ has been drawn. Find the equation of the straight line you should draw on the graph to solve $x^2-4x-1=0$.',
      {'t': 'eqn', 'a': 'y=2x-2'}, LINE),
    I('15.sketching', False, 'Find the $y$-coordinate of the point where the curve $y=(x-2)(x+3)(x-5)$ crosses the $y$-axis.',
      {'t': 'num', 'a': '30'}, chk=(-2) * 3 * (-5)),
    I('15.sketching', False, 'The curve $y=2^x+k$ passes through the point $(0,\\,5)$. Write down the equation of its asymptote.',
      {'t': 'num', 'a': '4', 'wrong': [{'v': '5', 'msg': '2⁰ = 1, so k = 4'}]}, 'Type it like y = 2.', chk=5 - 1),

    # ---------------- 16 Differentiation
    I('16.differentiating', False, 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ when $y=4x^3-5x^2+7x-2$.',
      {'t': 'expr', 'a': '12x^2-10x+7'}, FX, dchk=lambda x: 4 * x ** 3 - 5 * x * x + 7 * x - 2),
    I('16.differentiating', False, 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ when $y=x^2(2x-5)$.',
      {'t': 'expr', 'a': '6x^2-10x'}, FX, dchk=lambda x: x * x * (2 * x - 5)),
    I('16.tangents', False, 'Find the gradient of the curve $y=x^3-4x$ at the point where $x=2$.',
      {'t': 'num', 'a': '8', 'wrong': [{'v': '0', 'msg': 'that is the y-value; differentiate to find the gradient'}]}, chk=3 * 4 - 4),
    I('16.tangents', False, 'Find the equation of the tangent to the curve $y=x^2+3x-1$ at the point where $x=1$.',
      {'t': 'eqn', 'a': 'y=5x-2'}, LINE),
    I('16.turning', False, 'Find the coordinates of the turning point of $y=x^2-6x+11$.',
      {'t': 'point', 'a': '(3,2)'}, PTS, pchk=[3, 2]),
    I('16.turning', False, 'Find the coordinates of the two turning points of $y=x^3-12x+5$.',
      {'t': 'points', 'a': ['(2, -11)', '(-2, 21)']}, 'Type both points, e.g. (1, 2), (−3, 5).'),

    # ---------------- 17 Functions
    I('17.notation', False, '$f(x)=5-2x$. Find $f(-3)$.',
      {'t': 'num', 'a': '11'}, chk=5 + 6),
    I('17.notation', False, '$f(x)=3x-1$. Find $x$ when $f(x)=8$.',
      {'t': 'num', 'a': '3', 'wrong': [{'v': '23', 'msg': 'that is f(8); here f(x) = 8, so solve 3x − 1 = 8'}]}, chk=3),
    I('17.inverse', False, '$f(x)=\\dfrac{2x+5}{3}$. Find $f^{-1}(x)$.',
      {'t': 'expr', 'a': '(3x-5)/2', 'hints': [{'e': '3/(2x+5)', 'msg': 'the inverse is not the reciprocal: rearrange y = (2x + 5)/3 for x'}]}, 'Type f⁻¹(x) = ... in terms of x.', fx=lambda x: (3 * x - 5) / 2),
    I('17.inverse', False, '$g(x)=4-5x$. Find $g^{-1}(9)$.',
      {'t': 'num', 'a': '-1', 'wrong': [{'v': '-41', 'msg': 'that is g(9); the inverse undoes g'}]}, chk=(4 - 9) / 5),
    I('17.composite', False, '$f(x)=2x-3$ and $g(x)=x^2$. Find $fg(x)$.',
      {'t': 'expr', 'a': '2x^2-3', 'hints': [{'e': '(2x-3)^2', 'msg': 'that is gf(x): fg(x) means do g first, then f'}]}, FX, fx=lambda x: 2 * x * x - 3),
    I('17.composite', False, '$f(x)=3x+1$ and $g(x)=x-4$. Solve $gf(x)=12$.',
      {'t': 'num', 'a': '5', 'wrong': [{'v': '23/3', 'msg': 'that solves fg(x) = 12: gf(x) means do f first, then g'}]}, chk=5),

    # ---------------- 18 Coordinate geometry
    I('18.gradient', False, 'Find the length of the line joining $(-2,\\,3)$ and $(4,\\,-5)$.',
      {'t': 'num', 'a': '10'}, chk=math.hypot(6, 8)),
    I('18.gradient', False, 'Find the gradient of the line joining $(-1,\\,7)$ and $(3,\\,-5)$.',
      {'t': 'num', 'a': '-3', 'wrong': [{'v': '-1/3', 'msg': 'gradient is change in y divided by change in x'}]}, chk=-12 / 4),
    I('18.equations', False, 'Find the equation of the line through $(2,\\,-1)$ and $(6,\\,7)$.',
      {'t': 'eqn', 'a': 'y=2x-5'}, LINE),
    I('18.equations', False, 'Find the gradient of the line $3x+2y=12$.',
      {'t': 'num', 'a': '-3/2', 'wrong': [{'v': '3', 'msg': 'rearrange to y = ... first'}]}, chk=-1.5),
    I('18.perpendicular', False, 'Find the equation of the line that is perpendicular to $y=4x-3$ and passes through $(8,\\,1)$.',
      {'t': 'eqn', 'a': 'y=-x/4+3'}, LINE),
    I('18.perpendicular', False, '$A$ is the point $(-2,\\,5)$ and $B$ is the point $(6,\\,1)$. Find the equation of the perpendicular bisector of $AB$.',
      {'t': 'eqn', 'a': 'y=2x-1'}, LINE),

    # ---------------- 19 Geometrical terms and bearings
    I('19.symmetry', False, 'Write down the order of rotational symmetry of a regular hexagon.',
      {'t': 'num', 'a': '6'}, chk=6),
    I('19.symmetry', False, 'A cuboid has a square base and a height that is different from the side of the base. How many planes of symmetry does it have?',
      {'t': 'num', 'a': '5'}, chk=5),
    I('19.bearings', False, 'The bearing of $B$ from $A$ is $064^\\circ$. Find the bearing of $A$ from $B$.',
      {'t': 'num', 'a': '244', 'wrong': [{'v': '296', 'msg': 'add 180° to find the back bearing'}]}, 'Type the number only, e.g. 075.', chk=64 + 180),
    I('19.bearings', False, 'A map has a scale of $1:25\\,000$. Two villages are 7.2 cm apart on the map. Find the actual distance between them in kilometres.',
      {'t': 'num', 'a': '1.8'}, NUM, chk=7.2 * 25000 / 100000),

    # ---------------- 20 Similarity
    I('20.similar', False, 'Two triangles are similar. A side of 6 cm in the smaller triangle corresponds to a side of 15 cm in the larger triangle. Another side of the smaller triangle is 4 cm. Find the corresponding side of the larger triangle.',
      {'t': 'num', 'a': '10'}, NUM, chk=4 * 15 / 6),
    I('20.similar', False, 'In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$, with $DE$ parallel to $BC$. $AD=4$ cm, $DB=6$ cm and $DE=5$ cm. Find $BC$.',
      {'t': 'num', 'a': '12.5', 'wrong': [{'v': '7.5', 'msg': 'compare AD with AB = 10 cm, not with DB'}]}, NUM, chk=5 * 10 / 4),
    I('20.areavolume', False, 'Two mathematically similar cylinders have heights 4 cm and 6 cm. The volume of the smaller cylinder is $64\\text{ cm}^3$. Find the volume of the larger cylinder.',
      {'t': 'num', 'a': '216', 'wrong': [{'v': '96', 'msg': 'for volumes, cube the length scale factor'}, {'v': '144', 'msg': 'for volumes, cube the length scale factor'}]}, NUM, chk=64 * 1.5 ** 3),
    I('20.areavolume', True, 'Two mathematically similar bottles have surface areas $180\\text{ cm}^2$ and $405\\text{ cm}^2$. The smaller bottle is 12 cm tall. Find the height of the larger bottle.',
      {'t': 'num', 'a': '18', 'wrong': [{'v': '27', 'msg': 'the area scale factor is the square of the length scale factor'}]}, NUM, chk=12 * math.sqrt(405 / 180)),

    # ---------------- 21 Angles and polygons
    I('21.facts', False, 'Two angles on a straight line are $(3x+20)^\\circ$ and $(2x+10)^\\circ$. Find $x$.',
      {'t': 'num', 'a': '30'}, chk=150 / 5),
    I('21.facts', False, 'In triangle $ABC$, $AB=AC$ and angle $BAC=48^\\circ$. Find angle $ABC$.',
      {'t': 'num', 'a': '66', 'wrong': [{'v': '48', 'msg': 'the equal angles are at B and C, opposite the equal sides'}]}, NUM, chk=(180 - 48) / 2),
    I('21.polygons', False, 'Each interior angle of a regular polygon is $156^\\circ$. How many sides does the polygon have?',
      {'t': 'num', 'a': '15'}, chk=360 / 24),
    I('21.polygons', False, 'Find the sum of the interior angles of an octagon.',
      {'t': 'num', 'a': '1080', 'wrong': [{'v': '1440', 'msg': 'the sum is (n − 2) × 180°'}]}, NUM, chk=6 * 180),

    # ---------------- 22 Circle theorems
    I('22.angles', False, '$A$, $B$ and $C$ are points on a circle with centre $O$. $B$ is on the major arc $AC$. Angle $AOC=124^\\circ$. Find angle $ABC$.',
      {'t': 'num', 'a': '62', 'wrong': [{'v': '248', 'msg': 'the angle at the centre is twice the angle at the circumference'}]}, NUM, chk=124 / 2),
    I('22.angles', False, '$ABCD$ is a cyclic quadrilateral. Angle $DAB=3x^\\circ$ and angle $BCD=(x+40)^\\circ$. Find $x$.',
      {'t': 'num', 'a': '35', 'wrong': [{'v': '20', 'msg': 'opposite angles in a cyclic quadrilateral add to 180°, they are not equal'}]}, chk=140 / 4),
    I('22.chords', False, '$PT$ is a tangent to a circle with centre $O$ at the point $T$. Angle $TOP=52^\\circ$. Find angle $OPT$.',
      {'t': 'num', 'a': '38'}, NUM, chk=180 - 90 - 52),
    I('22.chords', False, 'A chord of length 16 cm is 6 cm from the centre of a circle. Find the radius of the circle.',
      {'t': 'num', 'a': '10', 'wrong': [{'v': num(math.hypot(16, 6)), 'msg': 'the perpendicular from the centre bisects the chord, so use half of 16', 'sf': True}]}, NUM, chk=math.hypot(8, 6)),

    # ---------------- 23 Area, perimeter and circles
    I('23.units', False, 'Change $3.5\\text{ m}^2$ into $\\text{cm}^2$.',
      {'t': 'num', 'a': '35000', 'wrong': [{'v': '350', 'msg': '1 m² is 100 × 100 = 10 000 cm²'}]}, NUM, chk=3.5 * 10000),
    I('23.units', False, 'Change $0.6\\text{ m}^3$ into $\\text{cm}^3$.',
      {'t': 'num', 'a': '600000', 'wrong': [{'v': '6000', 'msg': '1 m³ is 100 × 100 × 100 cm³'}, {'v': '60', 'msg': '1 m³ is 100 × 100 × 100 cm³'}]}, NUM, chk=0.6 * 1e6),
    I('23.area', False, 'A trapezium has parallel sides of 7 cm and 11 cm. The perpendicular distance between them is 5 cm. Find the area of the trapezium.',
      {'t': 'num', 'a': '45', 'wrong': [{'v': '90', 'msg': 'the area is half the sum of the parallel sides times the height'}]}, NUM, chk=0.5 * 18 * 5),
    I('23.area', True, 'A shape is made from a rectangle 12 cm by 8 cm with a semicircle of diameter 8 cm joined to one of the 8 cm sides. Find the area of the shape.',
      {'t': 'num', 'a': num(96 + 8 * math.pi), 'wrong': [{'v': num(96 + 32 * math.pi), 'msg': 'the radius of the semicircle is 4 cm', 'sf': True}]}, SF3, chk=96 + 8 * math.pi),
    I('23.circles', False, 'A sector of a circle has radius 9 cm and angle $80^\\circ$. Find the arc length. Give your answer in terms of $\\pi$.',
      {'t': 'num', 'a': '4pi', 'exact': True}, PI, chk=2 * math.pi * 9 * 80 / 360),
    I('23.circles', True, 'A sector of a circle has radius 7 cm and angle $135^\\circ$. Find the perimeter of the sector.',
      {'t': 'num', 'a': num(14 + 2 * math.pi * 7 * 135 / 360), 'wrong': [{'v': num(2 * math.pi * 7 * 135 / 360), 'msg': 'that is the arc only: add the two radii', 'sf': True}]}, SF3, chk=14 + 2 * math.pi * 7 * 135 / 360),

    # ---------------- 24 Surface area and volume
    I('24.prisms', True, 'A solid cylinder has radius 5 cm and height 12 cm. Find its total surface area.',
      {'t': 'num', 'a': '170pi', 'wrong': [{'v': '120pi', 'msg': 'add the areas of the two circular ends', 'sf': True}, {'v': '300pi', 'msg': 'that is the volume', 'sf': True}]}, SF3, chk=2 * math.pi * 25 + 2 * math.pi * 5 * 12),
    I('24.prisms', False, 'A prism has a cross-section that is a right-angled triangle with shorter sides 6 cm and 8 cm. The prism is 15 cm long. Find its volume.',
      {'t': 'num', 'a': '360', 'wrong': [{'v': '720', 'msg': 'the area of the triangle is ½ × 6 × 8'}]}, NUM, chk=24 * 15),
    I('24.cones', True, 'A cone has base radius 6 cm and perpendicular height 8 cm. Find its curved surface area.',
      {'t': 'num', 'a': '60pi', 'wrong': [{'v': '48pi', 'msg': 'use the slant height, not the perpendicular height', 'sf': True}]}, SF3, chk=math.pi * 6 * 10),
    I('24.cones', True, 'A sphere has volume $500\\text{ cm}^3$. Find its radius.',
      {'t': 'num', 'a': num(_sph)}, SF3, chk=_sph),
    I('24.compound', True, 'A solid is made from a cylinder of radius 3 cm and height 10 cm, with a hemisphere of radius 3 cm on top. Find the volume of the solid.',
      {'t': 'num', 'a': '108pi', 'wrong': [{'v': '126pi', 'msg': 'a hemisphere is half a sphere', 'sf': True}]}, SF3, chk=math.pi * 9 * 10 + 2 / 3 * math.pi * 27),
    I('24.compound', True, 'A cone has base radius 6 cm and height 12 cm. A small cone of height 4 cm is cut off the top, leaving a frustum. Find the volume of the frustum.',
      {'t': 'num', 'a': num(_frus)}, SF3, chk=_frus),

    # ---------------- 25 Pythagoras and right-angled trigonometry
    I('25.pythagoras', True, 'A right-angled triangle has hypotenuse 13.5 cm and one other side 8.1 cm. Find the length of the third side.',
      {'t': 'num', 'a': '10.8', 'wrong': [{'v': num(math.hypot(13.5, 8.1)), 'msg': 'the hypotenuse is the longest side, so subtract the squares', 'sf': True}]}, SF3, chk=math.sqrt(13.5 ** 2 - 8.1 ** 2)),
    I('25.pythagoras', True, 'A 6 m ladder leans against a vertical wall. The foot of the ladder is 1.8 m from the wall on horizontal ground. How far up the wall does the ladder reach?',
      {'t': 'num', 'a': num(_lad)}, SF3, chk=_lad),
    I('25.sohcahtoa', True, 'Triangle $ABC$ has a right angle at $B$. $AB=7.2$ cm and $BC=5.4$ cm. Find angle $BAC$.',
      {'t': 'num', 'a': num(math.atan(0.75) / D)}, DEG, chk=math.atan(5.4 / 7.2) / D),
    I('25.sohcahtoa', True, 'Triangle $ABC$ has a right angle at $C$. $AB=15$ cm and angle $BAC=38^\\circ$. Find $BC$.',
      {'t': 'num', 'a': num(15 * math.sin(38 * D)), 'wrong': [{'v': num(15 * math.cos(38 * D)), 'msg': 'BC is opposite the 38° angle: use sine', 'sf': True}]}, SF3, chk=15 * math.sin(38 * D)),
    I('25.exact', False, 'Find the exact value of $\\sin60^\\circ\\times\\tan30^\\circ$.',
      {'t': 'num', 'a': '1/2', 'exact': True}, chk=math.sin(60 * D) * math.tan(30 * D)),
    I('25.exact', False, 'Triangle $ABC$ has a right angle at $B$. Angle $BAC=60^\\circ$ and $AC=8$ cm. Find the exact length of $BC$.',
      {'t': 'num', 'a': '4sqrt(3)', 'exact': True}, ROOT, chk=8 * math.sin(60 * D)),
    I('25.problems', True, 'From the top of a vertical cliff 45 m high, the angle of depression of a boat is $28^\\circ$. Find the horizontal distance from the foot of the cliff to the boat.',
      {'t': 'num', 'a': num(_cliff), 'wrong': [{'v': num(45 * math.tan(28 * D)), 'msg': 'the cliff is opposite the angle of elevation from the boat: divide by tan 28°', 'sf': True}]}, SF3, chk=_cliff),
    I('25.problems', True, 'A ship sails 12 km on a bearing of $040^\\circ$. How far north of its starting point is it?',
      {'t': 'num', 'a': num(_north), 'wrong': [{'v': num(12 * math.sin(40 * D)), 'msg': 'that is how far east: the bearing is measured from north', 'sf': True}]}, SF3, chk=_north),

    # ---------------- 26 Trigonometric graphs, sine and cosine rules
    I('26.graphs', True, 'Solve $\\sin x=0.4$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.',
      {'t': 'list', 'a': [num(_sinx), num(180 - _sinx)]}, LIST + ' Give each answer correct to 1 decimal place.', chk=[_sinx, 180 - _sinx]),
    I('26.graphs', False, 'Solve $2\\cos x+1=0$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.',
      {'t': 'list', 'a': ['120', '240']}, LIST, chk=[120, 240]),
    I('26.sine', True, 'In triangle $ABC$, angle $A=52^\\circ$, angle $B=71^\\circ$ and $BC=9$ cm. Find $AC$.',
      {'t': 'num', 'a': num(_sr1)}, SF3, chk=_sr1),
    I('26.sine', True, 'In triangle $ABC$, $AB=11$ cm, $BC=8$ cm and angle $A=40^\\circ$. Angle $C$ is acute. Find angle $C$.',
      {'t': 'num', 'a': num(_sr2)}, DEG, chk=_sr2),
    I('26.cosine', True, 'A triangle has sides 6 cm, 8 cm and 11 cm. Find the largest angle of the triangle.',
      {'t': 'num', 'a': num(_cr1)}, DEG, chk=_cr1),
    I('26.cosine', True, 'Triangle $PQR$ has $PQ=8$ cm, $PR=11$ cm and angle $QPR=35^\\circ$. Find the area of the triangle.',
      {'t': 'num', 'a': num(_area), 'wrong': [{'v': num(_area * 2), 'msg': 'the area is ½ab sin C', 'sf': True}]}, SF3, chk=_area),

    # ---------------- 27 3D
    I('27.lengths', True, 'The diagram shows a cuboid measuring 8 cm by 5 cm by 4 cm. Find the length of the diagonal $AG$.',
      {'t': 'num', 'a': num(math.sqrt(105))}, SF3, chk=math.sqrt(64 + 25 + 16)),
    I('27.lengths', True, 'The pyramid $VABCD$ has a square base of side 6 cm. Its vertex $V$ is 9 cm vertically above the centre of the base. Find the length of the sloping edge $VA$.',
      {'t': 'num', 'a': num(math.sqrt(99))}, SF3, chk=math.sqrt(18 + 81)),
    I('27.angles', True, 'The diagram shows a cuboid with base 8 cm by 5 cm and height 4 cm. Find the angle between the diagonal $AG$ and the base $ABCD$.',
      {'t': 'num', 'a': num(math.atan(4 / math.sqrt(89)) / D)}, DEG, chk=math.atan2(4, math.sqrt(89)) / D),
    I('27.angles', True, 'The pyramid $VABCD$ has a square base of side 6 cm. Its vertex $V$ is 9 cm vertically above the centre of the base. Find the angle between the edge $VA$ and the base.',
      {'t': 'num', 'a': num(math.atan(9 / math.sqrt(18)) / D)}, DEG, chk=math.atan2(9, math.sqrt(18)) / D),

    # ---------------- 28 Transformations
    I('28.images', False, 'The point $(3,\\,-2)$ is reflected in the line $y=x$. Find the coordinates of its image.',
      {'t': 'point', 'a': '(-2,3)'}, PTS, pchk=[-2, 3]),
    I('28.images', False, 'The point $(4,\\,1)$ is rotated $90^\\circ$ anticlockwise about the origin. Find the coordinates of its image.',
      {'t': 'point', 'a': '(-1,4)'}, PTS, pchk=[-1, 4]),
    I('28.describing', False, 'The diagram shows triangles $P$ and $Q$. $Q$ is an enlargement of $P$ with scale factor 2. Find the centre of enlargement.',
      {'t': 'point', 'a': '(1,0)'}, PTS, pchk=[1, 0]),
    I('28.describing', False, 'A translation maps the point $(2,\\,5)$ to $(-1,\\,9)$. Find the vector of the translation.',
      {'t': 'vec', 'a': '(-3, 4)'}, VEC, chk=[-3, 4]),

    # ---------------- 29 Vectors
    I('29.column', False, '$\\mathbf a=\\begin{pmatrix}3\\\\-4\\end{pmatrix}$ and $\\mathbf b=\\begin{pmatrix}-1\\\\2\\end{pmatrix}$. Find $2\\mathbf a-3\\mathbf b$.',
      {'t': 'vec', 'a': '(9, -14)'}, VEC, chk=[9, -14]),
    I('29.column', False, 'Find the magnitude of $\\begin{pmatrix}5\\\\-12\\end{pmatrix}$.',
      {'t': 'num', 'a': '13'}, chk=13),
    I('29.geometry', False, '$\\overrightarrow{OA}=\\mathbf a$ and $\\overrightarrow{OB}=\\mathbf b$. $M$ is the midpoint of $AB$. Find $\\overrightarrow{OM}$ in terms of $\\mathbf a$ and $\\mathbf b$.',
      {'t': 'expr', 'a': '(a+b)/2', 'vars': ['a', 'b'], 'noX': True, 'hints': [{'e': '(b-a)/2', 'msg': 'that is AM; add OA to get OM'}]}, AB, vx={'a': 1.3, 'b': 0.4}, chk=0.85),
    I('29.geometry', False, '$\\overrightarrow{OA}=\\mathbf a$ and $\\overrightarrow{OB}=\\mathbf b$. $P$ is on $AB$ with $AP:PB=1:3$. Find $\\overrightarrow{OP}$ in terms of $\\mathbf a$ and $\\mathbf b$.',
      {'t': 'expr', 'a': '3a/4+b/4', 'vars': ['a', 'b'], 'noX': True}, AB, vx={'a': 1.3, 'b': 0.4}, chk=0.75 * 1.3 + 0.1),

    # ---------------- 30 Probability
    I('30.single', False, 'The probability that Omar wins a game is 0.15. He plays the game 60 times. Find the number of times he is expected to win.',
      {'t': 'num', 'a': '9'}, chk=0.15 * 60),
    I('30.single', False, 'A bag holds red, blue and green counters in the ratio $2:3:5$. A counter is taken at random. Find the probability that it is not blue.',
      {'t': 'num', 'a': '7/10'}, chk=0.7),
    I('30.combined', False, 'Two fair six-sided dice are rolled. Find the probability that the total score is 9.',
      {'t': 'num', 'a': '1/9'}, chk=4 / 36),
    I('30.combined', False, 'A bag holds 5 red and 3 blue counters. Two counters are taken at random without replacement. Find the probability that they are different colours.',
      {'t': 'num', 'a': '15/28', 'wrong': [{'v': '15/56', 'msg': 'red then blue OR blue then red: there are two ways'}, {'v': '15/32', 'msg': 'the first counter is not replaced'}]}, chk=2 * 5 / 8 * 3 / 7),
    I('30.conditional', False, 'In a group of 40 students, 25 play tennis, 18 play golf and 7 play both. A student who plays tennis is chosen at random. Find the probability that this student also plays golf.',
      {'t': 'num', 'a': '7/25', 'wrong': [{'v': '7/40', 'msg': 'choose only from the 25 who play tennis'}, {'v': '7/18', 'msg': 'choose only from the 25 who play tennis'}]}, chk=7 / 25),
    I('30.conditional', False, 'Of 50 people, 30 are adults. 12 of the adults and 8 of the children wear glasses. A person who wears glasses is chosen at random. Find the probability that this person is an adult.',
      {'t': 'num', 'a': '3/5', 'wrong': [{'v': '2/5', 'msg': 'that is 12 out of 30 adults; choose only from the 20 who wear glasses'}]}, chk=12 / 20),

    # ---------------- 31 Averages, charts and scatter diagrams
    I('31.averages', False, 'The mean of five numbers is 14. Four of the numbers are 9, 12, 16 and 20. Find the fifth number.',
      {'t': 'num', 'a': '13'}, chk=70 - 57),
    I('31.averages', True, 'The table shows the times, $t$ minutes, that 20 students spent on homework. Calculate an estimate of the mean time. ' +
      tab([['\\text{Time }(t)', '0<t\\leqslant10', '10<t\\leqslant20', '20<t\\leqslant30', '30<t\\leqslant50'], ['\\text{Frequency}', '4', '9', '5', '2']]),
      {'t': 'num', 'a': '18', 'wrong': [{'v': '5', 'msg': 'that is the mean frequency: multiply each midpoint by its frequency'}]}, NUM, chk=(5 * 4 + 15 * 9 + 25 * 5 + 40 * 2) / 20),
    I('31.scatter', False, 'In a survey, 15 of the 72 students chose football. The results are shown in a pie chart. Find the angle of the sector for football.',
      {'t': 'num', 'a': '75'}, NUM, chk=15 / 72 * 360),
    I('31.scatter', False, 'A line of best fit on a scatter diagram passes through $(10,\\,62)$ and $(30,\\,42)$. Use the line to estimate $y$ when $x=22$.',
      {'t': 'num', 'a': '50'}, chk=62 - 12),

    # ---------------- 32 Cumulative frequency and histograms
    I('32.cumulative', False, 'The cumulative frequency table shows the masses, $m$ grams, of 80 apples. How many apples have a mass of more than 30 g? ' +
      tab([['m\\leqslant10', 'm\\leqslant20', 'm\\leqslant30', 'm\\leqslant40', 'm\\leqslant50'], ['8', '26', '51', '70', '80']]),
      {'t': 'num', 'a': '29', 'wrong': [{'v': '51', 'msg': '51 apples have a mass of 30 g or less'}]}, chk=80 - 51),
    I('32.cumulative', False, 'A cumulative frequency curve is drawn for 80 values. At what cumulative frequency should you read across to estimate the upper quartile?',
      {'t': 'num', 'a': '60'}, chk=0.75 * 80),
    I('32.histograms', False, 'In a histogram, the class $10<h\\leqslant25$ has frequency 36. Find the frequency density for this class.',
      {'t': 'num', 'a': '2.4', 'wrong': [{'v': '5/12', 'msg': 'frequency density is frequency divided by class width'}]}, chk=36 / 15),
    I('32.histograms', False, 'In a histogram, the bar for $20<t\\leqslant30$ has height 3.2 and the bar for $30<t\\leqslant50$ has height 1.5. Find the total frequency for these two classes.',
      {'t': 'num', 'a': '62', 'wrong': [{'v': '4.7', 'msg': 'the heights are frequency densities: multiply each by its class width'}]}, chk=3.2 * 10 + 1.5 * 20),
]

_n = {}
for _it in ITEMS:
    _n[_it['skill']] = _n.get(_it['skill'], 0) + 1
    if (_it['skill'], _n[_it['skill']]) in FIGS:
        _it['fig'] = FIGS[(_it['skill'], _n[_it['skill']])]
