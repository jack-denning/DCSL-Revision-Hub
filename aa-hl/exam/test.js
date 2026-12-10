// Checks the AA HL exam papers.  Run from the repository folder:  node aa-hl/exam/test.js
// Every part accepts its own answer, tests a real skill, and each paper adds up to its total.
const fs = require('fs');
const Engine = require('../../shared/engine.js');
const { EXAM_PAPERS } = require('./papers.js');
const skills = new Set(JSON.parse(fs.readFileSync(__dirname + '/../diagnostic/skill-map.json')).skills.map(s => s.id));
let bad = 0;
for (const p of EXAM_PAPERS) {
  let total = 0, parts = 0;
  const byTopic = {};
  for (const q of p.questions) for (const pt of q.parts) {
    parts++; total += pt.marks;
    if (!skills.has(pt.skill)) { bad++; console.log('Unknown skill', p.id, q.n, pt.l, pt.skill); }
    const t = pt.skill.split('.')[0];
    byTopic[t] = (byTopic[t] || 0) + pt.marks;
    let input = pt.part.t === 'fill' ? pt.part.slots.map(s => s.a) : pt.part.t === 'choice' ? String(pt.part.a) : Array.isArray(pt.part.a) ? pt.part.a.join(', ') : pt.part.a;
    if (pt.part.plusC) input += ' + C';
    const r = Engine.check(input, pt.part);
    if (r.status !== 'correct') { bad++; console.log('Own answer not accepted', p.id, q.n + pt.l, r.status, r.msg || ''); }
  }
  if (total !== p.total) { bad++; console.log(`${p.id} totals ${total}, not ${p.total}`); }
  console.log(`${p.id}: ${p.questions.length} questions, ${parts} parts, ${total} marks`);
  console.log('   ' + Object.entries(byTopic).sort((a, b) => b[1] - a[1]).map(([t, m]) => `${t}:${m}`).join(' '));
}
// answers typed the way the answer box tidies them (x^2 becomes x²)
const sup = { 2: '²', 3: '³' };
for (const p of EXAM_PAPERS) for (const q of p.questions) for (const pt of q.parts) {
  if (pt.part.t !== 'expr' || !/\^\d/.test(pt.part.a)) continue;
  let typed = pt.part.a.replace(/\^(\d)/g, (m, d) => sup[d] || m);
  if (pt.part.plusC) typed += ' + c';
  const r = Engine.check(typed, pt.part);
  if (r.status !== 'correct') { bad++; console.log('Typed form not accepted', p.id, q.n + pt.l, JSON.stringify(typed), r.status, r.msg || ''); }
}
// listed wrong answers must not be accepted
for (const p of EXAM_PAPERS) for (const q of p.questions) for (const pt of q.parts) for (const w of pt.part.wrong || []) {
  if (Engine.check(w.v, pt.part).status === 'correct') { bad++; console.log('Wrong answer accepted', p.id, q.n + pt.l, w.v); }
}
// mock papers leave out the scheme of work's last two units
const OUT = /^(H9|H10|H11|H16|H17)\.|^H13\.limits$/;
for (const p of EXAM_PAPERS.filter(p => p.set === 'mock')) for (const q of p.questions) for (const pt of q.parts) {
  if (OUT.test(pt.skill)) { bad++; console.log('Left-out topic in a mock paper', p.id, q.n + pt.l, pt.skill); }
}
// other ways a student might type some answers
const ALSO = {
  'P1A 12b': '2cis(-4π/9), 2cis(2π/9), 2cis(8π/9)', 'P1A 13b': 'r = (3, -2, -5) + t(-1, 3, 5)', 'P1A 11e': '(e^x sin x - e^x cos x)/2 + C',
  'P1A 6b': '3π/4, arctan3', 'P2A 12c': '-5x + y + 3z = -6', 'P2A 10b': 'y = 3e^(-x) + x - 1', 'M1A 11c': '2e^(iπ/2), 2e^(-iπ/6), 2e^(-5iπ/6)',
  'M1A 13f': '1<x<3 or x<-1', 'M1A 7b': '0.5 + (√7/2)i, 0.5 - (√7/2)i', 'P3A 1f': '(z² + ((1+√5)/2)z + 1)(z² - ((√5-1)/2)z + 1)', 'M3A 2a': '-k'
};
for (const [where, typed] of Object.entries(ALSO)) {
  const [id, qp] = where.split(' ');
  const p = EXAM_PAPERS.find(x => x.id === id), q = p.questions.find(x => qp.startsWith(String(x.n)) && qp.slice(String(x.n).length) === (x.parts.find(y => qp === x.n + y.l) || {}).l);
  const pt = q && q.parts.find(y => qp === q.n + y.l);
  if (!pt) { bad++; console.log('No part', where); continue; }
  const r = Engine.check(typed, pt.part);
  if (r.status !== 'correct') { bad++; console.log('Other form not accepted', where, JSON.stringify(typed), r.status, r.msg || ''); }
}
console.log(bad ? `${bad} problems` : 'all good');
process.exit(bad ? 1 : 0);
