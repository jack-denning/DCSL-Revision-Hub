// Checks the Learn units: every part accepts its own answer, every 3 s.f. answer shown is accepted when typed, listed wrong answers are
// rejected, links point at real sections, and no question repeats one from the booklets, challenges, diagnostic, exam papers or HL pages.
// Run from the repository folder:  node aa-sl/tools/test_learn.js
const fs = require('fs'), path = require('path');
const Engine = require('../../shared/engine.js');
const katex = require('../../shared/katex/katex.min.js');
const SL = path.join(__dirname, '..'), HL = path.join(SL, '..', 'aa-hl');
const load = (f, names) => new Function(fs.readFileSync(f, 'utf8') + `; return [${names}];`)();
let fails = 0, n = 0, typed = 0;
const fail = (...a) => { fails++; console.log('FAIL', ...a); };
const tex = (s, where) => { for (const m of String(s).replace(/\\\$/g, '').matchAll(/\$([^$]+)\$/g)) try { katex.renderToString(m[1], { throwOnError: true }); } catch (e) { fail('maths', where, m[1], e.message); } if ((String(s).replace(/\\\$/g, '').match(/\$/g) || []).length % 2) fail('odd $', where, s); };
const T = x => { try { katex.renderToString(x, { throwOnError: true }); } catch (e) { fail('tex', x, e.message); } };
const own = p => p.t === 'fill' ? p.slots.map(s => s.a) : p.t === 'choice' ? String(p.a) : Array.isArray(p.a) ? p.a.join(', ') : p.a;
const units = fs.readdirSync(path.join(SL, 'learn')).filter(f => /^U\d+\.js$/.test(f)).map(f => load(path.join(SL, 'learn', f), 'WORKSHEET, GRAPHS'));
const booklets = {};
for (const f of fs.readdirSync(path.join(SL, 'booklets'))) { const [W] = load(path.join(SL, 'booklets', f), 'WORKSHEET'); booklets[W.id] = W; }
const mine = [], ids = new Set();
for (const [W, G] of units) for (const s of W.sections) {
  tex(s.note, s.id);
  for (const h of ((s.intro || '') + (s.outro || '')).matchAll(/t=(\w+)(?:#([\w-]+))?"/g)) if (!booklets[h[1]] || (h[2] && !booklets[h[1]].sections.some(x => x.id === h[2]))) fail('link', W.id, s.id, h[0]);
  for (const e of s.examples || []) { tex(e.q, s.id); if (e.graph && !G[e.graph]) fail('graph', e.graph); e.steps.forEach(x => { tex(x[0], s.id); T(x[1]); tex(x[2], s.id); }); mine.push([W.id + ' ' + s.id + ' example', e.q, '']); }
  for (const q of s.qs) {
    if (ids.has(W.id + q.id)) fail('duplicate id', W.id, q.id); ids.add(W.id + q.id);
    tex(q.stem, q.id); tex(q.hint, q.id);
    if (q.graph && !G[q.graph]) fail('graph', q.graph);
    if (!q.hint && !q.guided) fail('no hint', W.id, q.id);
    for (const p of q.parts) {
      n++; const at = `${W.id} ${q.id}${p.l}`;
      tex(p.q, at); tex(p.hint, at); tex(p.why, at); if (p.t === 'self') tex(p.show, at); else T(p.show);
      (p.wrong || []).forEach(w => tex(w.msg, at));
      mine.push([at, q.stem, p.q]);
      if (p.t === 'self' || p.t === 'graph') continue;
      const r = Engine.check(own(p), p); if (r.status !== 'correct') fail('own answer', at, own(p), r.status, r.msg || '');
      if (p.t === 'choice') p.opts.forEach((o, i) => { if (/[$\\]/.test(o)) fail('maths in option', at, o); });
      for (const w of p.wrong || []) { const x = Engine.check(w.v, p); if (x.status === 'correct' || x.msg !== w.msg) fail('wrong answer', at, w.v, x.status); }
      if (p.t === 'num' && !p.exact) { const m = p.show.replace(/\\,/g, '').match(/^(?:.*\\approx)?\\?\$?(-?[\d.]+)(?=$|\\%|\^|\\text)/); if (m) { typed++; const x = Engine.check(m[1], p); if (x.status !== 'correct') fail('shown value', at, m[1], p.a, x.status); } }
    }
  }
}
// overlaps: same words and numbers. Questions are compared as stem + part, with maths spacing removed.
const norm = s => String(s || '').replace(/<svg[\s\S]*?<\/svg>/g, '').replace(/<[^>]+>/g, ' ').replace(/\\(?:displaystyle|dfrac|tfrac|frac|left|right|[,;:! ])/g, ' ').replace(/Type [^.]*\./g, '').replace(/[${}\s]+/g, ' ').trim().toLowerCase();
const maths = s => [...String(s || '').replace(/\\\$/g, '').matchAll(/\$([^$]+)\$/g)].map(m => m[1].replace(/\\(?:displaystyle|d?t?frac)|[{}\s]|\\[,;:! ]/g, '')).filter(x => x.length >= 9);
const old = [];
const addW = (W, tag) => W.sections.forEach(s => { s.qs.forEach(q => q.parts.forEach(p => old.push([tag + ' ' + W.id + ' Q' + q.n + p.l, q.stem, p.q]))); (s.examples || []).forEach(e => old.push([tag + ' ' + W.id + ' ex', e.q, ''])); });
Object.values(booklets).forEach(W => addW(W, 'SL'));
for (const f of fs.readdirSync(path.join(HL, 'booklets'))) addW(load(path.join(HL, 'booklets', f), 'WORKSHEET')[0], 'HL');
for (const d of [SL, HL]) {
  const ex = load(path.join(d, 'exam/papers.js'), 'EXAM_PAPERS')[0]; ex.forEach(P => P.questions.forEach(q => q.parts.forEach(p => old.push(['exam ' + P.id + ' Q' + q.n + p.l, q.stem, p.q]))));
  const src = fs.readFileSync(path.join(d, 'diagnostic/items.js'), 'utf8'), name = src.match(/const (\w*ITEMS\w*)/)[1];
  const it = load(path.join(d, 'diagnostic/items.js'), name)[0]; (Array.isArray(it) ? it : Object.values(it).flat()).forEach(x => old.push(['diag ' + x.id, x.q, '']));
  if (fs.existsSync(path.join(d, 'challenges.js'))) Object.entries(load(path.join(d, 'challenges.js'), 'CHALLENGES')[0]).forEach(([k, c]) => c.qs.forEach(q => q.parts.forEach(p => old.push(['challenge ' + k, q.stem, p.q]))));
}
const oldM = new Map(); old.forEach(([id, a, b]) => maths(a + ' ' + b).forEach(m => { if (!oldM.has(m)) oldM.set(m, id); }));
const nums = s => (norm(s).match(/-?\d+(?:\.\d+)?/g) || []);
const words = s => new Set(norm(s).match(/[a-z]{4,}|\d+(?:\.\d+)?/g) || []);
const oldW = old.map(([id, a, b]) => [id, words(a + ' ' + b), norm(a + ' ' + b)]);
let near = 0;
const seen = new Set();
for (const [id, a, b] of mine) {
  for (const m of maths(a + ' ' + b)) if (oldM.has(m) && !seen.has(m)) { seen.add(m); near++; console.log('same maths:', id, '|', m, '|', oldM.get(m)); }
  const w = words(a + ' ' + b), t = norm(a + ' ' + b); if (w.size < 5) continue;
  for (const [oid, ow, ot] of oldW) { const k = [...w].filter(x => ow.has(x)).length, j = k / (w.size + ow.size - k); if (j > 0.72 || ot === t) { near++; console.log('similar:', id, '|', oid, '|', j.toFixed(2), '|', t.slice(0, 110)); } }
}
console.log(`${n} parts, ${typed} shown values typed in, compared with ${old.length} existing questions: ${fails} failures, ${near} possible overlaps to look at`);
process.exit(fails ? 1 : 0);
