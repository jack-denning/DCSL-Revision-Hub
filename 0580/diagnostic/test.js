// Checks the 0580 diagnostic question bank.  Run from the repository folder:  node 0580/diagnostic/test.js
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
// how students might type answers: [item id, typed answer, expected status]
const TYPED = [
  ['A-F1-1', '17', 'correct'], ['A-F1-1', '10', 'wrong'], ['A-F1-2', '0.04', 'wrong'],
  ['A-F2-1', '7/20', 'correct'], ['A-F3-1', '4x - 7', 'correct'], ['A-F3-1', '3(2x-5)-2(x-4)', 'partial'],
  ['A-F3-2', '4x(3x-2)', 'correct'], ['A-F3-2', '2x(6x-4)', 'partial'], ['A-F4-1', 'x = -4', 'correct'], ['A-F4-2', '7.5', 'correct'],
  ['A-F5-1', '(1, 5)', 'correct'], ['A-F6-2', '113', 'correct'], ['A-F6-2', '36π', 'correct'],
  ['A-1.types-1', '2^3 × 3^2 × 5', 'correct'], ['A-1.types-1', '2³ × 3² × 5', 'correct'], ['A-1.types-1', '8 × 45', 'partial'],
  ['A-2.rules-1', '2 1/4', 'correct'], ['A-2.rules-1', '2.25', 'correct'], ['A-2.algebra-1', '27x^12/y^6', 'correct'],
  ['A-2.standard-1', '2.4 × 10^4', 'correct'], ['A-2.standard-1', '24000', 'partial'], ['A-2.standard-1', '24 × 10^3', 'partial'],
  ['A-3.fractions-1', '1 1/3', 'correct'], ['A-3.fractions-1', '4/3', 'correct'], ['A-3.fractions-1', '8/6', 'partial'],
  ['A-3.recurring-1', '5/11', 'correct'], ['A-3.recurring-1', '45/99', 'partial'],
  ['A-4.calculator-1', '1.608', 'correct'], ['A-4.calculator-1', '1.61', 'partial'],
  ['A-6.interest-1', '3017.86', 'correct'], ['A-6.growth-1', '9846', 'correct'], ['A-6.growth-1', '7920', 'wrong'],
  ['A-7.simplify-1', '7√3', 'correct'], ['A-7.simplify-1', '√147', 'partial'], ['A-7.simplify-2', '13 + 2√2', 'correct'],
  ['A-7.rationalise-1', '2√6', 'correct'], ['A-7.rationalise-1', '12/√6', 'partial'], ['A-7.rationalise-2', '3 + √5', 'correct'],
  ['A-8.expanding-1', '2x² + 7x − 15', 'correct'], ['A-8.factorising-1', '(3x + 2)(x − 4)', 'correct'], ['A-8.factorising-1', '(x-4)(3x+2)', 'correct'],
  ['A-8.factorising-2', '(2a-b)(x+3y)', 'correct'], ['A-8.fractions-2', '(5x+1)/((x+2)(x-1))', 'correct'],
  ['A-9.simultaneous-1', '(3, -2.5)', 'correct'], ['A-9.subject-1', 'x = (5y+2)/3', 'correct'], ['A-9.subject-2', '(c+3)/(b-a)', 'correct'], ['A-9.subject-2', '-(c+3)/(a-b)', 'correct'],
  ['A-10.factorising-1', 'x = 7, x = -4', 'correct'], ['A-10.factorising-1', '-4, 7', 'correct'], ['A-10.square-1', '(x-4)^2-11', 'correct'], ['A-10.square-1', 'x^2-8x+5', 'partial'],
  ['A-10.square-2', '-3 ± √11', 'correct'], ['A-10.formula-1', '2.59, -0.26', 'correct'], ['A-10.formula-1', '2.6, -0.3', 'partial'],
  ['A-10.nonlinear-1', '(-4, -3), (3, 4)', 'correct'], ['A-11.numberline-1', '-1, 0, 1, 2, 3, 4', 'correct'],
  ['A-11.solving-1', 'x <= -4', 'correct'], ['A-11.solving-1', 'x ⩽ -4', 'correct'], ['A-11.solving-1', 'x >= -4', 'wrong'],
  ['A-12.linear-1', '4n + 3', 'correct'], ['A-12.nonlinear-2', '3 × 2^(n-1)', 'correct'], ['A-12.nonlinear-2', '1.5 × 2^n', 'correct'],
  ['A-15.tables-2', 'y = 2x - 2', 'correct'], ['A-15.sketching-2', 'y = 4', 'correct'],
  ['A-16.differentiating-1', '12x² − 10x + 7', 'correct'], ['A-16.tangents-2', 'y = 5x - 2', 'correct'], ['A-16.turning-2', '(-2, 21), (2, -11)', 'correct'],
  ['A-17.inverse-1', '(3x-5)/2', 'correct'], ['A-17.composite-1', '2x^2-3', 'correct'], ['A-17.composite-1', '(2x-3)^2', 'wrong'],
  ['A-18.perpendicular-1', 'y = -0.25x + 3', 'correct'], ['A-18.perpendicular-1', 'x + 4y = 12', 'correct'], ['A-18.perpendicular-2', 'y = 2x - 1', 'correct'],
  ['A-19.bearings-1', '244', 'correct'], ['A-19.bearings-1', '244°', 'correct'],
  ['A-23.circles-1', '4π', 'correct'], ['A-23.circles-1', '12.6', 'partial'], ['A-24.prisms-1', '534', 'correct'],
  ['A-25.exact-2', '4√3', 'correct'], ['A-25.sohcahtoa-1', '36.9', 'correct'], ['A-26.graphs-1', '23.6, 156.4', 'correct'], ['A-26.graphs-2', '120, 240', 'correct'],
  ['A-28.describing-2', '(-3, 4)', 'correct'], ['A-29.column-1', '(9, -14)', 'correct'], ['A-29.column-1', '9i - 14j', 'correct'],
  ['A-29.geometry-1', '½a + ½b', 'correct'], ['A-29.geometry-1', '(a+b)/2', 'correct'], ['A-29.geometry-2', '0.75a + 0.25b', 'correct'],
  ['A-30.combined-2', '15/28', 'correct'], ['A-30.combined-2', '15/56', 'wrong'], ['A-31.averages-2', '18', 'correct'],
];
const byId = Object.fromEntries(DIAG_ITEMS.map(it => [it.id, it]));
for (const [id, typed, want] of TYPED) {
  if (!byId[id]) { bad++; console.log('No item', id); continue; }
  const r = Engine.check(typed, byId[id].part);
  if (r.status !== want) { bad++; console.log('Typed', id, JSON.stringify(typed), 'gave', r.status, r.msg || '', '(wanted', want + ')'); }
}
console.log(`${DIAG_ITEMS.length} items, ${TYPED.length} typed checks, ${bad} problems`);
process.exit(bad ? 1 : 0);
