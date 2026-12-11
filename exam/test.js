// Checks the exam papers.  Run from the repository folder:  node exam/test.js
// Every part accepts its own answer, tests a real skill, and each paper adds up to its total.
const fs = require('fs');
const Engine = require('../shared/engine.js');
const { EXAM_PAPERS, EXAM_TYPING } = require('./papers.js');
const skills = new Set(JSON.parse(fs.readFileSync(__dirname + '/../diagnostic/skill-map.json')).skills.map(s => s.id));
let bad = 0;
for (const p of EXAM_PAPERS) {
  let total = 0, parts = 0;
  const byTopic = {};
  for (const q of p.questions) for (const pt of q.parts) {
    parts++; total += pt.marks;
    if (!skills.has(pt.skill)) { bad++; console.log('Unknown skill', p.id, q.n, pt.l, pt.skill); }
    const t = pt.skill.replace(/[a-z]\d?$/, '').replace(/^(\d\d)[a-z]$/, '$1');
    byTopic[t] = (byTopic[t] || 0) + pt.marks;
    let input = pt.part.t === 'fill' ? pt.part.slots.map(s => s.a) : pt.part.t === 'choice' ? String(pt.part.a) : Array.isArray(pt.part.a) ? pt.part.a.join(', ') : pt.part.a;
    if (pt.part.plusC) input += ' + c';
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
// mock papers leave out differentiation, integration and kinematics (14a-14d), and every typing hint exists
for (const p of EXAM_PAPERS) for (const q of p.questions) for (const pt of q.parts) {
  if (p.set === 'mock' && /^14/.test(pt.skill)) { bad++; console.log('Left-out topic in a mock paper', p.id, q.n + pt.l, pt.skill); }
  if (pt.type && !(pt.type in EXAM_TYPING)) { bad++; console.log('Unknown typing hint', p.id, q.n + pt.l, pt.type); }
}
console.log(bad ? `${bad} problems` : 'all good');
process.exit(bad ? 1 : 0);
