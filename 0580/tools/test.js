// Checks the 0580 booklets against the answer engine.
// Run from the repository folder:  node 0580/tools/test.js
// 1. Every part accepts its own answer.  2. Typed forms a student might use are accepted or rejected as expected.
const fs = require('fs');
const path = require('path');
const Engine = require('../../shared/engine.js');
const dir = path.join(__dirname, '..', 'booklets');

const books = {}, graphs = {};
for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.js'))) {
  const [W, G] = new Function(fs.readFileSync(path.join(dir, f), 'utf8') + '; return [WORKSHEET, GRAPHS];')();
  books[W.id] = W; graphs[W.id] = G;
}
// a model set of plotted points: the key points moved to the nearest grid point, plus points on the curve if needed
function modelPlot(G) {
  const sn = Engine.plotSnap(G), r = (v, st) => +(Math.round(v / st) * st).toFixed(4);
  const pts = (G.pts || []).map(k => [r(k[0], sn.x), r(k[1], sn.y)]);
  const fn = G.fns.find(f => !f.dash), [a, b] = fn.dom || G.x;
  for (let x = Math.ceil(a / sn.x) * sn.x; pts.length < 3 && x <= b; x += sn.x) {
    const y = fn.f(x), yy = r(y, sn.y);
    if (isFinite(y) && Math.abs(y - yy) < sn.y / 4 && !pts.some(p => p[0] === r(x, sn.x))) pts.push([r(x, sn.x), yy]);
  }
  return pts;
}

let fails = 0, n = 0;
const parts = {};
for (const [id, w] of Object.entries(books)) {
  for (const sec of w.sections) for (const q of sec.qs) for (const p of q.parts) {
    // parts that share a letter (one PDF letter asking for two things) are keyed 4.4b, 4.4b2, 4.4b3, ...
    let key = `${id}.${q.n}${p.l}`, k = 2; while (parts[key]) key = `${id}.${q.n}${p.l}${k++}`;
    parts[key] = p;
    n++;
    if (p.t === 'self') continue;
    if (p.t === 'graph') {
      const G = graphs[id][p.g];
      if (!G) { fails++; console.log(`FAIL ${id} Q${q.n}${p.l}: no graph "${p.g}"`); continue; }
      const r = Engine.checkPlot(modelPlot(G), G);
      if (r.status !== 'correct') { fails++; console.log(`FAIL own plot ${id} Q${q.n}${p.l}:`, JSON.stringify(modelPlot(G)), r.status, r.msg); }
      for (const k of G.pts || []) if (!G.fns.some(f => !f.dash && Math.abs(f.f(k[0]) - k[1]) < 0.02 * Math.max(1, Math.abs(k[1])))) { fails++; console.log(`FAIL ${id} Q${q.n}${p.l}: key point ${k} is not on a curve`); }
      continue;
    }
    if (q.graph && !graphs[id][q.graph]) { fails++; console.log(`FAIL ${id} Q${q.n}: no graph "${q.graph}"`); }
    let input;
    if (p.t === 'fill') input = p.slots.map(s => s.a);
    else if (p.t === 'choice') input = String(p.a);
    else if (Array.isArray(p.a)) input = p.a.join(', ');
    else input = p.a + (p.plusC ? ' + C' : '');
    const r = Engine.check(input, p);
    if (r.status !== 'correct') { fails++; console.log(`FAIL own answer ${id} Q${q.n}${p.l}:`, JSON.stringify(input), r.status, r.msg || ''); }
  }
}

// [part, what a student types (array for fill), expected status]
const typed = [
  // 1 Types of number and sets
  ['1.1d', 'sqrt2, pi', 'correct'], ['1.1d', 'π, √2', 'correct'], ['1.1a', '2, 17, 9', 'partial'],
  ['1.2a', '2^3*3^2', 'correct'], ['1.2a', '2³×3²', 'correct'], ['1.2a', '72', 'partial'], ['1.3c', ['12', '2^3*3^3*5^2*7'], 'correct'],
  ['1.4', ['08', '36'], 'correct'], ['1.5d', '4/7', 'correct'], ['1.7a', '{6, 12}', 'correct'], ['1.7a', '6, 12', 'correct'],
  ['1.12c', '2', 'correct'], ['1.13b', '32/50', 'correct'], ['1.13b', '0.64', 'correct'],
  // 2 Powers
  ['2.2b', '1/49', 'correct'], ['2.2b', '0.0204', 'partial'], ['2.2f', '4/9', 'correct'],
  ['2.3a', '2^1', 'correct'], ['2.3a', '2', 'partial'], ['2.3e', '2^(1/2)', 'correct'], ['2.3e', '2^0.5', 'correct'], ['2.3f', '2^(-5/2)', 'correct'], ['2.3f', '2^-2.5', 'correct'],
  ['2.4a', '6x^2', 'correct'], ['2.4a', '6x²', 'correct'], ['2.4e', '8x^15/27', 'correct'], ['2.4e', '(8/27)x^15', 'correct'], ['2.4f', '12/x', 'correct'], ['2.4f', '12x^-1', 'correct'],
  ['2.5c', '1/5', 'correct'], ['2.5c', '0.2', 'correct'], ['2.5e', '1.5', 'correct'], ['2.9b', '8x^6y^-3', 'correct'], ['2.9b', '8x^6/y^3', 'correct'],
  ['2.6c', ['6.7', '7'], 'correct'], ['2.6c', ['67', '6'], 'wrong'], ['2.11a', ['8', '20'], 'correct'], ['2.12a', '1/3', 'correct'],
  // 3 Fractions
  ['3.1a', '17/12', 'correct'], ['3.1a', '1 5/12', 'correct'], ['3.1a', '34/24', 'partial'], ['3.1b', '1 9/10', 'correct'], ['3.1d', '2 1/2', 'correct'], ['3.1d', '5/2', 'correct'],
  ['3.3b', '0.4545', 'correct'], ['3.3c', '0.5833', 'correct'], ['3.4c', '8/45', 'correct'], ['3.4c', '16/90', 'partial'], ['3.4e', '1 2/9', 'correct'],
  ['3.8b', '-12', 'correct'], ['3.10', '-10', 'correct'], ['3.11b', '107/330', 'correct'], ['3.12', '2 3/4', 'correct'], ['3.12', '11/4', 'correct'], ['3.13', '120', 'correct'],
  // 4 Estimation
  ['4.1b', '39.0', 'correct'], ['4.1b', '39', 'partial'], ['4.1c', '0.0050', 'correct'], ['4.1c', '0.005', 'partial'], ['4.1d', '278000', 'correct'],
  ['4.3a', '3.55', 'correct'], ['4.4b', ['3.65', '3.75'], 'correct'], ['4.5', '13.5 <= l < 14.5', 'correct'], ['4.5', '13.5<=l<=14.5', 'wrong'],
  ['4.8', ['7.44', '8.14'], 'correct'], ['4.9a', ['3', '15'], 'correct'], ['4.9b', '2.67', 'correct'], ['4.9c', '4.80', 'correct'], ['4.9c', '4.8', 'partial'],
  ['4.10b', '131', 'correct'], ['4.12', '13.2', 'correct'], ['4.13a', '7.11', 'correct'],
  // 5 Ratio
  ['5.1b', ['5', '2'], 'correct'], ['5.1b', ['15', '6'], 'wrong'], ['5.2a', '150, 90', 'correct'], ['5.2a', '$150, $90', 'invalid'], ['5.7a', '543.75', 'correct'],
  ['5.7b', ['444.5', '157.48'], 'correct'], ['5.8c', '15', 'correct'], ['5.9b', '3967', 'correct'], ['5.10a', ['5', '35'], 'correct'], ['5.10a', ['05', '35'], 'correct'],
  ['5.11b', ['11', '9', '16'], 'correct'], ['5.12c', ['12', '45'], 'correct'], ['5.14a', '631.80', 'correct'], ['5.14a', '631.8', 'partial'],
  // 6 Percentages
  ['6.2c', '15', 'correct'], ['6.4a', '75', 'correct'], ['6.4a', '72', 'wrong'], ['6.5b', ['5624.32', '624.32'], 'correct'], ['6.7', '7', 'correct'],
  ['6.8', '10794.52', 'correct'], ['6.9a', '33598', 'correct'], ['6.11b', '85.71', 'correct'], ['6.11c2', '2', 'correct'], ['6.13', '11.2', 'correct'],
  ['6.14b', '500*2^(t/3)', 'correct'], ['6.14b', '500(2^(t/3))', 'correct'], ['6.14b', '500*2^t', 'wrong'],
  // 7 Surds
  ['7.1a', '2sqrt5', 'correct'], ['7.1a', '2√5', 'correct'], ['7.1a', 'sqrt20', 'partial'], ['7.1a', '4.47', 'partial'], ['7.1e', '5√3', 'correct'],
  ['7.3a', '4√3 + 3', 'correct'], ['7.3a', '3+4sqrt3', 'correct'], ['7.3a', 'sqrt3(4+sqrt3)', 'partial'], ['7.3c', '11-4√7', 'correct'],
  ['7.5a', '2√5', 'correct'], ['7.5a', '10/√5', 'partial'], ['7.5c', '(√5+1)/2', 'correct'], ['7.5c', '2/(√5-1)', 'partial'], ['7.5e', '3+2√2', 'correct'],
  ['7.6b', '6+2√2', 'correct'], ['7.7a', '√14', 'correct'], ['7.7b', '0.5', 'correct'], ['7.8', '(5+√3)/11', 'correct'], ['7.8', '2/(5-√3)', 'partial'],
  // 8 Algebraic manipulation
  ['8.2', '3x^2+3xy+4', 'correct'], ['8.2', '3x²+3xy+4', 'correct'], ['8.3b', 'x^2+2x-15', 'correct'], ['8.3b', '(x+5)(x-3)', 'partial'], ['8.3c', '3x²-11xy-4y²', 'correct'],
  ['8.4a', '3x(3x+5y)', 'correct'], ['8.4b', '(a+b)(x+3y)', 'correct'], ['8.4d', '(x+5)^2', 'correct'], ['8.4d', '(x+5)(x+5)', 'correct'],
  ['8.4h', 'x(x-3)(x+3)', 'correct'], ['8.4h', 'x(x^2-9)', 'correct'], ['8.4i', '2x(x+3)(x-2)', 'correct'],
  ['8.5a', '(x+4)^2-13', 'correct'], ['8.5a', '(x+4)²-13', 'correct'], ['8.5a', 'x^2+8x+3', 'partial'], ['8.5b', '(x-5/2)^2-17/4', 'correct'], ['8.5b', '(x-2.5)^2-4.25', 'correct'], ['8.5c', '2(x-3)^2-11', 'correct'],
  ['8.6a', '(5x-12)/6', 'correct'], ['8.6a', 'x/3+(x-4)/2', 'partial'], ['8.6d', '(x^2-5)/((x-2)(x-3))', 'correct'], ['8.6d', '(x^2-5)/(x^2-5x+6)', 'correct'],
  ['8.7a', 'x/(x-3)', 'correct'], ['8.7c', '(2x-1)/(3x)', 'correct'], ['8.9', '1', 'correct'], ['8.11c', ['5', '3'], 'correct'],
  // 9 Linear equations
  ['9.1b', '-16/5', 'correct'], ['9.1b', '-3.2', 'correct'], ['9.1d', '4.4', 'correct'], ['9.2', '35', 'correct'], ['9.3', '4n^2+4n', 'correct'], ['9.3', '2n(2n+2)', 'partial'],
  ['9.4b', '0, 3.5', 'correct'], ['9.4b', '0, 7/2', 'correct'], ['9.4c', '3, -2', 'correct'], ['9.5b', ['3', '-1'], 'correct'], ['9.6', ['1', '0.55'], 'correct'],
  ['9.7a', '(y+3)/5', 'correct'], ['9.7a', 'y/5+3/5', 'correct'], ['9.7b', '(pr-q)/2', 'correct'], ['9.7c', 'sqrt((A-k)/3)', 'correct'], ['9.7c', '√((A-k)/3)', 'correct'],
  ['9.7d', 'gT^2/(4pi^2)', 'correct'], ['9.7d', 'gT²/(4π²)', 'correct'], ['9.7e', '(d-b)/(a-c)', 'correct'], ['9.7e', '(b-d)/(c-a)', 'correct'], ['9.7f', '(3y+2)/(y-1)', 'correct'],
  ['9.8', '3, -3', 'correct'], ['9.8', '±3', 'correct'], ['9.9', '(2+3a)/(3-b)', 'correct'], ['9.10a', ['13', '7'], 'correct'], ['9.11', '52', 'correct'],
  // 10 Quadratics
  ['10.1a', '2, 3', 'correct'], ['10.1a', 'x = 2, 3', 'correct'], ['10.1d', '4', 'partial'], ['10.1e', '±3/2', 'correct'], ['10.1e', '1.5, -1.5', 'correct'],
  ['10.2a', '(x+3)^2-13', 'correct'], ['10.2b', '-3±√13', 'correct'], ['10.2b', '-3+sqrt13, -3-sqrt13', 'correct'], ['10.2b', '0.606, -6.61', 'partial'], ['10.3', '2±√5', 'correct'],
  ['10.4a', '-0.44, -4.56', 'correct'], ['10.4b', '2.35, -0.85', 'correct'], ['10.5', '(3±√7)/2', 'correct'], ['10.6', ['9', '4'], 'correct'], ['10.7', '5', 'correct'], ['10.7', '-3', 'wrong'],
  ['10.8a', '(3,4), (-4,-3)', 'correct'], ['10.8c', '(3, 4), (4, 3)', 'correct'], ['10.8c', '(3, 4)', 'partial'],
  ['10.9a', '(3x-4)(2x+3)', 'correct'], ['10.9b', '4/3, -3/2', 'correct'], ['10.11b', '4.39, 0.11', 'correct'], ['10.12b', '(2, 1)', 'correct'], ['10.13a', '1, 3', 'correct'], ['10.13b', ['20', '2'], 'correct'],
  // 11 Inequalities
  ['11.1a', '-2 < x <= 3', 'correct'], ['11.1a', '-2<x⩽3', 'correct'], ['11.1a', '-2 <= x <= 3', 'wrong'], ['11.1b', 'x <= 1', 'correct'], ['11.1b', 'x < 1', 'wrong'],
  ['11.2a', '-3, -2, -1, 0, 1', 'correct'], ['11.2a', '-2, -1, 0, 1', 'partial'], ['11.3b', 'x <= -3', 'correct'], ['11.3b', 'x >= -3', 'wrong'], ['11.3c', '-1/3 <= x < 3', 'correct'],
  ['11.4', '3', 'correct'], ['11.6b', '(1, 2), (1, 3), (2, 2)', 'correct'], ['11.7a', 'x>=-3', 'correct'], ['11.9a', '-3 <= x < 3', 'correct'], ['11.10', '0.5 < x < 6', 'correct'],
  // 12 Sequences
  ['12.1a', ['23', '27'], 'correct'], ['12.2a', '3n+2', 'correct'], ['12.2b', '24-4n', 'correct'], ['12.2b', '-4n+24', 'correct'], ['12.2c', '5n-8', 'correct'],
  ['12.3b', '1', 'correct'], ['12.4a', '5n+1', 'correct'], ['12.5b', '2n^2+1', 'correct'], ['12.5b', '2n²+1', 'correct'], ['12.5e', '3×2^(n-1)', 'correct'], ['12.5e', '1.5×2^n', 'correct'],
  ['12.6a', 'n(n+1)', 'correct'], ['12.6a', 'n^2+n', 'correct'], ['12.7b', 'n^2+2n+4', 'correct'], ['12.8d', '(1/2)^n', 'correct'], ['12.8d', '1/2^n', 'correct'], ['12.8d', '2^-n', 'correct'], ['12.10', '5n-2', 'correct'],
  // 13 Proportion
  ['13.1a', '4x', 'correct'], ['13.1a', 'y = 4x', 'correct'], ['13.2a', '2x^2', 'correct'], ['13.3a', '4sqrt(x)', 'correct'], ['13.3a', '4√x', 'correct'], ['13.3c', '2.25', 'correct'],
  ['13.6a', '20/x^2', 'correct'], ['13.6a', '20x^-2', 'correct'], ['13.8a', '720/d^2', 'correct'], ['13.8a', 'F = 720/d²', 'correct'], ['13.9a', '108', 'correct'],
  // 16 Differentiation
  ['16.1a', '4x^3', 'correct'], ['16.1a', '4x³', 'correct'], ['16.1b', '6x-5', 'correct'], ['16.1f', '8x+4', 'correct'], ['16.2b', '1', 'correct'],
  ['16.3a', '(5, -4)', 'correct'], ['16.3b', '±2', 'correct'], ['16.4', 'y = 5x - 1', 'correct'], ['16.4', 'y=5x+1', 'wrong'],
  ['16.5a', '(4, -13)', 'correct'], ['16.5b', '(0, 0), (2, -4)', 'correct'], ['16.5d', '(1,-6),(-2,21)', 'correct'], ['16.6b', '1250', 'correct'],
  ['16.7a', '3x^2-12x+9', 'correct'], ['16.7b', '(1, 4), (3, 0)', 'correct'], ['16.8', ['-6', '7'], 'correct'], ['16.9a', 'y=4x-8', 'correct'], ['16.9b', '(-2/3, -32/27)', 'correct'],
  ['16.10a', '30-10t', 'correct'], ['16.10b', '45', 'correct'],
  // 17 Functions
  ['17.1d', '6', 'correct'], ['17.2a', '0 <= f(x) <= 9', 'correct'], ['17.2a', '0<=y<=9', 'correct'], ['17.2b', '{-1, 1, 3, 5}', 'correct'],
  ['17.3a', '(x-7)/2', 'correct'], ['17.3a', 'x/2-7/2', 'correct'], ['17.3d', '3/x-2', 'correct'], ['17.3d', '(3-2x)/x', 'correct'], ['17.3e', '(x+1)^3', 'correct'], ['17.3e', '(x+1)³', 'correct'],
  ['17.4c', '2x^2-5', 'correct'], ['17.4d', '(2x+1)^2-3', 'correct'], ['17.4d', '4x^2+4x-2', 'correct'], ['17.5', '1/(x+1)', 'correct'], ['17.5', '2/(2x+2)', 'correct'], ['17.52', '(3x+1)/(x-1)', 'correct'],
  ['17.6a', '0, -4', 'correct'], ['17.7c', '(x+3)/4', 'correct'], ['17.8', '(3x+1)/(x-2)', 'correct'], ['17.9a', '1/(3x-1)', 'correct'], ['17.9b2', '0.85, -1.18', 'correct'],
  ['17.10a', '(x+3)^2-4', 'correct'], ['17.10b', 'f(x) >= -4', 'correct'], ['17.10c', '-3+√(x+4)', 'correct'], ['17.10c', 'sqrt(x+4)-3', 'correct'],
  // 18 Coordinate geometry
  ['18.1b', '-3/2', 'correct'], ['18.1b', '-1.5', 'correct'], ['18.2c', ['sqrt34', '2.5', '0.5'], 'correct'], ['18.2c', ['5.83', '2.5', '0.5'], 'correct'],
  ['18.3b', ['-5/4', '2'], 'correct'], ['18.4a', 'y=3x-1', 'correct'], ['18.4c', 'x+2y=4', 'correct'], ['18.4c', 'y = -0.5x + 2', 'correct'], ['18.4c', 'y=-x/2+2', 'correct'], ['18.4d', 'y=-2', 'correct'],
  ['18.5', 'y = -3/2x + 2', 'correct'], ['18.5', 'y=-1.5x+2', 'correct'], ['18.5', '3x+2y=4', 'correct'], ['18.5', 'y=-2/3x+2', 'wrong'], ['18.7', 'y=4x-3', 'correct'],
  ['18.8a', '-2/3', 'correct'], ['18.8b', 'y=0.5x-1', 'correct'], ['18.8c', '3x+2y=3', 'correct'], ['18.8c', 'y=-1.5x+1.5', 'correct'],
  ['18.9c', 'y=-3x+19', 'correct'], ['18.9d', '2√10', 'correct'], ['18.9d', '√40', 'partial'], ['18.10d', '3y=4x-7', 'correct'], ['18.10d', 'y=4/3x-7/3', 'correct'], ['18.11', '(3, 3)', 'correct'],
  // 19 Bearings
  ['19.2a', ['2', '2'], 'correct'], ['19.2e', ['0', '2'], 'correct'], ['19.42', '58', 'correct'], ['19.42', '57', 'correct'], ['19.7a', '245', 'correct'], ['19.7a', '245°', 'correct'],
  ['19.8', ['135', '7.07'], 'correct'], ['19.8', ['135', '5√2'], 'correct'], ['19.9c', '106.9', 'correct'], ['19.10b', '0.75', 'correct'],
  // 20 Similarity, 21 Angles
  ['20.1', ['12', '13.5'], 'correct'], ['20.2a', '12.5', 'correct'], ['20.4a', ['4', '9'], 'correct'], ['20.4b', '270', 'correct'], ['20.7c', '0.48', 'correct'], ['20.9c', '0.781', 'correct'], ['20.9c', '0.78125', 'correct'],
  ['21.2a', '70, 70', 'correct'], ['21.2a', '70', 'partial'], ['21.3', '65', 'correct'], ['21.33', '115', 'correct'], ['21.9', '68, 68, 44', 'correct'], ['21.9', '44, 68, 68', 'correct'],
  // 22 Circle theorems, 23 Area, 24 Volume
  ['22.1', '90', 'correct'], ['22.13', '55', 'correct'], ['22.2', '28', 'correct'], ['22.5', ['105', '70'], 'correct'], ['22.7', ['65', '130'], 'correct'], ['22.9c', '36', 'correct'], ['22.11b', '45.2', 'correct'],
  ['23.1c', '24000', 'correct'], ['23.3a', '44', 'correct'], ['23.3a', '43.98', 'correct'], ['23.3c', '36pi', 'correct'], ['23.3c', '36π', 'correct'], ['23.3c', '113', 'partial'],
  ['23.4a', ['2pi', '9pi'], 'correct'], ['23.4a', ['2π', '9π'], 'correct'], ['23.4b', '55.4', 'correct'], ['23.4c', '53.7', 'correct'],
  ['23.5a', '60+4.5pi', 'correct'], ['23.5a', '60+9π/2', 'correct'], ['23.5a', '74.1', 'partial'], ['23.5b', '26+3π', 'correct'], ['23.9a', '64-16π', 'correct'], ['23.9b', '16+4π', 'correct'],
  ['24.3a', ['160pi', '503'], 'correct'], ['24.4b', '96π', 'correct'], ['24.4b', '302', 'correct'], ['24.5a', ['36π', '113'], 'correct'], ['24.7', ['90pi', '75pi'], 'correct'], ['24.7', ['283', '236'], 'correct'],
  ['24.8', '396', 'correct'], ['24.8', '126π', 'correct'], ['24.9a', '603', 'correct'], ['24.12', '9.95', 'correct'],
  // 25, 26 Trigonometry
  ['25.1c', '8.60', 'correct'], ['25.1c', '8.6', 'correct'], ['25.3a', '6.88', 'correct'], ['25.4c', '50.0', 'correct'], ['25.4c', '50', 'correct'],
  ['25.5b', 'sqrt3/2', 'correct'], ['25.5b', '√3/2', 'correct'], ['25.5b', '0.866', 'partial'], ['25.5e', '2√3/3', 'correct'], ['25.5e', '2/√3', 'correct'],
  ['25.6', '5, 5√3', 'correct'], ['25.7b', '246', 'correct'], ['25.8', ['9.19', '7.71'], 'correct'], ['25.11', '27.4', 'correct'], ['25.12', ['12', '6√3'], 'correct'], ['25.13c', '113.1', 'correct'],
  ['26.1b', ['90', '1', '180', '-1'], 'correct'], ['26.1c', '90, 270', 'correct'], ['26.2a', '36.9, 143.1', 'correct'], ['26.2a', '36.9', 'partial'], ['26.2d', '199.5, 340.5', 'correct'],
  ['26.3b', '120, 240', 'correct'], ['26.4b', '-0.643', 'correct'], ['26.5a', '11.1', 'correct'], ['26.6', '53.5, 126.5', 'correct'], ['26.7b', '95.7', 'correct'],
  ['26.9a', '22.2', 'correct'], ['26.9b', '39.4', 'correct'], ['26.10a', '13.2', 'correct'], ['26.11a', '240, 300', 'correct'], ['26.12a', '102.6', 'correct'], ['26.12b', '23.4', 'correct'],
  // 27 3D, 28 Transformations
  ['27.1b', '11.2', 'correct'], ['27.1b', '√125', 'correct'], ['27.1c', '26.6', 'correct'], ['27.3c', '59.5', 'correct'], ['27.4a', '6√3', 'correct'], ['27.4a', '10.4', 'partial'], ['27.6c', '39.8', 'correct'],
  ['28.1a2', ['-5', '2'], 'correct'], ['28.1b2', 'y=0', 'correct'], ['28.1c3', '(0, 0)', 'correct'], ['28.1d2', ['2', '0', '0'], 'correct'],
  ['28.2c', '(-1, 4)', 'correct'], ['28.3b', '(0, -1), (-2, -1), (-2, -2)', 'correct'], ['28.5a2', ['-1/2', '0', '0'], 'correct'], ['28.5a2', ['-0.5', '0', '0'], 'correct'], ['28.5a2', ['0.5', '0', '0'], 'partial'],
  ['28.5b3', '(1, 0)', 'correct'], ['28.6b', '(2, -5)', 'correct'],
  // 29 Vectors, 30 Probability
  ['29.1a', '(1, 3)', 'correct'], ['29.1a', 'i+3j', 'correct'], ['29.1b', '(8, -6)', 'correct'], ['29.1c', '√10', 'correct'], ['29.2', '(-3, 2)', 'correct'], ['29.2', '(3, -2)', 'wrong'],
  ['29.3b', '±3', 'correct'], ['29.4a', '(6, -8)', 'correct'], ['29.4c', '(5, -1)', 'correct'],
  ['29.5a', 'a+c', 'correct'], ['29.5b', 'c-a', 'correct'], ['29.5b', 'a-c', 'wrong'], ['29.5c', 'a+1/2c', 'correct'], ['29.5c', 'a+c/2', 'correct'], ['29.5d', '1/2c-a', 'correct'],
  ['29.7b', '3/4a+1/4b', 'correct'], ['29.7b', '(3a+b)/4', 'correct'], ['29.7c', '1/4b-3/4a', 'correct'], ['29.8b', ['1', '-2'], 'correct'],
  ['30.1a', '1/2', 'correct'], ['30.1a', '0.5', 'correct'], ['30.1a', '5/10', 'correct'], ['30.2b', '0.2', 'correct'], ['30.3b', '115', 'correct'], ['30.4c', '1/4', 'correct'], ['30.4c', '9/36', 'correct'],
  ['30.5a', ['11', '7', '8', '4'], 'correct'], ['30.5c', '26/30', 'correct'], ['30.6b', ['2/15', '13/15', '7/15'], 'correct'], ['30.7b', '6/13', 'correct'],
  ['30.9c', '12/19', 'correct'], ['30.10b', '15/28', 'correct'], ['30.10c', '1/56', 'correct'], ['30.11b', '0.5', 'correct'], ['30.12c', '0.375', 'correct'], ['30.12c', '3/8', 'correct'],
  // 31, 32 Statistics
  ['31.1d', '6.73', 'correct'], ['31.1d', '74/11', 'correct'], ['31.2', ['1', '1', '1.3'], 'correct'], ['31.3b', '21.5', 'correct'], ['31.5', ['120', '90', '150'], 'correct'],
  ['31.6c', '21', 'correct'], ['31.8b', '55', 'correct'], ['31.8b', '62', 'wrong'], ['31.9c', '25.6', 'correct'], ['31.10b', '18', 'correct'],
  ['32.1', ['8', '23', '45', '56', '60'], 'correct'], ['32.2a', '45', 'correct'], ['32.2a', '50', 'wrong'], ['32.2b', ['30', '59'], 'correct'], ['32.3', ['1.2', '4', '5', '1.8', '0.5'], 'correct'],
  ['32.4a', ['10', '24', '20', '18', '9'], 'correct'], ['32.4c', '38', 'correct'], ['32.5c', '36.3', 'correct'], ['32.5d', '27', 'correct'], ['32.6b', '3.6', 'correct'],
];
for (const [key, input, want] of typed) {
  const p = parts[key];
  if (!p) { fails++; console.log('NO PART', key); continue; }
  let r; try { r = Engine.check(input, p); } catch (e) { r = { status: 'error', msg: e.message }; }
  if (r.status !== want) { fails++; console.log(`FAIL ${key}: typed ${JSON.stringify(input)} gave ${r.status}, expected ${want}`, r.msg || ''); }
}
console.log(`${Object.keys(books).length} booklets, ${n} parts, ${typed.length} typed checks, ${fails} failures`);
process.exit(fails ? 1 : 0);
