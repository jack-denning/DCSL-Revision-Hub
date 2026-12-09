// Checks the AA SL diagnostic question bank.  Run from the repository folder:  node aa-sl/diagnostic/test.js
// Every item must accept its own answer, test a real skill, and every version needs two items per skill
// in each section that has questions.
const fs = require('fs');
const Engine = require('../../shared/engine.js');
const { DIAG_VERSIONS, DIAG_SECTIONS, DIAG_ITEMS } = require('./items.js');
const skills = new Set(JSON.parse(fs.readFileSync(__dirname + '/skill-map.json')).skills.map(s => s.id));
let bad = 0;
const ids = new Set();
for (const it of DIAG_ITEMS) {
  if (ids.has(it.id)) { bad++; console.log('Duplicate id', it.id); }
  ids.add(it.id);
  if (!skills.has(it.skill)) { bad++; console.log('Unknown skill', it.id, it.skill); }
  let input = Array.isArray(it.part.a) ? it.part.a.join(', ') : it.part.a;
  if (it.part.plusC) input += ' + C';
  const r = Engine.check(input, it.part);
  if (r.status !== 'correct') { bad++; console.log('Own answer not accepted', it.id, r.status, r.msg || ''); }
}
for (const sec of DIAG_SECTIONS) {
  if (!DIAG_ITEMS.some(it => sec.skills.includes(it.skill))) { console.log(`${sec.name}: no questions yet`); continue; }
  for (const v of DIAG_VERSIONS) for (const s of sec.skills.concat(sec.found)) {
    const n = DIAG_ITEMS.filter(it => it.v === v && it.skill === s).length;
    if (n < 2) { bad++; console.log(`Version ${v} has ${n} item(s) for ${s}`); }
  }
  console.log(`${sec.name}: ${DIAG_ITEMS.filter(it => sec.skills.concat(sec.found).includes(it.skill)).length} questions`);
}
const sup = { 2: '²', 3: '³' };
for (const it of DIAG_ITEMS) {
  if (it.part.t !== 'expr' || !/\^\d/.test(it.part.a)) continue;
  let typed = it.part.a.replace(/\^(\d)/g, (m, d) => sup[d] || m);
  if (it.part.plusC) typed += ' + C';
  const r = Engine.check(typed, it.part);
  if (r.status !== 'correct') { bad++; console.log('Typed form not accepted', it.id, JSON.stringify(typed), r.status, r.msg || ''); }
}
console.log(`${DIAG_ITEMS.length} items, ${bad} problems`);
process.exit(bad ? 1 : 0);
