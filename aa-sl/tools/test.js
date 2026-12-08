// Checks the AA SL booklets against the answer engine.
// Run from the repository folder:  node aa-sl/tools/test.js
// 1. Every part accepts its own answer.  2. Typed forms a student might use are accepted or rejected as expected.
const fs = require('fs');
const path = require('path');
const Engine = require('../../shared/engine.js');
const dir = path.join(__dirname, '..', 'booklets');

const books = {};
for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.js'))) {
  const W = new Function(fs.readFileSync(path.join(dir, f), 'utf8') + '; return WORKSHEET;')();
  books[W.id] = W;
}

let fails = 0, n = 0;
const parts = {};
for (const [id, w] of Object.entries(books)) {
  for (const sec of w.sections) for (const q of sec.qs) for (const p of q.parts) {
    parts[`${id}.${q.n}${p.l}`] = p;
    n++;
    if (p.t === 'self') continue;
    let input;
    if (p.t === 'fill') input = p.slots.map(s => s.a);
    else if (p.t === 'choice') input = String(p.a);
    else if (Array.isArray(p.a)) input = p.a.join(', ');
    else input = p.a;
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
];
for (const [key, input, want] of typed) {
  const p = parts[key];
  if (!p) { fails++; console.log('NO PART', key); continue; }
  let r; try { r = Engine.check(input, p); } catch (e) { r = { status: 'error', msg: e.message }; }
  if (r.status !== want) { fails++; console.log(`FAIL ${key}: typed ${JSON.stringify(input)} gave ${r.status}, expected ${want}`, r.msg || ''); }
}
console.log(`${Object.keys(books).length} booklets, ${n} parts, ${typed.length} typed checks, ${fails} failures`);
process.exit(fails ? 1 : 0);
