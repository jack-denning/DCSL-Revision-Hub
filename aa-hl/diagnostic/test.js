// Checks the AA HL diagnostic question bank.  Run from the repository folder:  node aa-hl/diagnostic/test.js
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
  for (const v of DIAG_VERSIONS) for (const s of sec.skills.concat(sec.core, sec.found)) {
    const n = DIAG_ITEMS.filter(it => it.v === v && it.skill === s).length;
    if (n < 2) { bad++; console.log(`Version ${v} has ${n} item(s) for ${s}`); }
  }
  console.log(`${sec.name}: ${DIAG_ITEMS.filter(it => sec.skills.concat(sec.core, sec.found).includes(it.skill)).length} questions`);
}
for (const it of DIAG_ITEMS) for (const w of it.part.wrong || []) {
  const r = Engine.check(w.v, it.part);
  if (r.status === 'correct') { bad++; console.log('Wrong answer accepted', it.id, w.v); }
}
// other ways a student might type the same answer
const ALSO = {
  'A-H1.counting-1': ['5!*3!'], 'A-H2.arithmetic-1': ['0.5 - 2.5i', '(1-5i)/2'], 'A-H2.equations-1': ['2-3i, 2+3i'],
  'A-H3.polar-1': ['2cis(2π/3)'], 'A-H3.demoivre-2': ['2cis(-π/2), 2cis(π/6), 2cis(5π/6)'],
  'A-H8.compound-1': ['(√6+√2)/4'], 'A-H9.basics-2': ['(2/3, -1/3, 2/3)', '(2i - j + 2k)/3'],
  'A-H10.equations-1': ['r = (5,1,2) + t(-3,-2,1)'],
  'A-H10.equations-2': ['r = (3,-4,4) + λ(-2,1,-4)'], 'A-H11.planes-1': ['6x + 8y + 2z = 14', 'r·(3,4,1) = 7'],
  'A-H11.vector-1': ['4i - 5j - 6k'], 'A-H16.homogeneous-1': ['y/x = ln x + C', 'y = x(ln(x) + C)'],
  'A-H16.integrating-2': ['y = Ce^x + e^(2x)'], 'A-H16.separable-2': ['arctan(y) = x²/2 + C'],
  'A-H14.partial-1': ['2ln|x-1| + 3ln|x+2| + C'], 'A-H5.factor-2': ['(x+2)(x-1)(x-3)'], 'A-H3.conjugate-2': ['(z²-2z+5)(z²+1)'],
  'A-H13.rates-1': ['4π', '12.6'], 'A-H15.yvolumes-1': ['7.5π'], 'A-H14.parts-1': ['(1/4)e^(2x)(2x - 1) + C']
};
for (const [id, forms] of Object.entries(ALSO)) {
  const it = DIAG_ITEMS.find(x => x.id === id);
  if (!it) { bad++; console.log('No item', id); continue; }
  for (const f of forms) {
    const r = Engine.check(f, it.part);
    if (r.status !== 'correct') { bad++; console.log('Other form not accepted', id, JSON.stringify(f), r.status, r.msg || ''); }
  }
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
