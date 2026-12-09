// Checks the 0580 exam papers.  Run from the repository folder:  node 0580/exam/test.js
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
// Mock papers leave out Topic 16 (differentiation)
for (const p of EXAM_PAPERS.filter(p => p.set === 'mock')) for (const q of p.questions) for (const pt of q.parts)
  if (pt.skill.startsWith('16.')) { bad++; console.log('Mock paper uses Topic 16', p.id, q.n + pt.l); }
// Paper 2 parts must not need a calculator: no answer that is only accepted to 3 s.f.
for (const p of EXAM_PAPERS.filter(p => !p.calc)) for (const q of p.questions) for (const pt of q.parts)
  if (pt.type === 'sf' || pt.type === 'deg' || pt.type === 'money') { bad++; console.log('Calculator-style answer on a non-calculator paper', p.id, q.n + pt.l); }
// how students might type answers: [paper, question+part, typed, expected status]
const TYPED = [
  ['P2A', '2', '2² × 3² × 7', 'correct'], ['P2A', '2', '252', 'partial'], ['P2A', '6', '3 7/10', 'wrong'], ['P2A', '6', '1 7/10', 'correct'], ['P2A', '6', '17/10', 'correct'],
  ['P2A', '5', '1.5 × 10^-2', 'correct'], ['P2A', '5', '0.015', 'partial'],
  ['P2A', '8a', '4x² − 20x + 25', 'correct'], ['P2A', '8a', '4x²+25', 'wrong'], ['P2A', '8b', '(x+3)(2x-5)', 'correct'], ['P2A', '8c', 'x/(x+4)', 'correct'],
  ['P2A', '9a', 'r = √(3V/(πh))', 'correct'], ['P2A', '9b', '(3, -1)', 'correct'], ['P2A', '10a', 'x = 3, x = -5', 'correct'],
  ['P2A', '11a', '3√2', 'correct'], ['P2A', '11b', '12 − 6√3', 'correct'], ['P2A', '13c', 'y = 0.5x - 3', 'correct'], ['P2A', '13c', 'x - 2y = 6', 'correct'],
  ['P2A', '14c', '-1/3a + 1/6c', 'correct'], ['P2A', '14c', 'c/6 - a/3', 'correct'], ['P2A', '15a', '(-3, 1), (-6, 1), (-3, 3)', 'correct'],
  ['P2A', '18b', '60, 120', 'correct'], ['P2A', '18b', '60', 'partial'], ['P2A', '20b', '(1, 5), (3, 1)', 'correct'],
  ['P4A', '1b', '678.84', 'correct'], ['P4A', '1b', '678.85', 'correct'], ['P4A', '6b', '3.14, -0.64', 'correct'], ['P4A', '6c', '(a+2y)/(y-1)', 'correct'],
  ['P4A', '10a', '11.8', 'correct'], ['P4A', '11', '146.3, 326.3', 'correct'], ['P4A', '19a', 'y = -3/2x + 4', 'correct'], ['P4A', '19a', '3x + 2y = 8', 'correct'],
  ['P4A', '19c', '(1.85, 1.23)', 'correct'],
  ['M2A', '13c', 'y = -4/3x - 2', 'correct'], ['M2A', '14b', '0.4a + 0.6b', 'correct'], ['M4A', '1b', '918.37', 'correct'], ['M4A', '7', '(4, 7), (-1, 2)', 'correct'],
];
const find = (id, ql) => { const p = EXAM_PAPERS.find(x => x.id === id); for (const q of p.questions) for (const pt of q.parts) if (q.n + pt.l === ql) return pt; };
for (const [id, ql, typed, want] of TYPED) {
  const pt = find(id, ql);
  if (!pt) { bad++; console.log('No part', id, ql); continue; }
  const r = Engine.check(typed, pt.part);
  if (r.status !== want) { bad++; console.log('Typed', id, ql, JSON.stringify(typed), 'gave', r.status, r.msg || '', '(wanted', want + ')', '| answer', JSON.stringify(pt.part.a)); }
}
console.log(bad ? `${bad} problems` : 'all good');
process.exit(bad ? 1 : 0);
