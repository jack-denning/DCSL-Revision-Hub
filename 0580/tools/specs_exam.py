"""0580 Extended exam-style papers, version A. New questions in the style of the Cambridge papers (not copied).
Like the real Extended papers: 100 marks and 2 hours each.
Paper 2: no calculator. Paper 4: calculator. The topic spread follows topic-weights.json (20 past papers):
P2 leans on algebra (8), indices (2), coordinate geometry (18), vectors (29), number (1, 3), surds (7), probability (30)
and transformations (28); P4 on trigonometry (26), percentages (6), statistics (31), algebra (8, 9), functions (17),
mensuration (23, 24) and graphs (15).
The mock papers (set 'mock') cover everything except Topic 16 (differentiation).
Each part: l, q, marks, skill (diagnostic/skill-map.json), part (engine), show (LaTeX answer), optional type
(a key of TYPING) and a check (see build_assess.py)."""
import math
from assess_maths import num, D, root
from common import PRIMES, SURDS, RAT, EXPANDED, COMPSQ, ONEFRAC

TYPING = {
    'list': 'Type all the answers, separated by commas.',
    'ineq': 'Type < or >, and <= or >= for ⩽ and ⩾.',
    'point': 'Type a point as (x, y).',
    'points': 'Type all the points, e.g. (1, 2), (−3, 5).',
    'line': 'Type an equation, e.g. y = 2x − 5.',
    'sf': 'Give your answer correct to 3 significant figures.',
    'deg': 'Give your answer correct to 1 decimal place (type the number only).',
    'dp2': 'Give your answers correct to 2 decimal places.',
    'money': 'Give your answer to the nearest cent (type the number only).',
    'x': 'Type your answer in terms of x.',
    'exact': 'Give an exact answer, e.g. 2sqrt3 or 3 + sqrt5.',
    'pi': 'Give your answer in terms of π. Type π as pi.',
    'vec': 'Type a column vector as (x, y), e.g. (3, −4).',
    'ab': 'Type your answer in terms of a and b, e.g. 2a + b/3.',
    'ac': 'Type your answer in terms of a and c, e.g. 2a + c/3.',
    'pq': 'Type your answer in terms of p and q, e.g. 2p + q/3.',
    'n': 'Type your answer in terms of n.',
    'sform': 'Type a power of 10 like 3.2*10^5.',
    'mixed': 'Type a mixed number like 2 1/5.',
    'pf': 'Type powers with ^, e.g. 2^2 × 3.',
    'num': 'Type the number only.',
}

EXPF = {'re': EXPANDED, 'msg': 'Right expression. Now expand the brackets and simplify.'}
PROD = {'re': r'^-?[0-9]*\([^()]+\)\([^()]+\)$', 'msg': 'Right expression, but not written as a product of two brackets.'}
STD = {'re': r'^-?[1-9](\.\d+)?\*10\^', 'msg': 'Right value. Now write it in standard form.'}


def P(l, q, marks, skill, part, show, type=None, **chk):
    d = {'l': l, 'q': q, 'marks': marks, 'skill': skill, 'part': part, 'show': show}
    if type:
        d['type'] = type
    d.update(chk)
    return d


def Q(n, parts, stem=None, fig=None):
    d = {'n': n, 'parts': parts}
    if stem:
        d['stem'] = stem
    if fig:
        d['fig'] = fig
    return d


def tab(rows):
    cols = len(rows[0])
    body = r' \\ \hline '.join(' & '.join(r) for r in rows)
    return r'$\begin{array}{|' + 'c|' * cols + r'}\hline ' + body + r' \\ \hline\end{array}$'


# ======================================================================== Paper 2A (no calculator)
P2A = {
    'id': 'P2A', 'paper': 2, 'version': 'A', 'calc': False, 'title': 'Paper 2', 'time': '2 hours', 'minutes': 120, 'total': 100,
    'questions': [
        Q(1, [
            P('a', 'Work out $0.3^2$.', 1, '3.fractions', {'t': 'num', 'a': '0.09', 'wrong': [{'v': '0.9', 'msg': '0.3 × 0.3 = 0.09'}, {'v': '0.6', 'msg': 'squaring is not doubling'}]}, '0.09', chk=0.09),
            P('b', 'Work out $1.2\\div0.04$.', 1, '3.fractions', {'t': 'num', 'a': '30', 'wrong': [{'v': '3', 'msg': 'check the place value: 120 ÷ 4'}]}, '30', chk=30)]),
        Q(2, [
            P('a', 'Write 252 as a product of its prime factors.', 2, '1.types', {'t': 'num', 'a': '2^2*3^2*7', 'form': {'re': PRIMES, 'msg': 'Right value. Now write it as a product of prime factors.'}}, '2^2\\times3^2\\times7', 'pf', chk=252),
            P('b', 'Find the lowest common multiple (LCM) of 252 and 120.', 2, '1.types', {'t': 'num', 'a': '2520', 'wrong': [{'v': '12', 'msg': 'that is the HCF'}]}, '2520', chk=252 * 120 // math.gcd(252, 120))]),
        Q(3, [
            P('a', 'Find $n(A\\cap B)$.', 1, '1.sets', {'t': 'num', 'a': '5'}, '5', chk=len({2, 3, 5, 7, 11, 13} & {1, 3, 5, 7, 9, 11, 13, 15})),
            P('b', "Find $n(A'\\cap B')$.", 2, '1.sets', {'t': 'num', 'a': '6'}, '6', chk=len(set(range(1, 16)) - {2, 3, 5, 7, 11, 13} - {1, 3, 5, 7, 9, 11, 13, 15}))],
          stem='$\\mathscr{E}=\\{\\text{integers from 1 to 15}\\}$, $A=\\{\\text{prime numbers}\\}$ and $B=\\{\\text{odd numbers}\\}$.'),
        Q(4, [
            P('a', 'Simplify $3a\\times4ab$.', 1, '2.algebra', {'t': 'expr', 'a': '12a^2*b', 'vars': ['a', 'b'], 'noX': True}, '12a^2b', vx={'a': 1.3, 'b': 0.7}, chk=12 * 1.69 * 0.7),
            P('b', 'Simplify $\\left(x^5\\right)^3\\div x^7$.', 1, '2.algebra', {'t': 'expr', 'a': 'x^8', 'dom': [0.5, 2], 'form': {'re': r'^x\^\(?8\)?$', 'msg': 'Right expression. Now simplify fully.'}}, 'x^8', 'x', fx=lambda x: x ** 8),
            P('c', 'Find the value of $16^{\\frac34}$.', 1, '2.rules', {'t': 'num', 'a': '8', 'wrong': [{'v': '12', 'msg': 'the fractional power means a root then a power, not a multiplication'}]}, '8', chk=16 ** 0.75),
            P('d', 'Find the value of $\\left(\\dfrac19\\right)^{-\\frac12}$.', 1, '2.rules', {'t': 'num', 'a': '3', 'wrong': [{'v': '1/3', 'msg': 'a negative power means take the reciprocal'}]}, '3', chk=(1 / 9) ** -0.5)]),
        Q(5, [
            P('a', 'Write $0.000\\,506$ in standard form.', 1, '2.standard', {'t': 'num', 'a': '5.06*10^(-4)', 'form': STD}, '5.06\\times10^{-4}', 'sform', chk=0.000506),
            P('b', 'Work out $(3\\times10^{4})\\times(5\\times10^{-7})$. Give your answer in standard form.', 2, '2.standard', {'t': 'num', 'a': '1.5*10^(-2)', 'form': STD}, '1.5\\times10^{-2}', 'sform', chk=3e4 * 5e-7)]),
        Q(6, [
            P('', 'Work out $3\\tfrac12-1\\tfrac45$. Give your answer as a mixed number in its simplest form.', 3, '3.fractions', {'t': 'num', 'a': '1 7/10', 'exact': True, 'simplest': True}, '1\\tfrac{7}{10}', 'mixed', chk=3.5 - 1.8)]),
        Q(7, [
            P('', 'Write the recurring decimal $0.1\\dot3\\dot6$ as a fraction in its simplest form.', 3, '3.recurring', {'t': 'num', 'a': '3/22', 'exact': True, 'simplest': True}, '\\dfrac{3}{22}', chk=0.1 + 36 / 990)]),
        Q(8, [
            P('a', 'Expand and simplify $(2x-5)^2$.', 2, '8.expanding', {'t': 'expr', 'a': '4x^2-20x+25', 'form': EXPF, 'hints': [{'e': '4x^2+25', 'msg': 'write (2x − 5)(2x − 5) and expand both brackets'}]}, '4x^2-20x+25', 'x', fx=lambda x: (2 * x - 5) ** 2),
            P('b', 'Factorise completely $6x^2y-15xy^2$.', 2, '8.factorising', {'t': 'expr', 'a': '3xy(2x-5y)', 'vars': ['x', 'y'], 'form': {'re': r'^-?3xy\(|\)\*?3xy$', 'msg': 'Right expression, but not fully factorised.'}}, '3xy(2x-5y)', vx={'x': 1.3, 'y': 0.4}, chk=6 * 1.69 * 0.4 - 15 * 1.3 * 0.16),
            P('c', 'Factorise $2x^2+x-15$.', 2, '8.factorising', {'t': 'expr', 'a': '(2x-5)(x+3)', 'form': PROD}, '(2x-5)(x+3)', fx=lambda x: 2 * x * x + x - 15),
            P('d', 'Simplify $\\dfrac{x^2-4x}{x^2-16}$.', 3, '8.fractions', {'t': 'expr', 'a': 'x/(x+4)', 'dom': [5, 8]}, '\\dfrac{x}{x+4}', 'x', fx=lambda x: (x * x - 4 * x) / (x * x - 16))]),
        Q(9, [
            P('a', 'Solve $5(2x-3)=3x+6$.', 2, '9.linear', {'t': 'num', 'a': '3'}, 'x=3', chk=21 / 7),
            P('b', 'Make $r$ the subject of the formula $V=\\tfrac13\\pi r^2h$.', 3, '9.subject', {'t': 'expr', 'a': 'sqrt(3V/(pi*h))', 'vars': ['V', 'h'], 'noX': True, 'dom': [1, 4]}, 'r=\\sqrt{\\dfrac{3V}{\\pi h}}', vx={'V': 2.3, 'h': 1.7}, chk=math.sqrt(3 * 2.3 / (math.pi * 1.7))),
            P('c', 'Solve the simultaneous equations $3x+4y=5$ and $2x-3y=9$.', 3, '9.simultaneous', {'t': 'point', 'a': '(3,-1)'}, 'x=3,\\ y=-1', 'point', pchk=[3, -1])]),
        Q(10, [
            P('a', 'Solve $x^2+2x-15=0$.', 3, '10.factorising', {'t': 'list', 'a': ['3', '-5']}, 'x=3,\\ x=-5', 'list', chk=[3, -5]),
            P('b', 'Write $x^2-10x+7$ in the form $(x-a)^2-b$.', 2, '10.square', {'t': 'expr', 'a': '(x-5)^2-18', 'form': {'re': COMPSQ, 'msg': 'Right expression, but not in completed-square form.'}}, '(x-5)^2-18', fx=lambda x: x * x - 10 * x + 7)]),
        Q(11, [
            P('a', 'Simplify $\\sqrt{50}-\\sqrt8$.', 2, '7.simplify', {'t': 'num', 'a': '3sqrt(2)', 'exact': True, 'form': {'re': r'^3\*?sqrt\(?2\)?$', 'msg': 'Right value. Now write it in the form k√2.'}}, '3\\sqrt2', 'exact', chk=math.sqrt(50) - math.sqrt(8)),
            P('b', 'Rationalise the denominator and simplify $\\dfrac{6}{2+\\sqrt3}$.', 3, '7.rationalise', {'t': 'num', 'a': '12-6sqrt(3)', 'exact': True, 'form': {'re': RAT, 'msg': 'Right value. Now rationalise the denominator.'}}, '12-6\\sqrt3', 'exact', chk=6 / (2 + math.sqrt(3)))]),
        Q(12, [
            P('a', 'One counter is taken at random. Find the probability that it is not green.', 1, '30.single', {'t': 'num', 'a': '3/4'}, '\\dfrac{9}{12}=\\dfrac34', chk=9 / 12),
            P('b', 'Two counters are taken at random, without replacement. Find the probability that both are blue.', 3, '30.combined', {'t': 'num', 'a': '5/33', 'wrong': [{'v': '25/144', 'msg': 'the first counter is not replaced'}]}, '\\dfrac{5}{12}\\times\\dfrac{4}{11}=\\dfrac{5}{33}', chk=5 / 12 * 4 / 11),
            P('c', 'Leila takes a counter at random, notes its colour and puts it back. She does this 60 times. Find the expected number of times she takes a red counter.', 1, '30.single', {'t': 'num', 'a': '20'}, '20', chk=60 * 4 / 12)],
          stem='A bag contains 4 red counters, 5 blue counters and 3 green counters.'),
        Q(13, [
            P('a', 'Find the coordinates of the midpoint of $AB$.', 2, '18.gradient', {'t': 'point', 'a': '(2,-2)'}, '(2,\\,-2)', 'point', pchk=[2, -2]),
            P('b', 'Find the gradient of $AB$.', 2, '18.gradient', {'t': 'num', 'a': '-2', 'wrong': [{'v': '-1/2', 'msg': 'gradient is change in y ÷ change in x'}]}, '-2', chk=-12 / 6),
            P('c', 'Find the equation of the perpendicular bisector of $AB$.', 3, '18.perpendicular', {'t': 'eqn', 'a': 'y=x/2-3'}, 'y=\\tfrac12x-3', 'line'),
            P('d', 'Find the length of $AB$. Give your answer in the form $k\\sqrt5$.', 2, '18.gradient', {'t': 'num', 'a': '6sqrt(5)', 'exact': True, 'form': {'re': r'^6\*?sqrt\(?5\)?$', 'msg': 'Right value. Now write it in the form k√5.'}}, '6\\sqrt5', 'exact', chk=math.hypot(6, 12))],
          stem='$A$ is the point $(-1,\\,4)$ and $B$ is the point $(5,\\,-8)$.'),
        Q(14, [
            P('a', 'Find $3\\mathbf p-2\\mathbf q$.', 2, '29.column', {'t': 'vec', 'a': '(8, -17)'}, '\\begin{pmatrix}8\\\\-17\\end{pmatrix}', 'vec', chk=[8, -17]),
            P('b', 'Find $|\\mathbf p+\\mathbf q|$. Give your answer as a surd.', 2, '29.column', {'t': 'num', 'a': 'sqrt(2)', 'exact': True}, '\\sqrt2', 'exact', chk=math.sqrt(2))],
          stem='$\\mathbf p=\\begin{pmatrix}2\\\\-3\\end{pmatrix}$ and $\\mathbf q=\\begin{pmatrix}-1\\\\4\\end{pmatrix}$.'),
        Q(15, [
            P('a', 'Find $\\overrightarrow{OB}$ in terms of $\\mathbf a$ and $\\mathbf c$.', 1, '29.geometry', {'t': 'expr', 'a': 'a+c', 'vars': ['a', 'c'], 'noX': True}, '\\mathbf a+\\mathbf c', 'ac', vx={'a': 1.3, 'c': 0.4}, chk=1.7),
            P('b', 'Find $\\overrightarrow{OM}$ in terms of $\\mathbf a$ and $\\mathbf c$.', 1, '29.geometry', {'t': 'expr', 'a': 'a+c/2', 'vars': ['a', 'c'], 'noX': True}, '\\mathbf a+\\tfrac12\\mathbf c', 'ac', vx={'a': 1.3, 'c': 0.4}, chk=1.5),
            P('c', 'Find $\\overrightarrow{MN}$ in terms of $\\mathbf a$ and $\\mathbf c$. Give your answer in its simplest form.', 3, '29.geometry', {'t': 'expr', 'a': '-a/3+c/6', 'vars': ['a', 'c'], 'noX': True, 'hints': [{'e': 'a/3-c/6', 'msg': 'that is NM: MN = ON − OM'}]}, '-\\tfrac13\\mathbf a+\\tfrac16\\mathbf c', 'ac', vx={'a': 1.3, 'c': 0.4}, chk=-1.3 / 3 + 0.4 / 6)],
          stem='$OABC$ is a parallelogram. $\\overrightarrow{OA}=\\mathbf a$ and $\\overrightarrow{OC}=\\mathbf c$. $M$ is the midpoint of $AB$. $N$ is the point on $OB$ such that $ON:NB=2:1$.'),
        Q(16, [
            P('a', 'Triangle $T$ is reflected in the line $x=-1$. Find the coordinates of the vertices of the image.', 2, '28.images', {'t': 'points', 'a': ['(-3, 1)', '(-6, 1)', '(-3, 3)']}, '(-3,1),\\ (-6,1),\\ (-3,3)', 'points'),
            P('b', 'Triangle $T$ is rotated $90^\\circ$ clockwise about the origin. Find the coordinates of the vertices of the image.', 2, '28.images', {'t': 'points', 'a': ['(1, -1)', '(1, -4)', '(3, -1)']}, '(1,-1),\\ (1,-4),\\ (3,-1)', 'points'),
            P('c', 'Triangle $T$ is enlarged with scale factor $-\\tfrac12$ and centre $(1,\\,1)$. Find the coordinates of the vertices of the image.', 2, '28.images', {'t': 'points', 'a': ['(1, 1)', '(-0.5, 1)', '(1, 0)']}, '(1,1),\\ (-\\tfrac12,1),\\ (1,0)', 'points')],
          stem='The diagram shows triangle $T$ on a coordinate grid.'),
        Q(17, [
            P('a', 'Each interior angle of a regular polygon is 5 times its exterior angle. Find the number of sides of the polygon.', 3, '21.polygons', {'t': 'num', 'a': '12'}, '12', chk=360 / 30),
            P('b', '$A$, $B$, $C$ and $D$ lie on a circle. Angle $ABC=104^\\circ$. Find angle $ADC$.', 1, '22.angles', {'t': 'num', 'a': '76'}, '76^\\circ', 'num', chk=180 - 104),
            P('c', '$PA$ and $PB$ are tangents from $P$ to a circle with centre $O$. Angle $APB=48^\\circ$. Find angle $AOB$.', 2, '22.chords', {'t': 'num', 'a': '132', 'wrong': [{'v': '96', 'msg': 'the tangents meet the radii at 90°: the angles in quadrilateral OAPB add to 360°'}]}, '132^\\circ', 'num', chk=360 - 90 - 90 - 48)]),
        Q(18, [
            P('a', 'A sector of a circle has radius 6 cm and angle $150^\\circ$. Find the area of the sector.', 2, '23.circles', {'t': 'num', 'a': '15pi', 'exact': True}, '15\\pi\\text{ cm}^2', 'pi', chk=math.pi * 36 * 150 / 360),
            P('b', 'A solid cone has base radius 3 cm and slant height 5 cm. Find its total surface area.', 2, '24.cones', {'t': 'num', 'a': '24pi', 'exact': True, 'wrong': [{'v': '15pi', 'msg': 'add the area of the circular base'}]}, '24\\pi\\text{ cm}^2', 'pi', chk=math.pi * 3 * 5 + math.pi * 9),
            P('c', 'Find the volume of a sphere with radius 3 cm.', 2, '24.cones', {'t': 'num', 'a': '36pi', 'exact': True}, '36\\pi\\text{ cm}^3', 'pi', chk=4 / 3 * math.pi * 27)],
          stem='Give each answer in terms of $\\pi$.'),
        Q(19, [
            P('a', 'Triangle $ABC$ has a right angle at $B$. Angle $BAC=30^\\circ$ and $AC=12$ cm. Find the exact length of $AB$.', 2, '25.exact', {'t': 'num', 'a': '6sqrt(3)', 'exact': True}, '6\\sqrt3\\text{ cm}', 'exact', chk=12 * math.cos(30 * D)),
            P('b', 'Solve $\\sin x=\\dfrac{\\sqrt3}{2}$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.', 2, '26.graphs', {'t': 'list', 'a': ['60', '120'], 'wrong': [{'v': '60', 'msg': 'there is a second solution: sin(180° − x) = sin x'}]}, '60^\\circ,\\ 120^\\circ', 'list', chk=[60, 120])]),
        Q(20, [
            P('a', 'Find $f(-2)$.', 1, '17.notation', {'t': 'num', 'a': '-8'}, '-8', chk=3 * -2 - 2),
            P('b', 'Find $f^{-1}(x)$.', 2, '17.inverse', {'t': 'expr', 'a': '(x+2)/3'}, 'f^{-1}(x)=\\dfrac{x+2}{3}', 'x', fx=lambda x: (x + 2) / 3),
            P('c', 'Find $gf(x)$. Give your answer in the form $ax^2+bx+c$.', 3, '17.composite', {'t': 'expr', 'a': '9x^2-12x+5', 'form': EXPF, 'hints': [{'e': '3x^2+1', 'msg': 'that is fg(x): gf(x) means do f first'}]}, '9x^2-12x+5', 'x', fx=lambda x: (3 * x - 2) ** 2 + 1)],
          stem='$f(x)=3x-2$ and $g(x)=x^2+1$.'),
        Q(21, [
            P('a', 'Find $\\dfrac{\\mathrm dy}{\\mathrm dx}$.', 2, '16.differentiating', {'t': 'expr', 'a': '3x^2-12x+9'}, '3x^2-12x+9', 'x', dchk=lambda x: x ** 3 - 6 * x * x + 9 * x + 1),
            P('b', 'Find the coordinates of the two turning points of the curve.', 4, '16.turning', {'t': 'points', 'a': ['(1, 5)', '(3, 1)']}, '(1,\\,5)\\text{ and }(3,\\,1)', 'points')],
          stem='A curve has equation $y=x^3-6x^2+9x+1$.'),
        Q(22, [
            P('a', 'Find an expression for the $n$th term of the sequence $5,\\ 9,\\ 13,\\ 17,\\ \\dots$', 2, '12.linear', {'t': 'expr', 'a': '4n+1', 'vars': ['n'], 'noX': True}, '4n+1', 'n', vx={'n': 2.3}, chk=4 * 2.3 + 1),
            P('b', 'Find an expression for the $n$th term of the sequence $3,\\ 8,\\ 15,\\ 24,\\ \\dots$', 2, '12.nonlinear', {'t': 'expr', 'a': 'n^2+2n', 'vars': ['n'], 'noX': True}, 'n^2+2n', 'n', vx={'n': 2.3}, chk=2.3 ** 2 + 4.6)]),
        Q(23, [
            P('a', 'Calculate the mean score.', 3, '31.averages', {'t': 'num', 'a': '2.65', 'wrong': [{'v': '2.5', 'msg': 'that is the mean of the scores 1 to 4: use the frequencies'}]}, '2.65', chk=(3 + 10 + 24 + 16) / 20),
            P('b', 'Find the median score.', 1, '31.averages', {'t': 'num', 'a': '3'}, '3', chk=3)],
          stem='The table shows the scores of 20 students in a quiz. ' + tab([['\\text{Score}', '1', '2', '3', '4'], ['\\text{Frequency}', '3', '5', '8', '4']])),
        Q(24, [
            P('a', 'Solve $7-2x<3x+22$.', 2, '11.solving', {'t': 'ineq', 'a': 'x>-3'}, 'x>-3', 'ineq'),
            P('b', 'List the integers $n$ that satisfy $-3<n\\leqslant2$.', 1, '11.numberline', {'t': 'list', 'a': ['-2', '-1', '0', '1', '2']}, '-2,\\,-1,\\,0,\\,1,\\,2', 'list', chk=[-2, -1, 0, 1, 2])]),
        Q(25, [
            P('', '$y$ is inversely proportional to $x^2$. When $x=2$, $y=9$. Find $y$ when $x=6$.', 3, '13.direct', {'t': 'num', 'a': '1', 'wrong': [{'v': '3', 'msg': 'y is inversely proportional to x², not x'}]}, 'y=1', chk=36 / 36)]),
        Q(26, [
            P('', 'Solve $8^x=4^{x+1}$.', 2, '2.algebra', {'t': 'num', 'a': '2'}, 'x=2', chk=2)]),
        Q(27, [
            P('', 'Two mathematically similar solids have surface areas $16\\text{ cm}^2$ and $36\\text{ cm}^2$. The volume of the smaller solid is $40\\text{ cm}^3$. Find the volume of the larger solid.', 3, '20.areavolume',
              {'t': 'num', 'a': '135', 'wrong': [{'v': '90', 'msg': 'that uses the area scale factor: the volume scale factor is (3/2)³'}]}, '135\\text{ cm}^3', 'num', chk=40 * 1.5 ** 3)]),
        Q(28, [
            P('a', 'Find the height of the bar for the class $0<t\\leqslant10$.', 1, '32.histograms', {'t': 'num', 'a': '1.5'}, '1.5', chk=15 / 10),
            P('b', 'The bar for the class $10<t\\leqslant30$ has height 0.8. Find the frequency for this class.', 1, '32.histograms', {'t': 'num', 'a': '16'}, '16', chk=0.8 * 20)],
          stem='In a histogram of times, $t$ minutes, the class $0<t\\leqslant10$ has frequency 15.'),
        Q(29, [
            P('', 'After a 20% increase, the price of a bicycle is \\$84. Find the price before the increase.', 2, '6.reverse', {'t': 'num', 'a': '70', 'wrong': [{'v': '67.2', 'msg': 'divide by 1.2: taking 20% off the new price does not undo the increase'}]}, '\\$70', 'num', chk=84 / 1.2)]),
    ]}

# ======================================================================== Paper 4A (calculator)
_ci = 615 * 1.025 ** 4
_dep = 1200 * 0.88 ** 3
_q1, _q2 = (5 + math.sqrt(57)) / 4, (5 - math.sqrt(57)) / 4
_bc = math.sqrt(9.2 ** 2 + 12.5 ** 2 - 2 * 9.2 * 12.5 * math.cos(64 * D))
_areaABC = 0.5 * 9.2 * 12.5 * math.sin(64 * D)
_angB = math.asin(12.5 * math.sin(64 * D) / _bc) / D
_tanx = math.atan(2 / 3) / D
_ag = math.sqrt(144 + 25 + 49)
_aga = math.atan(7 / 13) / D
_pr = math.hypot(8, 5)
_brg = 70 + math.atan(5 / 8) / D
P4A = {
    'id': 'P4A', 'paper': 4, 'version': 'A', 'calc': True, 'title': 'Paper 4', 'time': '2 hours', 'minutes': 120, 'total': 100,
    'questions': [
        Q(1, [
            P('a', 'Find the amount Sofia receives.', 2, '5.ratio', {'t': 'num', 'a': '600'}, '\\$600', 'num', chk=1350 * 4 / 9),
            P('b', 'Kenji spends 18% of his share. Find how much he spends.', 1, '6.change', {'t': 'num', 'a': '135'}, '\\$135', 'num', chk=0.18 * 750),
            P('c', 'Kenji spends 18% of his share and invests the rest at 2.5% per year compound interest. Find the value of his investment after 4 years.', 3, '6.interest', {'t': 'num', 'a': f'{_ci:.2f}', 'within': 0.006, 'wrong': [{'v': '676.5', 'msg': 'that is simple interest'}]}, f'\\${_ci:.2f}', 'money', chk=_ci, rel=1e-4)],
          stem='Sofia and Kenji share \\$1350 in the ratio $4:5$.'),
        Q(2, [
            P('a', 'In a sale, the price of a laptop is reduced by 30% to \\$840. Find the price before the sale.', 2, '6.reverse', {'t': 'num', 'a': '1200', 'wrong': [{'v': '1092', 'msg': 'divide by 0.7 to undo a 30% reduction'}]}, '\\$1200', 'num', chk=840 / 0.7),
            P('b', 'A different laptop costs \\$1200. Its value falls by 12% each year. Find its value after 3 years.', 2, '6.growth', {'t': 'num', 'a': f'{_dep:.2f}', 'within': 0.006}, f'\\${_dep:.2f}', 'money', chk=_dep, rel=1e-4),
            P('c', 'After how many complete years will the value of this laptop first be less than \\$500?', 2, '6.growth', {'t': 'num', 'a': '7'}, '7', chk=math.ceil(math.log(500 / 1200) / math.log(0.88)))]),
        Q(3, [
            P('a', 'Find the acceleration during the first 8 seconds.', 1, '14.speed', {'t': 'num', 'a': '2.5'}, '2.5\\text{ m/s}^2', 'num', chk=20 / 8),
            P('b', 'Find the total distance travelled.', 3, '14.speed', {'t': 'num', 'a': '800'}, '800\\text{ m}', 'num', chk=0.5 * 8 * 20 + 30 * 20 + 0.5 * 12 * 20),
            P('c', 'Find the average speed for the whole journey.', 1, '5.rates', {'t': 'num', 'a': '16'}, '16\\text{ m/s}', 'num', chk=800 / 50)],
          stem='The diagram shows the speed–time graph of a car\'s journey.'),
        Q(4, [
            P('a', 'Find the upper bound of the perimeter of the rectangle.', 2, '4.bounds', {'t': 'num', 'a': '28.4'}, '28.4\\text{ cm}', 'num', chk=2 * (8.45 + 5.75)),
            P('b', 'Find the lower bound of the area of the rectangle.', 2, '4.bounds', {'t': 'num', 'a': '47.1775'}, '47.1775\\text{ cm}^2', 'num', chk=8.35 * 5.65)],
          stem='A rectangle measures 8.4 cm by 5.7 cm, each correct to 1 decimal place.'),
        Q(5, [
            P('a', 'Calculate an estimate of the mean mass.', 4, '31.averages', {'t': 'num', 'a': '62.2'}, '62.2\\text{ g}', 'num', chk=(45 * 6 + 55 * 14 + 65 * 22 + 80 * 8) / 50),
            P('b', 'In a histogram of this data, find the height of the bar for the class $70<m\\leqslant90$.', 2, '32.histograms', {'t': 'num', 'a': '0.4', 'wrong': [{'v': '8', 'msg': 'the height is the frequency density: frequency ÷ class width'}]}, '0.4', chk=8 / 20),
            P('c', 'Two of the eggs are chosen at random, without replacement. Find the probability that both have a mass of more than 70 g.', 3, '30.combined', {'t': 'num', 'a': '4/175', 'wrong': [{'v': '16/625', 'msg': 'the first egg is not replaced'}]}, '\\dfrac{8}{50}\\times\\dfrac{7}{49}=\\dfrac{4}{175}', chk=8 / 50 * 7 / 49)],
          stem='The table shows the masses, $m$ grams, of 50 eggs. ' + tab([['\\text{Mass }(m)', '40<m\\leqslant50', '50<m\\leqslant60', '60<m\\leqslant70', '70<m\\leqslant90'], ['\\text{Frequency}', '6', '14', '22', '8']])),
        Q(6, [
            P('a', 'Solve $\\dfrac{x+3}{4}-\\dfrac{2x-1}{3}=1$.', 3, '9.fractional', {'t': 'num', 'a': '1/5'}, 'x=\\tfrac15', chk=0.2),
            P('b', 'Solve $2x^2-5x-4=0$. Give your answers correct to 2 decimal places.', 3, '10.formula', {'t': 'list', 'a': [f'{_q1:.2f}', f'{_q2:.2f}'], 'exact': True}, f'{_q1:.2f},\\ {_q2:.2f}', 'dp2', chk=[round(_q1, 2), round(_q2, 2)]),
            P('c', 'Make $x$ the subject of $y=\\dfrac{x+a}{x-2}$.', 4, '9.subject', {'t': 'expr', 'a': '(a+2y)/(y-1)', 'vars': ['a', 'y'], 'noX': True, 'dom': [2, 4]}, 'x=\\dfrac{a+2y}{y-1}', vx={'a': 1.3, 'y': 2.4}, chk=(1.3 + 4.8) / 1.4)]),
        Q(7, [
            P('a', 'Find $fg(1)$.', 2, '17.composite', {'t': 'num', 'a': '4', 'wrong': [{'v': '5', 'msg': 'that is gf(1): fg(1) means do g first'}]}, '4', chk=2 ** (3 * 1 - 1)),
            P('b', 'Find $g^{-1}(x)$.', 2, '17.inverse', {'t': 'expr', 'a': '(x+1)/3'}, 'g^{-1}(x)=\\dfrac{x+1}{3}', 'x', fx=lambda x: (x + 1) / 3),
            P('c', 'Solve $gh(x)=11$.', 3, '17.composite', {'t': 'list', 'a': ['2', '-2']}, 'x=\\pm2', 'list', chk=[2, -2])],
          stem='$f(x)=2^x$, $g(x)=3x-1$ and $h(x)=x^2$.'),
        Q(8, [
            P('a', 'Find the value of $y$ when $x=-1.5$.', 1, '15.tables', {'t': 'num', 'a': '2.125'}, '2.125', chk=(-1.5) ** 3 + 4.5 + 1),
            P('b', 'Find $\\dfrac{\\mathrm dy}{\\mathrm dx}$.', 2, '16.differentiating', {'t': 'expr', 'a': '3x^2-3'}, '3x^2-3', 'x', dchk=lambda x: x ** 3 - 3 * x + 1),
            P('c', 'Find the coordinates of the two turning points.', 3, '16.turning', {'t': 'points', 'a': ['(-1, 3)', '(1, -1)']}, '(-1,\\,3)\\text{ and }(1,\\,-1)', 'points'),
            P('d', 'Use your answers to write down how many solutions the equation $x^3-3x+1=0$ has.', 1, '15.sketching', {'t': 'num', 'a': '3'}, '3', chk=3)],
          stem='A curve has equation $y=x^3-3x+1$.'),
        Q(9, [
            P('a', 'Find the value of $a$.', 1, '15.sketching', {'t': 'num', 'a': '80'}, 'a=80', chk=80),
            P('b', 'Find the value of $b$.', 2, '6.growth', {'t': 'num', 'a': '0.8'}, 'b=0.8', chk=math.sqrt(51.2 / 80))],
          stem='The temperature, $T\\,^\\circ$C, of a drink $x$ minutes after it is made is given by $T=a\\times b^x$. When $x=0$, $T=80$. When $x=2$, $T=51.2$.'),
        Q(10, [
            P('a', 'Calculate $BC$.', 3, '26.cosine', {'t': 'num', 'a': num(_bc)}, f'{_bc:.3g}\\text{{ cm}}', 'sf', chk=_bc),
            P('b', 'Calculate the area of triangle $ABC$.', 2, '26.cosine', {'t': 'num', 'a': num(_areaABC)}, f'{_areaABC:.3g}\\text{{ cm}}^2', 'sf', chk=_areaABC),
            P('c', 'Calculate angle $ABC$. It is an acute angle.', 3, '26.sine', {'t': 'num', 'a': num(_angB)}, f'{_angB:.1f}^\\circ', 'deg', chk=_angB)],
          stem='In triangle $ABC$, $AB=9.2$ cm, $AC=12.5$ cm and angle $BAC=64^\\circ$.'),
        Q(11, [
            P('', 'Solve $3\\tan x+2=0$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.', 3, '26.graphs', {'t': 'list', 'a': [num(180 - _tanx), num(360 - _tanx)]}, f'{180 - _tanx:.1f}^\\circ,\\ {360 - _tanx:.1f}^\\circ', 'list', chk=[180 - _tanx, 360 - _tanx])]),
        Q(12, [
            P('a', 'Calculate the length $AG$.', 2, '27.lengths', {'t': 'num', 'a': num(_ag)}, f'{_ag:.3g}\\text{{ cm}}', 'sf', chk=_ag),
            P('b', 'Calculate the angle between $AG$ and the base $ABCD$.', 3, '27.angles', {'t': 'num', 'a': num(_aga)}, f'{_aga:.1f}^\\circ', 'deg', chk=_aga)],
          stem='$ABCDEFGH$ is a cuboid with base $ABCD$. $AB=12$ cm, $BC=5$ cm and the height $CG=7$ cm.'),
        Q(13, [
            P('a', 'A solid metal sphere of radius 6 cm is melted down and made into a cylinder of radius 4 cm. Find the height of the cylinder.', 3, '24.compound', {'t': 'num', 'a': '18'}, '18\\text{ cm}', 'num', chk=(4 / 3 * 216) / 16),
            P('b', 'Find the arc length of a sector of radius 15 cm and angle $108^\\circ$.', 2, '23.circles', {'t': 'num', 'a': '9pi'}, f'{9 * math.pi:.3g}\\text{{ cm}}', 'sf', chk=2 * math.pi * 15 * 108 / 360),
            P('c', 'Find the total surface area of a solid hemisphere of radius 5 cm.', 2, '24.cones', {'t': 'num', 'a': '75pi', 'wrong': [{'v': '50pi', 'msg': 'add the flat circular face', 'sf': True}]}, f'{75 * math.pi:.4g}\\text{{ cm}}^2', 'sf', chk=3 * math.pi * 25)]),
        Q(14, [
            P('', 'Two mathematically similar jugs have capacities 1.6 litres and 5.4 litres. The smaller jug is 18 cm tall. Find the height of the larger jug.', 3, '20.areavolume', {'t': 'num', 'a': '27', 'wrong': [{'v': '60.75', 'msg': 'capacities use the volume scale factor: take the cube root to find the length scale factor'}]}, '27\\text{ cm}', 'num', chk=18 * (5.4 / 1.6) ** (1 / 3))]),
        Q(15, [
            P('a', 'Find an expression for the $n$th term of the sequence $5,\\ 15,\\ 45,\\ 135,\\ \\dots$', 2, '12.nonlinear', {'t': 'expr', 'a': '5*3^(n-1)', 'vars': ['n'], 'noX': True}, '5\\times3^{n-1}', 'n', vx={'n': 2.3}, chk=5 * 3 ** 1.3),
            P('b', 'Which term of this sequence is 3645?', 2, '12.nonlinear', {'t': 'num', 'a': '7'}, '7\\text{th}', chk=1 + math.log(729, 3)),
            P('c', 'Find an expression for the $n$th term of the sequence $4,\\ 11,\\ 22,\\ 37,\\ \\dots$', 3, '12.nonlinear', {'t': 'expr', 'a': '2n^2+n+1', 'vars': ['n'], 'noX': True}, '2n^2+n+1', 'n', vx={'n': 2.3}, chk=2 * 2.3 ** 2 + 3.3)]),
        Q(16, [
            P('a', 'Find the probability that Ravi is late on Monday.', 3, '30.combined', {'t': 'num', 'a': '0.225'}, '0.3\\times0.4+0.7\\times0.15=0.225', chk=0.3 * 0.4 + 0.7 * 0.15),
            P('b', 'Ravi is late on Monday. Find the probability that it rained.', 2, '30.conditional', {'t': 'num', 'a': '8/15'}, '\\dfrac{0.12}{0.225}=\\dfrac{8}{15}', chk=0.12 / 0.225)],
          stem='The tree diagram shows the probability that it rains on Monday, and the probability that Ravi is late for school.'),
        Q(17, [
            P('a', '$\\overrightarrow{OP}=\\mathbf p$ and $\\overrightarrow{OQ}=\\mathbf q$. $R$ is the point on $PQ$ such that $PR:RQ=2:3$. Find $\\overrightarrow{OR}$ in terms of $\\mathbf p$ and $\\mathbf q$.', 2, '29.geometry',
              {'t': 'expr', 'a': '3p/5+2q/5', 'vars': ['p', 'q'], 'noX': True}, '\\tfrac35\\mathbf p+\\tfrac25\\mathbf q', 'pq', vx={'p': 1.3, 'q': 0.4}, chk=0.6 * 1.3 + 0.16),
            P('b', '$\\mathbf a=\\begin{pmatrix}5\\\\-2\\end{pmatrix}$ and $\\mathbf b=\\begin{pmatrix}-1\\\\3\\end{pmatrix}$. Find $|\\mathbf a+2\\mathbf b|$.', 2, '29.column', {'t': 'num', 'a': '5'}, '5', chk=math.hypot(3, 4))]),
        Q(18, [
            P('a', 'How many students took more than 40 minutes?', 1, '32.cumulative', {'t': 'num', 'a': '16'}, '16', chk=120 - 104),
            P('b', 'What percentage of the students took 20 minutes or less?', 2, '32.cumulative', {'t': 'num', 'a': num(38 / 120 * 100)}, f'{38 / 120 * 100:.3g}\\%', 'sf', chk=38 / 120 * 100)],
          stem='The cumulative frequency table shows the times, $t$ minutes, that 120 students took to finish a puzzle. ' +
               tab([['t\\leqslant10', 't\\leqslant20', 't\\leqslant30', 't\\leqslant40', 't\\leqslant50'], ['12', '38', '75', '104', '120']])),
        Q(19, [
            P('a', 'Find the equation of line $L$.', 3, '18.equations', {'t': 'eqn', 'a': 'y=-1.5x+4'}, 'y=-\\tfrac32x+4', 'line'),
            P('b', 'Find the equation of the line perpendicular to $L$ that passes through the origin.', 2, '18.perpendicular', {'t': 'eqn', 'a': 'y=2x/3'}, 'y=\\tfrac23x', 'line'),
            P('c', 'Find the coordinates of the point where the two lines meet.', 3, '9.simultaneous', {'t': 'point', 'a': '(24/13,16/13)'}, '\\left(\\tfrac{24}{13},\\,\\tfrac{16}{13}\\right)', 'point', pchk=[24 / 13, 16 / 13])],
          stem='Line $L$ passes through the points $(-2,\\,7)$ and $(4,\\,-2)$.'),
        Q(20, [
            P('', 'The point $(x,\\,y)$ has integer coordinates and satisfies $x\\geqslant2$, $y\\geqslant1$ and $x+y\\leqslant6$. Find the largest possible value of $3x+2y$.', 2, '11.regions', {'t': 'num', 'a': '17'}, '17\\text{ at }(5,\\,1)', chk=max(3 * x + 2 * y for x in range(2, 7) for y in range(1, 7) if x + y <= 6))]),
        Q(21, [
            P('a', 'A translation maps the point $(-3,\\,2)$ to $(4,\\,-1)$. Write down the translation vector.', 1, '28.describing', {'t': 'vec', 'a': '(7, -3)'}, '\\begin{pmatrix}7\\\\-3\\end{pmatrix}', 'vec', chk=[7, -3]),
            P('b', 'An enlargement with centre $(0,\\,0)$ maps the point $(2,\\,-4)$ to $(5,\\,-10)$. Write down the scale factor.', 1, '28.describing', {'t': 'num', 'a': '2.5'}, '2.5', chk=2.5)]),
        Q(22, [
            P('', '$d$ is directly proportional to $t^2$. When $t=3$, $d=45$. Find the positive value of $t$ when $d=120$.', 3, '13.direct', {'t': 'num', 'a': num(math.sqrt(24))}, f'{math.sqrt(24):.3g}', 'sf', chk=math.sqrt(24))]),
        Q(23, [
            P('', 'The mass of the Earth is $5.97\\times10^{24}$ kg and the mass of the Moon is $7.35\\times10^{22}$ kg. How many times heavier is the Earth than the Moon?', 2, '2.standard', {'t': 'num', 'a': num(5.97e24 / 7.35e22)}, f'{5.97e24 / 7.35e22:.3g}', 'sf', chk=5.97e24 / 7.35e22)]),
        Q(24, [
            P('', 'Bus A leaves a bus station every 12 minutes and bus B every 18 minutes. Both buses leave at 9 am. How many minutes later do they next leave at the same time?', 2, '1.types', {'t': 'num', 'a': '36', 'wrong': [{'v': '6', 'msg': 'you need the lowest common multiple, not the HCF'}]}, '36', chk=36)]),
        Q(25, [
            P('a', 'Calculate the distance $PR$.', 2, '25.pythagoras', {'t': 'num', 'a': num(_pr)}, f'{_pr:.3g}\\text{{ km}}', 'sf', chk=_pr),
            P('b', 'Calculate the bearing of $R$ from $P$.', 3, '25.problems', {'t': 'num', 'a': num(_brg)}, f'{_brg:.1f}^\\circ', 'deg', chk=_brg)],
          stem='A boat sails 8 km from $P$ to $Q$ on a bearing of $070^\\circ$. It then sails 5 km from $Q$ to $R$ on a bearing of $160^\\circ$, as shown in the diagram.'),
        Q(26, [
            P('', 'Change 72 km/h into metres per second.', 1, '5.rates', {'t': 'num', 'a': '20'}, '20\\text{ m/s}', 'num', chk=72000 / 3600)]),
        Q(27, [
            P('', 'Each interior angle of a regular polygon is $140^\\circ$. Find the number of sides.', 2, '21.polygons', {'t': 'num', 'a': '9'}, '9', chk=360 / 40)]),
    ]}

# ======================================================================== Mock Paper 2 (no calculator, no Topic 16)
M2A = {
    'id': 'M2A', 'set': 'mock', 'paper': 2, 'version': 'A', 'calc': False, 'title': 'Paper 2', 'time': '2 hours', 'minutes': 120, 'total': 100,
    'questions': [
        Q(1, [
            P('a', 'Work out $0.6\\times0.07$.', 1, '3.fractions', {'t': 'num', 'a': '0.042'}, '0.042', chk=0.042),
            P('b', 'Work out $4-6\\div(-2)$.', 1, '3.fractions', {'t': 'num', 'a': '7', 'wrong': [{'v': '1', 'msg': 'divide before you subtract'}]}, '7', chk=7)]),
        Q(2, [
            P('a', 'Find the highest common factor (HCF) of 90 and 150.', 1, '1.types', {'t': 'num', 'a': '30'}, '30', chk=math.gcd(90, 150)),
            P('b', 'Write 90 as a product of its prime factors.', 2, '1.types', {'t': 'num', 'a': '2*3^2*5', 'form': {'re': PRIMES, 'msg': 'Right value. Now write it as a product of prime factors.'}}, '2\\times3^2\\times5', 'pf', chk=90)]),
        Q(3, [
            P('a', 'Find $n(A\\cup B)$.', 1, '1.sets', {'t': 'num', 'a': '9'}, '9', chk=len({4, 8, 12, 16, 20} | {1, 2, 4, 5, 10, 20})),
            P('b', 'A number is chosen at random from $\\mathscr{E}$. Find the probability that it is in $A\\cap B$.', 2, '30.single', {'t': 'num', 'a': '1/10', 'wrong': [{'v': '2', 'msg': 'that is the number of elements: give a probability'}]}, '\\dfrac{2}{20}=\\dfrac{1}{10}', chk=2 / 20)],
          stem='$\\mathscr{E}=\\{\\text{integers from 1 to 20}\\}$, $A=\\{\\text{multiples of }4\\}$ and $B=\\{\\text{factors of }20\\}$.'),
        Q(4, [
            P('a', 'Simplify $\\dfrac{12x^7y^3}{4x^2y}$.', 2, '2.algebra', {'t': 'expr', 'a': '3x^5*y^2', 'vars': ['x', 'y'], 'dom': [0.5, 2]}, '3x^5y^2', vx={'x': 1.1, 'y': 0.9}, chk=3 * 1.1 ** 5 * 0.81),
            P('b', 'Find the value of $27^{-\\frac23}$.', 2, '2.rules', {'t': 'num', 'a': '1/9', 'wrong': [{'v': '9', 'msg': 'a negative power means take the reciprocal'}, {'v': '-18', 'msg': 'the power means a cube root, then square'}]}, '\\dfrac19', chk=27 ** (-2 / 3)),
            P('c', 'Solve $2^{x-1}=\\dfrac18$.', 2, '2.algebra', {'t': 'num', 'a': '-2'}, 'x=-2', chk=-3 + 1)]),
        Q(5, [
            P('', 'Work out $\\dfrac{4.8\\times10^{6}}{1.6\\times10^{-2}}$. Give your answer in standard form.', 2, '2.standard', {'t': 'num', 'a': '3*10^8', 'form': STD}, '3\\times10^{8}', 'sform', chk=4.8e6 / 1.6e-2)]),
        Q(6, [
            P('', 'Work out $2\\tfrac25\\times1\\tfrac{7}{8}$. Give your answer as a mixed number in its simplest form.', 3, '3.fractions', {'t': 'num', 'a': '4 1/2', 'exact': True, 'simplest': True}, '4\\tfrac12', 'mixed', chk=2.4 * 1.875)]),
        Q(7, [
            P('', 'Write the recurring decimal $0.4\\dot5$ as a fraction in its simplest form.', 3, '3.recurring', {'t': 'num', 'a': '41/90', 'exact': True, 'simplest': True}, '\\dfrac{41}{90}', chk=0.4 + 5 / 90)]),
        Q(8, [
            P('a', 'Expand and simplify $(x+4)(x-3)(2x+1)$.', 3, '8.expanding', {'t': 'expr', 'a': '2x^3+3x^2-23x-12', 'form': EXPF}, '2x^3+3x^2-23x-12', 'x', fx=lambda x: (x + 4) * (x - 3) * (2 * x + 1)),
            P('b', 'Factorise completely $3x^2-75$.', 2, '8.factorising', {'t': 'expr', 'a': '3(x+5)(x-5)', 'form': {'re': r'^3\(', 'msg': 'Right expression, but not fully factorised.'}}, '3(x+5)(x-5)', fx=lambda x: 3 * x * x - 75),
            P('c', 'Factorise $xy-3x+2y-6$.', 2, '8.factorising', {'t': 'expr', 'a': '(x+2)(y-3)', 'vars': ['x', 'y'], 'form': PROD}, '(x+2)(y-3)', vx={'x': 1.3, 'y': 0.4}, chk=3.3 * -2.6),
            P('d', 'Write $\\dfrac{2}{x-3}-\\dfrac{1}{x+2}$ as a single fraction in its simplest form.', 3, '8.fractions', {'t': 'expr', 'a': '(x+7)/((x-3)(x+2))', 'dom': [4, 7], 'form': {'re': ONEFRAC, 'msg': 'Right expression. Now write it as a single fraction.'}}, '\\dfrac{x+7}{(x-3)(x+2)}', 'x', fx=lambda x: 2 / (x - 3) - 1 / (x + 2))]),
        Q(9, [
            P('a', 'Solve $\\dfrac{3x-1}{4}=\\dfrac{x+5}{2}$.', 3, '9.fractional', {'t': 'num', 'a': '11'}, 'x=11', chk=11),
            P('b', 'Make $p$ the subject of $q=\\dfrac{2p+3}{p}$.', 3, '9.subject', {'t': 'expr', 'a': '3/(q-2)', 'vars': ['q'], 'noX': True, 'dom': [3, 5]}, 'p=\\dfrac{3}{q-2}', vx={'q': 3.4}, chk=3 / 1.4),
            P('c', 'Solve the simultaneous equations $5x+2y=11$ and $3x-4y=17$.', 3, '9.simultaneous', {'t': 'point', 'a': '(3,-2)'}, 'x=3,\\ y=-2', 'point', pchk=[3, -2])]),
        Q(10, [
            P('a', 'Solve $3x^2-x-10=0$.', 3, '10.factorising', {'t': 'list', 'a': ['2', '-5/3']}, 'x=2,\\ x=-\\tfrac53', 'list', chk=[2, -5 / 3]),
            P('b', 'Solve $x^2-6x+2=0$. Give your answers in surd form.', 3, '10.formula', {'t': 'list', 'a': ['3+sqrt(7)', '3-sqrt(7)'], 'exact': True}, '3\\pm\\sqrt7', 'list', chk=[3 + math.sqrt(7), 3 - math.sqrt(7)])]),
        Q(11, [
            P('a', 'Expand and simplify $(4-\\sqrt3)^2$.', 2, '7.simplify', {'t': 'num', 'a': '19-8sqrt(3)', 'exact': True, 'form': {'re': SURDS, 'msg': 'Right value. Now expand and simplify fully.'}}, '19-8\\sqrt3', 'exact', chk=(4 - math.sqrt(3)) ** 2),
            P('b', 'Write $\\dfrac{10}{\\sqrt5}$ in the form $k\\sqrt5$.', 2, '7.rationalise', {'t': 'num', 'a': '2sqrt(5)', 'exact': True, 'form': {'re': RAT, 'msg': 'Right value. Now rationalise the denominator.'}}, '2\\sqrt5', 'exact', chk=10 / math.sqrt(5))]),
        Q(12, [
            P('a', 'Find the probability that both bulbs are faulty.', 2, '30.combined', {'t': 'num', 'a': '1/66'}, '\\dfrac{2}{12}\\times\\dfrac{1}{11}=\\dfrac{1}{66}', chk=2 / 12 / 11),
            P('b', 'Find the probability that exactly one bulb is faulty.', 3, '30.combined', {'t': 'num', 'a': '10/33', 'wrong': [{'v': '5/33', 'msg': 'faulty then working OR working then faulty: two ways'}]}, '2\\times\\dfrac{2}{12}\\times\\dfrac{10}{11}=\\dfrac{10}{33}', chk=2 * 2 / 12 * 10 / 11)],
          stem='A box contains 12 light bulbs. 2 of them are faulty. Two bulbs are taken at random without replacement.'),
        Q(13, [
            P('a', 'Find the gradient of the line $4x-3y=12$.', 2, '18.equations', {'t': 'num', 'a': '4/3', 'wrong': [{'v': '4', 'msg': 'rearrange to y = ... first'}]}, '\\tfrac43', chk=4 / 3),
            P('b', 'Find the equation of the line parallel to $4x-3y=12$ that passes through $(3,\\,-1)$.', 2, '18.perpendicular', {'t': 'eqn', 'a': 'y=4x/3-5'}, 'y=\\tfrac43x-5', 'line'),
            P('c', '$C$ is $(-3,\\,2)$ and $D$ is $(5,\\,8)$. Find the length of $CD$.', 2, '18.gradient', {'t': 'num', 'a': '10'}, '10', chk=math.hypot(8, 6)),
            P('d', 'Find the equation of the line through $C$ that is perpendicular to $CD$.', 3, '18.perpendicular', {'t': 'eqn', 'a': 'y=-4x/3-2'}, 'y=-\\tfrac43x-2', 'line')]),
        Q(14, [
            P('a', 'Find $\\overrightarrow{AB}$ in terms of $\\mathbf a$ and $\\mathbf b$.', 1, '29.geometry', {'t': 'expr', 'a': 'b-a', 'vars': ['a', 'b'], 'noX': True, 'hints': [{'e': 'a-b', 'msg': 'that is BA: AB = −a + b'}]}, '\\mathbf b-\\mathbf a', 'ab', vx={'a': 1.3, 'b': 0.4}, chk=-0.9),
            P('b', 'Find $\\overrightarrow{OP}$ in terms of $\\mathbf a$ and $\\mathbf b$. Give your answer in its simplest form.', 2, '29.geometry', {'t': 'expr', 'a': '2a/5+3b/5', 'vars': ['a', 'b'], 'noX': True}, '\\tfrac25\\mathbf a+\\tfrac35\\mathbf b', 'ab', vx={'a': 1.3, 'b': 0.4}, chk=0.52 + 0.24),
            P('c', '$\\mathbf a=\\begin{pmatrix}4\\\\1\\end{pmatrix}$ and $\\mathbf b=\\begin{pmatrix}-1\\\\6\\end{pmatrix}$. Find $\\overrightarrow{OP}$ as a column vector.', 2, '29.column', {'t': 'vec', 'a': '(1, 4)'}, '\\begin{pmatrix}1\\\\4\\end{pmatrix}', 'vec', chk=[1, 4])],
          stem='$\\overrightarrow{OA}=\\mathbf a$ and $\\overrightarrow{OB}=\\mathbf b$. $P$ is the point on $AB$ such that $AP:PB=3:2$.'),
        Q(15, [
            P('a', 'Triangle $S$ is translated by the vector $\\begin{pmatrix}-4\\\\3\\end{pmatrix}$. Find the coordinates of the vertices of the image.', 2, '28.images', {'t': 'points', 'a': ['(-2, 4)', '(1, 4)', '(1, 6)']}, '(-2,4),\\ (1,4),\\ (1,6)', 'points'),
            P('b', 'Triangle $S$ is reflected in the line $y=x$. Find the coordinates of the vertices of the image.', 2, '28.images', {'t': 'points', 'a': ['(1, 2)', '(1, 5)', '(3, 5)']}, '(1,2),\\ (1,5),\\ (3,5)', 'points'),
            P('c', 'Triangle $S$ is mapped onto the triangle with vertices $(-1,\\,2)$, $(-1,\\,5)$ and $(-3,\\,5)$ by a rotation. Find the centre of the rotation.', 2, '28.describing', {'t': 'point', 'a': '(0,0)'}, '(0,\\,0)', 'point', pchk=[0, 0])],
          stem='The diagram shows triangle $S$ on a coordinate grid.'),
        Q(16, [
            P('a', 'The sum of the interior angles of a polygon is $1800^\\circ$. Find the number of sides.', 2, '21.polygons', {'t': 'num', 'a': '12'}, '12', chk=1800 / 180 + 2),
            P('b', '$A$, $B$ and $C$ lie on a circle with centre $O$. $AC$ is a diameter and angle $BAC=27^\\circ$. Find angle $BCA$.', 2, '22.angles', {'t': 'num', 'a': '63'}, '63^\\circ', 'num', chk=90 - 27),
            P('c', 'The angles of a triangle are $(2x+15)^\\circ$, $(3x-5)^\\circ$ and $(x+20)^\\circ$. Find $x$.', 2, '21.facts', {'t': 'num', 'a': '25'}, 'x=25', chk=150 / 6)]),
        Q(17, [
            P('a', 'A sector has radius 8 cm and angle $45^\\circ$. Find its perimeter. Give your answer in the form $a+b\\pi$.', 3, '23.circles', {'t': 'num', 'a': '16+2pi', 'exact': True, 'wrong': [{'v': '2pi', 'msg': 'that is the arc only: add the two radii'}]}, '16+2\\pi\\text{ cm}', 'pi', chk=16 + 2 * math.pi),
            P('b', 'A cylinder has radius 3 cm and height 8 cm. Find its total surface area in terms of $\\pi$.', 2, '24.prisms', {'t': 'num', 'a': '66pi', 'exact': True}, '66\\pi\\text{ cm}^2', 'pi', chk=2 * math.pi * 9 + 2 * math.pi * 3 * 8),
            P('c', 'A cone has base radius 6 cm and perpendicular height 4 cm. Find its volume in terms of $\\pi$.', 2, '24.cones', {'t': 'num', 'a': '48pi', 'exact': True}, '48\\pi\\text{ cm}^3', 'pi', chk=math.pi * 36 * 4 / 3)]),
        Q(18, [
            P('a', 'Find the exact value of $\\cos30^\\circ+\\sin45^\\circ\\times\\cos45^\\circ$.', 2, '25.exact', {'t': 'num', 'a': '(sqrt(3)+1)/2', 'exact': True}, '\\dfrac{\\sqrt3+1}{2}', 'exact', chk=math.cos(30 * D) + 0.5),
            P('b', 'Solve $\\cos x=-\\dfrac12$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.', 2, '26.graphs', {'t': 'list', 'a': ['120', '240']}, '120^\\circ,\\ 240^\\circ', 'list', chk=[120, 240]),
            P('c', 'A right-angled triangle has shorter sides $\\sqrt{11}$ cm and 5 cm. Find the length of the hypotenuse.', 2, '25.pythagoras', {'t': 'num', 'a': '6'}, '6\\text{ cm}', 'num', chk=math.sqrt(11 + 25))]),
        Q(19, [
            P('a', 'Find $g(-3)$.', 1, '17.notation', {'t': 'num', 'a': '10'}, '10', chk=9 + 1),
            P('b', 'Find $f^{-1}(x)$.', 2, '17.inverse', {'t': 'expr', 'a': '(5-x)/2'}, 'f^{-1}(x)=\\dfrac{5-x}{2}', 'x', fx=lambda x: (5 - x) / 2),
            P('c', 'Solve $fg(x)=-15$.', 3, '17.composite', {'t': 'list', 'a': ['3', '-3']}, 'x=\\pm3', 'list', chk=[3, -3])],
          stem='$f(x)=5-2x$ and $g(x)=x^2+1$.'),
        Q(20, [
            P('a', 'Find the $n$th term of the sequence $13,\\ 9,\\ 5,\\ 1,\\ \\dots$', 2, '12.linear', {'t': 'expr', 'a': '17-4n', 'vars': ['n'], 'noX': True}, '17-4n', 'n', vx={'n': 2.3}, chk=17 - 9.2),
            P('b', 'Find the $n$th term of the sequence $2,\\ 16,\\ 54,\\ 128,\\ \\dots$', 2, '12.nonlinear', {'t': 'expr', 'a': '2n^3', 'vars': ['n'], 'noX': True}, '2n^3', 'n', vx={'n': 2.3}, chk=2 * 2.3 ** 3)]),
        Q(21, [
            P('a', 'Find the range of the numbers.', 1, '31.averages', {'t': 'num', 'a': '9'}, '9', chk=12 - 3),
            P('b', 'Find the mean of the numbers.', 2, '31.averages', {'t': 'num', 'a': '7'}, '7', chk=(3 + 5 + 6 + 8 + 9 + 12 + 6) / 7)],
          stem='Seven numbers are $3,\\ 5,\\ 6,\\ 8,\\ 9,\\ 12,\\ 6$.'),
        Q(22, [
            P('a', 'Solve $5x+3\\geqslant2(x-6)$.', 2, '11.solving', {'t': 'ineq', 'a': 'x>=-5'}, 'x\\geqslant-5', 'ineq'),
            P('b', 'Find the largest integer value of $k$ such that the point $(k,\\,2)$ lies in the region $x+3y<14$.', 2, '11.regions', {'t': 'num', 'a': '7', 'wrong': [{'v': '8', 'msg': 'at k = 8 the point is on the line, not in the region'}]}, '7', chk=7)]),
        Q(23, [
            P('', '$y$ is directly proportional to the cube of $x$. When $x=2$, $y=20$. Find $x$ when $y=67.5$.', 3, '13.direct', {'t': 'num', 'a': '3'}, 'x=3', chk=(67.5 / 2.5) ** (1 / 3))]),
        Q(24, [
            P('', 'In triangle $ABC$, $D$ is on $AB$ and $E$ is on $AC$ with $DE$ parallel to $BC$. $AD=6$ cm, $DB=3$ cm and $BC=12$ cm. Find $DE$.', 2, '20.similar', {'t': 'num', 'a': '8', 'wrong': [{'v': '24', 'msg': 'compare AD with AB = 9 cm'}]}, '8\\text{ cm}', 'num', chk=12 * 6 / 9)]),
        Q(25, [
            P('a', 'Find the cumulative frequency for $h\\leqslant30$.', 1, '32.cumulative', {'t': 'num', 'a': '22'}, '22', chk=4 + 7 + 11),
            P('b', 'Find the frequency density for the class $30<h\\leqslant60$.', 1, '32.histograms', {'t': 'num', 'a': '0.6'}, '0.6', chk=18 / 30)],
          stem='The table shows the heights, $h$ cm, of some plants. ' + tab([['\\text{Height }(h)', '0<h\\leqslant10', '10<h\\leqslant20', '20<h\\leqslant30', '30<h\\leqslant60'], ['\\text{Frequency}', '4', '7', '11', '18']])),
        Q(26, [
            P('', 'Change $2.5\\text{ m}^2$ into $\\text{cm}^2$.', 1, '23.units', {'t': 'num', 'a': '25000'}, '25\\,000', chk=25000)]),
        Q(27, [
            P('', 'The bearing of $Q$ from $P$ is $295^\\circ$. Find the bearing of $P$ from $Q$.', 2, '19.bearings', {'t': 'num', 'a': '115'}, '115^\\circ', 'num', chk=295 - 180)]),
    ]}

# ======================================================================== Mock Paper 4 (calculator, no Topic 16)
_m_c4 = math.sqrt(8.2 ** 2 - 3.1) / (2.6 * 1.15)
_m_ci = 840 * 1.018 ** 5
_m_dep = 25000 * 0.85 ** 6
_m_q1, _m_q2 = (-3 + math.sqrt(9 + 40)) / 4, (-3 - math.sqrt(49)) / 4
_m_q3, _m_q4 = (7 + math.sqrt(49 + 48)) / 6, (7 - math.sqrt(97)) / 6
_m_ac = math.sqrt(14 ** 2 + 9 ** 2 - 2 * 14 * 9 * math.cos(118 * D))
_m_area = 0.5 * 14 * 9 * math.sin(118 * D)
_m_angA = math.asin(9 * math.sin(118 * D) / _m_ac) / D
_m_sin = math.asin(0.35) / D
_m_diag = math.sqrt(10 ** 2 + 10 ** 2)
_m_edge = math.sqrt((_m_diag / 2) ** 2 + 12 ** 2)
_m_ang = math.atan(12 / (_m_diag / 2)) / D
_m_h = 3 * 500 / (math.pi * 25)
_m_frus = math.pi / 3 * (8 ** 2 * 20 - 4 ** 2 * 10)
_m_cliff = 60 / math.tan(35 * D) - 60 / math.tan(52 * D)
M4A = {
    'id': 'M4A', 'set': 'mock', 'paper': 4, 'version': 'A', 'calc': True, 'title': 'Paper 4', 'time': '2 hours', 'minutes': 120, 'total': 100,
    'questions': [
        Q(1, [
            P('a', 'Find the amount Amira receives.', 2, '5.ratio', {'t': 'num', 'a': '1260'}, '\\$1260', 'num', chk=4200 * 3 / 10),
            P('b', 'Tomas spends $\\tfrac27$ of his share. Find how much he has left.', 2, '3.fractions', {'t': 'num', 'a': '1500'}, '\\$1500', 'num', chk=2100 * 5 / 7),
            P('c', 'Ben invests his share at 1.8% per year compound interest. Find the value of his investment after 5 years.', 3, '6.interest', {'t': 'num', 'a': f'{_m_ci:.2f}', 'within': 0.006, 'wrong': [{'v': '915.6', 'msg': 'that is simple interest'}]}, f'\\${_m_ci:.2f}', 'money', chk=_m_ci, rel=1e-4)],
          stem='\\$4200 is shared between Amira, Ben and Tomas in the ratio $3:2:5$.'),
        Q(2, [
            P('a', 'A shop buys a jacket for \\$45 and sells it for \\$63. Find the percentage profit.', 2, '6.change', {'t': 'num', 'a': '40', 'wrong': [{'v': num(18 / 63 * 100), 'msg': 'divide by the original price, $45', 'sf': True}]}, '40\\%', 'num', chk=18 / 45 * 100),
            P('b', 'A car costs \\$25 000. Its value falls by 15% each year. Find its value after 6 years.', 2, '6.growth', {'t': 'num', 'a': f'{_m_dep:.2f}', 'within': 0.006}, f'\\${_m_dep:.2f}', 'money', chk=_m_dep, rel=1e-4),
            P('c', 'The price of a phone increased by 6% to \\$742. Find the price before the increase.', 2, '6.reverse', {'t': 'num', 'a': '700'}, '\\$700', 'num', chk=742 / 1.06)]),
        Q(3, [
            P('a', 'Find the deceleration of the cyclist at the end of the journey.', 2, '14.speed', {'t': 'num', 'a': '1.2'}, '1.2\\text{ m/s}^2', 'num', chk=18 / 15),
            P('b', 'Find the total distance travelled.', 3, '14.speed', {'t': 'num', 'a': '459'}, '459\\text{ m}', 'num', chk=0.5 * 12 * 18 + 12 * 18 + 0.5 * 15 * 18),
            P('c', 'A train travels 312 km in 2 hours 40 minutes. Find its average speed in km/h.', 2, '5.rates', {'t': 'num', 'a': '117', 'wrong': [{'v': num(312 / 2.4), 'msg': '40 minutes is 2/3 of an hour, not 0.4', 'sf': True}]}, '117\\text{ km/h}', 'num', chk=312 / (8 / 3))],
          stem='The diagram shows the speed–time graph of a cyclist\'s journey.'),
        Q(4, [
            P('', 'A runner runs 110 m, correct to the nearest 10 m, in 12.5 seconds, correct to the nearest 0.1 second. Find the lower bound of the runner\'s average speed.', 3, '4.bounds',
              {'t': 'num', 'a': num(105 / 12.55), 'wrong': [{'v': num(105 / 12.45), 'msg': 'for the lowest speed, divide the lowest distance by the highest time', 'sf': True}]}, f'{105 / 12.55:.4g}\\text{{ m/s}}', 'sf', chk=105 / 12.55)]),
        Q(45, [
            P('', 'Work out $\\dfrac{\\sqrt{8.2^2-3.1}}{2.6\\times1.15}$. Give your answer correct to 4 significant figures.', 2, '4.calculator', {'t': 'num', 'a': f'{_m_c4:.4g}', 'exact': True}, f'{_m_c4:.4g}', 'num', chk=float(f'{_m_c4:.4g}'))]),
        Q(5, [
            P('a', 'Calculate an estimate of the mean time.', 4, '31.averages', {'t': 'num', 'a': num((10 * 8 + 25 * 18 + 35 * 24 + 50 * 10) / 60)}, f'{(10 * 8 + 25 * 18 + 35 * 24 + 50 * 10) / 60:.3g}', 'sf', chk=(10 * 8 + 25 * 18 + 35 * 24 + 50 * 10) / 60),
            P('b', 'Find the frequency density for the class $0<t\\leqslant20$.', 1, '32.histograms', {'t': 'num', 'a': '0.4'}, '0.4', chk=8 / 20),
            P('c', 'Two of the people are chosen at random. Find the probability that both took more than 40 minutes.', 3, '30.combined', {'t': 'num', 'a': '3/118', 'wrong': [{'v': '1/36', 'msg': 'the first person is not replaced'}]}, '\\dfrac{10}{60}\\times\\dfrac{9}{59}=\\dfrac{3}{118}', chk=10 / 60 * 9 / 59)],
          stem='The table shows the times, $t$ minutes, that 60 people took to travel to work. ' + tab([['\\text{Time }(t)', '0<t\\leqslant20', '20<t\\leqslant30', '30<t\\leqslant40', '40<t\\leqslant60'], ['\\text{Frequency}', '8', '18', '24', '10']])),
        Q(6, [
            P('a', 'Solve $2x^2+3x-5=0$.', 2, '10.factorising', {'t': 'list', 'a': ['1', '-5/2']}, 'x=1,\\ x=-\\tfrac52', 'list', chk=[_m_q1, _m_q2]),
            P('b', 'Solve $3x^2-7x-4=0$. Give your answers correct to 2 decimal places.', 3, '10.formula', {'t': 'list', 'a': [f'{_m_q3:.2f}', f'{_m_q4:.2f}'], 'exact': True}, f'{_m_q3:.2f},\\ {_m_q4:.2f}', 'dp2', chk=[round(_m_q3, 2), round(_m_q4, 2)]),
            P('c', 'A rectangle has length $(2x+1)$ cm and width $(x-1)$ cm. Its area is $35\\text{ cm}^2$. Find the value of $x$.', 4, '10.forming', {'t': 'num', 'a': '4.5', 'wrong': [{'v': '-4', 'msg': 'reject x = −4: the width would be negative'}]}, 'x=4.5', chk=4.5)]),
        Q(7, [
            P('a', 'Solve the simultaneous equations $y=x^2-2x-1$ and $y=x+3$.', 5, '10.nonlinear', {'t': 'points', 'a': ['(4, 7)', '(-1, 2)']}, '(4,\\,7)\\text{ and }(-1,\\,2)', 'points')]),
        Q(8, [
            P('a', 'Find $h(-2)$.', 1, '17.notation', {'t': 'num', 'a': '1/9'}, '\\dfrac19', chk=3 ** -2),
            P('b', 'Find $g^{-1}(x)$.', 2, '17.inverse', {'t': 'expr', 'a': '(2x+3)/5'}, 'g^{-1}(x)=\\dfrac{2x+3}{5}', 'x', fx=lambda x: (2 * x + 3) / 5),
            P('c', 'Find $fg(x)$ in its simplest form.', 2, '17.composite', {'t': 'expr', 'a': '(5x-3)/2+4', 'hints': [{'e': '(5x+17)/2', 'msg': 'that is gf(x)'}]}, '\\dfrac{5x+5}{2}', 'x', fx=lambda x: (5 * x - 3) / 2 + 4),
            P('d', 'Solve $hf(x)=81$.', 3, '17.composite', {'t': 'num', 'a': '0'}, 'x=0', chk=4 - 4)],
          stem='$f(x)=x+4$, $g(x)=\\dfrac{5x-3}{2}$ and $h(x)=3^x$.'),
        Q(9, [
            P('a', 'Find the value of $y$ when $x=2.5$.', 1, '15.tables', {'t': 'num', 'a': '-1.75'}, '-1.75', chk=2.5 ** 2 - 10 + 2),
            P('b', 'The graph of $y=x^2-4x+2$ is drawn. Find the equation of the straight line that you should draw on it to solve $x^2-6x+5=0$.', 2, '15.tables', {'t': 'eqn', 'a': 'y=2x-3'}, 'y=2x-3', 'line'),
            P('c', 'By completing the square, find the coordinates of the turning point of the graph of $y=x^2-4x+2$.', 2, '10.square', {'t': 'point', 'a': '(2,-2)'}, '(2,\\,-2)', 'point', pchk=[2, -2])],
          stem='This question is about the curve $y=x^2-4x+2$.'),
        Q(10, [
            P('a', 'Calculate $AC$.', 3, '26.cosine', {'t': 'num', 'a': num(_m_ac)}, f'{_m_ac:.3g}\\text{{ cm}}', 'sf', chk=_m_ac),
            P('b', 'Calculate the area of triangle $ABC$.', 2, '26.cosine', {'t': 'num', 'a': num(_m_area)}, f'{_m_area:.3g}\\text{{ cm}}^2', 'sf', chk=_m_area),
            P('c', 'Calculate angle $BAC$.', 3, '26.sine', {'t': 'num', 'a': num(_m_angA)}, f'{_m_angA:.1f}^\\circ', 'deg', chk=_m_angA)],
          stem='In triangle $ABC$, $AB=14$ cm, $BC=9$ cm and angle $ABC=118^\\circ$.'),
        Q(11, [
            P('', 'Solve $\\sin x=0.35$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.', 3, '26.graphs', {'t': 'list', 'a': [num(_m_sin), num(180 - _m_sin)]}, f'{_m_sin:.1f}^\\circ,\\ {180 - _m_sin:.1f}^\\circ', 'list', chk=[_m_sin, 180 - _m_sin])]),
        Q(12, [
            P('a', 'Calculate the length of a sloping edge of the pyramid.', 3, '27.lengths', {'t': 'num', 'a': num(_m_edge)}, f'{_m_edge:.3g}\\text{{ cm}}', 'sf', chk=_m_edge),
            P('b', 'Calculate the angle between a sloping edge and the base.', 2, '27.angles', {'t': 'num', 'a': num(_m_ang)}, f'{_m_ang:.1f}^\\circ', 'deg', chk=_m_ang),
            P('c', 'Calculate the volume of the pyramid.', 2, '24.cones', {'t': 'num', 'a': '400'}, '400\\text{ cm}^3', 'num', chk=100 * 12 / 3)],
          stem='A pyramid has a square base of side 10 cm. Its vertex is 12 cm vertically above the centre of the base.'),
        Q(13, [
            P('a', 'A cylinder of radius 5 cm holds 500 cm³ of water. Find the depth of the water.', 2, '24.prisms', {'t': 'num', 'a': num(500 / (25 * math.pi))}, f'{500 / (25 * math.pi):.3g}\\text{{ cm}}', 'sf', chk=500 / (25 * math.pi)),
            P('b', 'A cone of radius 8 cm and height 20 cm has a cone of radius 4 cm and height 10 cm cut from its top. Find the volume of the frustum that is left.', 3, '24.compound', {'t': 'num', 'a': num(_m_frus)}, f'{_m_frus:.4g}\\text{{ cm}}^3', 'sf', chk=_m_frus),
            P('c', 'Change $4500\\text{ cm}^3$ into litres.', 1, '23.units', {'t': 'num', 'a': '4.5'}, '4.5', chk=4.5)]),
        Q(14, [
            P('', 'Two mathematically similar statues have heights 15 cm and 24 cm. The smaller statue has a surface area of $350\\text{ cm}^2$. Find the surface area of the larger statue.', 3, '20.areavolume', {'t': 'num', 'a': '896', 'wrong': [{'v': '560', 'msg': 'for areas, square the length scale factor'}]}, '896\\text{ cm}^2', 'num', chk=350 * 1.6 ** 2)]),
        Q(15, [
            P('a', 'Find the $n$th term of the sequence $7,\\ 10,\\ 15,\\ 22,\\ 31,\\ \\dots$', 3, '12.nonlinear', {'t': 'expr', 'a': 'n^2+6', 'vars': ['n'], 'noX': True}, 'n^2+6', 'n', vx={'n': 2.3}, chk=2.3 ** 2 + 6),
            P('b', 'The $n$th term of another sequence is $200\\times0.9^{n-1}$. Find the first term that is less than 100.', 2, '12.nonlinear', {'t': 'num', 'a': num(200 * 0.9 ** 7)}, f'{200 * 0.9 ** 7:.4g}', 'sf', chk=200 * 0.9 ** 7)]),
        Q(16, [
            P('a', 'Find the probability that both counters are the same colour.', 3, '30.combined', {'t': 'num', 'a': '7/15'}, '\\dfrac{6}{10}\\times\\dfrac{5}{9}+\\dfrac{4}{10}\\times\\dfrac{3}{9}=\\dfrac{7}{15}', chk=0.6 * 5 / 9 + 0.4 * 3 / 9),
            P('b', 'The two counters are the same colour. Find the probability that they are both red.', 2, '30.conditional', {'t': 'num', 'a': '5/7'}, '\\dfrac{1/3}{7/15}=\\dfrac57', chk=(0.6 * 5 / 9) / (7 / 15))],
          stem='A bag contains 6 red counters and 4 yellow counters. Two counters are taken at random without replacement.'),
        Q(17, [
            P('a', '$\\overrightarrow{OA}=\\mathbf a$ and $\\overrightarrow{OB}=\\mathbf b$. $M$ is the midpoint of $OA$ and $N$ is the midpoint of $OB$. Find $\\overrightarrow{MN}$ in terms of $\\mathbf a$ and $\\mathbf b$.', 2, '29.geometry', {'t': 'expr', 'a': 'b/2-a/2', 'vars': ['a', 'b'], 'noX': True}, '\\tfrac12\\mathbf b-\\tfrac12\\mathbf a', 'ab', vx={'a': 1.3, 'b': 0.4}, chk=-0.45),
            P('b', 'Find the magnitude of $\\begin{pmatrix}-7\\\\4\\end{pmatrix}$.', 2, '29.column', {'t': 'num', 'a': num(math.sqrt(65))}, f'{math.sqrt(65):.3g}', 'sf', chk=math.sqrt(65))]),
        Q(18, [
            P('a', 'Find the number of students who scored more than 60.', 1, '32.cumulative', {'t': 'num', 'a': '45'}, '45', chk=200 - 155),
            P('b', 'Find the position you would read the lower quartile from on a cumulative frequency curve.', 1, '32.cumulative', {'t': 'num', 'a': '50'}, '50', chk=50)],
          stem='The cumulative frequency table shows the scores, $s$, of 200 students in a test. ' + tab([['s\\leqslant20', 's\\leqslant40', 's\\leqslant60', 's\\leqslant80', 's\\leqslant100'], ['14', '62', '155', '188', '200']])),
        Q(19, [
            P('a', 'Find the equation of line $L$.', 3, '18.equations', {'t': 'eqn', 'a': 'y=3x-5'}, 'y=3x-5', 'line'),
            P('b', 'Find the coordinates of the point where $L$ meets the line $x+2y=11$.', 3, '9.simultaneous', {'t': 'point', 'a': '(3,4)'}, '(3,\\,4)', 'point', pchk=[3, 4])],
          stem='Line $L$ passes through $(1,\\,-2)$ and $(4,\\,7)$.'),
        Q(20, [
            P('', 'Find the integer values of $x$ that satisfy $3<2x+5\\leqslant13$.', 3, '11.numberline', {'t': 'list', 'a': ['0', '1', '2', '3', '4']}, '0,\\,1,\\,2,\\,3,\\,4', 'list', chk=[0, 1, 2, 3, 4])]),
        Q(21, [
            P('', 'A point $(3,\\,-2)$ is enlarged with centre $(1,\\,1)$ and scale factor 3. Find the coordinates of its image.', 2, '28.images', {'t': 'point', 'a': '(7,-8)'}, '(7,\\,-8)', 'point', pchk=[7, -8])]),
        Q(22, [
            P('', '$y$ is inversely proportional to the square root of $x$. When $x=16$, $y=5$. Find $y$ when $x=50$.', 3, '13.direct', {'t': 'num', 'a': num(20 / math.sqrt(50))}, f'{20 / math.sqrt(50):.3g}', 'sf', chk=20 / math.sqrt(50))]),
        Q(23, [
            P('', 'A virus is $1.2\\times10^{-7}$ m long. A bacterium is $3\\times10^{-6}$ m long. How many times longer is the bacterium than the virus?', 2, '2.standard', {'t': 'num', 'a': '25'}, '25', chk=3e-6 / 1.2e-7)]),
        Q(24, [
            P('', 'From the top of a vertical tower 60 m tall, the angles of depression of two boats due east of the tower are $52^\\circ$ and $35^\\circ$. Find the distance between the boats.', 4, '25.problems', {'t': 'num', 'a': num(_m_cliff)}, f'{_m_cliff:.3g}\\text{{ m}}', 'sf', chk=_m_cliff)]),
        Q(25, [
            P('', 'Each exterior angle of a regular polygon is $24^\\circ$. Find the sum of its interior angles.', 2, '21.polygons', {'t': 'num', 'a': '2340'}, '2340^\\circ', 'num', chk=13 * 180)]),
        Q(26, [
            P('', 'Solve $\\dfrac{2}{x+1}+\\dfrac{3}{x}=2$. Give your answers correct to 2 decimal places.', 4, '9.fractional',
              {'t': 'list', 'a': [f'{(3 + math.sqrt(33)) / 4:.2f}', f'{(3 - math.sqrt(33)) / 4:.2f}'], 'exact': True}, f'{(3 + math.sqrt(33)) / 4:.2f},\\ {(3 - math.sqrt(33)) / 4:.2f}', 'dp2',
              chk=[round((3 + math.sqrt(33)) / 4, 2), round((3 - math.sqrt(33)) / 4, 2)])]),
    ]}

# ======================================================================== Mock Paper 2, version B (no calculator, no Topic 16)
M2B = {
    'id': 'M2B', 'set': 'mock', 'paper': 2, 'version': 'B', 'calc': False, 'title': 'Paper 2', 'time': '2 hours', 'minutes': 120, 'total': 100,
    'questions': [
        Q(1, [
            P('a', 'Work out $0.8\\times0.05$.', 1, '3.fractions', {'t': 'num', 'a': '0.04', 'wrong': [{'v': '0.4', 'msg': 'count the decimal places: 8 × 5 = 40, then 3 places'}]}, '0.04', chk=0.04),
            P('b', 'Work out $5+12\\div(-3)$.', 1, '3.fractions', {'t': 'num', 'a': '1', 'wrong': [{'v': '-17/3', 'msg': 'divide before you add'}]}, '1', chk=5 - 4)]),
        Q(2, [
            P('a', 'Find the highest common factor (HCF) of 84 and 126.', 1, '1.types', {'t': 'num', 'a': '42'}, '42', chk=math.gcd(84, 126)),
            P('b', 'Write 126 as a product of its prime factors.', 2, '1.types', {'t': 'num', 'a': '2*3^2*7', 'form': {'re': PRIMES, 'msg': 'Right value. Now write it as a product of prime factors.'}}, '2\\times3^2\\times7', 'pf', chk=126)]),
        Q(3, [
            P('', 'A number is chosen at random from $\\mathscr{E}$. Find the probability that it is in $A\\cap B$.', 2, '30.single', {'t': 'num', 'a': '1/6', 'wrong': [{'v': '2', 'msg': 'that is the number of elements: give a probability'}]}, '\\dfrac{2}{12}=\\dfrac16',
              chk=len({2, 4, 6, 8, 10, 12} & {3, 6, 9, 12}) / 12)],
          stem='$\\mathscr{E}=\\{\\text{integers from 1 to 12}\\}$, $A=\\{\\text{even numbers}\\}$ and $B=\\{\\text{multiples of }3\\}$.'),
        Q(4, [
            P('a', 'Simplify $\\left(2x^3y\\right)^4$.', 2, '2.algebra', {'t': 'expr', 'a': '16x^12*y^4', 'vars': ['x', 'y'], 'dom': [0.5, 1.5], 'hints': [{'e': '8x^12*y^4', 'msg': '2⁴ = 16'}]}, '16x^{12}y^4', vx={'x': 1.1, 'y': 0.9}, chk=16 * 1.1 ** 12 * 0.9 ** 4),
            P('b', 'Find the value of $125^{\\frac23}$.', 2, '2.rules', {'t': 'num', 'a': '25'}, '25', chk=125 ** (2 / 3)),
            P('c', 'Work out $\\left(6\\times10^{5}\\right)\\times\\left(4\\times10^{-2}\\right)$. Give your answer in standard form.', 2, '2.standard', {'t': 'num', 'a': '2.4*10^4', 'form': STD}, '2.4\\times10^{4}', 'sform', chk=6e5 * 4e-2)]),
        Q(5, [
            P('a', 'Work out $2\\tfrac23\\div1\\tfrac35$. Give your answer as a mixed number in its simplest form.', 3, '3.fractions', {'t': 'num', 'a': '1 2/3', 'exact': True, 'simplest': True}, '1\\tfrac23', 'mixed', chk=(8 / 3) / (8 / 5)),
            P('b', 'Write the recurring decimal $0.\\dot2\\dot7$ as a fraction in its simplest form.', 3, '3.recurring', {'t': 'num', 'a': '3/11', 'exact': True, 'simplest': True}, '\\dfrac{27}{99}=\\dfrac{3}{11}', chk=27 / 99)]),
        Q(6, [
            P('a', 'Simplify $\\sqrt{50}+\\sqrt{18}$.', 2, '7.simplify', {'t': 'num', 'a': '8sqrt(2)', 'exact': True, 'form': {'re': SURDS, 'msg': 'Right value. Now simplify the surds.'}}, '8\\sqrt2', 'exact', chk=math.sqrt(50) + math.sqrt(18)),
            P('b', 'Rationalise the denominator and simplify $\\dfrac{\\sqrt5+1}{\\sqrt5-1}$.', 2, '7.rationalise', {'t': 'num', 'a': '(3+sqrt(5))/2', 'exact': True, 'form': {'re': RAT, 'msg': 'Right value. Now rationalise the denominator.'}}, '\\dfrac{3+\\sqrt5}{2}', 'exact',
              chk=(math.sqrt(5) + 1) / (math.sqrt(5) - 1))]),
        Q(7, [
            P('a', 'Expand and simplify $(2x-3)(x+4)-(x-1)^2$.', 2, '8.expanding', {'t': 'expr', 'a': 'x^2+7x-13', 'form': EXPF}, 'x^2+7x-13', 'x', fx=lambda x: (2 * x - 3) * (x + 4) - (x - 1) ** 2),
            P('b', 'Factorise $6x^2-x-2$.', 2, '8.factorising', {'t': 'expr', 'a': '(3x-2)(2x+1)', 'form': PROD}, '(3x-2)(2x+1)', fx=lambda x: 6 * x * x - x - 2),
            P('c', 'Factorise completely $2x^3-18x$.', 2, '8.factorising', {'t': 'expr', 'a': '2x(x-3)(x+3)', 'form': {'re': r'^2x\(', 'msg': 'Right expression, but not fully factorised.'}}, '2x(x-3)(x+3)', fx=lambda x: 2 * x ** 3 - 18 * x),
            P('d', 'Simplify $\\dfrac{x^2-9}{x^2+x-6}$.', 3, '8.fractions', {'t': 'expr', 'a': '(x-3)/(x-2)', 'dom': [3.5, 6], 'form': {'re': r'^[^/^]*/[^/^]*$', 'msg': 'Right expression. Now factorise and cancel.'}}, '\\dfrac{x-3}{x-2}', 'x', fx=lambda x: (x * x - 9) / (x * x + x - 6)),
            P('e', 'Find the value of $3a-b^2$ when $a=-2$ and $b=-3$.', 1, '8.substitution', {'t': 'num', 'a': '-15', 'wrong': [{'v': '3', 'msg': '(−3)² = 9, so 3a − b² = −6 − 9'}]}, '-15', chk=3 * -2 - (-3) ** 2)]),
        Q(8, [
            P('a', 'Solve $5(x-2)=3x+4$.', 2, '9.linear', {'t': 'num', 'a': '7'}, 'x=7', chk=14 / 2),
            P('b', 'Make $r$ the subject of $V=\\tfrac13\\pi r^2h$.', 2, '9.subject', {'t': 'expr', 'a': 'sqrt(3V/(pi*h))', 'vars': ['V', 'h'], 'noX': True, 'dom': [1, 4]}, 'r=\\sqrt{\\dfrac{3V}{\\pi h}}', vx={'V': 2.3, 'h': 1.7}, chk=math.sqrt(3 * 2.3 / (math.pi * 1.7))),
            P('c', 'Solve the simultaneous equations $3x+2y=4$ and $5x-3y=13$.', 3, '9.simultaneous', {'t': 'point', 'a': '(2,-1)'}, 'x=2,\\ y=-1', 'point', pchk=[2, -1]),
            P('d', 'Solve $\\dfrac{4}{x+1}=\\dfrac{3}{x-2}$.', 2, '9.fractional', {'t': 'num', 'a': '11'}, 'x=11', chk=11)]),
        Q(9, [
            P('a', 'Solve $x^2+2x-15=0$.', 2, '10.factorising', {'t': 'list', 'a': ['3', '-5']}, 'x=3,\\ x=-5', 'list', chk=[3, -5]),
            P('b', 'Write $x^2-8x+3$ in the form $(x+p)^2+q$.', 2, '10.square', {'t': 'expr', 'a': '(x-4)^2-13', 'form': {'re': COMPSQ, 'msg': 'Right expression, but not in completed-square form.'}}, '(x-4)^2-13', fx=lambda x: x * x - 8 * x + 3),
            P('c', 'Hence solve $x^2-8x+3=0$. Give your answers in surd form.', 2, '10.square', {'t': 'list', 'a': ['4+sqrt(13)', '4-sqrt(13)'], 'exact': True}, '4\\pm\\sqrt{13}', 'list', chk=[4 + math.sqrt(13), 4 - math.sqrt(13)])]),
        Q(10, [
            P('a', 'Solve $3-2x<11$.', 2, '11.solving', {'t': 'ineq', 'a': 'x>-4', 'wrong': [{'v': 'x<-4', 'msg': 'dividing by −2 reverses the inequality'}]}, 'x>-4', 'ineq'),
            P('b', 'List the integer values of $n$ that satisfy $-3\\leqslant2n+1<7$.', 2, '11.numberline', {'t': 'list', 'a': ['-2', '-1', '0', '1', '2']}, '-2,\\,-1,\\,0,\\,1,\\,2', 'list', chk=[n for n in range(-10, 10) if -3 <= 2 * n + 1 < 7])]),
        Q(11, [
            P('', 'Find the $n$th term of the sequence $5,\\ 8,\\ 13,\\ 20,\\ 29,\\ \\dots$', 2, '12.nonlinear', {'t': 'expr', 'a': 'n^2+4', 'vars': ['n'], 'noX': True}, 'n^2+4', 'n', vx={'n': 2.3}, chk=2.3 ** 2 + 4)]),
        Q(12, [
            P('', '$y$ is inversely proportional to $x^2$. When $x=3$, $y=8$. Find $y$ when $x=6$.', 3, '13.direct', {'t': 'num', 'a': '2', 'wrong': [{'v': '4', 'msg': 'inversely proportional to x²: doubling x divides y by 4'}]}, 'y=2', chk=72 / 36)]),
        Q(13, [
            P('a', 'Find $f(-4)$.', 1, '17.notation', {'t': 'num', 'a': '-10'}, '-10', chk=3 * -4 + 2),
            P('b', 'Find $f^{-1}(x)$.', 2, '17.inverse', {'t': 'expr', 'a': '(x-2)/3'}, 'f^{-1}(x)=\\dfrac{x-2}{3}', 'x', fx=lambda x: (x - 2) / 3),
            P('c', 'Find $gf(x)$. Give your answer in the form $ax^2+bx+c$.', 3, '17.composite', {'t': 'expr', 'a': '9x^2+12x+3', 'form': EXPF, 'hints': [{'e': '3x^2-1', 'msg': 'that is fg(x): gf(x) means do f first'}]}, '9x^2+12x+3', 'x', fx=lambda x: (3 * x + 2) ** 2 - 1)],
          stem='$f(x)=3x+2$ and $g(x)=x^2-1$.'),
        Q(14, [
            P('a', 'Find the coordinates of the midpoint of $AB$.', 1, '18.gradient', {'t': 'point', 'a': '(2,1)'}, '(2,\\,1)', 'point', pchk=[2, 1]),
            P('b', 'Find the gradient of $AB$.', 1, '18.gradient', {'t': 'num', 'a': '-1'}, '-1', chk=(-2 - 4) / (5 + 1)),
            P('c', 'Find the equation of the perpendicular bisector of $AB$.', 3, '18.perpendicular', {'t': 'eqn', 'a': 'y=x-1'}, 'y=x-1', 'line'),
            P('d', 'Find the gradient of the line $2y=3x+7$.', 2, '18.equations', {'t': 'num', 'a': '3/2', 'wrong': [{'v': '3', 'msg': 'divide by 2 first: y = 1.5x + 3.5'}]}, '\\tfrac32', chk=1.5)],
          stem='$A$ is the point $(-1,\\,4)$ and $B$ is the point $(5,\\,-2)$.'),
        Q(15, [
            P('', 'The probability that a spinner lands on red is 0.3. The spinner is spun twice. Find the probability that it lands on red at least once.', 3, '30.combined', {'t': 'num', 'a': '0.51', 'wrong': [{'v': '0.6', 'msg': 'adding counts red-red twice: use 1 − P(no red)'}]}, '1-0.7^2=0.51', chk=1 - 0.7 ** 2)]),
        Q(16, [
            P('a', 'Triangle $T$ is reflected in the line $x=-1$. Find the coordinates of the vertices of the image.', 2, '28.images', {'t': 'points', 'a': ['(-3, 1)', '(-5, 1)', '(-3, 4)']}, '(-3,1),\\ (-5,1),\\ (-3,4)', 'points'),
            P('b', 'Triangle $T$ is mapped onto the triangle with vertices $(-1,\\,-1)$, $(-3,\\,-1)$ and $(-1,\\,-4)$ by a rotation of $180^\\circ$. Find the centre of the rotation.', 2, '28.describing', {'t': 'point', 'a': '(0,0)'}, '(0,\\,0)', 'point', pchk=[0, 0])],
          stem='The diagram shows triangle $T$ on a coordinate grid. Its vertices are $(1,\\,1)$, $(3,\\,1)$ and $(1,\\,4)$.'),
        Q(17, [
            P('a', 'Find $\\overrightarrow{OP}$ in terms of $\\mathbf a$ and $\\mathbf b$. Give your answer in its simplest form.', 2, '29.geometry', {'t': 'expr', 'a': '3a/4+b/4', 'vars': ['a', 'b'], 'noX': True}, '\\tfrac34\\mathbf a+\\tfrac14\\mathbf b', 'ab', vx={'a': 1.3, 'b': 0.4}, chk=0.75 * 1.3 + 0.1),
            P('b', '$\\mathbf p=\\begin{pmatrix}3\\\\-1\\end{pmatrix}$ and $\\mathbf q=\\begin{pmatrix}-2\\\\4\\end{pmatrix}$. Find $2\\mathbf p-\\mathbf q$ as a column vector.', 1, '29.column', {'t': 'vec', 'a': '(8, -6)'}, '\\begin{pmatrix}8\\\\-6\\end{pmatrix}', 'vec', chk=[8, -6])],
          stem='$\\overrightarrow{OA}=\\mathbf a$ and $\\overrightarrow{OB}=\\mathbf b$. $P$ is the point on $AB$ such that $AP:PB=1:3$.'),
        Q(18, [
            P('a', 'A trapezium has parallel sides of 6 cm and 10 cm. The distance between them is 5 cm. Find its area.', 2, '23.area', {'t': 'num', 'a': '40'}, '40\\text{ cm}^2', 'num', chk=0.5 * 16 * 5),
            P('b', 'Change 3.2 litres into $\\text{cm}^3$.', 1, '23.units', {'t': 'num', 'a': '3200'}, '3200', chk=3200)]),
        Q(19, [
            P('', 'The bearing of $B$ from $A$ is $064^\\circ$. Find the bearing of $A$ from $B$.', 2, '19.bearings', {'t': 'num', 'a': '244'}, '244^\\circ', 'num', chk=64 + 180)]),
        Q(20, [
            P('', 'Triangles $PQR$ and $XYZ$ are mathematically similar. $PQ=4$ cm, $XY=10$ cm and $QR=6$ cm. Find $YZ$.', 2, '20.similar', {'t': 'num', 'a': '15'}, '15\\text{ cm}', 'num', chk=6 * 10 / 4)]),
        Q(21, [
            P('', 'Find the size of each exterior angle of a regular polygon with 15 sides.', 2, '21.polygons', {'t': 'num', 'a': '24'}, '24^\\circ', 'num', chk=360 / 15)]),
        Q(22, [
            P('', '$A$, $B$ and $C$ lie on a circle with centre $O$, and $B$ is on the major arc $AC$. Angle $AOC=128^\\circ$. Find angle $ABC$.', 2, '22.angles', {'t': 'num', 'a': '64', 'wrong': [{'v': '128', 'msg': 'the angle at the circumference is half the angle at the centre'}]}, '64^\\circ', 'num', chk=128 / 2)]),
        Q(23, [
            P('', 'A cylinder has radius 5 cm and height 6 cm. Find its volume in terms of $\\pi$.', 2, '24.prisms', {'t': 'num', 'a': '150pi', 'exact': True}, '150\\pi\\text{ cm}^3', 'pi', chk=math.pi * 25 * 6)]),
        Q(24, [
            P('', 'A right-angled triangle has shorter sides 9 cm and 12 cm. Find the length of the hypotenuse.', 2, '25.pythagoras', {'t': 'num', 'a': '15'}, '15\\text{ cm}', 'num', chk=math.hypot(9, 12))]),
        Q(25, [
            P('', 'Solve $\\sin x=\\dfrac12$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.', 2, '26.graphs', {'t': 'list', 'a': ['30', '150']}, '30^\\circ,\\ 150^\\circ', 'list', chk=[30, 150])]),
        Q(26, [
            P('', 'The mean of five numbers is 8. Four of the numbers are 3, 7, 9 and 12. Find the fifth number.', 2, '31.averages', {'t': 'num', 'a': '9'}, '9', chk=5 * 8 - (3 + 7 + 9 + 12))]),
        Q(27, [
            P('', 'In a histogram, the class $20<t\\leqslant50$ has frequency 24. Find its frequency density.', 1, '32.histograms', {'t': 'num', 'a': '0.8'}, '0.8', chk=24 / 30)]),
    ]}

# ======================================================================== Mock Paper 4, version B (calculator, no Topic 16)
_b_ci = 5000 * 1.035 ** 4
_b_q1, _b_q2 = (5 + math.sqrt(73)) / 6, (5 - math.sqrt(73)) / 6
_b_fr = math.sqrt(10)
_b_QR = math.sqrt(8.5 ** 2 + 11.2 ** 2 - 2 * 8.5 * 11.2 * math.cos(47 * D))
_b_Q = math.acos((8.5 ** 2 + _b_QR ** 2 - 11.2 ** 2) / (2 * 8.5 * _b_QR)) / D
_b_area = 0.5 * 8.5 * 11.2 * math.sin(47 * D)
_b_tan = math.atan(7 / 3) / D
_b_diag = math.sqrt(100 + 36 + 16)
_b_dang = math.asin(4 / _b_diag) / D
_b_mean = (10 * 6 + 30 * 14 + 50 * 25 + 80 * 15) / 60
M4B = {
    'id': 'M4B', 'set': 'mock', 'paper': 4, 'version': 'B', 'calc': True, 'title': 'Paper 4', 'time': '2 hours', 'minutes': 120, 'total': 100,
    'questions': [
        Q(1, [
            P('', '\\$3600 is shared between Lena and Omar in the ratio $4:5$. Find Lena\'s share.', 2, '5.ratio', {'t': 'num', 'a': '1600'}, '\\$1600', 'num', chk=3600 * 4 / 9)]),
        Q(2, [
            P('a', '\\$5000 is invested at 3.5% per year compound interest. Find its value after 4 years.', 3, '6.interest', {'t': 'num', 'a': f'{_b_ci:.2f}', 'within': 0.006, 'wrong': [{'v': '5700', 'msg': 'that is simple interest'}]}, f'\\${_b_ci:.2f}', 'money', chk=_b_ci, rel=1e-4),
            P('b', 'In a sale, all prices are reduced by 12%. A coat costs \\$264 in the sale. Find its price before the sale.', 2, '6.reverse', {'t': 'num', 'a': '300', 'wrong': [{'v': num(264 * 1.12), 'msg': 'divide by 0.88: the sale price is 88% of the original', 'sf': True}]}, '\\$300', 'num', chk=264 / 0.88),
            P('c', 'The number of members of a club increases from 45 to 54. Find the percentage increase.', 2, '6.change', {'t': 'num', 'a': '20'}, '20\\%', 'num', chk=9 / 45 * 100)]),
        Q(3, [
            P('a', 'Find the acceleration of the car during the first 8 seconds.', 1, '14.speed', {'t': 'num', 'a': '2.5'}, '2.5\\text{ m/s}^2', 'num', chk=20 / 8),
            P('b', 'Find the total distance travelled.', 3, '14.speed', {'t': 'num', 'a': '600'}, '600\\text{ m}', 'num', chk=0.5 * 8 * 20 + 20 * 20 + 0.5 * 12 * 20),
            P('c', 'Find the average speed for the whole journey.', 1, '14.speed', {'t': 'num', 'a': '15'}, '15\\text{ m/s}', 'num', chk=600 / 40)],
          stem='The diagram shows the speed–time graph of a car\'s journey.'),
        Q(4, [
            P('', 'The length and width of a rectangle are 8.4 cm and 5.2 cm, each correct to the nearest 0.1 cm. Find the upper bound of the area of the rectangle.', 3, '4.bounds',
              {'t': 'num', 'a': '44.3625', 'exact': True, 'wrong': [{'v': num(8.35 * 5.15), 'msg': 'that is the lower bound: use 8.45 and 5.25'}, {'v': num(8.4 * 5.2), 'msg': 'use the upper bounds of the length and the width'}]}, '8.45\\times5.25=44.3625\\text{ cm}^2', 'num', chk=8.45 * 5.25)]),
        Q(5, [
            P('a', 'Calculate an estimate of the mean mass.', 4, '31.averages', {'t': 'num', 'a': num(_b_mean)}, f'{_b_mean:.4g}\\text{{ g}}', 'sf', chk=_b_mean),
            P('b', 'Find the frequency density for the class $60<m\\leqslant100$.', 1, '32.histograms', {'t': 'num', 'a': '0.375'}, '0.375', chk=15 / 40),
            P('c', 'Find the cumulative frequency for $m\\leqslant40$.', 1, '32.cumulative', {'t': 'num', 'a': '20'}, '20', chk=6 + 14)],
          stem='The table shows the masses, $m$ grams, of 60 apples. ' + tab([['\\text{Mass }(m)', '0<m\\leqslant20', '20<m\\leqslant40', '40<m\\leqslant60', '60<m\\leqslant100'], ['\\text{Frequency}', '6', '14', '25', '15']])),
        Q(6, [
            P('a', 'Solve $3x^2-5x-4=0$. Give your answers correct to 2 decimal places.', 3, '10.formula', {'t': 'list', 'a': [f'{_b_q1:.2f}', f'{_b_q2:.2f}'], 'exact': True}, f'{_b_q1:.2f},\\ {_b_q2:.2f}', 'dp2', chk=[round(_b_q1, 2), round(_b_q2, 2)]),
            P('b', 'Solve $2x^2+7x-15=0$.', 2, '10.factorising', {'t': 'list', 'a': ['3/2', '-5']}, 'x=1.5,\\ x=-5', 'list', chk=[1.5, -5]),
            P('c', 'A right-angled triangle has sides $x$ cm, $(x+7)$ cm and $(x+8)$ cm, where $(x+8)$ cm is the hypotenuse. Find the value of $x$.', 4, '10.forming', {'t': 'num', 'a': '5', 'wrong': [{'v': '-3', 'msg': 'reject x = −3: a length cannot be negative'}]}, 'x=5', chk=root(lambda x: x * x + (x + 7) ** 2 - (x + 8) ** 2, 0, 20)),
            P('d', 'Solve the simultaneous equations $y=2x+1$ and $x^2+y^2=34$.', 5, '10.nonlinear', {'t': 'points', 'a': ['(2.2, 5.4)', '(-3, -5)']}, '(2.2,\\,5.4)\\text{ and }(-3,\\,-5)', 'points')]),
        Q(7, [
            P('a', 'Solve $\\dfrac{3}{x-1}-\\dfrac{2}{x+2}=1$. Give your answers correct to 2 decimal places.', 4, '9.fractional', {'t': 'list', 'a': [f'{_b_fr:.2f}', f'{-_b_fr:.2f}'], 'exact': True}, f'\\pm{_b_fr:.2f}', 'dp2', chk=[round(_b_fr, 2), round(-_b_fr, 2)]),
            P('b', 'Make $x$ the subject of $y=\\dfrac{ax+3}{x-2}$.', 3, '9.subject', {'t': 'expr', 'a': '(2y+3)/(y-a)', 'vars': ['y', 'a'], 'noX': True, 'dom': [3, 5]}, 'x=\\dfrac{2y+3}{y-a}', vx={'y': 4.3, 'a': 1.6},
              chk=root(lambda x: (1.6 * x + 3) / (x - 2) - 4.3, 2.0001, 100))]),
        Q(8, [
            P('a', 'Find $h(1.5)$.', 1, '17.notation', {'t': 'num', 'a': '8'}, '8', chk=4 ** 1.5),
            P('b', 'Find $g^{-1}(x)$.', 2, '17.inverse', {'t': 'expr', 'a': '1/x-3', 'dom': [0.2, 2]}, 'g^{-1}(x)=\\dfrac1x-3', 'x', fx=lambda x: 1 / x - 3),
            P('c', 'Find $fg(x)$. Give your answer as a single fraction.', 2, '17.composite', {'t': 'expr', 'a': '(-5x-13)/(x+3)', 'dom': [0, 3], 'form': {'re': r'^[^/]*/\(?[^()/]*\)?$', 'msg': 'Right expression. Now write it as a single fraction.'}}, '\\dfrac{-5x-13}{x+3}', 'x', fx=lambda x: 2 / (x + 3) - 5),
            P('d', 'Solve $h(x)=\\dfrac{1}{16}$.', 2, '17.notation', {'t': 'num', 'a': '-2'}, 'x=-2', chk=math.log(1 / 16, 4))],
          stem='$f(x)=2x-5$, $g(x)=\\dfrac{1}{x+3}$ and $h(x)=4^x$.'),
        Q(9, [
            P('a', 'Calculate $QR$.', 3, '26.cosine', {'t': 'num', 'a': num(_b_QR)}, f'{_b_QR:.3g}\\text{{ cm}}', 'sf', chk=_b_QR),
            P('b', 'Calculate angle $PQR$.', 3, '26.sine', {'t': 'num', 'a': num(_b_Q)}, f'{_b_Q:.1f}^\\circ', 'deg', chk=180 - 47 - math.asin(8.5 * math.sin(47 * D) / _b_QR) / D),
            P('c', 'Calculate the area of triangle $PQR$.', 2, '26.cosine', {'t': 'num', 'a': num(_b_area)}, f'{_b_area:.3g}\\text{{ cm}}^2', 'sf', chk=_b_area),
            P('d', 'Solve $3\\tan x=7$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.', 3, '26.graphs', {'t': 'list', 'a': [num(_b_tan), num(180 + _b_tan)]}, f'{_b_tan:.1f}^\\circ,\\ {180 + _b_tan:.1f}^\\circ', 'list', chk=[_b_tan, 180 + _b_tan])],
          stem='In triangle $PQR$, $PQ=8.5$ cm, $PR=11.2$ cm and angle $QPR=47^\\circ$.'),
        Q(10, [
            P('a', 'Calculate the length of the diagonal $AG$.', 3, '27.lengths', {'t': 'num', 'a': num(_b_diag)}, f'{_b_diag:.3g}\\text{{ cm}}', 'sf', chk=_b_diag),
            P('b', 'Calculate the angle between $AG$ and the base $ABCD$.', 2, '27.angles', {'t': 'num', 'a': num(_b_dang)}, f'{_b_dang:.1f}^\\circ', 'deg', chk=math.atan(4 / math.hypot(10, 6)) / D)],
          stem='The diagram shows a cuboid $ABCDEFGH$. $AB=10$ cm, $BC=6$ cm and $CG=4$ cm.'),
        Q(11, [
            P('a', 'A solid is made from a cylinder of radius 3 cm and height 8 cm, with a hemisphere of radius 3 cm on top. Find the volume of the solid.', 3, '24.compound', {'t': 'num', 'a': num(90 * math.pi)}, f'{90 * math.pi:.4g}\\text{{ cm}}^3', 'sf', chk=math.pi * 9 * 8 + 2 / 3 * math.pi * 27),
            P('b', 'A cone has base radius 5 cm and slant height 13 cm. Find its curved surface area.', 2, '24.cones', {'t': 'num', 'a': num(65 * math.pi)}, f'{65 * math.pi:.4g}\\text{{ cm}}^2', 'sf', chk=math.pi * 5 * 13)]),
        Q(12, [
            P('a', 'Find how far up the wall the ladder reaches.', 2, '25.pythagoras', {'t': 'num', 'a': num(math.sqrt(6.5 ** 2 - 2.1 ** 2))}, f'{math.sqrt(6.5 ** 2 - 2.1 ** 2):.3g}\\text{{ m}}', 'sf', chk=math.sqrt(6.5 ** 2 - 2.1 ** 2)),
            P('b', 'Find the angle between the ladder and the ground.', 2, '25.sohcahtoa', {'t': 'num', 'a': num(math.acos(2.1 / 6.5) / D)}, f'{math.acos(2.1 / 6.5) / D:.1f}^\\circ', 'deg', chk=math.acos(2.1 / 6.5) / D)],
          stem='A ladder 6.5 m long leans against a vertical wall. The foot of the ladder is on horizontal ground, 2.1 m from the wall.'),
        Q(13, [
            P('a', 'Find the probability that both counters are green.', 2, '30.combined', {'t': 'num', 'a': '7/22', 'wrong': [{'v': '49/144', 'msg': 'the first counter is not replaced'}]}, '\\dfrac{7}{12}\\times\\dfrac{6}{11}=\\dfrac{7}{22}', chk=7 / 12 * 6 / 11),
            P('b', 'Find the probability that at least one counter is white.', 2, '30.combined', {'t': 'num', 'a': '15/22'}, '1-\\dfrac{7}{22}=\\dfrac{15}{22}', chk=1 - 7 / 12 * 6 / 11),
            P('c', 'The two counters are the same colour. Find the probability that they are both green.', 2, '30.conditional', {'t': 'num', 'a': '21/31'}, '\\dfrac{42}{42+20}=\\dfrac{21}{31}', chk=(7 * 6) / (7 * 6 + 5 * 4)),
            P('d', 'Instead, three counters are taken at random without replacement. Find the probability that they are all the same colour.', 2, '30.combined', {'t': 'num', 'a': '9/44'}, '\\dfrac{210+60}{1320}=\\dfrac{9}{44}', chk=(7 * 6 * 5 + 5 * 4 * 3) / (12 * 11 * 10))],
          stem='A bag contains 7 green counters and 5 white counters. Two counters are taken at random without replacement.'),
        Q(14, [
            P('a', 'Find the $n$th term of the sequence $2,\\ 9,\\ 16,\\ 23,\\ \\dots$', 1, '12.linear', {'t': 'expr', 'a': '7n-5', 'vars': ['n'], 'noX': True}, '7n-5', 'n', vx={'n': 2.3}, chk=7 * 2.3 - 5),
            P('b', 'The $n$th term of another sequence is $4\\times3^{n-1}$. Find the first term of this sequence that is greater than 10\\,000.', 2, '12.nonlinear', {'t': 'num', 'a': '26244'}, '26\\,244', chk=next(4 * 3 ** (n - 1) for n in range(1, 30) if 4 * 3 ** (n - 1) > 10000))]),
        Q(15, [
            P('', '$y$ is directly proportional to $\\sqrt x$. When $x=16$, $y=12$. Find $x$ when $y=21$.', 3, '13.direct', {'t': 'num', 'a': '49'}, 'x=49', chk=(21 / 3) ** 2)]),
        Q(16, [
            P('', 'A line has gradient $-\\tfrac12$ and passes through the point $(2,\\,-3)$. Find the coordinates of the point where it crosses the $x$-axis.', 3, '18.equations', {'t': 'point', 'a': '(-4,0)'}, '(-4,\\,0)', 'point', pchk=[root(lambda x: -3 - 0.5 * (x - 2), -20, 20), 0])]),
        Q(17, [
            P('', 'Two mathematically similar jugs have volumes $54\\text{ cm}^3$ and $250\\text{ cm}^3$. The smaller jug is 6 cm tall. Find the height of the larger jug.', 3, '20.areavolume', {'t': 'num', 'a': '10', 'wrong': [{'v': num(6 * 250 / 54), 'msg': 'for volumes, the scale factor is cubed: take the cube root', 'sf': True}]}, '10\\text{ cm}', 'num', chk=6 * (250 / 54) ** (1 / 3))]),
        Q(18, [
            P('a', 'Find the value of $y$ when $x=-1.5$.', 1, '15.tables', {'t': 'num', 'a': '2.125'}, '2.125', chk=(-1.5) ** 3 + 4.5 + 1),
            P('b', 'The graph of $y=x^3-3x+1$ is drawn. Find the equation of the straight line that you should draw on it to solve $x^3-5x+2=0$.', 1, '15.tables', {'t': 'eqn', 'a': 'y=2x-1'}, 'y=2x-1', 'line')],
          stem='This question is about the curve $y=x^3-3x+1$.'),
        Q(19, [
            P('a', 'Find the magnitude of $\\begin{pmatrix}5\\\\-12\\end{pmatrix}$.', 1, '29.column', {'t': 'num', 'a': '13'}, '13', chk=math.hypot(5, 12)),
            P('b', '$\\mathbf a=\\begin{pmatrix}2\\\\5\\end{pmatrix}$ and $\\mathbf b=\\begin{pmatrix}-1\\\\3\\end{pmatrix}$. Find $2\\mathbf a-3\\mathbf b$ as a column vector.', 1, '29.column', {'t': 'vec', 'a': '(7, 1)'}, '\\begin{pmatrix}7\\\\1\\end{pmatrix}', 'vec', chk=[7, 1])]),
    ]}


# Parts left out so that each paper is 100 marks (question number + part letter, or the question number alone).
DROP = {
    'P2A': ['1b', '2b', '4d', '5a', '8b', '9a', '12c', '13d', '14', '16c', '17b', '18c', '20a', '22b', '24b', '26', '29'],
    'P4A': ['1b', '2c', '3c', '5c', '8a', '13c', '15c', '18b', '20', '21', '22', '23', '24', '26', '27'],
    'M2A': ['2a', '4c', '12a', '13a', '14c', '15c', '16c', '17c', '18c', '20b', '21a', '25b', '26'],
    'M4A': ['1b', '2a', '3c', '45', '6a', '8a', '9a', '12c', '13c', '15b', '17b', '18b', '20', '21', '23', '25'],
}


# Diagrams (drawn by figs_assess.py), by the question number or question + part before trimming.
FIGS = {
    'P2A': {'15': 'p2a-vectors', '16': 'p2a-grid-T', '17c': 'p2a-tangents', '18a': 'p2a-sector', '18b': 'p2a-cone', '19a': 'p2a-tri30'},
    'P4A': {'3': 'p4a-speed', '10': 'p4a-triangle', '12': 'p4a-cuboid', '13b': 'p4a-sector', '16': 'p4a-tree', '17a': 'p4a-vectors', '25': 'p4a-bearing'},
    'M2A': {'14': 'm2a-vectors', '15': 'm2a-grid-S', '16b': 'm2a-diameter', '17a': 'm2a-sector', '17b': 'm2a-cylinder', '18c': 'm2a-right', '24': 'm2a-parallel'},
    'M4A': {'3': 'm4a-speed', '10': 'm4a-triangle', '12': 'm4a-pyramid', '13b': 'm4a-frustum', '17a': 'm4a-vectors', '24': 'm4a-tower'},
    'M2B': {'16': 'm2b-grid-T', '17': 'm2b-vectors', '22': 'm2b-centre'},
    'M4B': {'3': 'm4b-speed', '9': 'm4b-triangle', '10': 'm4b-cuboid', '11a': 'm4b-cylhemi', '12': 'm4b-ladder'},
}


def add_figs(paper):
    for q in paper['questions']:
        if str(q['n']) in FIGS.get(paper['id'], {}):
            q['fig'] = FIGS[paper['id']][str(q['n'])]
        for p in q['parts']:
            k = f"{q['n']}{p['l']}"
            if p['l'] and k in FIGS.get(paper['id'], {}):
                p['fig'] = FIGS[paper['id']][k]
    return paper


def trim(paper):
    """Drop the listed parts, then number the questions 1, 2, 3, ... and letter the parts a, b, c, ..."""
    drop = set(DROP.get(paper['id'], []))
    qs = []
    for q in paper['questions']:
        if str(q['n']) in drop:
            continue
        parts = [p for p in q['parts'] if f"{q['n']}{p['l']}" not in drop]
        if not parts:
            continue
        for i, p in enumerate(parts):
            p['l'] = '' if len(parts) == 1 else 'abcdefgh'[i]
        q = dict(q, parts=parts, n=len(qs) + 1)
        qs.append(q)
    paper['questions'] = qs
    return paper


PAPERS = [trim(add_figs(p)) for p in (P2A, P4A, M2A, M4A, M2B, M4B)]
