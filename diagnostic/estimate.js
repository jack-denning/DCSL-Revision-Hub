/* Diagnostic model: estimates how likely a student is to be secure in each skill, and picks the next question.

   It works with many imagined students ("particles") generated from the skill map, where a student usually
   only knows a skill if they know what it needs first. Each answer reweights the particles, so one answer
   tells us about the skill itself and about the skills linked to it. The same seed is used every time,
   so a student's estimates can be rebuilt from their stored answers alone. */
const DiagModel = (function () {
  const SET = {
    n: 20000, seed: 20261205,
    mix: [0.55, 0.78, 0.93],   // how likely a student is to know a skill whose prerequisites they know (weak, average, strong)
    nopre: 0.12,               // ... and one whose prerequisites they don't
    slip: 0.10, guess: 0.03,   // right answer despite not knowing (guess); wrong answer despite knowing (slip)
    dkSlip: 0.02,              // "Don't know" despite knowing
    lo: 0.15, hi: 0.95,        // a skill still needs asking while its chance is between these
    secure: 0.75, notyet: 0.35 // verdicts: at least 'secure' = Secure, at most 'notyet' = Not yet, between = Shaky
  };

  function mulberry32(a) {
    return function () {
      a |= 0; a = a + 0x6D2B79F5 | 0;
      let t = Math.imul(a ^ a >>> 15, 1 | a);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }

  // opts (optional): { n: number of particles, rb: true } — rb turns on Rao-Blackwell estimates (below).
  function create(skillMap, skillWeights, opts) {
    opts = opts || {};
    const N = opts.n || SET.n;
    const skills = skillMap.skills;
    const ids = skills.map(s => s.id), K = ids.length;
    const ix = Object.fromEntries(ids.map((id, k) => [id, k]));
    const needs = skills.map(s => s.needs.map(n => ix[n]));
    const W = skillWeights.skills;
    const val = ids.map(id => W[id].direct + 0.5 * W[id].supports);
    const order = ids.map((id, k) => k).sort((a, b) => W[ids[a]].level - W[ids[b]].level);
    const rnd = mulberry32(SET.seed);
    const parts = new Uint8Array(N * K), mixOf = new Float32Array(N);
    for (let i = 0; i < N; i++) {
      const p = SET.mix[Math.floor(rnd() * SET.mix.length)];
      mixOf[i] = p;
      const base = i * K;
      for (const k of order) {
        let ok = true;
        for (const a of needs[k]) if (!parts[base + a]) { ok = false; break; }
        parts[base + k] = rnd() < (ok ? p : SET.nopre) ? 1 : 0;
      }
    }
    const level = ids.map(id => W[id].level);
    // children, for finding the skills that sit below an answered one
    const kids = ids.map(() => []);
    needs.forEach((ns, k) => ns.forEach(a => kids[a].push(k)));
    return { ids, ix, K, N, needs, kids, val, level, parts, mixOf, rb: !!opts.rb, names: Object.fromEntries(skills.map(s => [s.id, s.name])) };
  }

  // likelihood of an outcome for a particle that does (1) or doesn't (0) know the skill
  function like(outcome, knows) {
    switch (outcome) {
      case 'right': return knows ? 1 - SET.slip : SET.guess;
      case 'wrong': return knows ? SET.slip : 1 - SET.guess;
      case 'dk': return knows ? SET.dkSlip : 1;
      case 'partial': return knows ? 0.5 : 0.2;   // e.g. right value but not fully factorised
      default: return 1;
    }
  }

  // responses: [{ skill, result }] -> chance of being secure in each skill (array by skill index)
  // With rb, a skill that wasn't answered and isn't needed by any answered skill is estimated from each particle's
  // chance of knowing it given its prerequisites, not from the particle's single 0/1 draw. The answers can't depend
  // on that draw, so this is the same estimate with far less noise: with many skills and answers only a few particles
  // keep any weight, and their draws for untouched skills would otherwise decide the verdict by chance.
  function posterior(m, responses) {
    const n = m.N || SET.n, K = m.K, w = new Float64Array(n).fill(1);
    for (const r of responses) {
      const k = m.ix[r.skill];
      if (k === undefined) continue;
      const l1 = like(r.result, 1), l0 = like(r.result, 0);
      let max = 0;
      for (let i = 0; i < n; i++) { w[i] *= m.parts[i * K + k] ? l1 : l0; if (w[i] > max) max = w[i]; }
      if (max > 0) for (let i = 0; i < n; i++) w[i] /= max;
    }
    const post = new Float64Array(K);
    // skills whose draw the answers depend on: the answered skills and everything they need
    const tied = new Uint8Array(K);
    if (m.rb) {
      const stack = [];
      for (const r of responses) { const k = m.ix[r.skill]; if (k !== undefined && !tied[k]) { tied[k] = 1; stack.push(k); } }
      while (stack.length) for (const a of m.needs[stack.pop()]) if (!tied[a]) { tied[a] = 1; stack.push(a); }
    }
    let tot = 0;
    for (let i = 0; i < n; i++) {
      const wi = w[i]; if (!wi) continue; tot += wi;
      const base = i * K;
      for (let k = 0; k < K; k++) {
        if (!m.rb || tied[k]) { if (m.parts[base + k]) post[k] += wi; continue; }
        let ok = true;
        for (const a of m.needs[k]) if (!m.parts[base + a]) { ok = false; break; }
        post[k] += wi * (ok ? m.mixOf[i] : SET.nopre);
      }
    }
    for (let k = 0; k < K; k++) post[k] /= tot;
    return post;
  }

  // pick the next skill to ask about: the most uncertain AND important skill that still has a question available
  // 'must' (optional) is a list of skills to choose from first, regardless of how sure we are: used so that
  // every topic in a section gets at least one direct question.
  function next(m, post, candidates, available, must, bounds) {
    const lo = bounds ? bounds[0] : SET.lo, hi = bounds ? bounds[1] : SET.hi;
    if (must && must.length) {
      // the most advanced skill in an untested topic: a right answer there also says most about its prerequisites
      const opts = must.filter(available).sort((a, b) => m.level[m.ix[b]] - m.level[m.ix[a]] || m.val[m.ix[b]] - m.val[m.ix[a]]);
      if (opts.length) { const k = m.ix[opts[0]]; return { skill: opts[0], score: 0, p: post[k], val: m.val[k], why: 'first question on this topic' }; }
    }
    let best = null;
    for (const id of candidates) {
      const k = m.ix[id], p = post[k];
      if (!(p > lo && p < hi) || !available(id)) continue;
      const score = p * (1 - p) * (m.val[k] + 1);
      if (!best || score > best.score) best = { skill: id, score, p, val: m.val[k], why: 'most uncertain and important' };
    }
    return best;
  }

  function verdict(p) { return p >= SET.secure ? 'secure' : p <= SET.notyet ? 'notyet' : 'shaky'; }

  return { SET, create, posterior, next, verdict };
})();
if (typeof module !== 'undefined') module.exports = DiagModel;
