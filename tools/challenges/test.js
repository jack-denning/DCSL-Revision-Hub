// Checks the Challenge tabs.  Run from the repository folder:  node tools/challenges/test.js
// Every topic has a challenge, and every auto-marked part accepts its own answer (also typed with ² and ³).
const path = require('path');
const Engine = require('../../shared/engine.js');
const R = path.join(__dirname, '..', '..');
const HUBS = [['0606', '.', []], ['AA SL', 'aa-sl', ['4B']], ['AA HL', 'aa-hl', []], ['0580', '0580', []]];
const sup = { 2: '²', 3: '³' };
let bad = 0, total = 0;
for (const [name, dir, skip] of HUBS) {
  let C;
  try { ({ CHALLENGES: C } = require(path.join(R, dir, 'challenges.js'))); } catch (e) { console.log(name + ': no challenges.js yet'); bad++; continue; }
  const fs = require('fs');
  const src = fs.readFileSync(path.join(R, dir, 'topics.js'), 'utf8').replace(/\bconst\s+/g, 'var ');
  const T = new Function(src + '; return TOPICS;')();
  for (const t of T) if (!skip.includes(t.id) && !C[t.id]) { bad++; console.log(name, 'no challenge for topic', t.id); }
  let parts = 0;
  for (const [id, ch] of Object.entries(C)) {
    if (!T.some(t => t.id === id)) { bad++; console.log(name, 'challenge for unknown topic', id); }
    for (const q of ch.qs) for (const p of q.parts) {
      parts++;
      if (p.t === 'self') { if (!p.show) { bad++; console.log(name, id, p.l, 'self part without a model answer'); } continue; }
      let input = p.t === 'fill' ? p.slots.map(s => s.a) : p.t === 'choice' ? String(p.a) : Array.isArray(p.a) ? p.a.join(', ') : p.a;
      if (p.plusC) input += ' + C';
      const r = Engine.check(input, p);
      if (r.status !== 'correct') { bad++; console.log(name, id, p.l, 'own answer not accepted:', r.status, r.msg || ''); }
      if (p.t === 'expr' && /\^\d/.test(p.a)) {
        let typed = p.a.replace(/\^(\d)/g, (m, d) => sup[d] || m);
        if (p.plusC) typed += ' + C';
        const r2 = Engine.check(typed, p);
        if (r2.status !== 'correct') { bad++; console.log(name, id, p.l, 'typed form not accepted:', JSON.stringify(typed), r2.status); }
      }
    }
  }
  total += parts;
  console.log(`${name}: ${Object.keys(C).length} challenges, ${parts} parts`);
}
console.log(bad ? `${bad} problems` : `all good (${total} parts)`);
process.exit(bad ? 1 : 0);
