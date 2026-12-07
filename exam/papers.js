/* Exam-style papers. Each paper matches the format of a real 0606 paper (80 marks, 2 hours) and the
   spread of topics in recent Paper 1 (non-calculator) or Paper 2 (calculator) papers.
   Add versions B, C, ... as new entries with the same structure.
   Every part: marks, the skill it tests (skill-map.json), 'part' checked by shared/engine.js, and 'show',
   the answer shown in the review afterwards. Online, marks are given for the final answer only. */

const EXAM_SCHEMA = 1;

const EXAM_PAPERS = [
{
  id: 'P1A', paper: 1, version: 'A', calc: false, title: 'Paper 1', time: '2 hours', total: 80,
  questions: [
    { n: 1, parts: [
      { l: 'a', q: 'Solve $|3x-2|=4-x$.', marks: 3, skill: '04a', part: { t: 'list', a: ['3/2', '-1'] }, show: 'x=\\tfrac32,\\ x=-1', type: 'list' },
      { l: 'b', q: 'Hence solve $|3x-2|<4-x$.', marks: 2, skill: '04a', part: { t: 'ineq', a: '-1<x<3/2' }, show: '-1<x<\\tfrac32', type: 'ineq' } ] },
    { n: 2, stem: 'The circle $C$ has equation $x^2+y^2-8x+2y-8=0$.', parts: [
      { l: 'a(i)', q: 'Find the coordinates of the centre of $C$.', marks: 2, skill: '08a', part: { t: 'point', a: '(4,-1)' }, show: '(4,\\,-1)', type: 'point' },
      { l: 'a(ii)', q: 'Find the radius of $C$.', marks: 1, skill: '08a', part: { t: 'num', a: '5' }, show: '5' },
      { l: 'b', q: 'The point $P(7,\\,3)$ lies on $C$. Find the equation of the tangent to $C$ at $P$, giving your answer in the form $ax+by=c$.', marks: 3, skill: '08b', part: { t: 'eqn', a: '3x+4y=33' }, show: '3x+4y=33', type: 'line' } ] },
    { n: 3, stem: 'The polynomial $p(x)=2x^3+ax^2+bx-6$ has a factor $x-2$. When $p(x)$ is divided by $x+1$ the remainder is $-12$.', parts: [
      { l: 'a', q: 'Find the values of $a$ and $b$.', marks: 4, skill: '03a',
        part: { t: 'fill', pieces: [{ tex: 'a=' }, { s: 0 }, { tex: ',\\quad b=' }, { s: 1 }], slots: [{ a: '-3' }, { a: '1' }] }, show: 'a=-3,\\ b=1' },
      { l: 'b', q: 'Write $p(x)$ as the product of a linear factor and a quadratic factor.', marks: 2, skill: '03b',
        part: { t: 'expr', a: '(x-2)(2x^2+x+3)', form: { re: '^\\((?:[^()]|\\^\\(\\d+\\))+\\)\\((?:[^()]|\\^\\(\\d+\\))+\\)$', msg: 'not written as a product' } }, show: '(x-2)(2x^2+x+3)' } ] },
    { n: 4, parts: [
      { l: 'a', q: 'Solve $\\log_3(2x+1)-\\log_3(x-1)=2$.', marks: 3, skill: '06b', part: { t: 'list', a: ['10/7'] }, show: 'x=\\tfrac{10}{7}' },
      { l: 'b', q: 'Solve $2^{2x+1}-5\\left(2^x\\right)+2=0$.', marks: 4, skill: '06b', part: { t: 'list', a: ['-1', '1'] }, show: 'x=-1,\\ x=1', type: 'list' },
      { l: 'c', q: 'Given that $\\log_x5=a$, write $\\log_x(25x)$ in terms of $a$.', marks: 2, skill: '06a', part: { t: 'expr', a: '2a+1', vars: ['a'] }, show: '2a+1', type: 'in terms of a' } ] },
    { n: 5, parts: [
      { l: 'a', q: 'Find the first three terms in the expansion of $\\left(2-\\dfrac{x}{4}\\right)^6$ in ascending powers of $x$. Simplify each term.', marks: 3, skill: '12a', part: { t: 'expr', a: '64-48x+15x^2' }, show: '64-48x+15x^2' },
      { l: 'b', q: 'Hence find the coefficient of $x^2$ in the expansion of $(1+2x)\\left(2-\\dfrac{x}{4}\\right)^6$.', marks: 2, skill: '12a', part: { t: 'num', a: '-81' }, show: '-81' },
      { l: 'c', q: 'Find the value of $n$ for which ${}^n\\mathrm{C}_2=45$.', marks: 2, skill: '11c', part: { t: 'num', a: '10' }, show: '10' } ] },
    { n: 6, stem: '$\\overrightarrow{OA}=\\mathbf{a}$ and $\\overrightarrow{OB}=\\mathbf{b}$. The point $P$ lies on $OA$ such that $OP:PA=2:1$, and $Q$ is the midpoint of $AB$.', parts: [
      { l: 'a', q: 'Find $\\overrightarrow{PQ}$ in terms of $\\mathbf{a}$ and $\\mathbf{b}$.', marks: 2, skill: '13b', part: { t: 'expr', a: 'b/2-a/6', vars: ['a', 'b'] }, show: '\\tfrac12\\mathbf{b}-\\tfrac16\\mathbf{a}', type: 'in terms of a and b' },
      { l: 'b', q: 'The line $PQ$ is extended to meet the line $OB$, extended, at $R$, where $\\overrightarrow{OR}=k\\mathbf{b}$. Find the value of $k$.', marks: 4, skill: '13b', part: { t: 'num', a: '2' }, show: 'k=2' } ] },
    { n: 7, stem: 'A curve has equation $y=x^3-6x^2+9x+1$.', parts: [
      { l: 'a', q: 'Find the coordinates of the stationary points of the curve.', marks: 4, skill: '14b2', part: { t: 'points', a: ['(1,5)', '(3,1)'] }, show: '(1,\\,5),\\ (3,\\,1)', type: 'points' },
      { l: 'b', q: 'Determine the nature of the stationary point $(1,\\,5)$.', marks: 2, skill: '14b2', part: { t: 'choice', a: 0, opts: ['It is a maximum point.', 'It is a minimum point.', 'It is a point of inflection.'] }, show: '\\text{maximum}' } ] },
    { n: 8, stem: 'The functions $f$ and $g$ are defined by $f(x)=x^2+4x$ for $x\\geqslant-2$, and $g(x)=2x-3$ for $x\\in\\mathbb{R}$.', parts: [
      { l: 'a', q: 'Find the range of $f$.', marks: 1, skill: '01a', part: { t: 'ineq', a: 'f(x)>=-4' }, show: 'f(x)\\geqslant-4', type: 'range' },
      { l: 'b', q: 'Find $f^{-1}(x)$.', marks: 3, skill: '01c', part: { t: 'expr', a: '-2+sqrt(x+4)', dom: [0.5, 3] }, show: 'f^{-1}(x)=-2+\\sqrt{x+4}' },
      { l: 'c', q: 'Solve $fg(x)=12$.', marks: 2, skill: '01b', part: { t: 'list', a: ['5/2'], reject: { '-3/2': 'did not reject x = −3/2 (g(x) must be at least −2)' } }, show: 'x=\\tfrac52' } ] },
    { n: 9, parts: [
      { l: '', q: 'Solve $2\\cos^2x+3\\sin x=3$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.', marks: 5, skill: '10c', part: { t: 'list', a: ['30', '90', '150'] }, show: 'x=30^\\circ,\\ 90^\\circ,\\ 150^\\circ', type: 'list' } ] },
    { n: 10, stem: 'The curve $y=x^2-4x+5$ and the line $y=x+1$ meet at the points $A$ and $B$.', parts: [
      { l: 'a', q: 'Find the $x$-coordinates of $A$ and $B$.', marks: 2, skill: '05a', part: { t: 'list', a: ['1', '4'] }, show: 'x=1,\\ x=4', type: 'list' },
      { l: 'b', q: 'Find the exact area of the region enclosed by the curve and the line.', marks: 4, skill: '14c2', part: { t: 'num', a: '9/2', exact: true }, show: '\\tfrac92' },
      { l: 'c', q: 'Find the exact value of $\\displaystyle\\int_0^{\\frac{\\pi}{8}}\\sec^2 2x\\,\\mathrm{d}x$.', marks: 3, skill: '14c1', part: { t: 'num', a: '1/2', exact: true }, show: '\\tfrac12' } ] },
    { n: 11, parts: [
      { l: 'a', q: 'Differentiate $x\\ln x$ with respect to $x$.', marks: 2, skill: '14a2', part: { t: 'expr', a: 'ln(x)+1', dom: [0.5, 3] }, show: '\\ln x+1' },
      { l: 'b', q: 'Hence find $\\displaystyle\\int\\ln x\\,\\mathrm{d}x$.', marks: 2, skill: '14c3', part: { t: 'expr', a: 'x ln(x)-x', plusC: true, dom: [0.5, 3] }, show: 'x\\ln x-x+c', type: 'plusc' },
      { l: 'c', q: 'Hence find the exact value of $\\displaystyle\\int_1^e\\ln x\\,\\mathrm{d}x$.', marks: 2, skill: '14c2', part: { t: 'num', a: '1' }, show: '1' } ] },
    { n: 12, parts: [
      { l: '', q: 'A particle moves in a straight line so that, $t$ seconds after passing through a fixed point $O$, its displacement from $O$ is $s=2t^3-9t^2+12t$ metres. Find the acceleration of the particle when it is first at rest.', marks: 3, skill: '14d1', part: { t: 'num', a: '-6' }, show: '-6\\text{ m s}^{-2}' } ] },
    { n: 13, stem: 'A sector of a circle has radius $r$ cm and angle $0.8$ radians. The perimeter of the sector is 14 cm.', parts: [
      { l: 'a', q: 'Find the value of $r$.', marks: 2, skill: '09a', part: { t: 'num', a: '5' }, show: 'r=5' },
      { l: 'b', q: 'Find the area of the sector.', marks: 1, skill: '09a', part: { t: 'num', a: '10' }, show: '10\\text{ cm}^2' } ] },
    { n: 14, parts: [
      { l: '', q: 'Find the values of $k$ for which the line $y=kx-1$ is a tangent to the curve $y=x^2+3$.', marks: 3, skill: '02b', part: { t: 'list', a: ['4', '-4'] }, show: 'k=4,\\ k=-4', type: 'list' } ] }
  ]
},
{
  id: 'P2A', paper: 2, version: 'A', calc: true, title: 'Paper 2', time: '2 hours', total: 80,
  questions: [
    { n: 1, parts: [
      { l: 'a', q: 'Find the set of values of $x$ for which $2x^2-5x-3>0$.', marks: 3, skill: '02c', part: { t: 'ineqs', a: ['x<-1/2', 'x>3'] }, show: 'x<-\\tfrac12,\\ x>3', type: 'ineq' },
      { l: 'b', q: 'Find the coordinates of the points where the curve $y=(x+1)(x-2)(x-4)$ meets the axes.', marks: 2, skill: '04c', part: { t: 'points', a: ['(-1,0)', '(2,0)', '(4,0)', '(0,8)'] }, show: '(-1,0),\\ (2,0),\\ (4,0),\\ (0,8)', type: 'points' },
      { l: 'c', q: 'Hence solve $(x+1)(x-2)(x-4)\\leqslant0$.', marks: 2, skill: '04c', part: { t: 'ineqs', a: ['x<=-1', '2<=x<=4'] }, show: 'x\\leqslant-1,\\ 2\\leqslant x\\leqslant4', type: 'ineq' } ] },
    { n: 2, stem: 'The variables $x$ and $y$ are related by the equation $y=Ab^x$, where $A$ and $b$ are constants. When $\\ln y$ is plotted against $x$, a straight line is obtained that passes through the points $(1,\\,2.3)$ and $(4,\\,4.1)$.', parts: [
      { l: 'a', q: 'Find the value of $b$.', marks: 2, skill: '07b', part: { t: 'num', a: '1.82212' }, show: 'b=1.82', type: 'sf' },
      { l: 'b', q: 'Find the value of $A$.', marks: 2, skill: '07b', part: { t: 'num', a: '5.47395' }, show: 'A=5.47', type: 'sf' },
      { l: 'c', q: 'Find the value of $y$ when $x=2.5$.', marks: 2, skill: '07b', part: { t: 'num', a: '24.5325' }, show: 'y=24.5', type: 'sf' } ] },
    { n: 3, parts: [
      { l: 'a', q: 'Solve $3\\sin2x=2\\cos2x$ for $0^\\circ\\leqslant x\\leqslant180^\\circ$.', marks: 4, skill: '10c', part: { t: 'list', a: ['16.8450', '106.845'] }, show: 'x=16.8^\\circ,\\ 106.8^\\circ', type: 'list' },
      { l: 'b', q: 'Solve $2\\sec^2y-5\\tan y=0$ for $0\\leqslant y\\leqslant\\pi$ radians.', marks: 4, skill: '10c', part: { t: 'list', a: ['1.10715', '0.463648'] }, show: 'y=0.464,\\ 1.11', type: 'list' },
      { l: 'c', q: 'Write down the amplitude of $y=4\\cos3x-1$.', marks: 1, skill: '10a', part: { t: 'num', a: '4' }, show: '4' },
      { l: 'd', q: 'The angle $\\theta$ is obtuse and $\\cos\\theta=-0.6$. Find the exact value of $\\tan\\theta$.', marks: 2, skill: '10b', part: { t: 'num', a: '-4/3', exact: true }, show: '-\\tfrac43' } ] },
    { n: 4, parts: [
      { l: 'a', q: 'Find the term independent of $x$ in the expansion of $\\left(2x-\\dfrac{1}{x^2}\\right)^9$.', marks: 3, skill: '12a', part: { t: 'num', a: '-5376' }, show: '-5376' },
      { l: 'b', q: 'An arithmetic progression has first term 5. The sum of the first 20 terms is 1050. Find the common difference.', marks: 2, skill: '12b', part: { t: 'num', a: '5' }, show: '5' },
      { l: 'c', q: 'For the arithmetic progression in part (b), find the least number of terms for which the sum is greater than 5000.', marks: 3, skill: '12b', part: { t: 'num', a: '45' }, show: '45' },
      { l: 'd(i)', q: 'A geometric progression has first term 64 and sum to infinity 256. Find the common ratio.', marks: 1, skill: '12c', part: { t: 'num', a: '3/4' }, show: '\\tfrac34' },
      { l: 'd(ii)', q: 'Find the sum of the first 6 terms of this geometric progression.', marks: 2, skill: '12c', part: { t: 'num', a: '210.438' }, show: '210', type: 'sf' } ] },
    { n: 5, stem: 'A closed cylinder has radius $x$ cm and volume $500\\text{ cm}^3$. Its total surface area is $S\\text{ cm}^2$.', parts: [
      { l: 'a', q: 'Find $S$ in terms of $x$.', marks: 2, skill: '14b2', part: { t: 'expr', a: '2pi x^2+1000/x', dom: [0.5, 3] }, show: 'S=2\\pi x^2+\\dfrac{1000}{x}', type: 'in terms of x' },
      { l: 'b', q: 'Find the value of $x$ for which $S$ is a minimum.', marks: 3, skill: '14b2', part: { t: 'num', a: '4.30127' }, show: 'x=4.30', type: 'sf' },
      { l: 'c', q: 'Find the minimum value of $S$.', marks: 1, skill: '14b2', part: { t: 'num', a: '348.734' }, show: '349', type: 'sf' } ] },
    { n: 6, parts: [
      { l: '', q: 'The volume of a sphere is increasing at a rate of $20\\text{ cm}^3\\text{ s}^{-1}$. Find the rate of increase of the radius when the radius is 5 cm.', marks: 3, skill: '14b3', part: { t: 'num', a: '0.0636620' }, show: '0.0637\\text{ cm s}^{-1}', type: 'sf' } ] },
    { n: 7, stem: 'A particle $P$ moves in a straight line. Its velocity $t$ seconds after passing through a fixed point $O$ is $v=4e^{-0.5t}-1\\text{ m s}^{-1}$.', parts: [
      { l: 'a', q: 'Find the time when $P$ is at rest.', marks: 2, skill: '14d1', part: { t: 'num', a: '2.77259' }, show: 't=2.77', type: 'sf' },
      { l: 'b', q: 'Find the acceleration of $P$ when $t=1$.', marks: 2, skill: '14d1', part: { t: 'num', a: '-1.21306' }, show: '-1.21\\text{ m s}^{-2}', type: 'sf' },
      { l: 'c', q: 'Find the total distance travelled by $P$ in the first 4 seconds.', marks: 3, skill: '14d2', part: { t: 'num', a: '3.5375', wrong: [{ v: '2.91732', msg: 'gave the displacement, not the distance' }] }, show: '3.54\\text{ m}', type: 'sf' } ] },
    { n: 8, parts: [
      { l: 'a', q: 'How many different 5-digit numbers greater than 40 000 can be formed from the digits 1, 2, 3, 4, 5, 6 and 7 if no digit is used more than once?', marks: 2, skill: '11a', part: { t: 'num', a: '1440' }, show: '1440' },
      { l: 'b', q: 'A committee of 6 people is chosen from 7 men and 5 women. Find the number of committees that contain at least 4 women.', marks: 2, skill: '11b', part: { t: 'num', a: '112' }, show: '112' },
      { l: 'c', q: 'Two of the men refuse to be on the committee together. Find the number of committees of 6 people that can now be chosen from the 12 people.', marks: 2, skill: '11b', part: { t: 'num', a: '714' }, show: '714' } ] },
    { n: 9, stem: 'The functions $f$ and $g$ are defined by $f(x)=e^{2x}+3$ for $x\\in\\mathbb{R}$, and $g(x)=\\ln(x-1)$ for $x>1$.', parts: [
      { l: 'a', q: 'Find the range of $f$.', marks: 1, skill: '01a', part: { t: 'ineq', a: 'f(x)>3' }, show: 'f(x)>3', type: 'range' },
      { l: 'b', q: 'Find $f^{-1}(x)$.', marks: 2, skill: '01c', part: { t: 'expr', a: 'ln(x-3)/2', dom: [3.5, 6] }, show: 'f^{-1}(x)=\\tfrac12\\ln(x-3)' },
      { l: 'c', q: 'Solve $gf(x)=4$.', marks: 2, skill: '01b', part: { t: 'num', a: '1.98134' }, show: 'x=1.98', type: 'sf' } ] },
    { n: 10, stem: 'The chord $AB$ of a circle with centre $O$ and radius 9 cm subtends an angle of 1.1 radians at $O$.', parts: [
      { l: 'a', q: 'Find the perimeter of the minor segment cut off by the chord $AB$.', marks: 3, skill: '09b', part: { t: 'num', a: '19.3084' }, show: '19.3\\text{ cm}', type: 'sf' },
      { l: 'b', q: 'Find the area of the minor segment.', marks: 2, skill: '09b', part: { t: 'num', a: '8.4561' }, show: '8.46\\text{ cm}^2', type: 'sf' } ] },
    { n: 11, parts: [
      { l: 'a', q: 'Differentiate $x^2e^{3x}$ with respect to $x$.', marks: 2, skill: '14a2', part: { t: 'expr', a: '2x e^(3x)+3x^2 e^(3x)' }, show: '2xe^{3x}+3x^2e^{3x}' },
      { l: 'b', q: 'Evaluate $\\displaystyle\\int_0^1\\left(e^{2x}+6x^2\\right)\\mathrm{d}x$.', marks: 3, skill: '14c2', part: { t: 'num', a: '5.19453' }, show: '5.19', type: 'sf' },
      { l: 'c', q: 'Find $\\displaystyle\\int\\frac{4}{2x+1}\\,\\mathrm{d}x$.', marks: 2, skill: '14c1', part: { t: 'expr', a: '2ln(2x+1)', plusC: true, dom: [0.5, 3] }, show: '2\\ln(2x+1)+c', type: 'plusc' } ] },
    { n: 12, stem: 'A boat leaves the point with position vector $(2\\mathbf{i}+5\\mathbf{j})$ km and travels with constant velocity $(6\\mathbf{i}-8\\mathbf{j})\\text{ km h}^{-1}$.', parts: [
      { l: 'a', q: 'Find the position vector of the boat after 1.5 hours.', marks: 1, skill: '13c', part: { t: 'vec', a: '11i-7j' }, show: '11\\mathbf{i}-7\\mathbf{j}', type: 'vec' },
      { l: 'b', q: 'Find the distance of the boat from the origin at this time.', marks: 2, skill: '13c', part: { t: 'num', a: '13.0384' }, show: '13.0\\text{ km}', type: 'sf' } ] },
    { n: 13, parts: [
      { l: '', q: 'Find the coordinates of the points where the line $y=x+1$ meets the circle $x^2+y^2=25$.', marks: 3, skill: '08b', part: { t: 'points', a: ['(3,4)', '(-4,-3)'] }, show: '(3,\\,4),\\ (-4,\\,-3)', type: 'points' } ] }
  ]
}
];

const EXAM_TYPING = {
  list: 'Type all the answers, separated by commas.',
  ineq: 'Type < or >, and <= or >= for ⩽ and ⩾. Use "or" between two parts.',
  range: 'Type an inequality, e.g. f(x) >= 2.',
  point: 'Type a point as (x, y).',
  points: 'Type each point as (x, y), separated by commas.',
  line: 'Type an equation, e.g. 2x + 3y = 7.',
  vec: 'Type a vector like 3i − 4j.',
  sf: 'Give your answer correct to 3 significant figures.',
  plusc: 'Remember + c.',
  'in terms of a': 'Type your answer in terms of a.',
  'in terms of a and b': 'Type your answer in terms of a and b.',
  'in terms of x': 'Type your answer in terms of x.'
};

if (typeof module !== 'undefined') module.exports = { EXAM_SCHEMA, EXAM_PAPERS, EXAM_TYPING };
