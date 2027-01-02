// Checks the UKMT diagnostic question bank.  Run from the repository folder:  node competitions/ukmt/diagnostic/test.js
// (add  sim  to also run imaginary students through the test and check that the report finds their weak skills)
const fs = require('fs');
const Engine = require('../../../shared/engine.js');
const DiagModel = require('../../../diagnostic/estimate.js');
const { DIAG_VERSIONS, DIAG_SECTIONS, DIAG_LINKS, DIAG_ITEMS } = require('./items.js');
const smap = JSON.parse(fs.readFileSync(__dirname + '/skill-map.json')), sw = JSON.parse(fs.readFileSync(__dirname + '/skill-weights.json'));
const SK = Object.fromEntries(smap.skills.map(s => [s.id, s]));
let bad = 0;
const fail = (...a) => { bad++; console.log(...a); };
const ids = new Set();
for (const it of DIAG_ITEMS) {
  if (ids.has(it.id)) fail('Duplicate id', it.id);
  ids.add(it.id);
  if (!SK[it.skill]) fail('Unknown skill', it.id, it.skill);
  const r = Engine.check(it.part.a, it.part);
  if (r.status !== 'correct') fail('Own answer not accepted', it.id, r.status, r.msg || '');
  if (it.fig && !fs.existsSync(__dirname + '/' + it.fig.src)) fail('No diagram', it.id);
  if ((it.q.match(/\$/g) || []).length % 2) fail('Odd number of $', it.id);
}
for (const sec of DIAG_SECTIONS) for (const v of DIAG_VERSIONS) for (const s of sec.skills) {
  const n = DIAG_ITEMS.filter(it => it.v === v && it.skill === s).length;
  if (n !== 2) fail(`Version ${v} has ${n} item(s) for ${s}`);
}
for (const s of smap.skills) if (!DIAG_LINKS[s.id]) fail('No booklet link', s.id);
// how students might type answers: [item id, typed answer, expected status]
const TYPED = [
  ['A-2.calc-1', '7/12', 'correct'], ['A-2.calc-2', '0.5', 'correct'], ['A-2.calc-2', '1/2', 'correct'], ['A-2.decimals-1', '3/11', 'correct'],
  ['A-3.ratio-1', '3 1/3', 'correct'], ['A-3.ratio-1', '10/3', 'correct'], ['A-3.speed-2', '1.5', 'correct'], ['A-3.speed-2', '1 1/2', 'correct'],
  ['A-3.percent-1', '20%', 'invalid'], ['A-3.percent-2', '£80', 'invalid'], ['A-1.order-1', '−5', 'correct'], ['A-1.order-1', '5', 'wrong'],
  ['A-7.fractions-2', '1 5/7', 'correct'], ['A-7.fractions-2', '7/12', 'wrong'], ['A-9.median-2', '10.5', 'correct'], ['A-9.median-2', '21/2', 'correct'],
  ['A-10.triangles-1', '56°', 'correct'], ['A-10.triangles-1', '62', 'wrong'], ['A-12.special-1', '7√2', 'correct'], ['A-12.special-1', '7sqrt2', 'correct'],
  ['A-12.special-2', '5√3', 'correct'], ['A-12.special-2', '10√3', 'wrong'], ['A-13.parts-1', '6π', 'correct'], ['A-13.parts-1', '6pi', 'correct'], ['A-13.parts-2', '33π', 'correct'],
  ['A-13.shaded-1', '64 − 16π', 'correct'], ['A-13.shaded-1', '64-16pi', 'correct'], ['A-13.shaded-1', '16(4-π)', 'correct'], ['A-13.shaded-2', '9π', 'correct'], ['A-13.shaded-2', '27π', 'wrong'],
  ['A-14.reflections-2', '(8, 3)', 'correct'], ['A-14.reflections-2', '8,3', 'correct'], ['A-14.symmetry-1', '(-2, 5)', 'correct'], ['A-14.symmetry-1', '(2, -5)', 'wrong'], ['A-14.symmetry-2', '(5, 0)', 'correct'],
  ['A-15.probability-1', '5/14', 'correct'], ['A-15.probability-1', '20/56', 'correct'], ['A-15.probability-1', '25/64', 'wrong'], ['A-T1-2', '9 cm', 'invalid'], ['A-10.algebra-1', 'x = 50', 'correct'],
];
const byId = Object.fromEntries(DIAG_ITEMS.map(it => [it.id, it]));
for (const [id, typed, want] of TYPED) {
  if (!byId[id]) { fail('No item', id); continue; }
  const r = Engine.check(typed, byId[id].part);
  if (r.status !== want) fail('Typed', id, JSON.stringify(typed), 'gave', r.status, r.msg || '', '(wanted', want + ')');
}
console.log(`${DIAG_ITEMS.length} items, ${TYPED.length} typed checks, ${bad} problems`);

if (process.argv.includes('sim')) {
  // the same rules as plan() and report() in index.html
  const model = DiagModel.create(smap, sw, { n: 60000, rb: true });
  const topicOf = id => SK[id].topic === 'F' ? id : SK[id].topic;
  const run = knows => {
    const R = [];
    for (const sec of DIAG_SECTIONS) {
      const mine = [];
      while (mine.length < sec.cap) {
        const post = DiagModel.posterior(model, R), asked = new Set(mine.map(r => topicOf(r.skill))), sk = new Set(mine.map(r => r.skill));
        const avail = id => R.filter(r => r.skill === id).length < 2, must = sec.skills.filter(id => !asked.has(topicOf(id)));
        let p = null;
        if (!must.length && mine.length < Math.min(sec.cap, Math.ceil(sec.skills.length / 2))) p = DiagModel.next(model, post, sec.skills.filter(id => !sk.has(id)), avail, null, [0, 1]);
        p = p || DiagModel.next(model, post, sec.skills, avail, must);
        if (!p) break;
        const r = { skill: p.skill, result: knows(p.skill) ? 'right' : 'dk' }; mine.push(r); R.push(r);
      }
    }
    const post = DiagModel.posterior(model, R), direct = {};
    R.forEach(r => (direct[r.skill] = direct[r.skill] || []).push(r.result));
    const P = id => { let p = post[model.ix[id]]; const d = direct[id]; if (d && d.every(x => x === 'right')) p = Math.max(p, .8); else if (d && d.every(x => x !== 'right')) p = Math.min(p, .3); return p; };
    const weak = new Set(model.ids.filter(id => direct[id] ? P(id) < .75 : P(id) <= .35));
    const val = id => model.val[model.ix[id]];
    const top = [...weak].filter(id => !SK[id].needs.some(n => weak.has(n))).sort((a, b) => (1 - P(b)) * val(b) - (1 - P(a)) * val(a)).slice(0, 3);
    return { n: R.length, weak, top };
  };
  const below = id => { const s = new Set([id]); let g = true; while (g) { g = false; for (const k of smap.skills) if (!s.has(k.id) && k.needs.some(n => s.has(n))) { s.add(k.id); g = true; } } return s; };
  const show = (name, knows) => { const r = run(knows), truth = model.ids.filter(id => !knows(id)); console.log(`${name}: ${r.n} questions, ${r.weak.size} weak (really ${truth.length}), agree on ${model.ids.filter(id => r.weak.has(id) === !knows(id)).length}/72; top: ${r.top.map(i => SK[i].name).join(' | ') || 'none'}`); return r; };
  if (show('Knows everything', () => true).weak.size) fail('A perfect student was given weak skills');
  show('Knows nothing', () => false);
  for (const id of ['T1', 'T2', '2.calc', '4.primes', '6.two', '7.identities', '10.triangles', '12.pythagoras', '13.parts', '15.choices']) { const b = below(id); show(`Weak at ${SK[id].name} and all that needs it`, k => !b.has(k)); }
  show('No geometry', id => !(+SK[id].topic >= 10 && +SK[id].topic <= 14));
  show('Basics only', id => sw.skills[id].level <= 2);
}
process.exit(bad ? 1 : 0);
