// Checks the UKMT booklets against the answer engine.  Run from the repository folder:  node competitions/ukmt/tools/test.js
const fs = require('fs'), path = require('path');
const Engine = require('../../../shared/engine.js');
const dir = path.join(__dirname, '..', 'booklets');
let fails = 0, n = 0; const parts = {};
for (const f of fs.readdirSync(dir)) {
  const W = new Function(fs.readFileSync(path.join(dir, f), 'utf8') + '; return WORKSHEET;')();
  for (const s of W.sections) for (const q of s.qs) for (const p of q.parts) {
    n++; parts[`${W.id}.${q.n}${p.l}`] = p;
    const r = Engine.check(String(p.a), p);
    if (r.status !== 'correct') { fails++; console.log('FAIL own answer', W.id, q.n, p.l, p.a, r.status, r.msg || ''); }
    if (p.t === 'choice') p.opts.forEach((o, i) => { if (i !== p.a && Engine.check(String(i), p).status === 'correct') { fails++; console.log('FAIL two right options', W.id, q.n); } });
    // a shown solution that is only a number, fraction or letter must be the marked answer
    const shown = String(p.show || '').replace(/\\[dt]?frac(?:\{(\d+)\}|(\d))(?:\{(\d+)\}|(\d))/g, (m, a, b, c, d) => (a || b) + '/' + (c || d)).replace(/\\,|\s/g, '');
    if (p.t !== 'choice' && /^-?[\d.]+(\/\d+)?$/.test(shown) && !/^(738|583|6264|63|91|169)$/.test(shown) && Engine.check(shown, p).status !== 'correct') { fails++; console.log('FAIL solution shown', W.id, q.n, p.l, shown, p.a); }
    const letter = /^([A-E])\)/.exec(p.t === 'choice' ? p.opts[p.a] : '');
    if (letter && !String(p.show).startsWith(`\\text{${letter[1]}}`)) { fails++; console.log('FAIL letter shown', W.id, q.n); }
    if (!p.hint && !q.hint) { fails++; console.log('FAIL no hint', W.id, q.n); }
  }
}
const typed = [
  ['13.1a', '9π', 'correct'], ['13.1a', '28.3', 'partial'], ['13.1d', 'π+4', 'correct'], ['13.1d', 'pi', 'wrong'], ['13.3b', '0.64', 'correct'],
  ['13.6b', '6√2', 'correct'], ['13.6b', '√72', 'correct'], ['13.6c', '3√2-3', 'correct'], ['13.6c', '3(√2-1)', 'correct'], ['13.9a', '100-25π', 'correct'], ['13.9a', '25π-100', 'wrong'],
  ['13.15b', '169π-240', 'correct'], ['13.16a', '2√5', 'correct'], ['13.16a', '√20', 'correct'], ['T6.6c', '9/14', 'correct'], ['T6.7', '1.2', 'correct'], ['T6.7', '1.20', 'correct'], ['T6.9b', '6π', 'correct']
];
for (const [k, v, want] of typed) { const r = Engine.check(v, parts[k]); if (r.status !== want) { fails++; console.log('FAIL typed', k, v, r.status, 'wanted', want); } }
// practice papers: 25 questions each, five different options, a solution and a real topic; every PDF named in the site exists
const site = path.join(__dirname, '..');
const PAPERS = new Function(fs.readFileSync(path.join(site, 'exam/papers.js'), 'utf8') + '; return IMC_PAPERS;')();
const { TOPICS, FOUNDATIONS } = new Function(fs.readFileSync(path.join(site, 'topics.js'), 'utf8') + '; return { TOPICS, FOUNDATIONS };')();
for (const p of PAPERS) {
  if (p.qs.length !== 25) { fails++; console.log('FAIL paper length', p.id); }
  if (!fs.existsSync(path.join(site, `pdfs/ukmt-imc-practice-paper-${p.id.toLowerCase()}.pdf`))) { fails++; console.log('FAIL no PDF', p.id); }
  for (const q of p.qs) if (new Set(q.opts).size !== 5 || !(q.a >= 0 && q.a < 5) || !q.sol || !TOPICS.some(t => t.id === q.topic)) { fails++; console.log('FAIL paper question', p.id, q.n); }
}
for (const t of [...TOPICS, ...FOUNDATIONS]) if (!t.file || !t.pdf || !fs.existsSync(path.join(site, t.file)) || !fs.existsSync(path.join(site, t.pdf))) { fails++; console.log('FAIL file or PDF missing', t.id); }
console.log(fails ? `${fails} problems` : `all good: ${n} parts, ${typed.length} typed checks`);
process.exit(fails ? 1 : 0);
