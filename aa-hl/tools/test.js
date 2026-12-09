// Checks the AA HL booklets against the answer engine.
// Run from the repository folder:  node aa-hl/tools/test.js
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
  const fn = G.fns.find(f => !f.dash);
  if (!fn) return pts;   // points only (an Argand diagram)
  const [a, b] = fn.dom || G.x;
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
      for (const k of G.fns.length ? G.pts || [] : []) if (!G.fns.some(f => !f.dash && Math.abs(f.f(k[0]) - k[1]) < 0.02 * Math.max(1, Math.abs(k[1])))) { fails++; console.log(`FAIL ${id} Q${q.n}${p.l}: key point ${k} is not on a curve`); }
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
const typed = require('./typed.js');
for (const [key, input, want] of typed) {
  const p = parts[key];
  if (!p) { fails++; console.log('NO PART', key); continue; }
  let r; try { r = Engine.check(input, p); } catch (e) { r = { status: 'error', msg: e.message }; }
  if (r.status !== want) { fails++; console.log(`FAIL ${key}: typed ${JSON.stringify(input)} gave ${r.status}, expected ${want}`, r.msg || ''); }
}
console.log(`${Object.keys(books).length} booklets, ${n} parts, ${typed.length} typed checks, ${fails} failures`);
process.exit(fails ? 1 : 0);
