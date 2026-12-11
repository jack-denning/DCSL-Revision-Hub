/* Exam-style papers. Each paper matches the format of a real 0606 paper (80 marks, 2 hours) and the
   spread of topics in recent Paper 1 (non-calculator) or Paper 2 (calculator) papers.
   Add versions B, C, ... as new entries with the same structure. Papers with set: 'mock' are the Mock Exam Practice
   papers, which leave out differentiation, integration and kinematics; the others are the full-syllabus papers.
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
},
/* ---------- Mock Exam Practice: the same format, but without differentiation, integration or kinematics
   (14a to 14d). The other topics' marks are scaled up in proportion to the real papers to fill the 80 marks. */
{
  id: 'M1A', set: 'mock', paper: 1, version: 'A', calc: false, title: 'Mock Exam Practice: Paper 1', time: '2 hours', total: 80,
  questions: [
    { n: 1, parts: [
      { l: 'a', q: 'Solve $|2x+1|=|x-4|$.', marks: 3, skill: '04a', part: { t: 'list', a: ['-5', '1'] }, show: 'x=-5,\\ x=1', type: 'list' },
      { l: 'b', q: 'Solve $x^{\\frac23}-5x^{\\frac13}+4=0$.', marks: 3, skill: '04b', part: { t: 'list', a: ['1', '64'] }, show: 'x=1,\\ x=64', type: 'list' } ] },
    { n: 2, parts: [
      { l: 'a', q: 'Write $2x^2-12x+7$ in the form $a(x+b)^2+c$, where $a$, $b$ and $c$ are constants.', marks: 3, skill: '02a',
        part: { t: 'expr', a: '2(x-3)^2-11', form: { re: '^-?\\d*\\(x[+-]\\d+\\)\\^\\(?2\\)?[+-]\\d+$', msg: 'not written in the form a(x + b)² + c' } }, show: '2(x-3)^2-11' },
      { l: 'b', q: 'Hence write down the coordinates of the minimum point of the curve $y=2x^2-12x+7$.', marks: 1, skill: '02a', part: { t: 'point', a: '(3,-11)' }, show: '(3,\\,-11)', type: 'point' } ] },
    { n: 3, stem: 'The polynomial $p(x)=x^3+ax^2+bx-10$ has a factor $x+2$. When $p(x)$ is divided by $x-1$ the remainder is $-24$.', parts: [
      { l: 'a', q: 'Find the values of $a$ and $b$.', marks: 4, skill: '03a',
        part: { t: 'fill', pieces: [{ tex: 'a=' }, { s: 0 }, { tex: ',\\quad b=' }, { s: 1 }], slots: [{ a: '-2' }, { a: '-13' }] }, show: 'a=-2,\\ b=-13' },
      { l: 'b', q: 'Hence solve the equation $p(x)=0$.', marks: 3, skill: '03b', part: { t: 'list', a: ['-2', '-1', '5'] }, show: 'x=-2,\\ x=-1,\\ x=5', type: 'list' } ] },
    { n: 4, parts: [
      { l: 'a', q: 'Solve $\\lg(x+3)+\\lg x=1$.', marks: 3, skill: '06b', part: { t: 'list', a: ['2'], reject: { '-5': 'did not reject x = −5 (lg x needs x > 0)' } }, show: 'x=2' },
      { l: 'b', q: 'Given that $\\log_a2=x$ and $\\log_a3=y$, write $\\log_a18$ in terms of $x$ and $y$.', marks: 2, skill: '06a', part: { t: 'expr', a: 'x+2y', vars: ['x', 'y'] }, show: 'x+2y', type: 'in terms of x and y' },
      { l: 'c', q: 'Solve $\\log_2x+\\log_4x=6$.', marks: 3, skill: '06b', part: { t: 'num', a: '16' }, show: 'x=16' } ] },
    { n: 5, stem: 'The points $A$ and $B$ have coordinates $(-1,\\,3)$ and $(5,\\,7)$.', parts: [
      { l: 'a', q: 'Find the equation of the perpendicular bisector of $AB$, giving your answer in the form $ax+by=c$, where $a$, $b$ and $c$ are integers.', marks: 3, skill: '07a', part: { t: 'eqn', a: '3x+2y=16' }, show: '3x+2y=16', type: 'line' },
      { l: 'b', q: 'Find the equation of the circle that has $AB$ as a diameter.', marks: 3, skill: '08a', part: { t: 'eqn', a: '(x-2)^2+(y-5)^2=13' }, show: '(x-2)^2+(y-5)^2=13', type: 'circle' },
      { l: 'c(i)', q: 'The line $y=x+8$ meets the circle at the points $P$ and $Q$. Find the coordinates of $P$ and $Q$.', marks: 3, skill: '08b', part: { t: 'points', a: ['(-1,7)', '(0,8)'] }, show: '(-1,\\,7),\\ (0,\\,8)', type: 'points' },
      { l: 'c(ii)', q: 'Find the exact length of $PQ$.', marks: 1, skill: '08b', part: { t: 'num', a: 'sqrt(2)', exact: true }, show: '\\sqrt2' } ] },
    { n: 6, stem: 'The functions $f$ and $g$ are defined by $f(x)=\\dfrac{2x+1}{x-3}$ for $x>3$, and $g(x)=x^2+2$ for $x\\geqslant0$.', parts: [
      { l: 'a', q: 'Find the range of $g$.', marks: 1, skill: '01a', part: { t: 'ineq', a: 'g(x)>=2' }, show: 'g(x)\\geqslant2', type: 'range' },
      { l: 'b', q: 'Find $gg(1)$.', marks: 1, skill: '01b', part: { t: 'num', a: '11' }, show: '11' },
      { l: 'c', q: 'Find $f^{-1}(x)$.', marks: 3, skill: '01c', part: { t: 'expr', a: '(3x+1)/(x-2)', dom: [3, 6] }, show: 'f^{-1}(x)=\\dfrac{3x+1}{x-2}' },
      { l: 'd', q: 'Solve $fg(x)=3$.', marks: 3, skill: '01b', part: { t: 'list', a: ['2sqrt(2)'], exact: true, reject: { '-2sqrt(2)': 'did not reject x = −2√2 (the domain of g is x ⩾ 0)' } }, show: 'x=2\\sqrt2' } ] },
    { n: 7, parts: [
      { l: 'a', q: 'The first three terms in the expansion of $(1+ax)^n$, in ascending powers of $x$, are $1+20x+160x^2$. Find the values of the constants $n$ and $a$.', marks: 4, skill: '12a',
        part: { t: 'fill', pieces: [{ tex: 'n=' }, { s: 0 }, { tex: ',\\quad a=' }, { s: 1 }], slots: [{ a: '5' }, { a: '4' }] }, show: 'n=5,\\ a=4' },
      { l: 'b', q: 'The second term of a geometric progression is 12 and the fourth term is 3. All the terms are positive. Find the sum to infinity of the progression.', marks: 3, skill: '12c', part: { t: 'num', a: '48' }, show: '48' },
      { l: 'c', q: 'The third term of an arithmetic progression is 11 and the tenth term is 32. Find the sum of the first 20 terms.', marks: 3, skill: '12b', part: { t: 'num', a: '670' }, show: '670' } ] },
    { n: 8, stem: 'A sector of a circle has radius 6 cm and area $15\\text{ cm}^2$.', parts: [
      { l: 'a', q: 'Find the angle of the sector, in radians.', marks: 2, skill: '09a', part: { t: 'num', a: '5/6', exact: true }, show: '\\tfrac56' },
      { l: 'b', q: 'Find the arc length of the sector.', marks: 1, skill: '09a', part: { t: 'num', a: '5' }, show: '5\\text{ cm}' } ] },
    { n: 9, parts: [
      { l: '', q: 'The line $2x+y=7$ meets the curve $xy=6$ at the points $A$ and $B$. Find the coordinates of $A$ and $B$.', marks: 3, skill: '05a', part: { t: 'points', a: ['(3/2,4)', '(2,3)'] }, show: '(\\tfrac32,\\,4),\\ (2,\\,3)', type: 'points' } ] },
    { n: 10, parts: [
      { l: 'a', q: 'Solve $\\tan2x=\\sqrt3$ for $0\\leqslant x\\leqslant\\pi$ radians, giving your answers in terms of $\\pi$.', marks: 3, skill: '10c', part: { t: 'list', a: ['pi/6', '2pi/3'], exact: true }, show: 'x=\\tfrac{\\pi}{6},\\ \\tfrac{2\\pi}{3}', type: 'list' },
      { l: 'b', q: 'The angle $\\theta$ is acute and $\\sin\\theta=\\frac13$. Find the exact value of $\\sec\\theta$.', marks: 2, skill: '10b', part: { t: 'num', a: '3sqrt(2)/4', exact: true }, show: '\\tfrac{3\\sqrt2}{4}' },
      { l: 'c', q: 'Write down the period, in degrees, of $y=3\\tan2x$.', marks: 1, skill: '10a', part: { t: 'num', a: '90' }, show: '90^\\circ' } ] },
    { n: 11, parts: [
      { l: '', q: 'The vectors $\\mathbf{a}$ and $\\mathbf{b}$ are $\\mathbf{a}=3\\mathbf{i}-4\\mathbf{j}$ and $\\mathbf{b}=-\\mathbf{i}+2\\mathbf{j}$. Find the exact value of $|2\\mathbf{a}+\\mathbf{b}|$.', marks: 2, skill: '13a', part: { t: 'num', a: 'sqrt(61)', exact: true }, show: '\\sqrt{61}' } ] },
    { n: 12, stem: '$\\overrightarrow{OA}=\\mathbf{a}$ and $\\overrightarrow{OB}=\\mathbf{b}$. The point $P$ lies on $AB$ such that $AP:PB=1:2$, and $M$ is the midpoint of $OB$.', parts: [
      { l: 'a', q: 'Find $\\overrightarrow{OP}$ in terms of $\\mathbf{a}$ and $\\mathbf{b}$.', marks: 2, skill: '13b', part: { t: 'expr', a: '2a/3+b/3', vars: ['a', 'b'] }, show: '\\tfrac23\\mathbf{a}+\\tfrac13\\mathbf{b}', type: 'in terms of a and b' },
      { l: 'b', q: 'The lines $OP$ and $AM$ meet at $X$, where $\\overrightarrow{OX}=\\lambda\\overrightarrow{OP}$. Find the value of $\\lambda$.', marks: 4, skill: '13b', part: { t: 'num', a: '3/4' }, show: '\\lambda=\\tfrac34' } ] },
    { n: 13, stem: 'The curve $y=e^{2x}-4$ meets the $x$-axis at $A$ and the $y$-axis at $B$.', parts: [
      { l: 'a', q: 'Find the exact $x$-coordinate of $A$.', marks: 2, skill: '06c', part: { t: 'num', a: 'ln(2)', exact: true }, show: '\\ln2' },
      { l: 'b', q: 'Find the $y$-coordinate of $B$.', marks: 1, skill: '06c', part: { t: 'num', a: '-3' }, show: '-3' },
      { l: 'c', q: 'The curve has an asymptote $y=k$. Write down the value of $k$.', marks: 1, skill: '06c', part: { t: 'num', a: '-4' }, show: '-4' } ] },
    { n: 14, parts: [
      { l: 'a', q: 'Find the number of different arrangements of the 6 letters of the word ORANGE.', marks: 1, skill: '11a', part: { t: 'num', a: '720' }, show: '720' },
      { l: 'b', q: 'Find the number of these arrangements in which the three vowels are next to each other.', marks: 2, skill: '11a', part: { t: 'num', a: '144' }, show: '144' } ] }
  ]
},
{
  id: 'M2A', set: 'mock', paper: 2, version: 'A', calc: true, title: 'Mock Exam Practice: Paper 2', time: '2 hours', total: 80,
  questions: [
    { n: 1, parts: [
      { l: 'a', q: 'Solve $|x^2-5|=4$.', marks: 3, skill: '04a', part: { t: 'list', a: ['3', '-3', '1', '-1'] }, show: 'x=\\pm1,\\ \\pm3', type: 'list' },
      { l: 'b', q: 'Solve $(x-1)(x+2)(x-5)>0$.', marks: 2, skill: '04c', part: { t: 'ineqs', a: ['-2<x<1', 'x>5'] }, show: '-2<x<1,\\ x>5', type: 'ineq' },
      { l: 'c', q: 'Find the set of values of $k$ for which the equation $x^2+(k-2)x+4=0$ has no real roots.', marks: 3, skill: '02b', part: { t: 'ineq', a: '-2<k<6' }, show: '-2<k<6', type: 'ineq k' } ] },
    { n: 2, stem: 'The variables $x$ and $y$ are related by the equation $y=ax^n$, where $a$ and $n$ are constants. When $\\lg y$ is plotted against $\\lg x$, a straight line is obtained that passes through the points $(0.3,\\,1.2)$ and $(1.5,\\,3.6)$.', parts: [
      { l: 'a', q: 'Find the value of $n$.', marks: 2, skill: '07b', part: { t: 'num', a: '2' }, show: 'n=2' },
      { l: 'b', q: 'Find the value of $a$.', marks: 2, skill: '07b', part: { t: 'num', a: '3.98107' }, show: 'a=3.98', type: 'sf' } ] },
    { n: 3, parts: [
      { l: 'a', q: 'Solve $6\\cos^2x+\\sin x-5=0$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.', marks: 5, skill: '10c', part: { t: 'list', a: ['30', '150', '199.471', '340.529'] }, show: 'x=30^\\circ,\\ 150^\\circ,\\ 199.5^\\circ,\\ 340.5^\\circ', type: 'list' },
      { l: 'b', q: 'Solve $3\\tan(y+1)=5$ for $0\\leqslant y\\leqslant2\\pi$ radians.', marks: 4, skill: '10c', part: { t: 'list', a: ['0.0303768', '3.17197'], letter: 'y' }, show: 'y=0.0304,\\ 3.17', type: 'list' },
      { l: 'c', q: 'The angle $\\theta$ is obtuse and $\\operatorname{cosec}\\theta=4$. Find the exact value of $\\cot\\theta$.', marks: 2, skill: '10b', part: { t: 'num', a: '-sqrt(15)', exact: true }, show: '-\\sqrt{15}' },
      { l: 'd', q: 'The curve $y=a\\sin bx+c$, where $a$ and $b$ are positive, has a maximum value of 7, a minimum value of $-1$ and a period of $120^\\circ$. Find the values of $a$, $b$ and $c$.', marks: 3, skill: '10a',
        part: { t: 'fill', pieces: [{ tex: 'a=' }, { s: 0 }, { tex: ',\\quad b=' }, { s: 1 }, { tex: ',\\quad c=' }, { s: 2 }], slots: [{ a: '4' }, { a: '3' }, { a: '3' }] }, show: 'a=4,\\ b=3,\\ c=3' } ] },
    { n: 4, parts: [
      { l: 'a', q: 'In the expansion of $(2+kx)^6$, where $k$ is a non-zero constant, the coefficient of $x^2$ is 4 times the coefficient of $x$. Find the value of $k$.', marks: 3, skill: '12a', part: { t: 'num', a: '16/5' }, show: 'k=3.2' },
      { l: 'b', q: 'Hence find the coefficient of $x^3$ in this expansion.', marks: 2, skill: '12a', part: { t: 'num', a: '5242.88' }, show: '5242.88' },
      { l: 'c', q: 'The fifth term of an arithmetic progression is 23 and the sum of the first 10 terms is 255. Find the first term and the common difference.', marks: 4, skill: '12b',
        part: { t: 'fill', pieces: [{ tex: '\\text{first term}=' }, { s: 0 }, { tex: ',\\quad\\text{common difference}=' }, { s: 1 }], slots: [{ a: '3' }, { a: '5' }] }, show: '3,\\ 5' },
      { l: 'd(i)', q: 'A geometric progression has first term 50 and common ratio 0.8. Find the sum to infinity.', marks: 1, skill: '12c', part: { t: 'num', a: '250' }, show: '250' },
      { l: 'd(ii)', q: 'Find the 10th term of this progression.', marks: 2, skill: '12c', part: { t: 'num', a: '6.7108864' }, show: '6.71', type: 'sf' },
      { l: 'd(iii)', q: 'Find the least number of terms for which the sum is greater than 240.', marks: 3, skill: '12c', part: { t: 'num', a: '15' }, show: '15' } ] },
    { n: 5, stem: 'Six boys and four girls stand in a line.', parts: [
      { l: 'a', q: 'Find the number of different arrangements in which the four girls all stand together.', marks: 2, skill: '11a', part: { t: 'num', a: '120960' }, show: '120\\,960' },
      { l: 'b', q: 'Find the number of different arrangements in which no two girls stand next to each other.', marks: 3, skill: '11a', part: { t: 'num', a: '604800' }, show: '604\\,800' },
      { l: 'c', q: 'A team of 5 is chosen from the ten children. Find the number of teams that contain more girls than boys.', marks: 3, skill: '11b', part: { t: 'num', a: '66' }, show: '66' } ] },
    { n: 6, stem: 'The functions $f$ and $g$ are defined by $f(x)=4-3e^{-x}$ for $x\\geqslant0$, and $g(x)=x^2+1$ for $x\\in\\mathbb{R}$.', parts: [
      { l: 'a', q: 'Find the range of $f$.', marks: 2, skill: '01a', part: { t: 'ineq', a: '1<=f(x)<4' }, show: '1\\leqslant f(x)<4', type: 'range' },
      { l: 'b', q: 'Find $f^{-1}(x)$.', marks: 3, skill: '01c', part: { t: 'expr', a: 'ln(3/(4-x))', dom: [1.5, 3.5] }, show: 'f^{-1}(x)=\\ln\\left(\\dfrac{3}{4-x}\\right)' },
      { l: 'c', q: 'Solve $fg(x)=3.5$.', marks: 2, skill: '01b', part: { t: 'list', a: ['0.889809', '-0.889809'] }, show: 'x=\\pm0.890', type: 'list' } ] },
    { n: 7, stem: 'The points $A$ and $B$ lie on a circle with centre $O$ and radius 8 cm, and angle $AOB=1.2$ radians. The tangent to the circle at $A$ meets the line $OB$, extended, at $C$. The region $R$ is bounded by the lines $AC$ and $CB$ and the minor arc $AB$.', parts: [
      { l: 'a', q: 'Find the length of $AC$.', marks: 2, skill: '09b', part: { t: 'num', a: '20.5772' }, show: '20.6\\text{ cm}', type: 'sf' },
      { l: 'b', q: 'Find the perimeter of $R$.', marks: 3, skill: '09b', part: { t: 'num', a: '44.2548' }, show: '44.3\\text{ cm}', type: 'sf' },
      { l: 'c', q: 'Find the area of $R$.', marks: 2, skill: '09b', part: { t: 'num', a: '43.9089' }, show: '43.9\\text{ cm}^2', type: 'sf' } ] },
    { n: 8, parts: [
      { l: '', q: 'The line through the point $P(-2,\\,5)$ that is perpendicular to the line $3x-4y=12$ meets the $x$-axis at $Q$. Find the coordinates of $Q$.', marks: 3, skill: '07a', part: { t: 'point', a: '(7/4,0)' }, show: '(1.75,\\,0)', type: 'point' } ] },
    { n: 9, parts: [
      { l: '', q: 'The line $y=2x-2$ meets the circle $(x-3)^2+(y+1)^2=20$ at the points $P$ and $Q$. Find the length of $PQ$.', marks: 4, skill: '08b', part: { t: 'num', a: '7.74597' }, show: '7.75', type: 'sf' } ] },
    { n: 10, parts: [
      { l: 'a', q: 'Find the remainder when $2x^3-3x^2+4x-5$ is divided by $2x-1$.', marks: 2, skill: '03a', part: { t: 'num', a: '-7/2' }, show: '-3.5' },
      { l: 'b', q: 'Solve $5^{2x-1}=40$.', marks: 2, skill: '06b', part: { t: 'num', a: '1.64601' }, show: 'x=1.65', type: 'sf' },
      { l: 'c', q: 'The line $y=2x+1$ meets the curve $y=x^2-2$ at the points $A$ and $B$. Find the coordinates of $A$ and $B$.', marks: 2, skill: '05a', part: { t: 'points', a: ['(3,7)', '(-1,-1)'] }, show: '(3,\\,7),\\ (-1,\\,-1)', type: 'points' } ] },
    { n: 11, stem: 'At 09:00, ship $A$ is at the point with position vector $(3\\mathbf{i}+4\\mathbf{j})$ km and ship $B$ is at the point with position vector $(-2\\mathbf{i}+14\\mathbf{j})$ km. Ship $A$ moves with velocity $(5\\mathbf{i}-2\\mathbf{j})\\text{ km h}^{-1}$ and ship $B$ moves with velocity $(8\\mathbf{i}-6\\mathbf{j})\\text{ km h}^{-1}$.', parts: [
      { l: 'a', q: 'Find the speed of ship $B$.', marks: 1, skill: '13c', part: { t: 'num', a: '10' }, show: '10\\text{ km h}^{-1}' },
      { l: 'b', q: 'Find the distance between the two ships at 11:00.', marks: 3, skill: '13c', part: { t: 'num', a: '2.23607' }, show: '2.24\\text{ km}', type: 'sf' } ] }
  ]
},
{
  id: 'M1B', set: 'mock', paper: 1, version: 'B', calc: false, title: 'Mock Exam Practice: Paper 1', time: '2 hours', total: 80,
  questions: [
    { n: 1, parts: [
      { l: 'a', q: 'Solve $|3x-1|=2x+6$.', marks: 3, skill: '04a', part: { t: 'list', a: ['7', '-1'] }, show: 'x=7,\\ x=-1', type: 'list' },
      { l: 'b', q: 'Solve $x^4-10x^2+9=0$.', marks: 3, skill: '04b', part: { t: 'list', a: ['1', '-1', '3', '-3'] }, show: 'x=\\pm1,\\ \\pm3', type: 'list' } ] },
    { n: 2, parts: [
      { l: 'a', q: 'Write $3x^2+12x+5$ in the form $a(x+b)^2+c$, where $a$, $b$ and $c$ are constants.', marks: 3, skill: '02a',
        part: { t: 'expr', a: '3(x+2)^2-7', form: { re: '^-?\\d*\\(x[+-]\\d+\\)\\^\\(?2\\)?[+-]\\d+$', msg: 'not written in the form a(x + b)² + c' } }, show: '3(x+2)^2-7' },
      { l: 'b', q: 'Hence write down the minimum value of $3x^2+12x+5$.', marks: 1, skill: '02a', part: { t: 'num', a: '-7' }, show: '-7' } ] },
    { n: 3, stem: 'The polynomial $p(x)=2x^3+ax^2+bx+6$ has a factor $x-3$. When $p(x)$ is divided by $x+1$ the remainder is 12.', parts: [
      { l: 'a', q: 'Find the values of $a$ and $b$.', marks: 4, skill: '03a',
        part: { t: 'fill', pieces: [{ tex: 'a=' }, { s: 0 }, { tex: ',\\quad b=' }, { s: 1 }], slots: [{ a: '-3' }, { a: '-11' }] }, show: 'a=-3,\\ b=-11' },
      { l: 'b', q: 'Hence solve the equation $p(x)=0$.', marks: 3, skill: '03b', part: { t: 'list', a: ['3', '1/2', '-2'] }, show: 'x=3,\\ x=\\tfrac12,\\ x=-2', type: 'list' } ] },
    { n: 4, parts: [
      { l: 'a', q: 'Solve $\\lg(2x+4)-\\lg(x-1)=1$.', marks: 3, skill: '06b', part: { t: 'num', a: '7/4' }, show: 'x=\\tfrac74' },
      { l: 'b', q: 'Solve $3^{2x}-4\\left(3^x\\right)+3=0$.', marks: 3, skill: '06b', part: { t: 'list', a: ['0', '1'] }, show: 'x=0,\\ x=1', type: 'list' },
      { l: 'c', q: 'Given that $\\log_2p=m$, write $\\log_2\\left(8p^3\\right)$ in terms of $m$.', marks: 2, skill: '06a', part: { t: 'expr', a: '3+3m', vars: ['m'] }, show: '3+3m', type: 'in terms of m' },
      { l: 'd', q: 'Solve $\\log_3x=4\\log_x3$.', marks: 4, skill: '06b', part: { t: 'list', a: ['9', '1/9'] }, show: 'x=9,\\ x=\\tfrac19', type: 'list' } ] },
    { n: 5, stem: 'The points $A$ and $B$ have coordinates $(-2,\\,1)$ and $(4,\\,9)$.', parts: [
      { l: 'a', q: 'Find the equation of the perpendicular bisector of $AB$, giving your answer in the form $ax+by=c$, where $a$, $b$ and $c$ are integers.', marks: 3, skill: '07a', part: { t: 'eqn', a: '3x+4y=23' }, show: '3x+4y=23', type: 'line' },
      { l: 'b', q: 'Find the equation of the circle that has $AB$ as a diameter.', marks: 3, skill: '08a', part: { t: 'eqn', a: '(x-1)^2+(y-5)^2=25' }, show: '(x-1)^2+(y-5)^2=25', type: 'circle' },
      { l: 'c', q: 'Find the equation of the tangent to the circle at $B$, giving your answer in the form $ax+by=c$, where $a$, $b$ and $c$ are integers.', marks: 3, skill: '08b', part: { t: 'eqn', a: '3x+4y=48' }, show: '3x+4y=48', type: 'line' },
      { l: 'd', q: 'The circle meets the $y$-axis at the points $P$ and $Q$. Find the exact length of $PQ$.', marks: 1, skill: '08b', part: { t: 'num', a: '4sqrt(6)', exact: true }, show: '4\\sqrt6' } ] },
    { n: 6, stem: 'The functions $f$ and $g$ are defined by $f(x)=(x-2)^2+3$ for $x\\geqslant2$, and $g(x)=2x-1$ for $x\\in\\mathbb{R}$.', parts: [
      { l: 'a', q: 'Find the range of $f$.', marks: 1, skill: '01a', part: { t: 'ineq', a: 'f(x)>=3' }, show: 'f(x)\\geqslant3', type: 'range' },
      { l: 'b', q: 'Find $f^{-1}(x)$.', marks: 2, skill: '01c', part: { t: 'expr', a: '2+sqrt(x-3)', dom: [3.5, 8] }, show: 'f^{-1}(x)=2+\\sqrt{x-3}' },
      { l: 'c', q: 'Write down the domain of $f^{-1}$.', marks: 1, skill: '01a', part: { t: 'ineq', a: 'x>=3' }, show: 'x\\geqslant3', type: 'ineq' },
      { l: 'd', q: 'Find $fg(3)$.', marks: 1, skill: '01b', part: { t: 'num', a: '12' }, show: '12' },
      { l: 'e', q: 'Solve $gf(x)=13$.', marks: 3, skill: '01b', part: { t: 'list', a: ['4'], reject: { '0': 'did not reject x = 0 (the domain of f is x ⩾ 2)' } }, show: 'x=4' } ] },
    { n: 7, parts: [
      { l: 'a', q: 'Find the coefficient of $x^2$ in the expansion of $\\left(2-\\dfrac{x}{2}\\right)^8$.', marks: 3, skill: '12a', part: { t: 'num', a: '448' }, show: '448' },
      { l: 'b', q: 'A geometric progression has first term 27 and sum to infinity 81. Find the third term of the progression.', marks: 3, skill: '12c', part: { t: 'num', a: '12' }, show: '12' },
      { l: 'c', q: 'An arithmetic progression has first term 5. The sum of the first 12 terms is 258. Find the common difference.', marks: 2, skill: '12b', part: { t: 'num', a: '3' }, show: '3' },
      { l: 'd', q: 'Find the 20th term of this arithmetic progression.', marks: 2, skill: '12b', part: { t: 'num', a: '62' }, show: '62' } ] },
    { n: 8, stem: 'A sector of a circle has radius $r$ cm and angle 0.8 radians. The perimeter of the sector is 28 cm.', parts: [
      { l: 'a', q: 'Find the value of $r$.', marks: 2, skill: '09a', part: { t: 'num', a: '10' }, show: 'r=10' },
      { l: 'b', q: 'Find the area of the sector.', marks: 1, skill: '09a', part: { t: 'num', a: '40' }, show: '40\\text{ cm}^2' } ] },
    { n: 9, parts: [
      { l: '', q: 'Solve the simultaneous equations $x+2y=5$ and $x^2+y^2=10$.', marks: 3, skill: '05a', part: { t: 'points', a: ['(3,1)', '(-1,3)'] }, show: 'x=3,\\ y=1\\ \\text{and}\\ x=-1,\\ y=3', type: 'points' } ] },
    { n: 10, parts: [
      { l: 'a', q: 'Solve $2\\sin^2x=1+\\cos x$ for $0\\leqslant x\\leqslant2\\pi$ radians, giving your answers in terms of $\\pi$.', marks: 3, skill: '10c', part: { t: 'list', a: ['pi/3', 'pi', '5pi/3'], exact: true }, show: 'x=\\tfrac{\\pi}{3},\\ \\pi,\\ \\tfrac{5\\pi}{3}', type: 'list' },
      { l: 'b', q: 'The angle $\\theta$ is obtuse and $\\cos\\theta=-\\frac35$. Find the exact value of $\\cot\\theta$.', marks: 2, skill: '10b', part: { t: 'num', a: '-3/4' }, show: '-\\tfrac34' },
      { l: 'c', q: 'Write down the period, in radians, of $y=2\\sin\\dfrac{x}{2}$.', marks: 1, skill: '10a', part: { t: 'num', a: '4pi', exact: true }, show: '4\\pi' } ] },
    { n: 11, stem: '$\\overrightarrow{OA}=\\mathbf{a}$ and $\\overrightarrow{OB}=\\mathbf{b}$. The point $P$ lies on $AB$ such that $AP:PB=1:3$, and $Q$ is the midpoint of $OA$.', parts: [
      { l: 'a', q: 'The vector $\\mathbf{c}=5\\mathbf{i}-12\\mathbf{j}$. Find the positive constant $k$ for which $|k\\mathbf{c}|=39$.', marks: 2, skill: '13a', part: { t: 'num', a: '3' }, show: 'k=3' },
      { l: 'b', q: 'Find $\\overrightarrow{OP}$ in terms of $\\mathbf{a}$ and $\\mathbf{b}$.', marks: 2, skill: '13b', part: { t: 'expr', a: '3a/4+b/4', vars: ['a', 'b'] }, show: '\\tfrac34\\mathbf{a}+\\tfrac14\\mathbf{b}', type: 'in terms of a and b' },
      { l: 'c', q: 'The lines $OP$ and $BQ$ meet at $X$, where $\\overrightarrow{OX}=\\mu\\overrightarrow{OP}$. Find the value of $\\mu$.', marks: 4, skill: '13b', part: { t: 'num', a: '4/7' }, show: '\\mu=\\tfrac47' } ] },
    { n: 12, parts: [
      { l: 'a', q: 'Find the number of different arrangements of the 7 letters of the word PLANETS.', marks: 1, skill: '11a', part: { t: 'num', a: '5040' }, show: '5040' },
      { l: 'b', q: 'Find the number of these arrangements that begin and end with a vowel.', marks: 2, skill: '11a', part: { t: 'num', a: '240' }, show: '2\\times5!=240' } ] }
  ]
},
{
  id: 'M2B', set: 'mock', paper: 2, version: 'B', calc: true, title: 'Mock Exam Practice: Paper 2', time: '2 hours', total: 80,
  questions: [
    { n: 1, parts: [
      { l: 'a', q: 'Solve $|x^2-2x-4|=4$.', marks: 3, skill: '04a', part: { t: 'list', a: ['-2', '0', '2', '4'] }, show: 'x=-2,\\ 0,\\ 2,\\ 4', type: 'list' },
      { l: 'b', q: 'Solve $(x+3)(x-2)(x-4)<0$.', marks: 2, skill: '04c', part: { t: 'ineqs', a: ['x<-3', '2<x<4'] }, show: 'x<-3,\\ 2<x<4', type: 'ineq' },
      { l: 'c', q: 'Find the set of values of $k$ for which the line $y=kx-2$ meets the curve $y=x^2+2x+2$.', marks: 3, skill: '02b', part: { t: 'ineqs', a: ['k<=-2', 'k>=6'] }, show: 'k\\leqslant-2,\\ k\\geqslant6', type: 'ineq k' } ] },
    { n: 2, parts: [
      { l: 'a', q: 'The variables $x$ and $y$ are related by the equation $y=Ab^x$, where $A$ and $b$ are constants. When $\\ln y$ is plotted against $x$, a straight line is obtained that passes through the points $(1,\\,2.4)$ and $(4,\\,4.2)$. Find the value of $b$.', marks: 2, skill: '07b', part: { t: 'num', a: '1.82212' }, show: 'b=e^{0.6}=1.82', type: 'sf' },
      { l: 'b', q: 'Find the value of $A$.', marks: 2, skill: '07b', part: { t: 'num', a: '6.04965' }, show: 'A=e^{1.8}=6.05', type: 'sf' },
      { l: 'c', q: 'The line through the point $P(3,\\,-1)$ that is parallel to the line $2x+5y=7$ meets the $y$-axis at $Q$. Find the coordinates of $Q$.', marks: 2, skill: '07a', part: { t: 'point', a: '(0,0.2)' }, show: '(0,\\,0.2)', type: 'point' },
      { l: 'd', q: 'Find the area of triangle $OPQ$, where $O$ is the origin.', marks: 1, skill: '07a', part: { t: 'num', a: '0.3' }, show: '0.3' } ] },
    { n: 3, parts: [
      { l: 'a', q: 'Solve $3\\tan^2x+5\\sec x+1=0$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.', marks: 5, skill: '10c', part: { t: 'list', a: ['120', '240'] }, show: 'x=120^\\circ,\\ 240^\\circ', type: 'list' },
      { l: 'b', q: 'Solve $2\\cos(2y-0.5)=1.2$ for $0\\leqslant y\\leqslant\\pi$ radians.', marks: 4, skill: '10c', part: { t: 'list', a: ['0.713648', '2.92795'], letter: 'y' }, show: 'y=0.714,\\ 2.93', type: 'list' },
      { l: 'c', q: 'The angle $\\theta$ satisfies $270^\\circ<\\theta<360^\\circ$ and $\\cot\\theta=-0.75$. Find the exact value of $\\operatorname{cosec}\\theta$.', marks: 2, skill: '10b', part: { t: 'num', a: '-1.25' }, show: '-1.25' },
      { l: 'd', q: 'The curve $y=a\\tan bx+c$, where $a$ and $b$ are positive, has a period of $60^\\circ$. It passes through the points $(0,\\,3)$ and $(15^\\circ,\\,5)$. Find the values of $a$, $b$ and $c$.', marks: 3, skill: '10a',
        part: { t: 'fill', pieces: [{ tex: 'a=' }, { s: 0 }, { tex: ',\\quad b=' }, { s: 1 }, { tex: ',\\quad c=' }, { s: 2 }], slots: [{ a: '2' }, { a: '3' }, { a: '3' }] }, show: 'a=2,\\ b=3,\\ c=3' } ] },
    { n: 4, parts: [
      { l: 'a', q: 'In the expansion of $(3+kx)^5$, where $k$ is a non-zero constant, the coefficient of $x^2$ is six times the coefficient of $x^3$. Find the value of $k$.', marks: 3, skill: '12a', part: { t: 'num', a: '1/2' }, show: 'k=0.5' },
      { l: 'b', q: 'Hence find the coefficient of $x$ in the expansion of $(3+kx)^5(1-2x)$.', marks: 3, skill: '12a', part: { t: 'num', a: '-283.5' }, show: '-283.5' },
      { l: 'c', q: 'The third term of a geometric progression is 18 and the sixth term is 3.888. Find the first term and the common ratio.', marks: 3, skill: '12c',
        part: { t: 'fill', pieces: [{ tex: '\\text{first term}=' }, { s: 0 }, { tex: ',\\quad\\text{common ratio}=' }, { s: 1 }], slots: [{ a: '50' }, { a: '0.6' }] }, show: '50,\\ 0.6' },
      { l: 'd', q: 'Find the sum to infinity of this progression.', marks: 1, skill: '12c', part: { t: 'num', a: '125' }, show: '125' },
      { l: 'e', q: 'Ali saves \\$20 in the first week. Each week after that, he saves \\$1.50 more than the week before. Find the least number of weeks for his total savings to be more than \\$2000.', marks: 3, skill: '12b', part: { t: 'num', a: '41' }, show: '41' },
      { l: 'f', q: 'Find the amount Ali saves in that final week.', marks: 2, skill: '12b', part: { t: 'num', a: '80' }, show: '\\$80' } ] },
    { n: 5, stem: 'A committee of 6 people is chosen from 7 men and 5 women.', parts: [
      { l: 'a', q: 'Find the number of different committees that can be chosen.', marks: 1, skill: '11b', part: { t: 'num', a: '924' }, show: '924' },
      { l: 'b', q: 'Find the number of committees with exactly 2 women.', marks: 2, skill: '11b', part: { t: 'num', a: '350' }, show: '\\binom52\\binom74=350' },
      { l: 'c', q: 'Find the number of committees with at least one man and at least one woman.', marks: 2, skill: '11b', part: { t: 'num', a: '917' }, show: '924-7=917' },
      { l: 'd', q: 'Four-digit numbers are made from the digits 1, 2, 3, 5, 7, 8 and 9. No digit is used more than once. Find how many of these numbers are greater than 5000.', marks: 3, skill: '11a', part: { t: 'num', a: '480' }, show: '4\\times6\\times5\\times4=480' } ] },
    { n: 6, stem: 'The functions $f$ and $g$ are defined by $f(x)=2+\\dfrac{5}{x+1}$ for $x\\geqslant0$, and $g(x)=\\sqrt{x+4}$ for $x\\geqslant-4$.', parts: [
      { l: 'a', q: 'Find the range of $f$.', marks: 2, skill: '01a', part: { t: 'ineq', a: '2<f(x)<=7' }, show: '2<f(x)\\leqslant7', type: 'range' },
      { l: 'b', q: 'Find $f^{-1}(x)$.', marks: 3, skill: '01c', part: { t: 'expr', a: '5/(x-2)-1', dom: [2.5, 7] }, show: 'f^{-1}(x)=\\dfrac{5}{x-2}-1' },
      { l: 'c', q: 'Solve $gf(x)=3$.', marks: 2, skill: '01b', part: { t: 'num', a: '2/3' }, show: 'x=\\tfrac23' } ] },
    { n: 7, stem: 'The points $A$ and $B$ lie on a circle with centre $O$ and radius 7 cm, and angle $AOB=2.2$ radians.', parts: [
      { l: 'a', q: 'Find the length of the chord $AB$.', marks: 2, skill: '09b', part: { t: 'num', a: '12.4769' }, show: '12.5\\text{ cm}', type: 'sf' },
      { l: 'b', q: 'Find the perimeter of the minor segment cut off by the chord $AB$.', marks: 2, skill: '09b', part: { t: 'num', a: '27.8769' }, show: '27.9\\text{ cm}', type: 'sf' },
      { l: 'c', q: 'Find the area of the major segment.', marks: 3, skill: '09b', part: { t: 'num', a: '119.846' }, show: '120\\text{ cm}^2', type: 'sf' } ] },
    { n: 8, stem: 'The line $y=x+10$ meets the circle $(x+2)^2+(y-3)^2=25$ at the points $P$ and $Q$.', parts: [
      { l: 'a', q: 'Find the coordinates of $P$ and $Q$.', marks: 3, skill: '08b', part: { t: 'points', a: ['(-2,8)', '(-7,3)'] }, show: '(-2,\\,8),\\ (-7,\\,3)', type: 'points' },
      { l: 'b', q: 'Find the length of $PQ$.', marks: 1, skill: '08b', part: { t: 'num', a: '7.07107' }, show: '7.07', type: 'sf' } ] },
    { n: 9, stem: 'At time $t=0$ seconds, a particle is at the point with position vector $(2\\mathbf{i}+3\\mathbf{j})$ m. It moves with constant velocity $(4\\mathbf{i}-3\\mathbf{j})\\text{ m s}^{-1}$.', parts: [
      { l: 'a', q: 'Find the speed of the particle.', marks: 1, skill: '13c', part: { t: 'num', a: '5' }, show: '5\\text{ m s}^{-1}' },
      { l: 'b', q: 'Find the position vector of the particle when $t=3$.', marks: 1, skill: '13c', part: { t: 'vec', a: '14i-6j' }, show: '14\\mathbf{i}-6\\mathbf{j}', type: 'vec' },
      { l: 'c', q: 'Find the value of $t$ when the particle is due east of the origin.', marks: 2, skill: '13c', part: { t: 'num', a: '1' }, show: 't=1' } ] },
    { n: 10, parts: [
      { l: 'a', q: 'Find the remainder when $x^3-4x^2+2x+7$ is divided by $x-3$.', marks: 2, skill: '03a', part: { t: 'num', a: '4' }, show: '4' },
      { l: 'b', q: 'Solve $2^{x+1}=3^{x-1}$.', marks: 2, skill: '06b', part: { t: 'num', a: '4.41902' }, show: 'x=4.42', type: 'sf' },
      { l: 'c', q: 'The line $y=3x-1$ meets the curve $y=2x^2-x-7$ at the points $A$ and $B$. Find the coordinates of $A$ and $B$.', marks: 2, skill: '05a', part: { t: 'points', a: ['(3,8)', '(-1,-4)'] }, show: '(3,\\,8),\\ (-1,\\,-4)', type: 'points' } ] }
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
  'in terms of x': 'Type your answer in terms of x.',
  'in terms of x and y': 'Type your answer in terms of x and y.',
  'in terms of m': 'Type your answer in terms of m.',
  circle: 'Type the equation, e.g. (x − 1)^2 + (y + 2)^2 = 9.',
  'ineq k': 'Type an inequality in k, e.g. k > 3 or 1 < k < 4.'
};

if (typeof module !== 'undefined') module.exports = { EXAM_SCHEMA, EXAM_PAPERS, EXAM_TYPING };
