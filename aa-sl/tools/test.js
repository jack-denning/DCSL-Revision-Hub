// Checks the AA SL booklets against the answer engine.
// Run from the repository folder:  node aa-sl/tools/test.js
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
  ['1.1a', ['1.6', '-2'], 'correct'], ['1.1a', ['16', '-3'], 'wrong'], ['1.1c', ['6.4', '4'], 'correct'], ['1.2', '499', 'correct'],
  ['1.3a', '5^-3', 'correct'], ['1.3a', '1/125', 'correct'], ['1.3b', '16x^4', 'correct'], ['1.3b', '16x⁴', 'correct'], ['1.3b', '2x^4', 'wrong'],
  ['1.3c', '8x²', 'correct'], ['1.3e', '1/9', 'correct'], ['1.3e', '9', 'wrong'], ['1.3f', 'x', 'correct'],
  ['1.4a', 'x = 4', 'correct'], ['1.4c', '-0.75', 'correct'], ['1.4c', '-3/4', 'correct'],
  ['1.5b', '-2', 'correct'], ['1.5e', '1/3', 'correct'], ['1.5f', '1.5', 'correct'],
  ['1.6a', 'log(36)', 'correct'], ['1.6a', '1.56', 'partial'], ['1.6a', 'log(9)+log(4)', 'partial'], ['1.6b', 'ln5', 'correct'], ['1.6b', 'ln(5)', 'correct'],
  ['1.6c', 'log_2(2x^3/y)', 'correct'], ['1.6c', 'log_2(2x³/y)', 'correct'], ['1.6c', '1+log_2(x^3/y)', 'partial'],
  ['1.7a', '2p+q', 'correct'], ['1.7a', 'q+2p', 'correct'], ['1.7b', 'p-q', 'correct'], ['1.7c', '2q+1', 'correct'], ['1.7c', '2q', 'wrong'],
  ['1.8c', '6', 'correct'], ['1.9a', '2.10', 'correct'], ['1.9a', '2.1', 'correct'], ['1.9b', '2.01', 'correct'],
  ['1.10a', '3.36', 'correct'], ['1.10b', '1.27', 'correct'], ['1.10c', '2.71', 'correct'],
  ['1.11a', 'ln(7)/2', 'correct'], ['1.11a', '(1/2)ln7', 'correct'], ['1.11a', '½ln7', 'correct'], ['1.11a', '0.973', 'partial'],
  ['1.11b', 'ln4', 'correct'], ['1.11b', '2ln2', 'correct'], ['1.11c', '29', 'correct'], ['1.11d', '4', 'correct'], ['1.11d', '4, -2', 'partial'],
  ['1.12', '2', 'correct'], ['1.12', '2, -2', 'partial'], ['1.13', 'ln2, ln3', 'correct'], ['1.13', 'ln(3), ln(2)', 'correct'], ['1.13', '0.693, 1.10', 'partial'],
  ['1.14a', '2+a', 'correct'], ['1.14b', 'a', 'correct'],
  ['1.15a', '2000', 'correct'], ['1.15b', '2838', 'correct'], ['1.15c', '19.8', 'correct'], ['1.15d', '22.4', 'correct'],
  ['2.1a', '83', 'correct'], ['2.1c', '50', 'correct'], ['2.1c', 'n = 50', 'correct'], ['2.3', '670', 'correct'], ['2.4', '25', 'correct'], ['2.4', '24', 'wrong'],
  ['2.6a', '-2', 'correct'], ['2.7a', '453', 'correct'], ['2.7b', '35', 'correct'],
  ['2.8b', '27/5', 'correct'], ['2.8b', '5.4', 'correct'], ['2.8c', '-1/2 < x < 1/2', 'correct'], ['2.8c', '-0.5<x<0.5', 'correct'], ['2.8d', '1/(1-2x)', 'correct'],
  ['2.9', '2/3', 'correct'], ['2.10a', '6584.05', 'correct'], ['2.10b', '6612.95', 'correct'], ['2.11a', '12423.75', 'correct'], ['2.11b', '7', 'correct'], ['2.11b', '6', 'wrong'],
  ['2.12', '17.4', 'correct'], ['2.13b', '6', 'correct'], ['2.13c', '59', 'correct'], ['2.14a', '2/3', 'correct'], ['2.14b', '11', 'correct'],
  ['2.15a', '365', 'correct'], ['2.15c', '342.07', 'correct'], ['2.15d', '3183.43', 'correct'], ['2.15e', '18', 'correct'],
  ['3.1a', 'x^4+8x^3+24x^2+32x+16', 'correct'], ['3.1a', '(x+2)^4', 'partial'], ['3.1b', '8 − 36x + 54x² − 27x³', 'correct'],
  ['3.2a', '1, 5, 10, 10, 5, 1', 'correct'], ['3.2a', '1, 5, 10, 5, 1', 'partial'], ['3.2b', '64+192x+240x^2', 'correct'], ['3.2c', '65.944', 'correct'],
  ['3.3a', '280', 'correct'], ['3.3b', '270', 'correct'], ['3.3b', '-270', 'wrong'], ['3.3c', '160', 'correct'], ['3.3d', '60', 'correct'],
  ['3.4', '2, -2', 'correct'], ['3.4', '±2', 'correct'], ['3.4', '2', 'partial'], ['3.7a', '1+5x+10x^2+10x^3+5x^4+x^5', 'correct'], ['3.7b', '10', 'correct'],
  ['3.8', '±3', 'correct'], ['3.10b', '35/8', 'correct'], ['3.10b', '4.375', 'correct'], ['3.10c', '-28', 'correct'], ['3.10d', '63/16', 'correct'],
  ['B1.1a', '0', 'correct'], ['B1.1c', '0', 'wrong'], ['B1.2a', '1/3', 'correct'], ['B1.2a', '0.333', 'partial'], ['B1.2d', '7/30', 'correct'],
  ['B1.3a', '3.14', 'correct'], ['B1.3c', '45700', 'correct'], ['B1.3d', '300000000', 'correct'], ['B1.3d', '3×10^8', 'correct'],
  ['B1.3e', '0.0000200', 'correct'], ['B1.3e', '0.00002', 'partial'], ['B1.3f', '7.00', 'correct'], ['B1.3f', '7', 'partial'],
  ['B1.4a', '14.5', 'correct'], ['B1.4b', '11.4', 'correct'], ['B1.5a', '4.17', 'correct'], ['B1.5a', '4', 'wrong'], ['B1.5b', '0.0402', 'correct'],
  ['B1.6a', ['11.5', '12.5', '7.5', '8.5'], 'correct'], ['B1.6b', '86.25, 106.25', 'correct'],
  ['B1.7b', ['3.02', '-4'], 'correct'], ['B1.8d', ['5.6', '-3'], 'correct'], ['B1.9a', '81.2', 'correct'], ['B1.9b', ['6.04', '24'], 'correct'],
  ['B1.10c', '-3', 'correct'], ['B1.11a', '±6', 'correct'], ['B1.11b', '3, -5', 'correct'], ['B1.11d', '2', 'correct'], ['B1.11d', '0', 'wrong'],
  ['B1.12a', '-3<x<3', 'correct'], ['B1.12b', '3 <= x <= 7', 'correct'], ['B1.12b', '3<x<7', 'wrong'],
  ['B1.13a', '2^2×3×5', 'correct'], ['B1.13a', '2²×3×5', 'correct'], ['B1.13a', '2×2×3×5', 'correct'], ['B1.13a', '60', 'partial'], ['B1.13a', '4×15', 'partial'],
  ['B1.13c', '7×11×13', 'correct'], ['B1.14a', ['6', '1260'], 'correct'], ['B1.14c', ['12', '340200'], 'correct'], ['B1.14c', ['12', '2^3×3^5×5^2×7'], 'correct'],
  ['B1.15', '72', 'correct'], ['B1.16a', ['1.26', '4'], 'correct'], ['B1.17b', ['8', '19'], 'correct'], ['B1.17c', '3.74', 'correct'],
  ['B1.18a', '2^2*3^2*7', 'correct'], ['B1.18c', ['36', '2520'], 'correct'], ['B1.19a', '456', 'correct'], ['B1.19b', ['4.56', '-4'], 'correct'],
  ['B1.19c', '471', 'correct'], ['B1.19d', '1.32', 'correct'], ['B1.19e', '9.07', 'correct'],
  ['B2.1c', '-9', 'correct'], ['B2.1c', '9', 'wrong'], ['B2.2b', '12x^7', 'correct'], ['B2.2b', '3x^2*4x^5', 'partial'], ['B2.2f', '3p^4q^2', 'correct'], ['B2.2f', '3p⁴q²', 'correct'],
  ['B2.3b', '1/8', 'correct'], ['B2.3h', '-1/8', 'correct'],
  ['B2.4a', 'x^-3', 'correct'], ['B2.4a', '1/x^3', 'partial'], ['B2.4c', '(1/4)x^-1', 'correct'], ['B2.4c', '0.25x^-1', 'correct'], ['B2.4c', 'x^-1/4', 'correct'], ['B2.4c', '4x^-1', 'wrong'],
  ['B2.4g', '(1/8)x^-3', 'correct'], ['B2.4g', '2x^-3', 'wrong'],
  ['B2.5h', '8', 'correct'], ['B2.6a', 'x^(1/3)', 'correct'], ['B2.6c', '4x^(-3/2)', 'correct'], ['B2.6c', '4x^-1.5', 'correct'], ['B2.6c', '4/(x sqrt x)', 'partial'],
  ['B2.6e', '(3/2)x^(-1/2)', 'correct'], ['B2.6e', '1.5x^-0.5', 'correct'], ['B2.6f', '2x', 'correct'],
  ['B2.7a', 'x+2x^-1', 'correct'], ['B2.7a', 'x+2/x', 'partial'], ['B2.7b', 'x^(3/2)+3x^(-1/2)', 'correct'], ['B2.7c', 'x + 2 + x^-1', 'correct'],
  ['B2.7d', 'x^(3/2)-x^(-1/2)', 'correct'], ['B2.7e', '2x^-1-5x^(-3/2)', 'correct'], ['B2.7f', '(1/2)x^-1-2x^2', 'correct'], ['B2.7f', '0.5x^-1 - 2x^2', 'correct'],
  ['B2.8c', '3/2', 'correct'], ['B2.8f', '-1/2', 'correct'], ['B2.8g', '-3/4', 'correct'],
  ['B2.9a', '2√3', 'correct'], ['B2.9a', '2sqrt3', 'correct'], ['B2.9a', '2sqrt(3)', 'correct'], ['B2.9a', '√12', 'partial'], ['B2.9a', '3.46', 'partial'],
  ['B2.9d', '13√3', 'correct'], ['B2.9e', '3√10', 'correct'], ['B2.9h', '√5/2', 'correct'], ['B2.9h', 'sqrt(5)/2', 'correct'],
  ['B2.10a', '2√3+3', 'correct'], ['B2.10a', '3+2√3', 'correct'], ['B2.10a', '√3(2+√3)', 'partial'], ['B2.10b', '3+2√2', 'correct'], ['B2.10d', '14-6√5', 'correct'], ['B2.10e', '√2-4', 'correct'],
  ['B2.11a', '√2/2', 'correct'], ['B2.11a', '1/√2', 'partial'], ['B2.11c', '√6/4', 'correct'], ['B2.11c', '3/(2√6)', 'partial'], ['B2.11d', '(2+√2)/2', 'correct'], ['B2.11d', '1+√2/2', 'correct'],
  ['B2.11e', '√5+2', 'correct'], ['B2.11g', '(11+6√2)/7', 'correct'], ['B2.11h', '(7-√35)/2', 'correct'],
  ['B2.12a', ['7/2'], 'correct'], ['B2.12a', ['3.5'], 'correct'], ['B2.12b', '7/4', 'correct'], ['B2.13a', '2x+3x^(-1/2)', 'correct'], ['B2.13b', '19', 'correct'],
  ['B2.14a', '√14', 'correct'], ['B2.14a', '3.74', 'partial'], ['B2.14b', '1/2', 'correct'], ['B2.15b', '1, 2', 'correct'], ['B2.15b', '2, 4', 'partial'], ['B2.15c', '0, 1', 'correct'],
  ['B3.1a', '6x-15', 'correct'], ['B3.1b', '-2x^2+8x', 'correct'], ['B3.1e', 'x²−6x+9', 'correct'], ['B3.1e', 'x^2+9', 'wrong'], ['B3.1h', '25-4x^2', 'correct'], ['B3.1i', '2x^2+3x+5', 'correct'],
  ['B3.2a', '2x^3-5x^2+5x+4', 'correct'], ['B3.2c', 'x^3-2x^2-5x+6', 'correct'], ['B3.2d', 'x^2+2+1/x^2', 'correct'], ['B3.2d', 'x^2+2+x^-2', 'correct'],
  ['B3.3a', '3(2x+3)', 'correct'], ['B3.3b', '2x(2x-5)', 'correct'], ['B3.3b', 'x(4x-10)', 'partial'], ['B3.3c', '(x+4)(x+3)', 'correct'], ['B3.3c', 'x^2+7x+12', 'partial'],
  ['B3.3h', '(2x−1)(3x+2)', 'correct'], ['B3.3i', '3(x-2)(x+2)', 'correct'], ['B3.3i', '3(x^2-4)', 'partial'], ['B3.3i', '(3x-6)(x+2)', 'partial'],
  ['B3.3j', '2x(x+2)(x-2)', 'correct'], ['B3.3j', '2x(x^2-4)', 'partial'], ['B3.3k', '(2x-3)^2', 'correct'], ['B3.3k', '(2x−3)²', 'correct'],
  ['B3.3l', '(x^2+4)(x-2)(x+2)', 'correct'], ['B3.3l', '(x²+4)(x+2)(x−2)', 'correct'], ['B3.3l', '(x^2+4)(x^2-4)', 'partial'],
  ['B3.4a', 'xe^x(x+2)', 'correct'], ['B3.4a', 'x(x+2)e^x', 'correct'], ['B3.4b', '3(x+1)(x-1)', 'correct'], ['B3.4b', '3(x^2-1)', 'partial'],
  ['B3.4c', 'x(x-3)^2(5x-6)', 'correct'], ['B3.4c', 'x(x−3)²(5x−6)', 'correct'], ['B3.4d', '5x^2(x-2)(x+2)', 'correct'], ['B3.4d', '5x^2(x^2-4)', 'partial'],
  ['B3.5a', '2(x+2)/3', 'correct'], ['B3.5a', '(2x+4)/3', 'correct'], ['B3.5a', '(4x+8)/6', 'partial'], ['B3.5b', 'x/(x-3)', 'correct'], ['B3.5b', '(x^2+3x)/(x^2-9)', 'partial'],
  ['B3.5c', '(x-3)/(x+2)', 'correct'], ['B3.5d', '2(x+2)/(x+1)', 'correct'], ['B3.5d', '(2x+4)/(x+1)', 'correct'], ['B3.5e', '2x(x-2)', 'correct'], ['B3.5e', '2x^2-4x', 'correct'], ['B3.5f', '1/2', 'correct'],
  ['B3.6a', '(5x-2)/6', 'correct'], ['B3.6b', '(2x+1)/(x(x+1))', 'correct'], ['B3.6b', '(2x+1)/(x²+x)', 'correct'], ['B3.6b', '1/x+1/(x+1)', 'partial'],
  ['B3.6c', '(x+7)/((x-2)(x+1))', 'correct'], ['B3.6d', 'x/(x+1)', 'correct'], ['B3.6e', '1/(x-1)', 'correct'], ['B3.6e', '(x+1)/(x^2-1)', 'partial'], ['B3.6f', '(x+6)/(x+3)', 'correct'],
  ['B3.7', '2, -3', 'correct'], ['B3.8a', '2x(x-3)(x+3)', 'correct'], ['B3.8b', '0, 3, -3', 'correct'], ['B3.8b', '3, -3', 'partial'],
  ['B3.9a', 'x^3-3x+2', 'correct'], ['B3.9b', '2', 'correct'], ['B3.10b', '±3', 'correct'],
  ['B3.11a', ['(x-3)(x+2)', '(x-3)(x+3)'], 'correct'], ['B3.11a', ['(x+2)(x-3)', '(x+3)(x-3)'], 'correct'], ['B3.11a', ['x^2-x-6', '(x-3)(x+3)'], 'partial'], ['B3.11d', '1', 'correct'],
  // Topics 4-7
  ['4.1', ['0.75', '3', '-4'], 'correct'], ['4.1', ['3/4', '3', '4'], 'partial'],
  ['4.2a', 'y = 2x − 5', 'correct'], ['4.2a', 'y+1=2(x-2)', 'partial'], ['4.2a', 'y=2x+5', 'wrong'], ['4.2b', 'y=-3x+7', 'correct'], ['4.2b', '3x+y=7', 'correct'],
  ['4.2c', '5x-2y-20=0', 'correct'], ['4.2c', '-5x+2y+20=0', 'correct'], ['4.2c', 'y=5x/2-10', 'partial'], ['4.3', '(2, 3)', 'correct'], ['4.3', '(3, 2)', 'wrong'],
  ['4.4a2', '±3', 'correct'], ['4.4b', 'x ≥ 2', 'correct'], ['4.4b2', 'f(x) ≥ 0', 'correct'], ['4.4b', 'x>2', 'wrong'], ['4.4c', 'x ≠ −3', 'correct'], ['4.4c2', 'g(x) ≠ 0', 'correct'], ['4.4d', 'h(x) >= -4', 'correct'],
  ['4.5a', '(2x+1)/3', 'correct'], ['4.5a', '2/(3x-1)', 'wrong'], ['4.5b', '∛(4−x)', 'correct'], ['4.5b', '(4-x)^(1/3)', 'correct'], ['4.5c', '2/(x-3)+1', 'correct'], ['4.5c', '(x-1)/(x-3)', 'correct'],
  ['4.6a', '2', 'correct'], ['4.6b', '0.5', 'correct'], ['4.7a', '8', 'correct'], ['4.7b', '9x²−6x+3', 'correct'], ['4.7b', '(3x-1)^2+2', 'partial'], ['4.7b', '3x^2+5', 'wrong'], ['4.7c', '±√7', 'correct'], ['4.7c', '2.65, -2.65', 'partial'],
  ['4.8b', '(x-2)/(5-2x)', 'correct'], ['4.8b', '-(x-2)/(2x-5)', 'correct'],
  ['4.9a', '2', 'correct'], ['4.9b', 'y = -0.5x + 12.5', 'correct'], ['4.9b', 'x+2y=25', 'correct'], ['4.9b', 'y=-x/2+11', 'wrong'], ['4.9c', '(25, 0)', 'correct'],
  ['4.10a', 'x+1', 'correct'], ['4.10b', '(x-3)/2', 'correct'], ['4.10c', '7', 'correct'], ['4.11a', 'f(x) ≥ 1', 'correct'], ['4.11b', '3+√(x−1)', 'correct'], ['4.11b', '3-sqrt(x-1)', 'wrong'],
  ['4.11c', '5', 'correct'], ['4.11c', '5, 2', 'partial'], ['4.11d', '4x²−28x+50', 'correct'], ['4.11d2', 'x >= 3.5', 'correct'], ['4.11d2', 'x>=7/2', 'correct'],
  ['4B.1', '3x - 4y + 1 = 0', 'correct'], ['4B.2a', '3, -2', 'correct'], ['4B.2b', '2/5', 'correct'], ['4B.2b', '0.4', 'correct'],
  ['4B.3a', 'C = 1200d + 5000', 'correct'], ['4B.3a', '1200d+5000', 'correct'], ['4B.3c', '5', 'correct'], ['4B.3c2', 0, 'correct'], ['4B.3c2', 1, 'wrong'],
  ['4B.5a', '2', 'correct'], ['4B.5b', '2+√(x−3)', 'correct'], ['4B.5b2', 'x>=3', 'correct'], ['4B.6b', '-2 ≤ f(x) ≤ 8', 'correct'], ['4B.6d3', '5', 'correct'], ['4B.6d', '-2 <= x <= 3', 'correct'], ['4B.6d2', '3 ≤ f⁻¹(x) ≤ 6', 'correct'],
  ['4B.7b2', '0 ≤ d ≤ 50', 'correct'], ['4B.7b', '0 ≤ t ≤ 36', 'correct'], ['4B.8a2', '(0.279, 3.13), (2.39, 0.792)', 'correct'], ['4B.8b', '-11<=f(x)<=7', 'correct'], ['4B.8c', '-0.481, 1.31, 3.17', 'correct'], ['4B.8d', '0.792 < k < 3.13', 'correct'],
  ['4B.9a', ['1', '2'], 'correct'], ['4B.9a', ['2', '1'], 'wrong'], ['4B.9b', '(0, -1), (-1/2, 0)', 'correct'], ['4B.9c2', 'g(x) ≠ 2', 'correct'], ['4B.9d', '(-2.25, 1.08), (0.480, -3.77), (2.77, 3.69)', 'correct'],
  ['4B.10a3', '-2.21, 2.52', 'correct'], ['4B.10a2', '(0.141, 5.75)', 'correct'], ['4B.10b', '-1.69, 1.38', 'correct'],
  ['4B.11b', '(x+4)/(x-1)', 'correct'], ['4B.12a', '(3, -2), (-3, 4)', 'correct'], ['4B.12a', '(3, -2)', 'partial'], ['4B.12b', '(x+2)/3', 'correct'],
  ['4B.13a', '√(x²+2x−1)', 'correct'], ['4B.13b', 'x <= -1-√2 or x >= -1+√2', 'correct'], ['4B.13b', 'x < -1-√2 or x > -1+√2', 'partial'],
  ['4B.13c', 'x-1+2√(x-1)', 'correct'], ['4B.13c2', 'x >= 1', 'correct'], ['4B.14b', ['2', '3'], 'correct'], ['4B.14c', '(2x+3)/(x-3)', 'correct'], ['4B.14d', 'f(x) ≠ 3', 'correct'],
  ['4B.15b', '2.48', 'correct'], ['4B.15d', '-2.15', 'correct'], ['4B.16a', '0.5', 'correct'], ['4B.16b', ['4.55', '9'], 'correct'], ['4B.16c', '18.5', 'correct'], ['4B.16e', '6.63', 'correct'],
  ['4B.16f', '(16.6, 1.66)', 'correct'], ['4B.16d2', '0 ≤ h(x) ≤ 4.55', 'correct'], ['4B.16d', '0 ≤ x ≤ 18.5', 'correct'],
  ['5.1a', '-1, 2, 3', 'correct'], ['5.1a2', '(0, 6)', 'correct'], ['5.1b2', '(2.54, -0.879)', 'correct'], ['5.1b', '(0.131, 6.06)', 'correct'], ['5.2', '(-2.86, 0.137), (2.44, 5.44)', 'correct'],
  ['5.33', 'y = 0', 'correct'], ['5.33', 'x = 0', 'wrong'], ['5.32', '(1, 0.368)', 'correct'], ['5.32', '(1, 1/e)', 'correct'],
  ['5.4a', '0', 'correct'], ['5.4a', '1', 'wrong'], ['5.4f', '1', 'correct'], ['5.5a', '(5, 13)', 'correct'], ['5.5b', '(2, 4)', 'correct'], ['5.5b', '(8, 4)', 'partial'], ['5.5c', '(12, -5)', 'correct'],
  ['5.7', '-x^2+8x-14', 'correct'], ['5.7', '-(x-4)^2+2', 'partial'], ['5.7', '-x^2+8x-16', 'wrong'],
  ['5.8a', '-2', 'correct'], ['5.9b', '(-1, 0), (1.50, 1.25)', 'correct'], ['5.9c', '-1 < x < 1.50', 'correct'], ['5.9c', '-1 < x < 1.5', 'correct'],
  ['5.10a', '(1, -4)', 'correct'], ['5.10c', '(-1, 7)', 'correct'], ['5.10d', '-x²-2x+6', 'correct'], ['5.10e', '-1±√7', 'correct'], ['5.10e', '1.65, -3.65', 'partial'],
  ['6.1a', '6', 'correct'], ['6.1b', 'x = 2', 'correct'], ['6.1c', '2(x-1)(x-3)', 'correct'], ['6.1c', '(2x-2)(x-3)', 'partial'], ['6.1d', '2(x−2)²−2', 'correct'], ['6.1d', '2x^2-8x+6', 'partial'],
  ['6.2a', '(x+3)²−8', 'correct'], ['6.2b', '3(x-2)^2-7', 'correct'], ['6.2b', '3(x-2)^2+1', 'wrong'], ['6.2c', '-(x-2)^2+5', 'correct'], ['6.2c', '5-(x-2)^2', 'partial'],
  ['6.3a', 'y = 2(x+1)(x-4)', 'correct'], ['6.3a', '2x^2-6x-8', 'correct'], ['6.3b', '2(x-3)^2+5', 'correct'],
  ['6.4a', '4, -3', 'correct'], ['6.4b', '1/2, -3', 'correct'], ['6.4c', '3±√5', 'correct'], ['6.4c', '5.24, 0.764', 'partial'], ['6.5', '2.59, -0.257', 'correct'],
  ['6.6a', '-3<x<5', 'correct'], ['6.6a', '-3<=x<=5', 'wrong'], ['6.6b', 'x <= -1/2 or x >= 2', 'correct'], ['6.6b', '-1/2 <= x <= 2', 'wrong'], ['6.6c', '-3<x<2', 'correct'],
  ['6.7a', '2', 'correct'], ['6.7b', '1', 'correct'], ['6.8a', '±2', 'correct'], ['6.8b', '-6 < k < 6', 'correct'], ['6.8c', 'k < -3 or k > 5', 'correct'], ['6.9', '4, -4', 'correct'],
  ['6.10a', '-2', 'correct'], ['6.10b', '-2 ± √6/2', 'correct'], ['6.10b', '-2±sqrt(1.5)', 'correct'], ['6.11', 'k<0 or k>4', 'correct'], ['6.12a', '11.5', 'correct'], ['6.12b', '2.96', 'correct'],
  ['6.13a', '(x-2)^2-1', 'correct'], ['6.13b', '2, -10', 'correct'], ['6.13c', '(3, 0)', 'correct'], ['6.13d', '-10<m<2', 'correct'],
  ['7.2a', ['3', '2'], 'correct'], ['7.2a2', '(-1/2, 0), (0, -1/3)', 'correct'], ['7.2a2', '(-0.5, 0), (0, -0.333)', 'correct'], ['7.2c', ['1/2', '0'], 'correct'], ['7.2c', ['0.5', '0'], 'correct'], ['7.2c2', '(0, -4)', 'correct'],
  ['7.32', 'x ≠ 2', 'wrong'], ['7.32', 'x ≠ 1', 'correct'], ['7.33', 'f⁻¹(x) ≠ 2', 'correct'], ['7.3', '(2x+1)/(x-1)', 'correct'], ['7.4a', 'y = -3', 'correct'], ['7.4a2', '(0, -2), (ln3, 0)', 'correct'], ['7.4a2', '(0, -2), (1.10, 0)', 'partial'], ['7.4c', 'x = 1', 'correct'], ['7.4d2', '(0, 0)', 'correct'],
  ['7.5a', 'e^(xln2)', 'correct'], ['7.5a', '2^x', 'partial'], ['7.5b', '½ln(x+1)', 'correct'], ['7.5b', 'ln(x+1)/2', 'correct'], ['7.5b2', 'x > -1', 'correct'],
  ['7.6a', '0, ln4', 'correct'], ['7.6a', 'ln1, ln4', 'correct'], ['7.6b', '3', 'correct'], ['7.6b', '3, -2', 'partial'], ['7.6c', '4', 'correct'],
  ['7.7a', '-1.68, 0.834', 'correct'], ['7.7b', '-1.92, 0.740', 'correct'], ['7.8a', '90', 'correct'], ['7.8b', '62.5', 'correct'], ['7.8c', '12.5', 'correct'], ['7.8d', ['20'], 'correct'],
  ['7.9a', ['4', '2'], 'correct'], ['7.9b', '(-3/4, 0)', 'correct'], ['7.9b', '(-0.75, 0)', 'correct'], ['7.9c', '(2x+3)/(x-4)', 'correct'], ['7.10', '0, 1', 'correct'],
  ['7.11a', 'e^x - 3', 'correct'], ['7.11b', ['-3', '-2'], 'correct'], ['7.11c', '-2.86, 1.24', 'correct'], ['7.11d', 'x+1', 'correct'], ['7.11d', 'e^(ln(x+3))-2', 'partial'], ['7.11d2', 'x>-3', 'correct'],
  // B4-B6
  ['B4.1b', '-4', 'correct'], ['B4.1b', '4', 'wrong'], ['B4.1h', '√13', 'correct'], ['B4.1h', '3.61', 'partial'], ['B4.2b', '-1.25', 'correct'], ['B4.3c', '-5/4', 'correct'], ['B4.3d', '-0.446', 'correct'],
  ['B4.4a', 'a = (v − u)/t', 'correct'], ['B4.4a', '(v-u)/t', 'correct'], ['B4.4a', 'v-u/t', 'wrong'], ['B4.4b', '(y-c)/m', 'correct'], ['B4.4c', '√(A/π)', 'correct'], ['B4.4c', 'sqrt(a/pi)', 'correct'],
  ['B4.4d', 'P/2 - l', 'correct'], ['B4.4d', '(P-2l)/2', 'correct'], ['B4.4e', '√(2E/m)', 'correct'], ['B4.4f', '3V/(πr²)', 'correct'], ['B4.4g', '(5y+2)/3', 'correct'],
  ['B4.4h', 'gT²/(4π²)', 'correct'], ['B4.4h', 'g(T/(2π))^2', 'correct'], ['B4.4i', 'y²−4', 'correct'],
  ['B4.5a', '(d-b)/(a-c)', 'correct'], ['B4.5a', '(b-d)/(c-a)', 'correct'], ['B4.5b', 'y/(3-y)', 'correct'], ['B4.5c', '(3y+1)/(y-2)', 'correct'], ['B4.5d', 'q(p+r)/(p-r)', 'correct'],
  ['B4.5e', '(1-y)/(1+y)', 'correct'], ['B4.5f', 'ab/(a-b)', 'correct'], ['B4.5f', 'ab/(b-a)', 'wrong'],
  ['B4.6a', '(u_n − u_1)/d + 1', 'correct'], ['B4.6a', '(uₙ-u₁)/d+1', 'invalid'], ['B4.6a', '(u_n-u₁+d)/d', 'correct'], ['B4.6b', '1 - u_1/S', 'correct'], ['B4.6c', 'S_n/n - (n-1)d/2', 'correct'],
  ['B4.6c', '(2S_n/n-(n-1)d)/2', 'correct'], ['B4.6d', 'l/r', 'correct'], ['B4.6d2', '2.5', 'correct'], ['B4.7a', '2821.20', 'correct'], ['B4.7a', '2821.2', 'correct'], ['B4.7b', 'A/(1+r/100)^n', 'correct'],
  ['B4.8a', '5', 'correct'], ['B4.8b', '(2y+1)/(3-y)', 'correct'], ['B4.9a', '1.74', 'correct'], ['B4.9b', '9.8T²/(4π²)', 'correct'], ['B4.9c', '0.993', 'correct'],
  ['B4.10b', '100((A/P)^(1/n)-1)', 'correct'], ['B4.10c', '3.33', 'correct'], ['B4.10d', '21', 'correct'], ['B4.10d', '20', 'wrong'],
  ['B5.1c', '-1/2', 'correct'], ['B5.1c', '-0.5', 'correct'], ['B5.1e', '13/5', 'correct'], ['B5.1e', '2.6', 'correct'], ['B5.2a', ['3', '2'], 'correct'], ['B5.2b', ['5', '-4'], 'correct'], ['B5.3', ['12', '5'], 'correct'],
  ['B5.4a', '(3, 4), (-2, -1)', 'correct'], ['B5.4a', '(4, 3), (-1, -2)', 'wrong'], ['B5.4c', '(-3, 4), (4, -3)', 'correct'],
  ['B5.5a', ']-∞, 5[', 'correct'], ['B5.5a', ']-inf, 5[', 'correct'], ['B5.5a', '(-∞, 5)', 'correct'], ['B5.5a', 'x < 5', 'partial'], ['B5.5a', ']-∞, 5]', 'wrong'],
  ['B5.5b', ']−∞, −2]', 'correct'], ['B5.5b', 'x ∈ ]−∞, −2]', 'correct'], ['B5.5c', ']-3, ∞[', 'correct'], ['B5.5d', '[-3, 4[', 'correct'], ['B5.5d', '[-3, 4)', 'correct'], ['B5.5d', '[-3, 4]', 'wrong'],
  ['B5.6a', '-1 <= x < 4', 'correct'], ['B5.6a2', '-1, 0, 1, 2, 3', 'correct'], ['B5.6a2', '-1, 0, 1, 2, 3, 4', 'partial'], ['B5.6b', '8', 'correct'], ['B5.6b', '7', 'wrong'],
  ['B5.7a', '{6, 12}', 'correct'], ['B5.7a', '6, 12', 'correct'], ['B5.7b', '{2, 3, 4, 6, 8, 9, 10, 12}', 'correct'], ['B5.7c', '1, 2, 4, 5, 7, 8, 10, 11', 'correct'], ['B5.7e', '{1,5,7,11}', 'correct'],
  ['B5.8a', '10', 'correct'], ['B5.8b', '12', 'correct'], ['B5.8b2', 0, 'correct'], ['B5.9', ']-∞, -4[', 'correct'], ['B5.9', 'x<-4', 'partial'],
  ['B5.10a', '(1, 1), (3, 5)', 'correct'], ['B5.10b', '2√5', 'correct'], ['B5.10b', '√20', 'correct'], ['B5.10b', '4.47', 'partial'],
  ['B5.11a', '{2, 3, 5, 7, 11, 13}', 'correct'], ['B5.11a', '1, 2, 3, 5, 7, 11, 13', 'wrong'], ['B5.11a2', '3, 6, 9, 12, 15', 'correct'], ['B5.11b', '{3}', 'correct'], ['B5.11c', ['10', '5'], 'correct'],
  ['B5.12a', ['3.5', '4.5'], 'correct'], ['B5.12b', '8', 'correct'], ['B5.12c', '0, 1, 2, 3, 4, 5', 'correct'],
  ['B6.1b', '0, 7', 'correct'], ['B6.1b', '7', 'partial'], ['B6.1c', '±4', 'correct'], ['B6.1e', '±3/2', 'correct'], ['B6.1g', '4, -2/3', 'correct'], ['B6.1i', '±1, ±2', 'correct'],
  ['B6.2a', '-3±√5', 'correct'], ['B6.2b', '(3±√41)/4', 'correct'], ['B6.2c', '(-1±√13)/6', 'correct'], ['B6.2c', '0.434, -0.768', 'partial'], ['B6.3', '2.37, -1.02', 'correct'],
  ['B6.4a', '(x+3)²+2', 'correct'], ['B6.4a2', '(-3, 2)', 'correct'], ['B6.4b', '(x-5/2)^2-21/4', 'correct'], ['B6.4b', '(x-2.5)^2-5.25', 'correct'], ['B6.4b2', '(2.5, -5.25)', 'correct'],
  ['B6.4c', '2(x-3)^2-11', 'correct'], ['B6.4d', '-(x-2)^2+5', 'correct'], ['B6.5', '-4±√13', 'correct'],
  ['B6.6a', '0', 'correct'], ['B6.6c', '2', 'correct'], ['B6.7a', '±6', 'correct'], ['B6.7b', 'p < 2', 'correct'], ['B6.7b', 'p <= 2', 'wrong'],
  ['B6.8a', '-2<x<3', 'correct'], ['B6.8b', 'x <= 0 or x >= 4', 'correct'], ['B6.8b', 'x >= 4', 'partial'], ['B6.8c', 'x < -3/2 or x > 1', 'correct'], ['B6.8d', '-3 ≤ x ≤ 3', 'correct'],
  ['B6.8e', '-2-√3 < x < -2+√3', 'correct'], ['B6.8f', 'x<1 or x>3', 'correct'], ['B6.8f', '1<x<3', 'wrong'],
  ['B6.9a', '2(x-2)^2-3', 'correct'], ['B6.9b', '(2, -3)', 'correct'], ['B6.9c', 'f(x) ≥ −3', 'correct'], ['B6.10', 'k < -2 or k > 6', 'correct'],
  ['B6.11a', '8.85', 'correct'], ['B6.11b', '2.57', 'correct'], ['B6.12b', '5, 15', 'correct'], ['B6.12c', ['100', '10'], 'correct'], ['B6.12d', '4 ≤ x ≤ 16', 'correct'],
  // Topics 8-11
  ['8.1', '6', 'correct'], ['8.12', ['3', '0', '2'], 'correct'], ['8.12', ['3', '0', '-2'], 'partial'], ['8.2', '0, 4', 'correct'], ['8.2', '4', 'partial'],
  ['8.3a', '314', 'correct'], ['8.3a', '100π', 'correct'], ['8.3a2', '283', 'correct'], ['8.3a2', '204', 'wrong'], ['8.3b', '268', 'correct'], ['8.3b2', '201', 'correct'],
  ['8.3c', '452', 'correct'], ['8.3c2', '339', 'correct'], ['8.3c2', '226', 'wrong'], ['8.3d', '213', 'correct'], ['8.3d2', '236', 'correct'],
  ['8.4', '320', 'correct'], ['8.4', '102π', 'correct'], ['8.42', '264', 'correct'], ['8.5a', '11.2', 'correct'], ['8.5b', '26.6', 'correct'], ['8.5b', '26.6°', 'correct'], ['8.5b', '0.464', 'wrong'],
  ['8.6a', '67.4', 'correct'], ['8.6b', '50.2', 'correct'], ['8.7', '57.2', 'correct'], ['8.8', '9.43', 'correct'], ['8.82', '032', 'correct'], ['8.82', '32', 'correct'], ['8.82', '58', 'wrong'],
  ['8.9a', '5.64', 'correct'], ['8.9b', '188', 'correct'], ['8.10a', '5', 'correct'], ['8.10a2', '√61', 'correct'], ['8.10a2', '7.81', 'correct'], ['8.10b', '50.2', 'correct'],
  ['8.11a', '637', 'correct'], ['8.11b', '352', 'correct'], ['8.11c', '6', 'correct'], ['8.11c', '5', 'wrong'], ['8.11d', '10.4', 'correct'], ['8.11d2', '73.3', 'correct'],
  ['9.1', '12.0', 'correct'], ['9.1', '12', 'correct'], ['9.12', '11.3', 'correct'], ['9.2', '50.0', 'correct'], ['9.2', '50', 'correct'], ['9.3', '49.9, 130.1', 'correct'], ['9.3', '49.9', 'partial'],
  ['9.4a', '8.48', 'correct'], ['9.4b', '96.4', 'correct'], ['9.5', '27√3/2', 'correct'], ['9.5', '23.4', 'partial'], ['9.6', '41.8, 138.2', 'correct'],
  ['9.7a', '5π/6', 'correct'], ['9.7a', '5pi/6', 'correct'], ['9.7a', '2.62', 'partial'], ['9.7a2', '5π/4', 'correct'], ['9.7b', '72', 'correct'], ['9.7b2', '210', 'correct'],
  ['9.8a', '2π', 'correct'], ['9.8a2', '6π', 'correct'], ['9.8b', '12', 'correct'], ['9.8b2', '60', 'correct'], ['9.9a', '4/3', 'correct'], ['9.9a2', '24', 'correct'], ['9.9b', '6', 'correct'],
  ['9.10', '8.57', 'correct'], ['9.11a', '√39', 'correct'], ['9.11a', '6.24', 'partial'], ['9.11b', '35√3/4', 'correct'], ['9.12a', '14', 'correct'], ['9.12b', '12.9', 'correct'], ['9.12c', '20.7', 'correct'],
  ['9.13a', '112.8', 'correct'], ['9.13a', '113', 'correct'], ['9.13b', '5030', 'correct'], ['9.13b', '5028', 'correct'], ['9.13c', '63.1, 116.9', 'correct'], ['9.13d2', '35.0', 'correct'], ['9.13d2', '125.5', 'wrong'],
  ['10.1a', '√2/2', 'correct'], ['10.1a', '1/√2', 'correct'], ['10.1a', '0.707', 'partial'], ['10.1b', '-√3/2', 'correct'], ['10.1b', '√3/2', 'wrong'], ['10.1c', '√3', 'correct'], ['10.1d', '-1/2', 'correct'],
  ['10.1e', '√2/2', 'correct'], ['10.1f', '-1', 'correct'], ['10.2a', '(-1/2, √3/2)', 'correct'], ['10.2b', 'y = √3x', 'wrong'], ['10.2b', 'y = x√3', 'correct'], ['10.2b', 'y=sqrt(3)x', 'correct'],
  ['10.3a', 'k', 'correct'], ['10.3b', '-k', 'correct'], ['10.3c', 'k', 'correct'], ['10.3d', '√(1−k²)', 'correct'], ['10.3e', '-k/√(1-k²)', 'correct'], ['10.3e', 'k/√(1-k²)', 'wrong'],
  ['10.4a', '-4/5', 'correct'], ['10.4a', '4/5', 'wrong'], ['10.4b', '-3/4', 'correct'], ['10.4c', '-24/25', 'correct'], ['10.4d', '7/25', 'correct'],
  ['10.5', '√7/4', 'correct'], ['10.52', '3√7/8', 'correct'], ['10.53', '1/8', 'correct'], ['10.6', '-2/√5', 'correct'], ['10.6', '-2√5/5', 'correct'], ['10.62', '-1/√5', 'correct'], ['10.63', '4/5', 'correct'], ['10.64', '-3/5', 'correct'],
  ['10.7a', 'sin x', 'correct'], ['10.7a', 'sin(x)', 'correct'], ['10.7b', 'tanx', 'correct'], ['10.7c', 'cos2x', 'correct'], ['10.7c', 'cos²x−sin²x', 'partial'], ['10.7d', '2sin2x', 'correct'], ['10.7d', '2sin(2x)', 'correct'],
  ['10.9a', '-12/13', 'correct'], ['10.9b', '5/12', 'correct'], ['10.9c', '120/169', 'correct'], ['10.9d', '119/169', 'correct'], ['10.10b', '1/2', 'correct'], ['10.10c', '√2/2', 'correct'], ['10.10c', '-√2/2', 'wrong'],
  ['10.11a', '2√2/3', 'correct'], ['10.11b', '4√2/9', 'correct'], ['10.11c', '-7/9', 'correct'], ['10.11d', 1, 'correct'], ['10.11d', 0, 'wrong'], ['10.11e', '-2√2', 'correct'], ['10.11f', '-2√2/3', 'correct'],
  ['11.1a', ['3', 'π', '0'], 'correct'], ['11.1a', ['3', '2π', '0'], 'partial'], ['11.1b', ['2', '6pi', '1'], 'correct'], ['11.1c', ['5', '12', '-4'], 'correct'], ['11.1d', 'π/2', 'correct'],
  ['11.32', '(π/3, 2), (4π/3, -2)', 'correct'], ['11.33', '5π/6, 11π/6', 'correct'], ['11.4', ['3', '2', '2'], 'correct'], ['11.5', ['4', 'π/4', '2', '5'], 'correct'],
  ['11.6a', ['8.2', '1.8'], 'correct'], ['11.6b', '12', 'correct'], ['11.6c', '7.77', 'correct'], ['11.6d', '0.607, 5.39', 'correct'], ['11.7b', '28.2', 'correct'], ['11.7c', '3.69', 'correct'],
  ['11.8a', 'π/6, 5π/6', 'correct'], ['11.8a', 'pi/6, 5pi/6', 'correct'], ['11.8a', 'π/6', 'partial'], ['11.8a', '0.524, 2.62', 'partial'], ['11.8b', '3π/4, 5π/4', 'correct'], ['11.8c', 'π/6, 7π/6', 'correct'],
  ['11.8d', 'π/6, 5π/6, 7π/6, 11π/6', 'correct'], ['11.8d', 'π/6, 5π/6', 'partial'], ['11.9', '-π/6, π/2', 'correct'],
  ['11.10a', 'π/2, 7π/6, 11π/6', 'correct'], ['11.10b', 'π/6, π/2, 5π/6', 'correct'], ['11.10c', 'π/6, 5π/6, 3π/2', 'correct'], ['11.10d', '0, π/3, π, 5π/3, 2π', 'correct'], ['11.10d', 'π/3, 5π/3', 'partial'],
  ['11.11a', '0, 2.28', 'correct'], ['11.11a', '2.28', 'partial'], ['11.11b', '0, 1.30', 'correct'], ['11.11b', '0, 1.3', 'correct'],
  ['11.12a', '-5 ≤ f(x) ≤ 3', 'correct'], ['11.12b', 'π', 'correct'], ['11.12c', 'π/12, 5π/12', 'correct'], ['11.13', '2π/3, 4π/3', 'correct'],
  ['11.14a', ['6', '22'], 'correct'], ['11.14b', 'π/12', 'correct'], ['11.14c', '8', 'correct'], ['11.14d', '23.6', 'correct'], ['11.14e', '8', 'correct'],
  ['11.15b', 'π/6, π/2, 5π/6, 3π/2', 'correct'], ['11.15c', '(π/6, √3/2), (π/2, 0), (5π/6, -√3/2), (3π/2, 0)', 'correct'], ['11.15c', '(π/6, √3/2), (π/2, 0)', 'partial'],
  // B7-B9
  ['B7.1a', '2', 'correct'], ['B7.1a2', '(3, 7)', 'correct'], ['B7.1a3', '4√5', 'correct'], ['B7.1a3', '√80', 'correct'], ['B7.1a3', '8.94', 'partial'], ['B7.1b', '-1/2', 'correct'],
  ['B7.1b2', '(1, 2.5)', 'correct'], ['B7.1b3', '3√5', 'correct'], ['B7.1c', '0', 'correct'], ['B7.1c2', '(-0.5, -1)', 'correct'], ['B7.1c3', '5', 'correct'],
  ['B7.2a', '(7, 4)', 'correct'], ['B7.2b', '7, -1', 'correct'], ['B7.3a', ['-2/3', '4'], 'correct'], ['B7.3b', 'y = 4x − 6', 'correct'], ['B7.3c', 'y=-2x+1', 'correct'], ['B7.3c', '2x+y=1', 'correct'],
  ['B7.3d', '4x-6y-3=0', 'correct'], ['B7.3d', 'y=2x/3-1/2', 'partial'], ['B7.3e', '(8, 0), (0, -6)', 'correct'], ['B7.4a', 'y=3x+1', 'correct'], ['B7.4b', 'y=5x/2-6', 'correct'], ['B7.4b', '5x-2y-12=0', 'correct'],
  ['B7.4c', 'y = -x/2 + 17/2', 'correct'], ['B7.4c', 'x+2y=17', 'correct'], ['B7.6a', '(4, 5)', 'correct'], ['B7.6b', '(1, -1)', 'correct'], ['B7.7', '16', 'correct'],
  ['B7.8a', 'y=2x+4', 'correct'], ['B7.8a', 'y-2=2(x+1)', 'partial'], ['B7.8b', 'x+2y-23=0', 'correct'], ['B7.8b', 'y=-x/2+23/2', 'partial'], ['B7.8c', '23', 'correct'], ['B7.9a', '-4', 'correct'], ['B7.9b', '25', 'correct'],
  ['B7.10b', '3√5', 'correct'], ['B7.10b2', '2√5', 'correct'], ['B7.10b3', '15', 'correct'], ['B7.10c', '(0, 4.5)', 'correct'], ['B7.10e', '(-4, 5)', 'correct'],
  ['B8.1a', '10', 'correct'], ['B8.1d', '-3/4', 'correct'], ['B8.1e', '3a+1', 'correct'], ['B8.1e', '3a-2', 'wrong'], ['B8.1f', '4x²−4x', 'correct'], ['B8.1h', '3, -1', 'correct'],
  ['B8.2a', 'x ≥ 2', 'correct'], ['B8.2a2', 'f(x) ≥ 0', 'correct'], ['B8.2b', 'x ≠ −3', 'correct'], ['B8.2b2', 'f(x) ≠ 0', 'correct'], ['B8.2c', 0, 'correct'], ['B8.2c2', 'f(x) >= 1', 'correct'],
  ['B8.2d2', 'f(x) >= -3', 'correct'], ['B8.3a', '-1 ≤ f(x) ≤ 7', 'correct'], ['B8.3b', '0 ≤ f(x) ≤ 9', 'correct'], ['B8.3b', '4 ≤ f(x) ≤ 9', 'wrong'],
  ['B8.4a', '17', 'correct'], ['B8.4b', '27', 'correct'], ['B8.4c', '3x²+5', 'correct'], ['B8.4d', '9x²-6x+3', 'correct'], ['B8.4e', '(x+1)/3', 'correct'], ['B8.4e', '1/(3x-1)', 'wrong'], ['B8.4f', '9x-4', 'correct'],
  ['B8.5a', '3x-4', 'correct'], ['B8.5b', '(5-x)/2', 'correct'], ['B8.5c', '(3x+1)/(x-2)', 'correct'], ['B8.6d2', ['0', '0'], 'correct'], ['B8.6e2', 'y = 0', 'correct'], ['B8.6f2', ['0', '2'], 'correct'],
  ['B8.7a', '(1, -1)', 'correct'], ['B8.7b', '-1.68, 0.834', 'correct'], ['B8.8a', 0, 'correct'], ['B8.8b', 1, 'correct'], ['B8.8b', 2, 'wrong'], ['B8.8d', 4, 'correct'], ['B8.8f', 6, 'correct'],
  ['B8.9a', '(2, 8)', 'correct'], ['B8.9b', '(3, 5)', 'correct'], ['B8.9b', '(1, 5)', 'partial'], ['B8.9d', '(1, 5)', 'correct'], ['B8.9f', '(-2, 5)', 'correct'],
  ['B8.10a', '2', 'correct'], ['B8.10b', '2x²−1', 'correct'], ['B8.10c', '(x+3)/2', 'correct'], ['B8.10d', '±2', 'correct'], ['B8.11a', '2(x-3)^2-5', 'correct'], ['B8.11a', '2x^2-12x+13', 'partial'], ['B8.11b', '(3, -5)', 'correct'],
  ['B8.12a', '(x-3)²-4', 'correct'], ['B8.12b', 'f(x) ≥ -4', 'correct'], ['B8.12c', '3+√(x+4)', 'correct'], ['B8.12c2', 'x ≥ -4', 'correct'], ['B8.12e', '2', 'correct'], ['B8.12e', '0, 2', 'partial'],
  ['B9.1a', '13', 'correct'], ['B9.1b', '5.74', 'correct'], ['B9.1c', '10.2', 'correct'], ['B9.1d', '39.5', 'correct'], ['B9.2', '21.3', 'correct'], ['B9.3', '67.4', 'correct'],
  ['B9.4a', '1', 'correct'], ['B9.4b', '1/4', 'correct'], ['B9.4c', '6', 'correct'], ['B9.4d', '1', 'correct'], ['B9.5', '4, 4√3', 'correct'], ['B9.5', '4, 6.93', 'partial'],
  ['B9.6a', '14.9', 'correct'], ['B9.6b', '15.7', 'correct'], ['B9.6b2', '41.3', 'correct'], ['B9.6c', '95.7', 'correct'],
  ['B9.7a', '245', 'correct'], ['B9.7b', '9.19', 'correct'], ['B9.7b2', '7.71', 'correct'], ['B9.7c2', '9.43', 'correct'], ['B9.7c3', '072', 'correct'], ['B9.7c3', '32', 'wrong'],
  ['B9.8a', '5.24', 'correct'], ['B9.8b', '15.7', 'correct'], ['B9.8c', '17.2', 'correct'], ['B9.8c', '5.24', 'wrong'],
  ['B9.9a', '36π', 'correct'], ['B9.9a', '113', 'partial'], ['B9.9a2', '36pi', 'correct'], ['B9.9b', '637', 'correct'], ['B9.9c', '4.92', 'correct'],
  ['B9.10a', '13.0', 'correct'], ['B9.10b', '52.2', 'correct'], ['B9.10c', '63.0', 'correct'], ['B9.11a', '7.82', 'correct'], ['B9.11b', '429', 'correct'],
  ['B9.12a', '96', 'correct'], ['B9.12b', '3√2', 'correct'], ['B9.12b', '√18', 'correct'], ['B9.12b', '4.24', 'partial'], ['B9.12c', '9.06', 'correct'], ['B9.12d', '62.1', 'correct'], ['B9.12e', '139', 'correct'],
  // Topics 12-21 and B10
  ['12.1a', 0, 'correct'], ['12.1b', 0, 'wrong'], ['12.2a', 1, 'correct'], ['12.2e', 3, 'correct'], ['12.3', ['24', '16'], 'correct'], ['12.3', ['16', '24'], 'wrong'],
  ['12.5', ['2', '34'], 'correct'], ['12.52', 0, 'correct'], ['12.6b', ['3', '21', '8', '15', '12', '30'], 'correct'], ['12.6b', ['3', '30', '8', '15', '12', '30'], 'partial'],
  ['12.8a', '28', 'correct'], ['12.8a', '27', 'correct'], ['12.8a', '25', 'wrong'], ['12.8b', '17', 'correct'], ['12.8b', '16', 'correct'], ['12.8c', '44', 'correct'], ['12.8c', '43', 'correct'],
  ['12.8d', '24', 'correct'], ['12.8d', '22', 'correct'], ['12.8e', ['6', '14', '25', '22', '13'], 'correct'], ['12.8e', ['6', '20', '45', '67', '80'], 'partial'],
  ['12.9a', ['20', '12'], 'correct'], ['12.9b', 4, 'correct'], ['12.10a', '14', 'correct'], ['12.10b', 0, 'correct'], ['12.10c', '50', 'correct'],
  ['12.11a', ['8', '30', '70', '104', '120'], 'correct'], ['12.11c', ['135', '120', '152'], 'correct'], ['12.11c', ['134', '121', '150'], 'correct'], ['12.11c', ['130', '120', '152'], 'partial'],
  ['12.11f', '28', 'correct'], ['12.11f', '26', 'correct'],
  ['13.1a', '15', 'correct'], ['13.1d', '3.39', 'correct'], ['13.1e', '11.5', 'correct'], ['13.1f', '4', 'correct'], ['13.2', '24.6', 'correct'], ['13.22', '11.1', 'correct'],
  ['13.3a', ['25', '3'], 'correct'], ['13.3a', ['25', '8'], 'partial'], ['13.3b', ['40', '6'], 'correct'], ['13.3c', ['56', '9'], 'correct'], ['13.4', '10', 'correct'],
  ['13.5a', '0.988', 'correct'], ['13.5a2', 0, 'correct'], ['13.5b', ['4.01', '47.3'], 'correct'], ['13.5b', ['4.0119', '47.32'], 'correct'], ['13.5b', ['4', '47'], 'wrong'], ['13.5c', '65.4', 'correct'],
  ['13.5d', ['0.244', '-11.4'], 'correct'], ['13.5d2', '5.63', 'correct'], ['13.5d2', '5.65', 'wrong'], ['13.6', '30', 'correct'],
  ['13.7a', ['9', '2.98'], 'correct'], ['13.7b', ['14', '2.98'], 'correct'], ['13.8a', '2', 'correct'], ['13.8b', '36', 'correct'],
  ['13.9a', ['27.1', '74.6'], 'correct'], ['13.9b', '0.998', 'correct'], ['13.9c', ['3.57', '-22.3'], 'correct'], ['13.9d', '77.8', 'correct'], ['13.9e', '27.2', 'correct'],
  ['14.1a', '5/36', 'correct'], ['14.1b', '11/36', 'correct'], ['14.1b', '12/36', 'wrong'], ['14.1c', '5/12', 'correct'], ['14.1c', '15/36', 'correct'], ['14.2', '9', 'correct'],
  ['14.3a', '0.7', 'correct'], ['14.3c', '0.3', 'correct'], ['14.3d', '0.2', 'correct'], ['14.4', '0.75', 'correct'], ['14.42', '0.25', 'correct'],
  ['14.5a', ['15', '7', '11', '17'], 'correct'], ['14.5b', '17/50', 'correct'], ['14.5b', '0.34', 'correct'], ['14.5c', '7/18', 'correct'], ['14.5c', '7/50', 'wrong'], ['14.5d', 1, 'correct'],
  ['14.6a', ['4/7', '3/7'], 'correct'], ['14.6b', '5/14', 'correct'], ['14.6c', '15/28', 'correct'], ['14.6d', '4/7', 'correct'], ['14.72', '0.3', 'correct'],
  ['14.8a', '0.2', 'correct'], ['14.8b', 0, 'correct'], ['14.8c', '0.5', 'correct'], ['14.9a', '0.0974', 'correct'], ['14.9b', '0.195', 'correct'],
  ['14.10b', '10', 'correct'], ['14.10b', '-9', 'wrong'], ['14.10c', '8/15', 'correct'], ['14.10d', '1/5', 'correct'], ['14.10d', '0.2', 'correct'],
  ['15.1a', '0.4', 'correct'], ['15.1b', '0.6', 'correct'], ['15.1c', '1.7', 'correct'], ['15.2', '1/10', 'correct'], ['15.2', '0.1', 'correct'], ['15.22', '3', 'correct'],
  ['15.3a', '-0.33', 'correct'], ['15.3a', '-1/3', 'correct'], ['15.3b', '1.67', 'correct'], ['15.4a', '0.200', 'correct'], ['15.4b', '0.383', 'correct'], ['15.4c', '0.150', 'correct'],
  ['15.4c', '0.0473', 'wrong'], ['15.4d', '3', 'correct'], ['15.4e', '2.1', 'correct'], ['15.5a', '0.202', 'correct'], ['15.5b', '0.102', 'correct'], ['15.5c', '5', 'correct'],
  ['15.6', '30', 'correct'], ['15.62', '4.8', 'correct'], ['15.7', '29', 'correct'], ['15.7', '28', 'wrong'], ['15.8', ['0.3', '0.2'], 'correct'],
  ['15.9a', '0.207', 'correct'], ['15.9b', '0.688', 'correct'], ['15.9c', '1.90', 'correct'], ['15.9c', '3.6', 'wrong'], ['15.10a', '0.360', 'correct'], ['15.10b', '0.924', 'correct'],
  ['15.10c', '1', 'correct'], ['15.10d', '0.0765', 'correct'], ['15.10e', '0.374', 'correct'],
  ['16.1a', ['50', '50', '50'], 'correct'], ['16.1b', '0.68', 'correct'], ['16.1d', '0.025', 'correct'], ['16.2a', '0.8', 'correct'], ['16.2c', '0.6', 'correct'], ['16.3', '400', 'correct'], ['16.32', '10', 'correct'],
  ['16.4a', '0.885', 'correct'], ['16.4b', '0.945', 'correct'], ['16.4c', '0.567', 'correct'], ['16.4d', '0.0139', 'correct'], ['16.5a', '0.0824', 'correct'], ['16.5b', '33.0', 'correct'], ['16.5b', '33', 'correct'],
  ['16.5c', '0.715', 'correct'], ['16.6a', '87.7', 'correct'], ['16.6b', '84.0', 'correct'], ['16.6b', '76.0', 'wrong'], ['16.6c', '4.05', 'correct'], ['16.7a', '73.4', 'correct'], ['16.7b', '43.9', 'correct'],
  ['16.8a', '1.5', 'correct'], ['16.8a2', '-1.6', 'correct'], ['16.8b', 0, 'correct'], ['16.9a', '0.885', 'correct'], ['16.9b', '0.691', 'correct'], ['16.9c', '0.819', 'correct'], ['16.9d', '1.64', 'correct'], ['16.9d', '1.645', 'correct'],
  ['16.10', '16.6', 'correct'], ['16.11', '9.65', 'correct'], ['16.12', ['42.1', '9.42'], 'correct'], ['16.13a', '0.0912', 'correct'], ['16.13b', '1.04', 'correct'],
  ['16.14a', '20', 'correct'], ['16.14b', '0.2', 'correct'], ['16.14c', '0.6', 'correct'], ['16.15', ['20.2', '6.12'], 'correct'],
  ['16.16a', '0.0912', 'correct'], ['16.16b', '0.818', 'correct'], ['16.16c', '0.0823', 'correct'], ['16.16d', '0.900', 'correct'], ['16.16d', '0.9', 'correct'], ['16.16e', '20.2', 'correct'],
  ['B10.1', '8.86', 'correct'], ['B10.1', '62/7', 'correct'], ['B10.12', '8', 'correct'], ['B10.13', '7', 'correct'], ['B10.14', '12', 'correct'], ['B10.2a', 1, 'correct'], ['B10.2b', '17.5', 'correct'],
  ['B10.3a', '12', 'correct'], ['B10.3b', '18', 'correct'], ['B10.4a', '0.3', 'correct'], ['B10.4a2', '0.8', 'correct'], ['B10.4b', '25', 'correct'], ['B10.5c', '3/4', 'correct'], ['B10.5c', '27/36', 'correct'],
  ['B10.6a', '0.75', 'correct'], ['B10.6c', '0.35', 'correct'], ['B10.7', '0.16', 'correct'], ['B10.72', '0.48', 'correct'], ['B10.8', '0.19', 'correct'],
  ['B10.9a', '80, 120, 160', 'correct'], ['B10.9b', '280', 'correct'], ['B10.9c', '15', 'correct'], ['B10.9d', '7680', 'correct'], ['B10.9d', '6000', 'wrong'], ['B10.10a', '75', 'correct'], ['B10.10b', '8', 'correct'],
  ['B10.11a', '90', 'correct'], ['B10.11b', '20', 'correct'], ['B10.11c', '70', 'correct'], ['B10.11d', '480', 'correct'], ['B10.12a', '13', 'correct'], ['B10.12b', '2', 'correct'],
  ['B10.13a', '1/22', 'correct'], ['B10.13b', '5/11', 'correct'], ['B10.14a', ['18', '10', '10', '12'], 'correct'], ['B10.14b', '0.36', 'correct'], ['B10.14c', '0.5', 'correct'],
  ['B10.15a', '1.5', 'correct'], ['B10.15b', '3.5', 'correct'], ['B10.15c', '13.7', 'correct'], ['B10.15c', '14', 'wrong'], ['B10.15d', '4.44', 'correct'], ['B10.15e', '20', 'correct'], ['B10.15e', '25', 'wrong'],
  ['17.1a', ['4.1', '4.01', '4.001'], 'correct'], ['17.1b', '4', 'correct'], ['17.3a', '12x²−6x', 'correct'], ['17.3b', '-10/x^3', 'correct'], ['17.3b', '-10x^-3', 'correct'], ['17.3b', '10/x^3', 'wrong'],
  ['17.3c', '4x+5', 'correct'], ['17.3c', '2', 'wrong'], ['17.3d', '2x+4/x^2', 'correct'], ['17.3d', '2x+4x^-2', 'correct'], ['17.3e', '-12x^-5', 'correct'], ['17.3f', '-1/x^2-4/x^3', 'correct'],
  ['17.4', 'x < -1 or x > 3', 'correct'], ['17.42', '-1<x<3', 'correct'], ['17.5', '-2<x<1', 'correct'], ['17.52', '-2, 1', 'correct'],
  ['17.6a', 'y = 3x − 7', 'correct'], ['17.6a2', 'y = -x/3 + 3', 'correct'], ['17.6a2', 'x+3y=9', 'correct'], ['17.6b', 'y=-2x-4', 'correct'], ['17.6b2', 'y = x/2 - 3/2', 'correct'], ['17.6b2', 'y = x/2 + 3/2', 'wrong'],
  ['17.7', '(2, 4), (-2, -4)', 'correct'], ['17.8', '3.91', 'correct'], ['17.82', ['3.91', '-6.22'], 'correct'], ['17.9a', '3x^2-12x', 'correct'], ['17.9b', '0<x<4', 'correct'], ['17.9c', 'y=-9x+9', 'correct'],
  ['17.10', '1', 'correct'], ['17.11a', '3x^2-3', 'correct'], ['17.11b', 'y = 9x - 14', 'correct'], ['17.11c2', '(-4, -50)', 'correct'], ['17.11d', '(1, 0), (-1, 4)', 'correct'],
  ['18.1a', '2/√x', 'correct'], ['18.1a', '2x^(-1/2)', 'correct'], ['18.1b', '2x^(-1/3)', 'correct'], ['18.1c', '2cosx+3sinx', 'correct'], ['18.1c', '2cos(x)-3sin(x)', 'wrong'], ['18.1d', '5e^x+1/x', 'correct'],
  ['18.1e', '1.5x^0.5-0.5x^-1.5', 'correct'], ['18.2a', '12(2x+5)^5', 'correct'], ['18.2a', '6(2x+5)^5', 'wrong'], ['18.2b', 'x/√(x²+1)', 'correct'], ['18.2c', '6xe^(3x^2)', 'correct'],
  ['18.2d', '4/(4x-1)', 'correct'], ['18.2d', '1/(4x-1)', 'wrong'], ['18.2e', '5cos(5x+π/3)', 'correct'], ['18.2f', '-3cos(x)^2 sin(x)', 'correct'], ['18.2f', '-3sin(x)cos(x)^2', 'correct'],
  ['18.3a', '2xe^(2x)+2x^2e^(2x)', 'correct'], ['18.3b', 'sin(3x)+3xcos(3x)', 'correct'], ['18.3c', '3x^2ln(x)+x^2', 'correct'], ['18.3d', 'e^x cos(x) - e^x sin(x)', 'correct'],
  ['18.4a', '(1-ln(x))/x^2', 'correct'], ['18.4a', '(1-lnx)/x²', 'correct'], ['18.4a', '1/x^2-ln(x)/x^2', 'partial'], ['18.4b', '-7/(x-3)^2', 'correct'], ['18.4c', '1/(1+cos(x))', 'correct'],
  ['18.4c', '(cos(x)+cos(x)^2+sin(x)^2)/(1+cos(x))^2', 'partial'], ['18.4d', 'e^x(x-1)^2/(x^2+1)^2', 'correct'],
  ['18.5a', '12x^2-12x', 'correct'], ['18.5b', '-4sin(2x)', 'correct'], ['18.5c', '-1/x^2', 'correct'], ['18.5d', 'e^x(x+2)', 'correct'], ['18.5d', 'xe^x+2e^x', 'correct'],
  ['18.6a', '-1<x<3', 'correct'], ['18.6b', ['-1', '3'], 'correct'], ['18.6b', ['3', '-1'], 'wrong'], ['18.6c', 'x>1', 'correct'], ['18.6d', '1', 'correct'], ['18.7', '0.167', 'correct'],
  ['18.8a', 'e^(2x)(2sin(x)+cos(x))', 'correct'], ['18.8b', '1', 'correct'], ['18.9c', '-14/(x+2)^3', 'correct'], ['18.10b', 'e^(-x)(x-2)', 'correct'], ['18.10c', '(1, 1/e)', 'correct'],
  ['18.10c', '(1, 0.368)', 'partial'], ['18.10d', '(2, 2/e^2)', 'correct'], ['18.10d', '(2, 2e^-2)', 'correct'], ['18.10e', 'y = x', 'correct'],
  ['19.1a', '(-2, 21)', 'correct'], ['19.1a2', '(2, -11)', 'correct'], ['19.1b', '(-1, 7)', 'correct'], ['19.1b2', '(2, -20)', 'correct'], ['19.1c', '(-3, -6)', 'correct'], ['19.1c2', '(3, 6)', 'correct'],
  ['19.1d', '(3, -27)', 'correct'], ['19.1d2', 2, 'correct'], ['19.1d2', 1, 'wrong'], ['19.2a', '(ln2, 2-2ln2)', 'correct'], ['19.2a', '(0.693, 0.614)', 'partial'], ['19.2a2', 1, 'correct'],
  ['19.2b', '(1/e, -1/e)', 'correct'], ['19.3a', '(2, 3)', 'correct'], ['19.3c', 'x<2', 'correct'], ['19.5', '100', 'correct'], ['19.6', '5', 'correct'], ['19.62', '2000', 'correct'], ['19.7', '32', 'correct'],
  ['19.8b', '349', 'correct'], ['19.9a', ['3', '-9'], 'correct'], ['19.9b', '(-3, 27)', 'correct'], ['19.9b2', 0, 'correct'], ['19.10', '(1, 2)', 'correct'],
  ['19.11a', '2000/x^2', 'correct'], ['19.11c', '11.0', 'correct'], ['19.11c', '11', 'correct'], ['19.11d', '21.81', 'correct'], ['19.11d', '21.8', 'correct'], ['19.11d', '2181', 'wrong'],
  ['20.1a', '2x^3-2x^2+x+C', 'correct'], ['20.1a', '2x³−2x²+x', 'partial'], ['20.1a', '2x^3-2x^2+x+5', 'partial'], ['20.1b', '-3/x + C', 'correct'], ['20.1c', '(2/3)x^(3/2)+c', 'correct'],
  ['20.1d', 'x^5/5+2x^3/3+x+C', 'correct'], ['20.1e', 'x^3/3-2x+C', 'correct'], ['20.1f', '-cos(x)+2sin(x)+C', 'correct'], ['20.1f', 'cos(x)+2sin(x)+C', 'wrong'],
  ['20.2a', '5ln(x)+C', 'correct'], ['20.2a', '5lnx + c', 'correct'], ['20.2b', '(1/3)e^(3x)+C', 'correct'], ['20.2b', '3e^(3x)+C', 'wrong'], ['20.2c', '½sin(2x)+C', 'correct'],
  ['20.2d', '½ln(2x+1)+C', 'correct'], ['20.2e', '(4x-3)^6/24+C', 'correct'], ['20.2e', '(4x-3)^6/6+C', 'wrong'], ['20.2f', '-(1/3)cos(3x-1)+C', 'correct'],
  ['20.3a', '(x^2+1)^5/5+C', 'correct'], ['20.3b', 'e^(x^2)/2+C', 'correct'], ['20.3c', 'sin(x)^4/4+C', 'correct'], ['20.3d', 'ln(x^3+2)+C', 'correct'], ['20.3e', '√(x²+9)+C', 'correct'],
  ['20.4a', '2x^3-2x+5', 'correct'], ['20.4a', '2x^3-2x', 'wrong'], ['20.4b', 'sin(x)+2', 'correct'], ['20.4c', 'e^(2x)/2+1/2', 'correct'],
  ['20.5a', '10', 'correct'], ['20.5b', '1', 'correct'], ['20.5c', '1', 'correct'], ['20.5d', '(e^2-1)/2', 'correct'], ['20.5d', '3.19', 'partial'], ['20.5e', '1/2', 'correct'],
  ['20.6a', '0.882', 'correct'], ['20.6b', '4.28', 'correct'], ['20.7a', '32/3', 'correct'], ['20.7b', '32/3', 'correct'], ['20.7c', '23/3', 'correct'], ['20.7c', '-3', 'wrong'], ['20.8', '0.421', 'correct'],
  ['20.9a', '(x^2-3)^5/10+C', 'correct'], ['20.9b', '24.4', 'correct'], ['20.9b', '122/5', 'correct'], ['20.10', '(3/2)sin(2x)+1/2', 'correct'], ['20.10', '1.5sin(2x)+0.5', 'correct'],
  ['20.11a', '(4, 8)', 'correct'], ['20.11b', '64/3', 'correct'], ['20.11c', '2', 'correct'], ['20.11d', '36', 'correct'],
  ['21.1a', '3t^2-12t+9', 'correct'], ['21.1a', 'v = 3t² − 12t + 9', 'correct'], ['21.1a', '3x^2-12x+9', 'invalid'], ['21.1a2', '6t-12', 'correct'], ['21.1b', '1, 3', 'correct'],
  ['21.1c', '12', 'correct'], ['21.1d', '-3', 'correct'], ['21.2a', '-8sin(2t)', 'correct'], ['21.2b', '2sin(2t)+1', 'correct'], ['21.2b', '2sin(2t)', 'wrong'], ['21.2c', 'π/4', 'correct'],
  ['21.3', '3t^2-4t+3', 'correct'], ['21.32', 't^3-2t^2+3t', 'correct'], ['21.33', '6', 'correct'], ['21.4a', '1, 3', 'correct'], ['21.4b', '4/3', 'correct'], ['21.4c', '4', 'correct'], ['21.4c', '4/3', 'wrong'],
  ['21.5a', '0.340, 2.80', 'correct'], ['21.5b', '-6.28', 'correct'], ['21.5b', '-2π', 'correct'], ['21.5c', '12.7', 'correct'],
  ['21.6a', '2, 4', 'correct'], ['21.6b', '20', 'correct'], ['21.6c', '28', 'correct'], ['21.6c', '20', 'wrong'], ['21.7a', '2.77', 'correct'], ['21.7a', '2ln4', 'correct'], ['21.7b', '6.96', 'correct'], ['21.7c', '3.69', 'correct'],
  ['21.8a', '12', 'correct'], ['21.8b', '4', 'correct'], ['21.8c', '25', 'correct'], ['21.8d', '39', 'correct'], ['21.8e', '0<t<2 or 4<t<=5', 'correct'], ['21.8e', '0<t<2 or 4<t<5', 'partial'],
];
for (const [key, input, want] of typed) {
  const p = parts[key];
  if (!p) { fails++; console.log('NO PART', key); continue; }
  let r; try { r = Engine.check(input, p); } catch (e) { r = { status: 'error', msg: e.message }; }
  if (r.status !== want) { fails++; console.log(`FAIL ${key}: typed ${JSON.stringify(input)} gave ${r.status}, expected ${want}`, r.msg || ''); }
}
console.log(`${Object.keys(books).length} booklets, ${n} parts, ${typed.length} typed checks, ${fails} failures`);
process.exit(fails ? 1 : 0);
