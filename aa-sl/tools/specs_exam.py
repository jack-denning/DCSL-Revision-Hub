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
    'pq': 'Type your answer in terms of p and q.',
    't': 'Type your answer in terms of t.',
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


# ---------------------------------------------------------------- Mock Exam Practice: Units 1-10 of the department SoW
# Up to and including Unit 10 Trigonometry: all of Topics 1-3; statistics 4.1-4.6, 4.10, 4.11 (no DRVs, binomial or
# normal); calculus 5.1-5.4, 5.6 (powers only, with chain/product/quotient), 5.7, 5.8, 5.9 (polynomial kinematics).
# Left out: integration, derivatives of e^x, ln x, sin x, cos x, Topics 15 and 16. The included topics fill the 80
# marks roughly in proportion to their marks on the real papers (topic-weights.json, restricted to these topics).
M1 = {
    'id': 'M1A', 'set': 'mock', 'paper': 1, 'version': 'A', 'calc': False, 'title': 'Paper 1', 'time': '90 minutes', 'minutes': 90, 'total': 80,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'An arithmetic sequence has $u_3=10$ and $u_7=26$.', 'parts': [
            P('a', 'Find the common difference.', 2, '2.arithmetic', {'t': 'num', 'a': '4'}, 'd=4', chk=(26 - 10) / 4),
            P('b', 'Find $u_1$.', 1, '2.arithmetic', {'t': 'num', 'a': '2'}, 'u_1=2', chk=10 - 2 * 4),
            P('c', 'Find $S_{20}$, the sum of the first 20 terms.', 2, '2.arithmetic', {'t': 'num', 'a': '800'}, 'S_{20}=800', chk=sum(2 + 4 * k for k in range(20))),
            P('d', 'A different sequence is geometric, with first term 27 and common ratio $\\tfrac13$. Find the sum to infinity of this sequence.', 2, '2.infinity', {'t': 'num', 'a': '81/2'}, 'S_\\infty=\\dfrac{81}{2}', chk=27 / (1 - 1 / 3))]},
        {'n': 2, 'section': 'A', 'parts': [
            P('a', 'Find the value of $8^{\\frac23}$.', 1, '1.exponents', {'t': 'num', 'a': '4'}, '4', chk=8 ** (2 / 3)),
            P('b', 'Solve $2^{x+1}=32$.', 2, '1.equations', {'t': 'num', 'a': '4'}, 'x=4', chk=math.log2(32) - 1),
            P('c', 'Given that $\\log_a 2=p$ and $\\log_a 3=q$, write $\\log_a 12$ in terms of $p$ and $q$.', 2, '1.logs', {'t': 'expr', 'a': '2p+q', 'vars': ['p', 'q'], 'noX': True}, '2p+q', 'pq', vx={'p': 0.7, 'q': 1.3}, chk=2 * 0.7 + 1.3),
            P('d', 'Find the coefficient of $x^2$ in the expansion of $(1+2x)^5$.', 2, '3.terms', {'t': 'num', 'a': '40', 'wrong': [{'v': '10', 'msg': 'left out the 2² from (2x)²'}]}, '40', chk=math.comb(5, 2) * 2 ** 2)]},
        {'n': 3, 'section': 'A', 'stem': 'Let $f(x)=3x+1$ and $g(x)=\\dfrac{x}{x-2}$, for $x\\neq2$.', 'parts': [
            P('a', 'Find $f^{-1}(x)$.', 2, '4.inverse', {'t': 'expr', 'a': '(x-1)/3'}, 'f^{-1}(x)=\\dfrac{x-1}{3}', 'x', fx=lambda x: (x - 1) / 3),
            P('b', 'Find $(f\\circ g)(3)$.', 2, '4.composite', {'t': 'num', 'a': '10'}, '10', chk=3 * (3 / (3 - 2)) + 1),
            P('c', 'Solve $(g\\circ f)(x)=2$.', 2, '4.composite', {'t': 'list', 'a': ['1']}, 'x=1', 'list', chk=[root(lambda x: (3 * x + 1) / (3 * x + 1 - 2) - 2, 0.8, 3)])]},
        {'n': 4, 'section': 'A', 'stem': 'Let $f(x)=2x^2-8x+3$.', 'parts': [
            P('a', 'Write $f(x)$ in the form $a(x-h)^2+k$.', 3, '6.forms', {'t': 'expr', 'a': '2(x-2)^2-5', 'form': {'re': '^2\\(x-2\\)\\^\\(?2\\)?-5$', 'msg': 'not in the form a(x − h)² + k'}}, '2(x-2)^2-5', fx=lambda x: 2 * x * x - 8 * x + 3),
            P('b', 'Write down the range of $f$.', 1, '6.forms', {'t': 'ineq', 'a': 'f(x)>=-5'}, 'f(x)\\geqslant-5', 'ineq'),
            P('c', 'Find the value of $k$ for which the equation $2x^2-8x+k=0$ has two equal roots.', 2, '6.discriminant', {'t': 'num', 'a': '8'}, 'k=8', chk=64 / 8)]},
        {'n': 5, 'section': 'A', 'stem': 'In a class of 30 students, 18 play football, 12 play tennis and 5 play neither. A student is chosen at random.', 'parts': [
            P('a', 'Find the probability that the student plays both football and tennis.', 2, '14.samplespace', {'t': 'num', 'a': '1/6'}, '\\dfrac{5}{30}=\\dfrac16', chk=(18 + 12 + 5 - 30) / 30),
            P('b', 'Given that the student plays football, find the probability that they also play tennis.', 2, '14.conditional', {'t': 'num', 'a': '5/18', 'wrong': [{'v': '5/12', 'msg': 'divided by the number who play tennis, not football'}]}, '\\dfrac{5}{18}', chk=5 / 18),
            P('c', 'Are the events "plays football" and "plays tennis" independent?', 2, '14.combined', {'t': 'choice', 'a': 1, 'opts': ['Yes, because some students play both', 'No, because $P(F)\\times P(T)=0.24$, which is not $P(F\\cap T)=\\tfrac16$', 'No, because $P(F)+P(T)\\neq1$']},
              '\\text{No: } \\tfrac{18}{30}\\times\\tfrac{12}{30}=0.24\\neq\\tfrac16')]},
        {'n': 6, 'section': 'A', 'stem': 'Let $\\cos x=\\dfrac35$, where $\\dfrac{3\\pi}{2}<x<2\\pi$.', 'parts': [
            P('a', 'Find the value of $\\sin x$.', 2, '10.unitcircle', {'t': 'num', 'a': '-4/5', 'wrong': [{'v': '4/5', 'msg': 'sine is negative in the fourth quadrant'}]}, '-\\dfrac45', chk=math.sin(2 * math.pi - math.acos(0.6))),
            P('b', 'Find the value of $\\cos2x$.', 2, '10.identities', {'t': 'num', 'a': '-7/25'}, '-\\dfrac{7}{25}', chk=math.cos(2 * (2 * math.pi - math.acos(0.6))))]},
        {'n': 7, 'section': 'A', 'parts': [
            P('', 'Solve $\\sin2x=\\dfrac{\\sqrt3}{2}$ for $0\\leqslant x\\leqslant\\pi$.', 4, '11.analytic', {'t': 'list', 'a': ['pi/6', 'pi/3'], 'exact': True, 'wrong': [{'v': 'pi/6', 'msg': 'there is a second solution: 2x can also be 2π/3'}]},
              'x=\\dfrac{\\pi}{6},\\ \\dfrac{\\pi}{3}', 'pilist', chk=[math.pi / 6, math.pi / 3])]},
        {'n': 8, 'section': 'A', 'stem': 'In triangle $ABC$, $AB=6$ cm, $AC=10$ cm and angle $BAC=60^\\circ$.', 'parts': [
            P('a', 'Find the exact area of the triangle.', 2, '9.cosine', {'t': 'num', 'a': '15sqrt(3)', 'exact': True}, '15\\sqrt3\\text{ cm}^2', 'exact', chk=0.5 * 60 * math.sin(60 * D)),
            P('b', 'Find the exact length of $BC$.', 3, '9.cosine', {'t': 'num', 'a': '2sqrt(19)', 'exact': True}, '\\sqrt{76}=2\\sqrt{19}\\text{ cm}', 'exact', chk=math.sqrt(36 + 100 - 120 * math.cos(60 * D)))]},
        # ---------------- Section B
        {'n': 9, 'section': 'B', 'stem': 'Let $f(x)=x^3-3x^2-9x+5$.', 'parts': [
            P('a', 'Find $f\'(x)$.', 2, '17.differentiating', {'t': 'expr', 'a': '3x^2-6x-9'}, 'f\'(x)=3x^2-6x-9', 'x', dchk=lambda x: x ** 3 - 3 * x * x - 9 * x + 5),
            P('b', 'Find the $x$-coordinates of the stationary points of the graph of $f$.', 3, '19.maxmin', {'t': 'list', 'a': ['-1', '3']}, 'x=-1,\\ x=3', 'list', chk=[-1, 3]),
            P('c', 'Find the coordinates of the local maximum point.', 2, '19.maxmin', {'t': 'point', 'a': '(-1,10)', 'wrong': [{'v': '(3,-22)', 'msg': 'that is the local minimum'}]}, '(-1,\\,10)', 'point'),
            P('d', 'Find the coordinates of the point of inflexion.', 2, '19.inflexion', {'t': 'point', 'a': '(1,-6)'}, '(1,\\,-6)', 'point'),
            P('e', 'Find the set of values of $x$ for which $f\'(x)<0$.', 3, '17.increasing', {'t': 'ineq', 'a': '-1<x<3'}, '-1<x<3', 'ineq'),
            P('f', 'Find the equation of the tangent to the graph of $f$ at the point where $x=0$.', 2, '17.tangents', {'t': 'eqn', 'a': 'y=-9x+5', 'through': [0, 5]}, 'y=-9x+5', 'line')]},
        {'n': 10, 'section': 'B', 'parts': [
            P('a', 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ for $y=(2x^2+1)^3$.', 2, '18.chain', {'t': 'expr', 'a': '12x(2x^2+1)^2', 'hints': [{'e': '3(2x^2+1)^2', 'msg': 'multiply by the derivative of the inside, 4x'}]}, '12x(2x^2+1)^2', 'x', dchk=lambda x: (2 * x * x + 1) ** 3),
            P('b', 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ for $y=\\dfrac{x}{x+1}$.', 2, '18.productquotient', {'t': 'expr', 'a': '1/(x+1)^2', 'dom': [0.2, 3]}, '\\dfrac{1}{(x+1)^2}', 'x', dchk=lambda x: x / (x + 1)),
            P('c', 'An open box has a square base of side $x$ cm and a volume of 500 cm³. Its surface area is $S=x^2+\\dfrac{2000}{x}$. Find the value of $x$ for which $S$ is a minimum.', 3, '19.optimisation', {'t': 'num', 'a': '10'}, 'x=10', chk=root(lambda x: 2 * x - 2000 / x ** 2, 2, 20)),
            P('d', 'Find the minimum surface area.', 2, '19.optimisation', {'t': 'num', 'a': '300'}, '300\\text{ cm}^2', chk=100 + 2000 / 10),
            P('e', 'Find the value of $\\dfrac{\\mathrm{d}^2S}{\\mathrm{d}x^2}$ when $x=10$.', 2, '18.second', {'t': 'num', 'a': '6'}, '6', chk=2 + 4000 / 1000)]},
        {'n': 11, 'section': 'B', 'stem': 'Let $f(x)=\\dfrac{2x+1}{x-3}$, for $x\\neq3$.', 'parts': [
            P('a', 'Write down the equation of the vertical asymptote of the graph of $f$.', 1, '7.rational', {'t': 'line', 'a': 'x=3'}, 'x=3'),
            P('b', 'Write down the equation of the horizontal asymptote of the graph of $f$.', 1, '7.rational', {'t': 'line', 'a': 'y=2'}, 'y=2'),
            P('c', 'Find the $x$-intercept of the graph of $f$.', 1, '7.rational', {'t': 'num', 'a': '-1/2'}, 'x=-\\tfrac12', chk=root(lambda x: (2 * x + 1) / (x - 3), -2, 1)),
            P('d', 'Find $f^{-1}(x)$.', 3, '4.inverse', {'t': 'expr', 'a': '(3x+1)/(x-2)', 'dom': [2.5, 5]}, 'f^{-1}(x)=\\dfrac{3x+1}{x-2}', 'x', fx=lambda x: (3 * x + 1) / (x - 2)),
            P('e', 'The graph of $f$ is translated 2 units to the left. Write down the equation of the vertical asymptote of the new graph.', 2, '5.transformations', {'t': 'line', 'a': 'x=1'}, 'x=1'),
            P('f', 'A second function is $h(x)=\\ln(x-1)+2$, for $x>1$. Find $h^{-1}(x)$.', 2, '7.explog', {'t': 'expr', 'a': '1+e^(x-2)'}, 'h^{-1}(x)=e^{x-2}+1', 'x', fx=lambda x: 1 + math.exp(x - 2))]},
    ]}

_m2PR = math.sqrt(81 + 144 - 216 * math.cos(105 * D))
_m2P = math.asin(12 * math.sin(105 * D) / _m2PR) / D
_m2inv = 8000 * (1 + 0.05 / 12) ** 120
_m2yrs = next(n for n in range(1, 60) if 30000 * 0.88 ** n < 10000)
_tx, _ty = [12, 15, 18, 21, 24, 27], [40, 48, 60, 65, 78, 85]
_tmx, _tmy = sum(_tx) / 6, sum(_ty) / 6
_tsxy = sum((x - _tmx) * (y - _tmy) for x, y in zip(_tx, _ty))
_tsxx = sum((x - _tmx) ** 2 for x in _tx)
_tsyy = sum((y - _tmy) ** 2 for y in _ty)
_ta, _tr = _tsxy / _tsxx, _tsxy / math.sqrt(_tsxx * _tsyy)
_tb = _tmy - _ta * _tmx
_gn = next(n for n in range(1, 60) if 4 * (1.5 ** n - 1) / 0.5 > 1000)
_h = lambda t: 1.8 * math.cos(math.pi * t / 6) + 4.5  # noqa: E731
_h1 = root(lambda t: _h(t) - 3.5, 0, 6)
_h5a = root(lambda t: _h(t) - 5, 0, 6)
_h5b = root(lambda t: _h(t) - 5, 6, 12)
_s = lambda t: t ** 3 - 9 * t * t + 15 * t + 4  # noqa: E731
_sdist = abs(_s(1) - _s(0)) + abs(_s(5) - _s(1)) + abs(_s(6) - _s(5))
_fr = lambda x: 10 * x / (x * x + 4)  # noqa: E731

M2 = {
    'id': 'M2A', 'set': 'mock', 'paper': 2, 'version': 'A', 'calc': True, 'title': 'Paper 2', 'time': '90 minutes', 'minutes': 90, 'total': 80,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'In triangle $PQR$, $PQ=9$ cm, $QR=12$ cm and angle $PQR=105^\\circ$.', 'parts': [
            P('a', 'Find $PR$.', 3, '9.cosine', {'t': 'num', 'a': num(_m2PR)}, f'PR={_m2PR:.3g}' + '\\text{ cm}', 'sf', chk=_m2PR),
            P('b', 'Find angle $QPR$.', 2, '9.sine', {'t': 'num', 'a': num(_m2P)}, f'{_m2P:.3g}' + '^\\circ', 'deg', chk=math.acos((81 + _m2PR ** 2 - 144) / (2 * 9 * _m2PR)) / D),
            P('c', 'Find the area of the triangle.', 2, '9.cosine', {'t': 'num', 'a': num(54 * math.sin(105 * D))}, f'{54 * math.sin(105 * D):.3g}' + '\\text{ cm}^2', 'sf', chk=0.5 * 9 * 12 * math.sin(105 * D))]},
        {'n': 2, 'section': 'A', 'parts': [
            P('a', 'Zara invests $\\$8000$ at an interest rate of 5% per year, compounded monthly. Find the value of her investment after 10 years, to the nearest cent.', 3, '2.finance', {'t': 'num', 'a': num(_m2inv), 'within': 0.006},
              f'\\${_m2inv:,.2f}'.replace(',', '\\,'), 'money', chk=_m2inv),
            P('b', 'A car worth $\\$30\\,000$ loses 12% of its value each year. Find the least number of whole years after which the car is worth less than $\\$10\\,000$.', 3, '2.finance', {'t': 'num', 'a': str(_m2yrs)}, f'{_m2yrs}\\text{{ years}}',
              chk=math.ceil(math.log(1 / 3) / math.log(0.88)))]},
        {'n': 3, 'section': 'A', 'stem': 'A shop records the midday temperature $x$ (°C) and the number of ice creams sold $y$ on six days: '
         '$(12,\\,40)$, $(15,\\,48)$, $(18,\\,60)$, $(21,\\,65)$, $(24,\\,78)$ and $(27,\\,85)$.', 'parts': [
            P('a', 'Find Pearson\'s product-moment correlation coefficient, $r$.', 2, '13.regression', {'t': 'num', 'a': num(_tr)}, f'r={_tr:.3g}', 'sf', chk=_tr),
            P('b', 'The regression line of $y$ on $x$ is $y=ax+b$. Find the value of $a$.', 1, '13.regression', {'t': 'num', 'a': num(_ta)}, f'a={_ta:.3g}', 'sf', chk=_ta),
            P('c', 'Find the value of $b$.', 1, '13.regression', {'t': 'num', 'a': num(_tb)}, f'b={_tb:.3g}', 'sf', chk=_tb),
            P('d', 'Use the regression line to estimate the number of ice creams sold on a day when the temperature is 20 °C.', 2, '13.regression', {'t': 'num', 'a': num(20 * _ta + _tb)}, f'{20 * _ta + _tb:.3g}', 'sf', chk=20 * _ta + _tb)]},
        {'n': 4, 'section': 'A', 'stem': 'Points $A$ and $B$ lie on a circle with centre $O$ and radius 8 cm. Angle $AOB=2.1$ radians.', 'parts': [
            P('a', 'Find the length of the minor arc $AB$.', 2, '9.radians', {'t': 'num', 'a': '16.8'}, '16.8\\text{ cm}', chk=8 * 2.1),
            P('b', 'Find the length of the chord $AB$.', 2, '9.cosine', {'t': 'num', 'a': num(16 * math.sin(1.05))}, f'{16 * math.sin(1.05):.3g}' + '\\text{ cm}', 'sf', chk=math.sqrt(128 - 128 * math.cos(2.1))),
            P('c', 'Find the area of the minor segment cut off by the chord $AB$.', 2, '9.radians', {'t': 'num', 'a': num(32 * (2.1 - math.sin(2.1)))}, f'{32 * (2.1 - math.sin(2.1)):.3g}' + '\\text{ cm}^2', 'sf', chk=0.5 * 64 * 2.1 - 0.5 * 64 * math.sin(2.1))]},
        {'n': 5, 'section': 'A', 'stem': 'A solid right cone has base radius 5 cm and slant height 13 cm.', 'parts': [
            P('a', 'Find the height of the cone.', 1, '8.rightangled', {'t': 'num', 'a': '12'}, '12\\text{ cm}', chk=math.sqrt(169 - 25)),
            P('b', 'Find the volume of the cone.', 2, '8.volume', {'t': 'num', 'a': '100pi'}, '100\\pi\\approx314\\text{ cm}^3', 'sf', chk=math.pi * 25 * 12 / 3),
            P('c', 'Find the total surface area of the cone.', 2, '8.volume', {'t': 'num', 'a': '90pi', 'wrong': [{'v': '65pi', 'sf': True, 'msg': 'left out the base'}]}, '90\\pi\\approx283\\text{ cm}^2', 'sf', chk=math.pi * 5 * 13 + math.pi * 25),
            P('d', 'Find the angle between the slant edge of the cone and its base.', 2, '8.rightangled', {'t': 'num', 'a': num(math.atan(12 / 5) / D)}, f'{math.atan(12 / 5) / D:.3g}' + '^\\circ', 'deg', chk=math.acos(5 / 13) / D)]},
        {'n': 6, 'section': 'A', 'stem': 'Events $A$ and $B$ are independent, with $P(A)=0.35$ and $P(B)=0.4$.', 'parts': [
            P('a', 'Find $P(A\\cap B)$.', 1, '14.combined', {'t': 'num', 'a': '0.14'}, '0.14', chk=0.35 * 0.4),
            P('b', 'Find $P(A\\cup B)$.', 2, '14.combined', {'t': 'num', 'a': '0.61', 'wrong': [{'v': '0.75', 'msg': 'A and B are not mutually exclusive: subtract P(A ∩ B)'}]}, '0.61', chk=0.35 + 0.4 - 0.14),
            P('c', 'Find $P(A\\mid B\')$.', 2, '14.conditional', {'t': 'num', 'a': '0.35'}, '0.35', chk=(0.35 - 0.14) / 0.6)]},
        {'n': 7, 'section': 'A', 'stem': 'The first three terms of a geometric sequence are 4, 6 and 9.', 'parts': [
            P('a', 'Find the common ratio.', 1, '2.geometric', {'t': 'num', 'a': '1.5'}, 'r=1.5', chk=6 / 4),
            P('b', 'Find the 10th term.', 2, '2.geometric', {'t': 'num', 'a': num(4 * 1.5 ** 9)}, f'u_{{10}}={4 * 1.5 ** 9:.4g}', 'sf', chk=4 * 1.5 ** 9),
            P('c', 'Find the least value of $n$ for which the sum of the first $n$ terms is greater than 1000.', 2, '2.geometric', {'t': 'num', 'a': str(_gn)}, f'n={_gn}', chk=next(n for n in range(1, 60) if sum(4 * 1.5 ** k for k in range(n)) > 1000))]},
        {'n': 8, 'section': 'A', 'parts': [
            P('a', 'Find the coefficient of $x^3$ in the expansion of $(2x-3)^7$.', 3, '3.terms', {'t': 'num', 'a': '22680', 'wrong': [{'v': '-22680', 'msg': 'check the sign: (−3)⁴ is positive'}]}, '22\\,680', chk=math.comb(7, 3) * 2 ** 3 * (-3) ** 4),
            P('b', 'Solve $5^x=40$.', 2, '1.equations', {'t': 'num', 'a': num(math.log(40) / math.log(5))}, f'x={math.log(40) / math.log(5):.3g}', 'sf', chk=root(lambda x: 5 ** x - 40, 1, 4))]},
        # ---------------- Section B
        {'n': 9, 'section': 'B', 'stem': 'The depth of water in a harbour is modelled by $h(t)=1.8\\cos\\left(\\dfrac{\\pi t}{6}\\right)+4.5$ metres, where $t$ is the time in hours after midnight, for $0\\leqslant t\\leqslant12$.', 'parts': [
            P('a', 'Write down the maximum depth of the water.', 1, '11.graphs', {'t': 'num', 'a': '6.3'}, '6.3\\text{ m}', chk=1.8 + 4.5),
            P('b', 'Write down the period of the model.', 1, '11.graphs', {'t': 'num', 'a': '12'}, '12\\text{ hours}', chk=2 * math.pi / (math.pi / 6)),
            P('c', 'Find the first time after midnight when the depth is 3.5 m. Give your answer in hours.', 2, '11.modelling', {'t': 'num', 'a': num(_h1)}, f't={_h1:.3g}', 'sf', chk=6 / math.pi * math.acos(-1 / 1.8)),
            P('d', 'Boats can only use the harbour when the depth is at least 3.5 m. Find the length of time between midnight and noon when boats cannot use the harbour. Give your answer in hours.', 3, '11.modelling', {'t': 'num', 'a': num(12 - 2 * _h1)},
              f'{12 - 2 * _h1:.3g}' + '\\text{ hours}', 'sf', chk=sum(0.0005 for i in range(24000) if _h(i * 0.0005) < 3.5), rel=1e-3),
            P('e', 'Find the times between midnight and noon when the depth is exactly 5 m.', 3, '11.modelling', {'t': 'list', 'a': [num(_h5a), num(_h5b)]}, f't={_h5a:.3g},\\ t={_h5b:.3g}', 'list', chk=[_h5a, 12 - _h5a])]},
        {'n': 10, 'section': 'B', 'stem': 'A particle moves in a straight line. Its displacement from a fixed point $O$ after $t$ seconds is $s=t^3-9t^2+15t+4$ metres, for $0\\leqslant t\\leqslant6$.', 'parts': [
            P('a', 'Find an expression for the velocity $v$ in terms of $t$.', 1, '21.differentiating', {'t': 'expr', 'a': '3t^2-18t+15', 'vars': ['t'], 'noX': True}, 'v=3t^2-18t+15', 't', vx={'t': 1.7}, chk=deriv(_s, 1.7), rel=1e-5),
            P('b', 'Find the times when the particle is at rest.', 3, '21.differentiating', {'t': 'list', 'a': ['1', '5']}, 't=1,\\ t=5', 'list', chk=[1, 5]),
            P('c', 'Find the acceleration of the particle when $t=4$.', 2, '21.differentiating', {'t': 'num', 'a': '6'}, '6\\text{ m s}^{-2}', chk=deriv(lambda t: deriv(_s, t, 1e-4), 4, 1e-3), rel=1e-4),
            P('d', 'Find the total distance travelled by the particle in the 6 seconds.', 3, '21.differentiating', {'t': 'num', 'a': str(int(_sdist)), 'wrong': [{'v': '18', 'msg': 'that is the change in displacement: the particle changes direction at t = 1 and t = 5'}]}, f'{int(_sdist)}\\text{{ m}}',
              chk=sum(abs(_s((i + 1) * 0.0005) - _s(i * 0.0005)) for i in range(12000)), rel=1e-6)]},
        {'n': 11, 'section': 'B', 'stem': 'Let $f(x)=\\dfrac{10x}{x^2+4}$, for $x\\in\\mathbb{R}$.', 'parts': [
            P('a', 'Find the coordinates of the local maximum point of the graph of $f$.', 2, '19.maxmin', {'t': 'point', 'a': '(2,2.5)'}, '(2,\\,2.5)', 'point', pchk=[root(lambda x: deriv(_fr, x), 0.5, 4), _fr(2)]),
            P('b', 'Find $f\'(x)$.', 3, '18.productquotient', {'t': 'expr', 'a': '(40-10x^2)/(x^2+4)^2'}, 'f\'(x)=\\dfrac{40-10x^2}{(x^2+4)^2}', 'x', dchk=_fr),
            P('c', 'Write down the range of $f$.', 2, '4.functions', {'t': 'ineq', 'a': '-2.5<=f(x)<=2.5'}, '-2.5\\leqslant f(x)\\leqslant2.5', 'ineq'),
            P('d', 'Solve $f(x)=0.5x$.', 2, '7.solving', {'t': 'list', 'a': ['-4', '0', '4']}, 'x=-4,\\ 0,\\ 4', 'list', chk=[root(lambda x: _fr(x) - 0.5 * x, -6, -1), 0, root(lambda x: _fr(x) - 0.5 * x, 1, 6)]),
            P('e', 'Write down the equation of the horizontal asymptote of the graph of $f$.', 1, '7.rational', {'t': 'line', 'a': 'y=0'}, 'y=0'),
            P('f', 'The graph of $f$ is stretched vertically by scale factor 2, then translated 3 units to the right. Find the coordinates of the image of the local maximum point.', 2, '5.transformations', {'t': 'point', 'a': '(5,5)'}, '(5,\\,5)', 'point'),
            P('g', 'Find the $x$-coordinates of the points of inflexion of the graph of $f$.', 2, '19.inflexion', {'t': 'list', 'a': ['-2sqrt(3)', '0', '2sqrt(3)']}, 'x=0,\\ \\pm2\\sqrt3\\ (\\pm3.46)', 'list',
              chk=[root(lambda x: deriv(lambda u: deriv(_fr, u, 1e-4), x, 1e-3), -5, -2), 0, root(lambda x: deriv(lambda u: deriv(_fr, u, 1e-4), x, 1e-3), 2, 5)], rel=1e-4)]},
    ]}

PAPERS += [M1, M2]


# ---------------------------------------------------------------- Mock Exam Practice, version B (same scope as version A)
_f1b = lambda x: x ** 3 - 6 * x * x + 9 * x + 1  # noqa: E731
M1B = {
    'id': 'M1B', 'set': 'mock', 'paper': 1, 'version': 'B', 'calc': False, 'title': 'Paper 1', 'time': '90 minutes', 'minutes': 90, 'total': 80,
    'questions': [
        {'n': 1, 'section': 'A', 'parts': [
            P('a', 'A geometric sequence has $u_1=48$ and $u_4=6$. Find the common ratio.', 2, '2.geometric', {'t': 'num', 'a': '1/2'}, 'r=\\dfrac12', chk=(6 / 48) ** (1 / 3)),
            P('b', 'Find the sum to infinity of this sequence.', 2, '2.infinity', {'t': 'num', 'a': '96'}, 'S_\\infty=96', chk=48 / (1 - 0.5)),
            P('c', 'An arithmetic sequence has first term 7 and common difference 3. Find the least value of $n$ for which $S_n>200$.', 3, '2.arithmetic', {'t': 'num', 'a': '10', 'wrong': [{'v': '9', 'msg': 'S₉ = 171, which is not more than 200'}]}, 'n=10',
              chk=next(n for n in range(1, 50) if n / 2 * (14 + 3 * (n - 1)) > 200))]},
        {'n': 2, 'section': 'A', 'parts': [
            P('a', 'Find the value of $16^{-\\frac34}$.', 1, '1.exponents', {'t': 'num', 'a': '1/8'}, '\\dfrac18', chk=16 ** -0.75),
            P('b', 'Find the value of $\\log_2 32-\\log_3\\dfrac19$.', 2, '1.logs', {'t': 'num', 'a': '7', 'wrong': [{'v': '3', 'msg': 'log₃(1/9) is −2, so subtracting it adds 2'}]}, '5-(-2)=7', chk=math.log2(32) - math.log(1 / 9, 3)),
            P('c', 'Solve $3^{2x}=27^{x-1}$.', 2, '1.equations', {'t': 'num', 'a': '3'}, 'x=3', chk=root(lambda x: 2 * x - 3 * (x - 1), 0, 10))]},
        {'n': 3, 'section': 'A', 'stem': 'Let $f(x)=4x-1$ and $g(x)=x^2+3$, for $x\\in\\mathbb{R}$.', 'parts': [
            P('a', 'Find $f^{-1}(x)$.', 2, '4.inverse', {'t': 'expr', 'a': '(x+1)/4'}, 'f^{-1}(x)=\\dfrac{x+1}{4}', 'x', fx=lambda x: (x + 1) / 4),
            P('b', 'Find $(g\\circ f)(1)$.', 2, '4.composite', {'t': 'num', 'a': '12', 'wrong': [{'v': '15', 'msg': 'found (f ∘ g)(1): g ∘ f means do f first'}]}, '(g\\circ f)(1)=12', chk=(4 * 1 - 1) ** 2 + 3),
            P('c', 'Solve $(f\\circ g)(x)=27$.', 2, '4.composite', {'t': 'list', 'a': ['2', '-2']}, 'x=\\pm2', 'list', chk=[2, -2]),
            P('d', 'The line $L$ passes through the points $(2,\\,5)$ and $(6,\\,-3)$. Find the equation of $L$ in the form $y=mx+c$.', 2, '4.lines', {'t': 'eqn', 'a': 'y=-2x+9', 'through': [2, 5]}, 'y=-2x+9', 'line')]},
        {'n': 4, 'section': 'A', 'stem': 'Let $f(x)=-x^2+4x+5$.', 'parts': [
            P('a', 'Write $f(x)$ in the form $a(x-h)^2+k$.', 2, '6.forms', {'t': 'expr', 'a': '-(x-2)^2+9', 'form': {'re': '^-1?\\(x-2\\)\\^\\(?2\\)?\\+9$', 'msg': 'not in the form a(x − h)² + k'}}, '-(x-2)^2+9', fx=lambda x: -x * x + 4 * x + 5),
            P('b', 'Find the $x$-intercepts of the graph of $f$.', 2, '6.equations', {'t': 'list', 'a': ['-1', '5']}, 'x=-1,\\ x=5', 'list', chk=[-1, 5]),
            P('c', 'Find the positive value of $k$ for which the equation $x^2+kx+9=0$ has two equal roots.', 2, '6.discriminant', {'t': 'num', 'a': '6', 'wrong': [{'v': '-6', 'msg': 'the question asks for the positive value'}]}, 'k=6', chk=math.sqrt(36))]},
        {'n': 5, 'section': 'A', 'stem': 'A bag contains 5 red and 3 blue marbles. Two marbles are taken at random, without replacement.', 'parts': [
            P('a', 'Find the probability that both marbles are red.', 2, '14.combined', {'t': 'num', 'a': '5/14', 'wrong': [{'v': '25/64', 'msg': 'the first marble is not replaced'}]}, '\\dfrac58\\times\\dfrac47=\\dfrac{5}{14}', chk=5 / 8 * 4 / 7),
            P('b', 'Find the probability that the marbles are different colours.', 2, '14.combined', {'t': 'num', 'a': '15/28', 'wrong': [{'v': '15/56', 'msg': 'red then blue OR blue then red: two ways'}]}, '2\\times\\dfrac58\\times\\dfrac37=\\dfrac{15}{28}', chk=2 * 5 / 8 * 3 / 7),
            P('c', 'Given that the two marbles are the same colour, find the probability that they are both red.', 2, '14.conditional', {'t': 'num', 'a': '10/13'}, '\\dfrac{5/14}{13/28}=\\dfrac{10}{13}', chk=(5 / 14) / (5 / 14 + 3 / 8 * 2 / 7))]},
        {'n': 6, 'section': 'A', 'stem': 'Let $\\sin\\theta=\\dfrac{5}{13}$, where $\\dfrac{\\pi}{2}<\\theta<\\pi$.', 'parts': [
            P('a', 'Find the value of $\\cos\\theta$.', 2, '10.unitcircle', {'t': 'num', 'a': '-12/13', 'wrong': [{'v': '12/13', 'msg': 'cosine is negative in the second quadrant'}]}, '-\\dfrac{12}{13}', chk=math.cos(math.pi - math.asin(5 / 13))),
            P('b', 'Find the value of $\\sin2\\theta$.', 2, '10.identities', {'t': 'num', 'a': '-120/169'}, '-\\dfrac{120}{169}', chk=math.sin(2 * (math.pi - math.asin(5 / 13))))]},
        {'n': 7, 'section': 'A', 'parts': [
            P('', 'Solve $2\\cos^2x-\\cos x-1=0$ for $0\\leqslant x\\leqslant2\\pi$.', 4, '11.analytic', {'t': 'list', 'a': ['0', '2pi/3', '4pi/3', '2pi'], 'exact': True},
              'x=0,\\ \\dfrac{2\\pi}{3},\\ \\dfrac{4\\pi}{3},\\ 2\\pi', 'pilist', chk=[0, 2 * math.pi / 3, 4 * math.pi / 3, 2 * math.pi])]},
        {'n': 8, 'section': 'A', 'parts': [
            P('a', 'A sector of a circle has radius 9 cm and angle $\\dfrac{2\\pi}{3}$. Find the exact length of its arc.', 2, '9.radians', {'t': 'num', 'a': '6pi', 'exact': True}, '6\\pi\\text{ cm}', 'pi', chk=9 * 2 * math.pi / 3),
            P('b', 'Find the exact area of the sector.', 1, '9.radians', {'t': 'num', 'a': '27pi', 'exact': True}, '27\\pi\\text{ cm}^2', 'pi', chk=0.5 * 81 * 2 * math.pi / 3),
            P('c', 'In triangle $ABC$, $AB=5$ cm, $BC=8$ cm and angle $ABC=60^\\circ$. Find $AC$.', 2, '9.cosine', {'t': 'num', 'a': '7'}, '7\\text{ cm}', chk=math.sqrt(25 + 64 - 80 * math.cos(60 * D)))]},
        {'n': 9, 'section': 'A', 'parts': [
            P('', 'Find the coefficient of $x^3$ in the expansion of $(2-x)^6$.', 2, '3.terms', {'t': 'num', 'a': '-160', 'wrong': [{'v': '160', 'msg': 'check the sign: (−x)³ is negative'}]}, '-160', chk=math.comb(6, 3) * 2 ** 3 * (-1) ** 3)]},
        # ---------------- Section B
        {'n': 10, 'section': 'B', 'stem': 'Let $f(x)=x^3-6x^2+9x+1$.', 'parts': [
            P('a', 'Find $f\'(x)$.', 2, '17.differentiating', {'t': 'expr', 'a': '3x^2-12x+9'}, 'f\'(x)=3x^2-12x+9', 'x', dchk=_f1b),
            P('b', 'Find the coordinates of the local minimum point of the graph of $f$.', 3, '19.maxmin', {'t': 'point', 'a': '(3,1)', 'wrong': [{'v': '(1,5)', 'msg': 'that is the local maximum'}]}, '(3,\\,1)', 'point',
              pchk=[root(lambda x: deriv(_f1b, x), 2, 4), _f1b(3)]),
            P('c', 'Find the coordinates of the point of inflexion of the graph of $f$.', 2, '19.inflexion', {'t': 'point', 'a': '(2,3)'}, '(2,\\,3)', 'point', pchk=[root(lambda x: 6 * x - 12, 0, 5), _f1b(2)]),
            P('d', 'Find the set of values of $x$ for which $f\'(x)>0$.', 2, '17.increasing', {'t': 'ineqs', 'a': ['x<1', 'x>3']}, 'x<1\\ \\text{or}\\ x>3', 'ineq'),
            P('e', 'Find the equation of the tangent to the graph of $f$ at the point where $x=4$.', 2, '17.tangents', {'t': 'eqn', 'a': 'y=9x-31', 'through': [4, 5]}, 'y=9x-31', 'line'),
            P('f', 'Find the equation of the normal to the graph of $f$ at the point where $x=0$.', 2, '17.tangents', {'t': 'eqn', 'a': 'y=-x/9+1', 'through': [0, 1]}, 'y=-\\dfrac19x+1', 'line')]},
        {'n': 11, 'section': 'B', 'parts': [
            P('a', 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ for $y=\\sqrt{4x+1}$.', 2, '18.chain', {'t': 'expr', 'a': '2/sqrt(4x+1)', 'dom': [0.5, 3], 'hints': [{'e': '1/(2sqrt(4x+1))', 'msg': 'multiply by the derivative of the inside, 4'}]}, '\\dfrac{2}{\\sqrt{4x+1}}', 'x', dchk=lambda x: math.sqrt(4 * x + 1)),
            P('b', 'Find $\\dfrac{\\mathrm{d}y}{\\mathrm{d}x}$ for $y=\\dfrac{x^2}{x-1}$.', 2, '18.productquotient', {'t': 'expr', 'a': '(x^2-2x)/(x-1)^2', 'dom': [1.5, 4]}, '\\dfrac{x^2-2x}{(x-1)^2}', 'x', dchk=lambda x: x * x / (x - 1)),
            P('c', 'A farmer uses 60 m of fencing to make three sides of a rectangular pen. A long wall forms the fourth side. The two sides at right angles to the wall are each $x$ m long, so the area of the pen is $A=x(60-2x)$. Find the value of $x$ for which $A$ is a maximum.', 3, '19.optimisation', {'t': 'num', 'a': '15'}, 'x=15', chk=root(lambda x: 60 - 4 * x, 1, 29)),
            P('d', 'Find the maximum area.', 2, '19.optimisation', {'t': 'num', 'a': '450'}, '450\\text{ m}^2', chk=15 * 30),
            P('e', 'Write down the value of $\\dfrac{\\mathrm{d}^2A}{\\mathrm{d}x^2}$.', 1, '18.second', {'t': 'num', 'a': '-4'}, '-4', chk=deriv(lambda x: deriv(lambda u: u * (60 - 2 * u), x, 1e-4), 7, 1e-3), rel=1e-4)]},
        {'n': 12, 'section': 'B', 'stem': 'Let $f(x)=\\dfrac{4x+3}{x-2}$, for $x\\neq2$.', 'parts': [
            P('a', 'Write down the equation of the vertical asymptote of the graph of $f$.', 1, '7.rational', {'t': 'line', 'a': 'x=2'}, 'x=2'),
            P('b', 'Write down the equation of the horizontal asymptote of the graph of $f$.', 1, '7.rational', {'t': 'line', 'a': 'y=4'}, 'y=4'),
            P('c', 'Find the $y$-intercept of the graph of $f$.', 1, '7.rational', {'t': 'num', 'a': '-3/2'}, 'y=-\\tfrac32', chk=(0 + 3) / (0 - 2)),
            P('d', 'Find $f^{-1}(x)$.', 3, '4.inverse', {'t': 'expr', 'a': '(2x+3)/(x-4)', 'dom': [4.5, 8]}, 'f^{-1}(x)=\\dfrac{2x+3}{x-4}', 'x', fx=lambda x: root(lambda t: (4 * t + 3) / (t - 2) - x, 2.0001, 1e6)),
            P('e', 'The graph of $y=f(x)$ is translated to the graph of $y=f(x+3)-1$. Write down the equation of the vertical asymptote of the new graph.', 1, '5.transformations', {'t': 'line', 'a': 'x=-1'}, 'x=-1'),
            P('f', 'Write down the equation of the horizontal asymptote of the new graph.', 1, '5.transformations', {'t': 'line', 'a': 'y=3'}, 'y=3'),
            P('g', 'A second function is $h(x)=e^{x-1}+2$, for $x\\in\\mathbb{R}$. Find $h^{-1}(x)$.', 2, '7.explog', {'t': 'expr', 'a': '1+ln(x-2)', 'dom': [2.5, 6]}, 'h^{-1}(x)=\\ln(x-2)+1', 'x', fx=lambda x: 1 + math.log(x - 2))]},
    ]}

_b2BC = math.sqrt(49 + 121 - 154 * math.cos(48 * D))
_b2C = math.asin(7 * math.sin(48 * D) / _b2BC) / D
_b2inv = 12000 * (1 + 0.036 / 4) ** 32
_b2yrs = next(n for n in range(1, 60) if 12000 * 1.009 ** (4 * n) > 18000)
_rx2, _ry2 = [2, 4, 5, 7, 8, 10], [35, 48, 52, 63, 70, 82]
_rmx, _rmy = sum(_rx2) / 6, sum(_ry2) / 6
_rsxy = sum((x - _rmx) * (y - _rmy) for x, y in zip(_rx2, _ry2))
_rsxx = sum((x - _rmx) ** 2 for x in _rx2)
_rsyy = sum((y - _rmy) ** 2 for y in _ry2)
_rsd = math.sqrt(_rsyy / 6)
_rr2 = _rsxy / math.sqrt(_rsxx * _rsyy)
_ry6 = _rmy + _rsxy / _rsxx * (6 - _rmx)
_pyr_e = math.sqrt(32 + 100)
_pyr_a = math.atan(10 / math.sqrt(32)) / D
_ln1, _ln2 = root(lambda x: math.log(x + 2) - x + 1, -1.9999, 0), root(lambda x: math.log(x + 2) - x + 1, 1, 5)
_T = lambda t: 15 - 7 * math.cos(math.pi * t / 12)  # noqa: E731
_T2 = lambda t: 16 + 6 * math.sin(math.pi * (t - 8) / 12)  # noqa: E731
_T18 = root(lambda t: _T(t) - 18, 0, 12)
_Tmeet = root(lambda t: _T(t) - _T2(t), 0, 6)
_s2 = lambda t: 2 * t ** 3 - 21 * t * t + 60 * t  # noqa: E731
_s2dist = abs(_s2(2) - _s2(0)) + abs(_s2(5) - _s2(2)) + abs(_s2(8) - _s2(5))
_sales10 = 2400 * 1.06 ** 9
_salesS = 2400 * (1.06 ** 10 - 1) / 0.06
_salesN = next(n for n in range(1, 60) if 2400 * 1.06 ** (n - 1) > 3000 + 150 * (n - 1))
_cyl = lambda r: 2 * math.pi * r * r + 1000 / r  # noqa: E731
_cylr = (250 / math.pi) ** (1 / 3)
M2B = {
    'id': 'M2B', 'set': 'mock', 'paper': 2, 'version': 'B', 'calc': True, 'title': 'Paper 2', 'time': '90 minutes', 'minutes': 90, 'total': 80,
    'questions': [
        {'n': 1, 'section': 'A', 'stem': 'In triangle $ABC$, $AB=7$ cm, $AC=11$ cm and angle $BAC=48^\\circ$.', 'parts': [
            P('a', 'Find $BC$.', 3, '9.cosine', {'t': 'num', 'a': num(_b2BC)}, f'BC={_b2BC:.3g}' + '\\text{ cm}', 'sf', chk=_b2BC),
            P('b', 'Find angle $ACB$.', 2, '9.sine', {'t': 'num', 'a': num(_b2C)}, f'{_b2C:.3g}' + '^\\circ', 'deg', chk=math.acos((121 + _b2BC ** 2 - 49) / (2 * 11 * _b2BC)) / D),
            P('c', 'Find the area of the triangle.', 2, '9.cosine', {'t': 'num', 'a': num(38.5 * math.sin(48 * D))}, f'{38.5 * math.sin(48 * D):.3g}' + '\\text{ cm}^2', 'sf', chk=0.5 * 7 * 11 * math.sin(48 * D))]},
        {'n': 2, 'section': 'A', 'stem': 'Points $A$ and $B$ lie on a circle with centre $O$ and radius 12 cm. Angle $AOB=1.3$ radians.', 'parts': [
            P('a', 'Find the length of the minor arc $AB$.', 1, '9.radians', {'t': 'num', 'a': '15.6'}, '15.6\\text{ cm}', chk=12 * 1.3),
            P('b', 'Find the length of the chord $AB$.', 2, '9.cosine', {'t': 'num', 'a': num(24 * math.sin(0.65))}, f'{24 * math.sin(0.65):.3g}' + '\\text{ cm}', 'sf', chk=math.sqrt(288 - 288 * math.cos(1.3))),
            P('c', 'Find the area of the minor segment cut off by the chord $AB$.', 3, '9.radians', {'t': 'num', 'a': num(72 * (1.3 - math.sin(1.3)))}, f'{72 * (1.3 - math.sin(1.3)):.3g}' + '\\text{ cm}^2', 'sf', chk=0.5 * 144 * 1.3 - 0.5 * 144 * math.sin(1.3))]},
        {'n': 3, 'section': 'A', 'parts': [
            P('a', 'Sam invests $\\$12\\,000$ at an interest rate of 3.6% per year, compounded quarterly. Find the value of the investment after 8 years, to the nearest cent.', 3, '2.finance', {'t': 'num', 'a': num(_b2inv), 'within': 0.006},
              f'\\${_b2inv:,.2f}'.replace(',', '\\,'), 'money', chk=_b2inv),
            P('b', 'Find the least number of complete years after which the value of Sam\'s investment is more than $\\$18\\,000$.', 2, '2.finance', {'t': 'num', 'a': str(_b2yrs)}, f'{_b2yrs}\\text{{ years}}',
              chk=math.ceil(math.log(1.5) / (4 * math.log(1.009))))]},
        {'n': 4, 'section': 'A', 'stem': 'Six students record the hours they spent revising, $x$, and their test score, $y$: '
         '$(2,\\,35)$, $(4,\\,48)$, $(5,\\,52)$, $(7,\\,63)$, $(8,\\,70)$ and $(10,\\,82)$.', 'parts': [
            P('a', 'Find the standard deviation of the test scores.', 2, '13.averages', {'t': 'num', 'a': num(_rsd)}, f'{_rsd:.3g}', 'sf', chk=math.sqrt(sum(y * y for y in _ry2) / 6 - _rmy ** 2)),
            P('b', 'Find Pearson\'s product-moment correlation coefficient, $r$.', 2, '13.regression', {'t': 'num', 'a': num(_rr2)}, f'r={_rr2:.3g}', 'sf', chk=_rr2),
            P('c', 'Use the regression line of $y$ on $x$ to estimate the score of a student who revised for 6 hours.', 2, '13.regression', {'t': 'num', 'a': num(_ry6)}, f'{_ry6:.3g}', 'sf', chk=_ry6)]},
        {'n': 5, 'section': 'A', 'stem': 'A right pyramid has a square base $ABCD$ of side 8 cm. Its vertex $V$ is 10 cm vertically above the centre of the base.', 'parts': [
            P('a', 'Find the volume of the pyramid.', 2, '8.volume', {'t': 'num', 'a': num(640 / 3)}, f'{640 / 3:.4g}' + '\\text{ cm}^3', 'sf', chk=64 * 10 / 3),
            P('b', 'Find the length of the diagonal $AC$ of the base.', 1, '8.distance', {'t': 'num', 'a': num(math.sqrt(128))}, f'{math.sqrt(128):.3g}' + '\\text{ cm}', 'sf', chk=math.hypot(8, 8)),
            P('c', 'Find the length of the edge $VA$.', 2, '8.rightangled', {'t': 'num', 'a': num(_pyr_e)}, f'{_pyr_e:.3g}' + '\\text{ cm}', 'sf', chk=math.sqrt(4 ** 2 + 4 ** 2 + 10 ** 2)),
            P('d', 'Find the angle between the edge $VA$ and the base.', 2, '8.rightangled', {'t': 'num', 'a': num(_pyr_a)}, f'{_pyr_a:.3g}' + '^\\circ', 'deg', chk=math.asin(10 / _pyr_e) / D)]},
        {'n': 6, 'section': 'A', 'stem': 'For two events $A$ and $B$, $P(A)=0.45$, $P(B)=0.3$ and $P(A\\cap B)=0.12$.', 'parts': [
            P('a', 'Find $P(A\\cup B)$.', 2, '14.combined', {'t': 'num', 'a': '0.63', 'wrong': [{'v': '0.75', 'msg': 'subtract P(A ∩ B): it was counted twice'}]}, '0.63', chk=0.45 + 0.3 - 0.12),
            P('b', 'Find $P(B\\mid A)$.', 2, '14.conditional', {'t': 'num', 'a': num(0.12 / 0.45)}, '\\dfrac{0.12}{0.45}\\approx0.267', 'sf', chk=4 / 15),
            P('c', 'Are the events $A$ and $B$ independent?', 1, '14.combined', {'t': 'choice', 'a': 2, 'opts': ['Yes, because $P(A\\cap B)\\neq0$', 'Yes, because $P(A)+P(B)<1$', 'No, because $P(A)\\times P(B)=0.135$, which is not $P(A\\cap B)$']},
              '\\text{No: } 0.45\\times0.3=0.135\\neq0.12')]},
        {'n': 7, 'section': 'A', 'parts': [
            P('a', 'Find the term independent of $x$ in the expansion of $\\left(2x+\\dfrac3x\\right)^8$.', 3, '3.terms', {'t': 'num', 'a': '90720'}, '\\binom84(2x)^4\\left(\\tfrac3x\\right)^4=90\\,720', chk=math.comb(8, 4) * 2 ** 4 * 3 ** 4),
            P('b', 'Solve $3^{x+2}=50$.', 2, '1.equations', {'t': 'num', 'a': num(math.log(50) / math.log(3) - 2)}, f'x={math.log(50) / math.log(3) - 2:.3g}', 'sf', chk=root(lambda x: 3 ** (x + 2) - 50, 0, 4))]},
        {'n': 8, 'section': 'A', 'parts': [
            P('a', 'Let $f(x)=2^x-3$, for $x\\in\\mathbb{R}$. Write down the range of $f$.', 2, '4.functions', {'t': 'ineq', 'a': 'f(x)>-3'}, 'f(x)>-3', 'ineq'),
            P('b', 'Solve $\\ln(x+2)=x-1$.', 3, '7.solving', {'t': 'list', 'a': [num(_ln1), num(_ln2)]}, f'x={_ln1:.3g},\\ x={_ln2:.3g}', 'list', chk=[_ln1, _ln2]),
            P('c', 'The graph of $y=x^2$ is translated by the vector $\\begin{pmatrix}3\\\\-2\\end{pmatrix}$. Write down the equation of the new graph.', 2, '5.transformations', {'t': 'expr', 'a': '(x-3)^2-2', 'hints': [{'e': '(x+3)^2-2', 'msg': 'a translation 3 to the right replaces x with x − 3'}]}, 'y=(x-3)^2-2', 'x', fx=lambda x: (x - 3) ** 2 - 2)]},
        # ---------------- Section B
        {'n': 9, 'section': 'B', 'stem': 'The temperature in a city, $T$ °C, is modelled by $T(t)=15-7\\cos\\left(\\dfrac{\\pi t}{12}\\right)$, where $t$ is the time in hours after midnight, for $0\\leqslant t\\leqslant24$.', 'parts': [
            P('a', 'Write down the minimum temperature.', 1, '11.graphs', {'t': 'num', 'a': '8'}, '8^\\circ\\text{C}', chk=15 - 7),
            P('b', 'Write down the period of the model.', 1, '11.graphs', {'t': 'num', 'a': '24'}, '24\\text{ hours}', chk=2 * math.pi / (math.pi / 12)),
            P('c', 'Find the first time after midnight when the temperature is 18 °C.', 2, '11.modelling', {'t': 'num', 'a': num(_T18)}, f't={_T18:.3g}', 'sf', chk=12 / math.pi * math.acos(-3 / 7)),
            P('d', 'Find the length of time during the day for which the temperature is more than 18 °C.', 3, '11.modelling', {'t': 'num', 'a': num(24 - 2 * _T18)}, f'{24 - 2 * _T18:.3g}' + '\\text{ hours}', 'sf',
              chk=sum(0.001 for i in range(24000) if _T(i * 0.001 + 0.0005) > 18), rel=1e-3),
            P('e', 'The temperature in a second city is modelled by $T_2(t)=16+6\\sin\\left(\\dfrac{\\pi(t-8)}{12}\\right)$. Find the first time after midnight when the two cities have the same temperature.', 3, '11.modelling', {'t': 'num', 'a': num(_Tmeet)}, f't={_Tmeet:.3g}', 'sf',
              chk=next(i * 1e-4 for i in range(1, 240000) if (_T(i * 1e-4) - _T2(i * 1e-4)) * (_T((i - 1) * 1e-4) - _T2((i - 1) * 1e-4)) <= 0), rel=1e-4)]},
        {'n': 10, 'section': 'B', 'stem': 'A particle moves in a straight line. Its displacement from a fixed point $O$ after $t$ seconds is $s=2t^3-21t^2+60t$ metres, for $0\\leqslant t\\leqslant8$.', 'parts': [
            P('a', 'Find an expression for the velocity $v$ in terms of $t$.', 1, '21.differentiating', {'t': 'expr', 'a': '6t^2-42t+60', 'vars': ['t'], 'noX': True}, 'v=6t^2-42t+60', 't', vx={'t': 1.7}, chk=deriv(_s2, 1.7), rel=1e-5),
            P('b', 'Find the times when the particle is at rest.', 2, '21.differentiating', {'t': 'list', 'a': ['2', '5']}, 't=2,\\ t=5', 'list', chk=[2, 5]),
            P('c', 'Find the acceleration of the particle when $t=1$.', 1, '21.differentiating', {'t': 'num', 'a': '-30'}, '-30\\text{ m s}^{-2}', chk=deriv(lambda t: deriv(_s2, t, 1e-4), 1, 1e-3), rel=1e-4),
            P('d', 'Find the total distance travelled by the particle in the 8 seconds.', 3, '21.differentiating', {'t': 'num', 'a': str(int(_s2dist)), 'wrong': [{'v': '160', 'msg': 'that is the final displacement: the particle changes direction at t = 2 and t = 5'}]}, f'{int(_s2dist)}\\text{{ m}}',
              chk=sum(abs(_s2((i + 1) * 0.0005) - _s2(i * 0.0005)) for i in range(16000)), rel=1e-6),
            P('e', 'Find the greatest speed of the particle for $0\\leqslant t\\leqslant8$.', 2, '21.differentiating', {'t': 'num', 'a': '108'}, '108\\text{ m s}^{-1}', chk=max(abs(deriv(_s2, i * 0.001)) for i in range(8001)), rel=1e-4)]},
        {'n': 11, 'section': 'B', 'stem': 'A company sells 2400 units in its first year. Its sales increase by 6% each year.', 'parts': [
            P('a', 'Find the number of units it sells in its 10th year.', 2, '2.geometric', {'t': 'num', 'a': num(_sales10)}, f'{_sales10:.4g}', 'sf', chk=2400 * 1.06 ** 9),
            P('b', 'Find the total number of units it sells in its first 10 years.', 2, '2.geometric', {'t': 'num', 'a': num(_salesS)}, f'{_salesS:.4g}', 'sf', chk=sum(2400 * 1.06 ** k for k in range(10))),
            P('c', 'A rival company sells 3000 units in its first year, and 150 more units each year after that. Find the first year in which the first company sells more units than the rival.', 2, '2.arithmetic', {'t': 'num', 'a': str(_salesN)}, f'\\text{{year }}{_salesN}', chk=_salesN)]},
        {'n': 12, 'section': 'B', 'parts': [
            P('a', 'A closed cylinder has volume 500 cm³ and radius $r$ cm. Its surface area is $S=2\\pi r^2+\\dfrac{1000}{r}$. Find the value of $r$ for which $S$ is a minimum.', 2, '19.optimisation', {'t': 'num', 'a': num(_cylr)}, f'r={_cylr:.3g}', 'sf', chk=root(lambda r: deriv(_cyl, r), 1, 10)),
            P('b', 'Find the minimum surface area.', 2, '19.optimisation', {'t': 'num', 'a': num(_cyl(_cylr))}, f'{_cyl(_cylr):.3g}' + '\\text{ cm}^2', 'sf', chk=min(_cyl(1 + i * 1e-4) for i in range(90000)), rel=1e-6),
            P('c', 'The volume of water in a tank after $t$ minutes is $V=(2t+1)^{\\frac32}$ litres. Find the rate at which the volume is increasing when $t=4$.', 3, '18.chain', {'t': 'num', 'a': '9'}, '9\\text{ litres per minute}', chk=deriv(lambda t: (2 * t + 1) ** 1.5, 4), rel=1e-6)]},
    ]}

PAPERS += [M1B, M2B]
