"""AA SL exam-style papers, version A. New questions in the style of the IB papers (not copied).
Like the real SL papers: 80 marks, 90 minutes, Section A (short questions) then Section B (longer questions).
Paper 1: no technology. Paper 2: GDC. The topic spread follows topic-weights.json (20 past papers):
P1 leans on 19, 6, 2, 4, 20, 14 and 1; P2 on 9, 2 (incl. finance), 15, 16, 21, 13 and 8.
Each part: l, q, marks, skill (diagnostic/skill-map.json), part (engine), show (LaTeX answer), optional type
(a key of TYPING) and a check (see build_assess.py)."""
import math
from assess_maths import normcdf, invnorm, binpdf, bincdf, root, integrate, deriv, num, D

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
    'r': 'Type your answer in terms of r.',
    'exact': 'Give an exact answer, e.g. 2sqrt3 or 3ln2 + 1.',
    'pi': 'Give an exact answer. Type π as pi.',
    'pilist': 'Type all the answers, separated by commas. Give exact answers: type π as pi, e.g. 3pi/4.',
    'log': 'Type log for log base 10, e.g. log(5).',
}


def P(l, q, marks, skill, part, show, type=None, **chk):
    d = {'l': l, 'q': q, 'marks': marks, 'skill': skill, 'part': part, 'show': show}
    if type:
        d['type'] = type
    d.update(chk)
    return d


# ---------------------------------------------------------------- Paper 1 (no technology)
P1 = {
    'id': 'P1A', 'paper': 1, 'version': 'A', 'calc': False, 'title': 'Paper 1', 'time': '90 minutes', 'minutes': 90, 'total': 80,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'An arithmetic sequence has $u_1=5$ and $u_4=17$.', 'parts': [
            P('a', 'Find the common difference.', 2, '2.arithmetic', {'t': 'num', 'a': '4'}, 'd=4', chk=(17 - 5) / 3),
            P('b', 'Find $S_{20}$, the sum of the first 20 terms.', 2, '2.arithmetic', {'t': 'num', 'a': '860'}, 'S_{20}=860', chk=sum(5 + 4 * k for k in range(20)))]},
        {'n': 2, 'section': 'A', 'stem': 'Let $f(x)=2x-3$ and $g(x)=x^2+1$, for $x\\in\\mathbb{R}$.', 'parts': [
            P('a', 'Find $f^{-1}(x)$.', 2, '4.inverse', {'t': 'expr', 'a': '(x+3)/2'}, 'f^{-1}(x)=\\dfrac{x+3}{2}', 'x', fx=lambda x: (x + 3) / 2),
            P('b', 'Find $(g\\circ f)(2)$.', 2, '4.composite', {'t': 'num', 'a': '2', 'wrong': [{'v': '9', 'msg': 'found (f ∘ g)(2): g ∘ f means do f first'}]}, '(g\\circ f)(2)=2', chk=(2 * 2 - 3) ** 2 + 1),
            P('c', 'Solve $(f\\circ g)(x)=9$.', 2, '4.composite', {'t': 'list', 'a': ['sqrt(5)', '-sqrt(5)'], 'exact': True}, 'x=\\pm\\sqrt5', 'list', chk=[math.sqrt(5), -math.sqrt(5)])]},
        {'n': 3, 'section': 'A', 'parts': [
            P('a', 'Find the value of $\\log_3 81$.', 1, '1.logs', {'t': 'num', 'a': '4'}, '4', chk=math.log(81, 3)),
            P('b', 'Find the value of $\\log 4+\\log 25$.', 2, '1.logs', {'t': 'num', 'a': '2', 'wrong': [{'v': 'log(29)', 'msg': 'adding logs multiplies the numbers: log 4 + log 25 = log 100'}]}, '2', chk=math.log10(100)),
            P('c', 'Solve $\\log_2 x+\\log_2(x-2)=3$.', 3, '1.equations', {'t': 'list', 'a': ['4'], 'reject': {'-2': 'x = −2 must be rejected: you can\'t take the log of a negative number'}}, 'x=4', 'list', chk=[4])]},
        {'n': 4, 'section': 'A', 'stem': 'Let $f(x)=x^2-6x+5$.', 'parts': [
            P('a', 'Write $f(x)$ in the form $(x-h)^2+k$.', 2, '6.forms', {'t': 'expr', 'a': '(x-3)^2-4', 'form': {'re': '^\\(x-3\\)\\^\\(?2\\)?-4$', 'msg': 'not in the form (x − h)² + k'}}, '(x-3)^2-4', fx=lambda x: x * x - 6 * x + 5),
            P('b', 'Write down the coordinates of the vertex of the graph of $y=f(x)$.', 1, '6.forms', {'t': 'point', 'a': '(3,-4)'}, '(3,\\,-4)', 'point'),
            P('c', 'The line $y=2x+c$ is a tangent to the graph of $y=f(x)$. Find the value of $c$.', 3, '6.discriminant', {'t': 'num', 'a': '-11'}, 'c=-11',
              chk=(lambda: (lambda x0: (x0 * x0 - 6 * x0 + 5) - 2 * x0)(4))())]},
        {'n': 5, 'section': 'A', 'stem': 'For two events $A$ and $B$, $P(A)=0.4$, $P(B)=0.5$ and $P(A\\cup B)=0.7$.', 'parts': [
            P('a', 'Find $P(A\\cap B)$.', 2, '14.samplespace', {'t': 'num', 'a': '0.2'}, '0.2', chk=0.4 + 0.5 - 0.7),
            P('b', 'Find $P(A\\mid B)$.', 2, '14.conditional', {'t': 'num', 'a': '0.4'}, '0.4', chk=0.2 / 0.5),
            P('c', 'Are $A$ and $B$ independent?', 2, '14.combined', {'t': 'choice', 'a': 0, 'opts': ['Yes, because $P(A\\cap B)=P(A)\\times P(B)$', 'No, because $P(A\\cap B)\\neq0$', 'No, because $P(A)+P(B)\\neq1$']}, '\\text{Yes: } 0.4\\times0.5=0.2=P(A\\cap B)')]},
        {'n': 6, 'section': 'A', 'stem': 'Let $\\sin\\theta=\\dfrac13$, where $\\dfrac{\\pi}{2}<\\theta<\\pi$.', 'parts': [
            P('a', 'Find the exact value of $\\cos\\theta$.', 2, '10.unitcircle', {'t': 'num', 'a': '-2sqrt(2)/3', 'exact': True, 'wrong': [{'v': '2sqrt(2)/3', 'msg': 'cosine is negative in the second quadrant'}]}, '-\\dfrac{2\\sqrt2}{3}', 'exact', chk=math.cos(math.pi - math.asin(1 / 3))),
            P('b', 'Find the exact value of $\\sin2\\theta$.', 3, '10.identities', {'t': 'num', 'a': '-4sqrt(2)/9', 'exact': True}, '-\\dfrac{4\\sqrt2}{9}', 'exact', chk=math.sin(2 * (math.pi - math.asin(1 / 3))))]},
        {'n': 7, 'section': 'A', 'parts': [
            P('', 'Solve $2\\sin^2x-\\sin x-1=0$ for $0\\leqslant x\\leqslant2\\pi$.', 4, '11.analytic', {'t': 'list', 'a': ['pi/2', '7pi/6', '11pi/6'], 'exact': True}, 'x=\\dfrac{\\pi}{2},\\ \\dfrac{7\\pi}{6},\\ \\dfrac{11\\pi}{6}', 'pilist',
              chk=[math.pi / 2, 7 * math.pi / 6, 11 * math.pi / 6])]},
        {'n': 8, 'section': 'A', 'stem': 'Let $f(x)=xe^{2x}$.', 'parts': [
            P('a', 'Find $f\'(x)$.', 2, '18.productquotient', {'t': 'expr', 'a': 'e^(2x)+2x*e^(2x)', 'dom': [0.2, 1.5]}, 'f\'(x)=e^{2x}+2xe^{2x}', 'x', dchk=lambda x: x * math.exp(2 * x)),
            P('b', 'Find the $x$-coordinate of the stationary point of the graph of $f$.', 2, '19.maxmin', {'t': 'num', 'a': '-1/2'}, 'x=-\\tfrac12', chk=root(lambda x: math.exp(2 * x) * (1 + 2 * x), -2, 0)),
            P('c', 'Find the equation of the tangent to the graph of $f$ at the origin.', 2, '17.tangents', {'t': 'eqn', 'a': 'y=x', 'through': [0, 0]}, 'y=x', 'line')]},
        # ---------------- Section B
        {'n': 9, 'section': 'B', 'stem': 'Let $f(x)=x^3-6x^2+9x$, for $0\\leqslant x\\leqslant4$.', 'parts': [
            P('a', 'Find $f\'(x)$.', 2, '17.differentiating', {'t': 'expr', 'a': '3x^2-12x+9'}, 'f\'(x)=3x^2-12x+9', 'x', dchk=lambda x: x ** 3 - 6 * x * x + 9 * x),
            P('b', 'Find the coordinates of the local maximum point.', 3, '19.maxmin', {'t': 'point', 'a': '(1,4)', 'wrong': [{'v': '(3,0)', 'msg': 'that is the local minimum'}]}, '(1,\\,4)', 'point'),
            P('c', 'Find the coordinates of the local minimum point.', 2, '19.maxmin', {'t': 'point', 'a': '(3,0)'}, '(3,\\,0)', 'point'),
            P('d', 'Find the coordinates of the point of inflexion.', 2, '19.inflexion', {'t': 'point', 'a': '(2,2)'}, '(2,\\,2)', 'point'),
            P('e', 'Find the area of the region enclosed by the graph of $f$ and the $x$-axis.', 4, '20.definite', {'t': 'num', 'a': '27/4'}, '\\dfrac{27}{4}', chk=integrate(lambda x: x ** 3 - 6 * x * x + 9 * x, 0, 3))]},
        {'n': 10, 'section': 'B', 'stem': 'A geometric sequence has $u_1=48$ and $u_4=6$.', 'parts': [
            P('a', 'Find the common ratio.', 2, '2.geometric', {'t': 'num', 'a': '1/2'}, 'r=\\tfrac12', chk=(6 / 48) ** (1 / 3)),
            P('b', 'Find the sum to infinity.', 2, '2.infinity', {'t': 'num', 'a': '96'}, 'S_\\infty=96', chk=48 / 0.5),
            P('c', 'Find the least value of $n$ for which $S_n>95$.', 4, '2.geometric', {'t': 'num', 'a': '7'}, 'n=7',
              chk=next(n for n in range(1, 50) if 96 * (1 - 0.5 ** n) > 95)),
            P('d', 'Find the constant term in the expansion of $\\left(x+\\dfrac{3}{x^2}\\right)^6$.', 3, '3.terms', {'t': 'num', 'a': '135'}, '135', chk=math.comb(6, 2) * 3 ** 2)]},
        {'n': 11, 'section': 'B', 'stem': 'Let $f(x)=\\dfrac{3}{x-2}+1$, for $x\\neq2$.', 'parts': [
            P('a', 'Write down the equation of the vertical asymptote of the graph of $f$.', 1, '7.rational', {'t': 'line', 'a': 'x=2'}, 'x=2'),
            P('b', 'Write down the equation of the horizontal asymptote of the graph of $f$.', 1, '7.rational', {'t': 'line', 'a': 'y=1'}, 'y=1'),
            P('c', 'Find the $x$-intercept of the graph of $f$.', 2, '7.rational', {'t': 'num', 'a': '-1'}, 'x=-1', chk=root(lambda x: 3 / (x - 2) + 1, -5, 1.5)),
            P('d', 'Find $f^{-1}(x)$.', 3, '4.inverse', {'t': 'expr', 'a': '2+3/(x-1)', 'dom': [1.5, 4]}, 'f^{-1}(x)=2+\\dfrac{3}{x-1}', 'x', fx=lambda x: 2 + 3 / (x - 1)),
            P('e', 'The graph of $f$ is translated 3 units to the right and 1 unit down to give the graph of $g$. Find $g(x)$.', 2, '5.transformations', {'t': 'expr', 'a': '3/(x-5)', 'dom': [6, 9]}, 'g(x)=\\dfrac{3}{x-5}', 'x', fx=lambda x: 3 / (x - 5)),
            P('f', 'Find the exact value of $\\displaystyle\\int_3^5 f(x)\\,\\mathrm{d}x$.', 4, '20.inspection', {'t': 'num', 'a': '3ln(3)+2', 'exact': True}, '3\\ln3+2', 'exact', chk=integrate(lambda x: 3 / (x - 2) + 1, 3, 5))]},
    ]}

# ---------------------------------------------------------------- Paper 2 (GDC)
_BC = math.sqrt(64 + 121 - 176 * math.cos(40 * D))
_B = math.acos((64 + _BC ** 2 - 121) / (2 * 8 * _BC)) / D
_inv8 = 5000 * (1 + 0.042 / 4) ** 32
_years = next(y for y in range(1, 100) if 5000 * (1 + 0.042 / 4) ** (4 * y) > 10000)
_hx, _hy = [2, 3, 5, 6, 8, 9], [52, 55, 63, 66, 73, 78]
_mx, _my = sum(_hx) / 6, sum(_hy) / 6
_sxy = sum((x - _mx) * (y - _my) for x, y in zip(_hx, _hy))
_sxx = sum((x - _mx) ** 2 for x in _hx)
_syy = sum((y - _my) ** 2 for y in _hy)
_ra, _rr = _sxy / _sxx, _sxy / math.sqrt(_sxx * _syy)
_rb = _my - _ra * _mx
_rs = math.sqrt(2 * 30 / 1.2)
v = lambda t: 8 * math.sin(0.5 * t) * math.exp(-0.1 * t)  # noqa: E731
_tmax = root(lambda t: deriv(v, t), 0.5, 5)
_disp = integrate(v, 0, 10)
_dist = integrate(lambda t: abs(v(t)), 0, 10, 60000)
_p2 = 3 / 28
_cylr = (250 / math.pi) ** (1 / 3)
_cylS = 2 * math.pi * _cylr ** 2 + 1000 / _cylr
_e1 = root(lambda x: math.exp(x) - 3 * x, 0, 1)
_e2 = root(lambda x: math.exp(x) - 3 * x, 1, 2)
_earea = integrate(lambda x: 3 * x - math.exp(x), _e1, _e2)

P2 = {
    'id': 'P2A', 'paper': 2, 'version': 'A', 'calc': True, 'title': 'Paper 2', 'time': '90 minutes', 'minutes': 90, 'total': 80,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'In triangle $ABC$, $AB=8$ cm, $AC=11$ cm and angle $BAC=40^\\circ$.', 'parts': [
            P('a', 'Find $BC$.', 3, '9.cosine', {'t': 'num', 'a': num(_BC)}, 'BC=' + f'{_BC:.3g}' + '\\text{ cm}', 'sf', chk=_BC),
            P('b', 'Find the area of triangle $ABC$.', 2, '9.cosine', {'t': 'num', 'a': num(0.5 * 8 * 11 * math.sin(40 * D))}, f'{0.5 * 88 * math.sin(40 * D):.3g}' + '\\text{ cm}^2', 'sf', chk=44 * math.sin(40 * D)),
            P('c', 'Find angle $ABC$.', 2, '9.sine', {'t': 'num', 'a': num(_B), 'wrong': [{'v': num(180 - _B), 'sf': True, 'msg': 'angle ABC is obtuse: the sine rule gives the acute angle, so use the cosine rule or 180° minus it'}]},
              f'{_B:.3g}' + '^\\circ', 'deg', chk=_B)]},
        {'n': 2, 'section': 'A', 'stem': '$\\$5000$ is invested at an interest rate of 4.2% per year, compounded quarterly.', 'parts': [
            P('a', 'Find the value of the investment after 8 years, to the nearest cent.', 3, '2.finance', {'t': 'num', 'a': num(_inv8), 'within': 0.006}, f'\\${_inv8:,.2f}'.replace(',', '\\,'), 'money', chk=_inv8),
            P('b', 'Find the least number of whole years after which the investment is worth more than $\\$10\\,000$.', 3, '2.finance', {'t': 'num', 'a': str(_years)}, f'{_years}\\text{{ years}}', chk=_years)]},
        {'n': 3, 'section': 'A', 'stem': 'The number of faulty light bulbs in a box of 20 is $X$, where $X\\sim B(20,\\,0.15)$.', 'parts': [
            P('a', 'Find $P(X=3)$.', 2, '15.binomial', {'t': 'num', 'a': num(binpdf(20, 0.15, 3))}, f'{binpdf(20, 0.15, 3):.3g}', 'sf', chk=binpdf(20, 0.15, 3)),
            P('b', 'Find $P(X\\geqslant5)$.', 2, '15.binomial', {'t': 'num', 'a': num(1 - bincdf(20, 0.15, 4)), 'wrong': [{'v': num(1 - bincdf(20, 0.15, 5)), 'sf': True, 'msg': 'found P(X > 5): P(X ⩾ 5) = 1 − P(X ⩽ 4)'}]},
              f'{1 - bincdf(20, 0.15, 4):.3g}', 'sf', chk=1 - bincdf(20, 0.15, 4)),
            P('c', 'Find $E(X)$.', 1, '15.binomial', {'t': 'num', 'a': '3'}, '3', chk=20 * 0.15),
            P('d', 'Find $\\mathrm{Var}(X)$.', 1, '15.binomial', {'t': 'num', 'a': '2.55'}, '2.55', chk=20 * 0.15 * 0.85)]},
        {'n': 4, 'section': 'A', 'stem': 'The masses of bags of flour are normally distributed with mean 500 g and standard deviation 12 g.', 'parts': [
            P('a', 'Find the probability that a bag has a mass of less than 480 g.', 2, '16.probabilities', {'t': 'num', 'a': num(normcdf(480, 500, 12))}, f'{normcdf(480, 500, 12):.3g}', 'sf', chk=normcdf(480, 500, 12)),
            P('b', 'Find the probability that a bag has a mass between 490 g and 515 g.', 2, '16.probabilities', {'t': 'num', 'a': num(normcdf(515, 500, 12) - normcdf(490, 500, 12))},
              f'{normcdf(515, 500, 12) - normcdf(490, 500, 12):.3g}', 'sf', chk=normcdf(515, 500, 12) - normcdf(490, 500, 12)),
            P('c', 'The heaviest 5% of bags are checked again. Find the mass above which a bag is checked again.', 2, '16.inverse', {'t': 'num', 'a': num(500 + 12 * invnorm(0.95))},
              f'{500 + 12 * invnorm(0.95):.4g}' + '\\text{ g}', 'sf', chk=500 + 12 * 1.644853627)]},
        {'n': 5, 'section': 'A', 'stem': 'Six students recorded the number of hours $x$ they revised and their test score $y$: '
         '$(2,\\,52)$, $(3,\\,55)$, $(5,\\,63)$, $(6,\\,66)$, $(8,\\,73)$ and $(9,\\,78)$.', 'parts': [
            P('a', 'Find Pearson\'s product-moment correlation coefficient, $r$.', 2, '13.regression', {'t': 'num', 'a': num(_rr)}, f'r={_rr:.3g}', 'sf', chk=_rr),
            P('b', 'The regression line of $y$ on $x$ is $y=ax+b$. Find the value of $a$.', 1, '13.regression', {'t': 'num', 'a': num(_ra)}, f'a={_ra:.3g}', 'sf', chk=_ra),
            P('c', 'Find the value of $b$.', 1, '13.regression', {'t': 'num', 'a': num(_rb)}, f'b={_rb:.3g}', 'sf', chk=_rb),
            P('d', 'Use the regression line to estimate the score of a student who revised for 7 hours.', 2, '13.regression', {'t': 'num', 'a': num(_ra * 7 + _rb)}, f'{_ra * 7 + _rb:.3g}', 'sf', chk=_ra * 7 + _rb)]},
        {'n': 6, 'section': 'A', 'stem': 'A sector of a circle has angle 1.2 radians and area 30 cm².', 'parts': [
            P('a', 'Find the radius of the sector.', 2, '9.radians', {'t': 'num', 'a': num(_rs)}, f'{_rs:.3g}' + '\\text{ cm}', 'sf', chk=math.sqrt(50)),
            P('b', 'Find the perimeter of the sector.', 2, '9.radians', {'t': 'num', 'a': num(3.2 * _rs), 'wrong': [{'v': num(1.2 * _rs), 'sf': True, 'msg': 'found the arc length only: add the two radii'}]}, f'{3.2 * _rs:.3g}' + '\\text{ cm}', 'sf', chk=2 * _rs + 1.2 * _rs),
            P('c', 'The chord joining the ends of the arc cuts off a segment. Find the area of the segment.', 2, '9.radians', {'t': 'num', 'a': num(25 * (1.2 - math.sin(1.2)))},
              f'{25 * (1.2 - math.sin(1.2)):.3g}' + '\\text{ cm}^2', 'sf', chk=30 - 0.5 * 50 * math.sin(1.2))]},
        {'n': 7, 'section': 'A', 'stem': 'A pyramid has a square base of side 10 cm. Its vertex is 12 cm vertically above the centre of the base.', 'parts': [
            P('a', 'Find the volume of the pyramid.', 2, '8.volume', {'t': 'num', 'a': '400'}, '400\\text{ cm}^3', chk=100 * 12 / 3),
            P('b', 'Find the length of a sloping edge of the pyramid.', 2, '8.rightangled', {'t': 'num', 'a': num(math.sqrt(194))}, f'{math.sqrt(194):.3g}' + '\\text{ cm}', 'sf', chk=math.dist((0, 0, 12), (5, 5, 0))),
            P('c', 'Find the angle between a sloping edge and the base.', 2, '8.rightangled', {'t': 'num', 'a': num(math.atan(12 / math.sqrt(50)) / D)}, f'{math.atan(12 / math.sqrt(50)) / D:.3g}' + '^\\circ', 'deg',
              chk=math.asin(12 / math.sqrt(194)) / D)]},
        # ---------------- Section B
        {'n': 8, 'section': 'B', 'stem': 'A particle moves in a straight line. Its velocity, in m s⁻¹, after $t$ seconds is $v(t)=8\\sin(0.5t)\\,e^{-0.1t}$, for $0\\leqslant t\\leqslant10$.', 'parts': [
            P('a', 'Find the initial acceleration of the particle.', 2, '21.differentiating', {'t': 'num', 'a': '4'}, '4\\text{ m s}^{-2}', chk=deriv(v, 0), rel=1e-5),
            P('b', 'Find the time when the particle first changes direction.', 2, '21.differentiating', {'t': 'num', 'a': '2pi'}, 't=2\\pi\\approx6.28', 'sf', chk=root(v, 5, 7)),
            P('c', 'Find the maximum speed of the particle in the first 5 seconds.', 2, '21.differentiating', {'t': 'num', 'a': num(v(_tmax))}, f'{v(_tmax):.3g}' + '\\text{ m s}^{-1}', 'sf', chk=max(v(i / 1000) for i in range(5001)), rel=1e-5),
            P('d', 'Find the displacement of the particle from its starting point after 10 seconds.', 2, '21.integrating', {'t': 'num', 'a': num(_disp)}, f'{_disp:.3g}' + '\\text{ m}', 'sf', chk=_disp),
            P('e', 'Find the total distance travelled in the 10 seconds.', 3, '21.distance', {'t': 'num', 'a': num(_dist), 'wrong': [{'v': num(_disp), 'sf': True, 'msg': 'that is the displacement: the distance is the integral of |v|'}]}, f'{_dist:.3g}' + '\\text{ m}', 'sf', chk=_dist),
            P('f', 'Find the acceleration of the particle when $t=3$.', 2, '21.differentiating', {'t': 'num', 'a': num(deriv(v, 3))}, f'{deriv(v, 3):.3g}' + '\\text{ m s}^{-2}', 'sf', chk=deriv(v, 3))]},
        {'n': 9, 'section': 'B', 'stem': 'A bag contains 3 red and 5 blue counters. Two counters are taken at random, without replacement. $X$ is the number of red counters taken.', 'parts': [
            P('a', 'Find $P(X=0)$.', 2, '14.combined', {'t': 'num', 'a': '5/14', 'wrong': [{'v': '25/64', 'msg': 'the first counter is not put back'}]}, '\\dfrac{5}{14}', chk=5 / 8 * 4 / 7),
            P('b', 'Find $P(X=1)$.', 2, '14.combined', {'t': 'num', 'a': '15/28', 'wrong': [{'v': '15/56', 'msg': 'one red can come first or second'}]}, '\\dfrac{15}{28}', chk=3 / 8 * 5 / 7 + 5 / 8 * 3 / 7),
            P('c', 'Find $P(X=2)$.', 1, '14.combined', {'t': 'num', 'a': '3/28'}, '\\dfrac{3}{28}', chk=3 / 8 * 2 / 7),
            P('d', 'Find $E(X)$.', 2, '15.drv', {'t': 'num', 'a': '3/4'}, '\\dfrac34', chk=15 / 28 + 2 * 3 / 28),
            P('e', 'In a game, a player pays $\\$k$ to take the two counters, and wins $\\$10$ for each red counter taken. Find the value of $k$ that makes the game fair.', 2, '15.drv', {'t': 'num', 'a': '7.5'}, 'k=7.5', chk=10 * 0.75),
            P('f', 'The game is played 10 times. Find the probability that both counters are red in at least 2 of the games.', 3, '15.binomial', {'t': 'num', 'a': num(1 - bincdf(10, _p2, 1))}, f'{1 - bincdf(10, _p2, 1):.3g}', 'sf', chk=1 - binpdf(10, _p2, 0) - binpdf(10, _p2, 1))]},
        {'n': 10, 'section': 'B', 'parts': [
            P('a', 'A closed cylinder has radius $r$ cm and volume 500 cm³. Find its height $h$ in terms of $r$.', 1, '19.optimisation', {'t': 'expr', 'a': '500/(pi*r^2)', 'vars': ['r'], 'noX': True, 'dom': [1, 5]}, 'h=\\dfrac{500}{\\pi r^2}', 'r', vx={'r': 2.2}, chk=500 / (math.pi * 2.2 ** 2)),
            P('b', 'The surface area of the cylinder is $S=2\\pi r^2+\\dfrac{1000}{r}$. Find the value of $r$ for which $S$ is a minimum.', 3, '19.optimisation', {'t': 'num', 'a': num(_cylr)}, f'r={_cylr:.3g}', 'sf', chk=root(lambda r: 4 * math.pi * r - 1000 / r ** 2, 1, 10)),
            P('c', 'Find the minimum surface area.', 2, '19.optimisation', {'t': 'num', 'a': num(_cylS)}, f'{_cylS:.3g}' + '\\text{ cm}^2', 'sf', chk=min(2 * math.pi * r * r + 1000 / r for r in [i / 10000 for i in range(30000, 60000)]), rel=1e-6),
            P('d', 'Solve $e^{x}=3x$.', 2, '7.solving', {'t': 'list', 'a': [num(_e1), num(_e2)]}, f'x={_e1:.3g},\\ x={_e2:.3g}', 'list', chk=[_e1, _e2]),
            P('e', 'Find the area of the region enclosed by the graphs of $y=e^{x}$ and $y=3x$.', 4, '20.definite', {'t': 'num', 'a': num(_earea)}, f'{_earea:.3g}', 'sf', chk=_earea)]},
    ]}

PAPERS = [P1, P2]
