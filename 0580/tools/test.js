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
];
for (const [key, input, want] of typed) {
  const p = parts[key];
  if (!p) { fails++; console.log('NO PART', key); continue; }
  let r; try { r = Engine.check(input, p); } catch (e) { r = { status: 'error', msg: e.message }; }
  if (r.status !== want) { fails++; console.log(`FAIL ${key}: typed ${JSON.stringify(input)} gave ${r.status}, expected ${want}`, r.msg || ''); }
}
console.log(`${Object.keys(books).length} booklets, ${n} parts, ${typed.length} typed checks, ${fails} failures`);
process.exit(fails ? 1 : 0);
