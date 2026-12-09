/* ===== Answer-checking engine ===== */
const Engine = (() => {
  const FN = {
    sqrt: Math.sqrt, cbrt: Math.cbrt, ln: Math.log, log: Math.log10, lg: Math.log10,
    exp: Math.exp, abs: Math.abs,
    sin: Math.sin, cos: Math.cos, tan: Math.tan,
    sec: v => 1 / Math.cos(v), cosec: v => 1 / Math.sin(v), csc: v => 1 / Math.sin(v), cot: v => 1 / Math.tan(v),
    // AA HL: inverse trig functions, and cis θ = cos θ + i sin θ (only meaningful for complex answers)
    arcsin: Math.asin, arccos: Math.acos, arctan: Math.atan, cis: () => NaN
  };
  const TRIG = ['sin', 'cos', 'tan', 'sec', 'cosec', 'csc', 'cot'];
  const VARS = ['x', 'y', 'p', 'q', 't', 'i', 'j', 'a', 'b'];
  // longest first, so "tan" is not read as t·a·n and "cosec" not as cos·e·c
  const WORDS = ['sqrt', 'cbrt', 'exp', 'abs', 'log', 'lg', 'ln', 'pi', 'e', 'arcsin', 'arccos', 'arctan', 'cis', ...TRIG, ...VARS].sort((a, b) => b.length - a.length);
  const LONGWORDS = WORDS.filter(w => w.length > 1);
  // Other letters a part may use (its "vars", e.g. ['T', 'l', 'g'] or ['u_n', 'u_1']), set while that part is read.
  // A letter matches either case unless both cases are listed (or the other case is e); u_1 needs the underscore.
  let EXTRA = null;
  function withVars(vars, fn) {
    const extra = (vars || []).filter(v => !VARS.includes(v));
    if (!extra.length) return fn();
    const map = {};
    for (const v of extra) {
      map[v] = v;
      if (v.length === 1) for (const o of [v.toLowerCase(), v.toUpperCase()]) if (o !== v && !(vars || []).includes(o) && o !== 'e' && !map[o]) map[o] = v;
    }
    const was = EXTRA; EXTRA = map;
    try { return fn(); } finally { EXTRA = was; }
  }

  const SUP = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-' };
  class ReadError extends Error {}
  const err = m => new ReadError(m);

  function normalise(s) {
    return String(s)
      .replace(/[−–—]/g, '-').replace(/[×·∙]/g, '*').replace(/÷/g, '/')
      // mixed numbers: 2 3/4 means 2 + 3/4 (a whole number, a space, then a fraction)
      .replace(/(^|[\s=(,+\-*<>])(\d+)\s+(\d+)\s*\/\s*(\d+)(?![\d.])/g, '$1($2+$3/$4)')
      // superscripts typed or tidied in the box: x², x⁻¹, 2¹⁰
      .replace(/⁻?[⁰¹²³⁴⁵⁶⁷⁸⁹]+/g, m => '^(' + [...m].map(c => SUP[c]).join('') + ')').replace(/⁻/g, '^-')
      .replace(/½/g, '(1/2)').replace(/⅓/g, '(1/3)').replace(/¼/g, '(1/4)').replace(/⅔/g, '(2/3)').replace(/¾/g, '(3/4)')
      .replace(/√/g, 'sqrt').replace(/∛/g, 'cbrt').replace(/π/g, 'pi')
      .replace(/₀/g, '_0').replace(/₁/g, '_1').replace(/₂/g, '_2').replace(/₃/g, '_3').replace(/₄/g, '_4')
      .replace(/₅/g, '_5').replace(/₆/g, '_6').replace(/₇/g, '_7').replace(/₈/g, '_8').replace(/₉/g, '_9')
      .replace(/\*\*/g, '^')
      .replace(/(^|[^a-z])(sin|cos|tan)\s*\^\s*(\(\s*-\s*1\s*\)|-\s*1(?![\d.]))/gi, '$1arc$2')
      .replace(/[⩽≤]/g, '<=').replace(/[⩾≥]/g, '>=').replace(/≠|=\/=|<>/g, '!=')
      .replace(/=</g, '<=').replace(/=>/g, '>=')
      .replace(/\+\/-|\+-/g, '±')
      .replace(/°|\bdegrees?\b/g, '')
      .trim();
  }

  function tokenize(s) {
    const t = []; let i = 0;
    while (i < s.length) {
      const c = s[i];
      if (/\s/.test(c)) { i++; continue; }
      const sp = i > 0 && /\s/.test(s[i - 1]);
      if (/[0-9.]/.test(c)) {
        let j = i; while (j < s.length && /[0-9.]/.test(s[j])) j++;
        const str = s.slice(i, j);
        if ((str.match(/\./g) || []).length > 1 || str === '.') throw err(`I can't read the number "${str}".`);
        t.push({ k: 'num', v: parseFloat(str), s: str, sp }); i = j; continue;
      }
      if (/[a-z]/i.test(c)) {
        let j = i; while (j < s.length && /[a-z]/i.test(s[j])) j++;
        let w = s.slice(i, j).toLowerCase(); let first = true;
        while (w.length) {
          if (EXTRA && !LONGWORDS.some(W => w.startsWith(W))) {
            const c0 = s[j - w.length], sub = w.length === 1 && s[j] === '_' && s[j + 1] ? c0 + '_' + s[j + 1] : null;
            if (sub && EXTRA[sub]) { t.push({ k: 'var', v: EXTRA[sub], sp: first ? sp : false }); j += 2; w = ''; break; }
            if (EXTRA[c0]) { t.push({ k: 'var', v: EXTRA[c0], sp: first ? sp : false }); w = w.slice(1); first = false; continue; }
          }
          const m = WORDS.find(W => w.startsWith(W));
          if (!m) throw err(`I don't recognise "${s.slice(i, j)}".`);
          const k = VARS.includes(m) ? 'var' : (m === 'e' || m === 'pi') ? 'const' : 'fn';
          // log written with a base: log_2(8), log_2 8 or log2(8)
          if (m === 'log' && w.length === 3 && (s[j] === '_' || /[0-9]/.test(s[j] || ''))) {
            t.push({ k: 'fn', v: 'logb', sp: first ? sp : false });
            if (s[j] === '_') j++;
            // read the base: a number or a single letter
            let b = j;
            if (/[0-9]/.test(s[b] || '')) { while (b < s.length && /[0-9.]/.test(s[b])) b++; t.push({ k: 'num', v: parseFloat(s.slice(j, b)), s: s.slice(j, b), sp: false, base: true }); }
            else if (s[b] === 'e') { b++; t.push({ k: 'const', v: 'e', sp: false, base: true }); }
            else if (/[a-z]/i.test(s[b] || '')) { const L = s[b].toLowerCase(); if (!VARS.includes(L)) throw err(`I can't use "${s[b]}" as a base.`); b++; t.push({ k: 'var', v: L, sp: false, base: true }); }
            else throw err('Put the base straight after log, e.g. log_2(8).');
            j = b; w = ''; break;
          }
          t.push({ k, v: m, sp: first ? sp : false });
          w = w.slice(m.length); first = false;
        }
        i = j; continue;
      }
      if (c === '!' && s[i + 1] !== '=') { t.push({ k: 'op', v: '!', sp }); i++; continue; }
      if ('+-*/^()|[]{}'.includes(c)) {
        let k = c; if ('[{'.includes(c)) k = '('; if (']}'.includes(c)) k = ')';
        t.push({ k: 'op', v: k, sp }); i++; continue;
      }
      if (c === '_') throw err('Use "_" only for the base of a log, e.g. log_2(8).');
      if (c === '±') throw err('Use ± only when listing answers, e.g. x = ±4.');
      if (c === '=') throw err('Too many "=" signs.');
      throw err(`I can't read "${c}".`);
    }
    return t;
  }

  function parse(str) {
    const T = tokenize(str); let p = 0; let absDepth = 0;
    if (!T.length) throw err('Nothing to read.');
    const peek = () => T[p];
    const next = () => T[p++];
    const isOp = v => peek() && peek().k === 'op' && peek().v === v;
    const expect = v => { if (!isOp(v)) throw err(v === ')' ? 'A bracket is missing ")".' : v === '|' ? 'A modulus sign "|" is missing.' : `Missing "${v}".`); next(); };

    function expr() {
      let a = term();
      while (isOp('+') || isOp('-')) { const o = next().v; const b = term(); a = { t: o, a, b }; }
      return a;
    }
    function startsPrimary() {
      const k = peek(); if (!k) return false;
      if (k.k !== 'op') return true;
      if (k.v === '(') return true;
      if (k.v === '|' && absDepth === 0) return true;
      return false;
    }
    function term() {
      let a = unary();
      for (;;) {
        if (isOp('*') || isOp('/')) { const o = next().v; const b = unary(); a = { t: o, a, b }; }
        else if (startsPrimary()) { const b = power(); a = { t: '*', a, b, imp: true }; }
        else break;
      }
      return a;
    }
    function unary() {
      if (isOp('-')) { next(); return { t: 'neg', a: unary() }; }
      if (isOp('+')) { next(); return unary(); }
      return power();
    }
    function power() {
      let base = primary();
      while (isOp('!')) { next(); base = { t: 'fact', a: base }; }
      if (isOp('^')) {
        next();
        let ex = unary();
        // e^2x is read as e^(2x)
        if (base.t === 'c' && base.v === 'e') {
          while (peek() && !peek().sp && (peek().k === 'var' || (peek().k === 'const' && peek().v === 'pi'))) ex = { t: '*', a: ex, b: primary(), imp: true };
        }
        return { t: '^', a: base, b: ex };
      }
      return base;
    }
    function fnArg() {
      if (isOp('(')) { next(); const a = expr(); expect(')'); return a; }
      if (!peek()) throw err('A log needs something after it.');
      let arg = power();
      while (peek() && (peek().k === 'num' || peek().k === 'var' || peek().k === 'const') && !peek().sp) arg = { t: '*', a: arg, b: power(), imp: true };
      return arg;
    }
    function primary() {
      const k = next();
      if (!k) throw err('Your answer seems to stop too early.');
      if (k.k === 'num') return { t: 'n', v: k.v, s: k.s };
      if (k.k === 'var') return { t: 'v', v: k.v };
      if (k.k === 'const') return { t: 'c', v: k.v };
      if (k.k === 'fn') {
        if (k.v === 'logb') {
          const bt = next();
          const base = bt.k === 'num' ? { t: 'n', v: bt.v, s: bt.s } : bt.k === 'var' ? { t: 'v', v: bt.v } : { t: 'c', v: 'e' };
          return { t: 'lb', b: base, a: fnArg() };
        }
        // sin^2 x means (sin x)^2
        if (TRIG.includes(k.v) && isOp('^')) {
          next(); const ex = unary();
          return { t: '^', a: { t: 'f', f: k.v, a: fnArg() }, b: ex };
        }
        return { t: 'f', f: k.v, a: fnArg() };
      }
      if (k.k === 'op' && k.v === '(') { const a = expr(); expect(')'); return a; }
      if (k.k === 'op' && k.v === '|') { absDepth++; const a = expr(); absDepth--; expect('|'); return { t: 'f', f: 'abs', a }; }
      if (k.k === 'op' && k.v === ')') throw err('There is an extra ")".');
      throw err(`I wasn't expecting "${k.v}" there.`);
    }
    const tree = expr();
    if (p < T.length) {
      const k = T[p];
      throw err(k.v === ')' ? 'There is an extra ")".' : `I wasn't expecting "${k.v}" there.`);
    }
    return tree;
  }

  function pw(b, e) {
    if (b < 0 && !Number.isInteger(e)) {
      for (let q = 3; q <= 15; q += 2) {
        const pq = e * q;
        if (Math.abs(pq - Math.round(pq)) < 1e-9) { const r = Math.pow(-b, e); return Math.round(pq) % 2 ? -r : r; }
      }
      return NaN;
    }
    return Math.pow(b, e);
  }
  function ev(n, env) {
    if (typeof env === 'number') env = { x: env };
    env = env || {};
    switch (n.t) {
      case 'n': return n.v;
      case 'v': return env[n.v] !== undefined ? env[n.v] : NaN;
      case 'c': return n.v === 'e' ? Math.E : Math.PI;
      case '+': return ev(n.a, env) + ev(n.b, env);
      case '-': return ev(n.a, env) - ev(n.b, env);
      case '*': return ev(n.a, env) * ev(n.b, env);
      case '/': return ev(n.a, env) / ev(n.b, env);
      case '^': return pw(ev(n.a, env), ev(n.b, env));
      case 'neg': return -ev(n.a, env);
      case 'f': return FN[n.f](ev(n.a, env));
      case 'fact': { const v = ev(n.a, env); if (!Number.isInteger(v) || v < 0 || v > 170) return NaN; let r = 1; for (let k = 2; k <= v; k++) r *= k; return r; }
      case 'lb': { const b = ev(n.b, env); if (!(b > 0) || b === 1) return NaN; return Math.log(ev(n.a, env)) / Math.log(b); }
    }
    return NaN;
  }
  function varsIn(n, set = new Set()) {
    if (!n) return set;
    if (n.t === 'v') set.add(n.v);
    if (n.a) varsIn(n.a, set); if (n.b) varsIn(n.b, set);
    return set;
  }
  const hasVar = n => varsIn(n).size > 0;

  /* ---- TeX for the "reads as" preview ---- */
  const isSum = n => n.t === '+' || n.t === '-';
  const P = s => `\\left(${s}\\right)`;
  function tex(n) {
    switch (n.t) {
      case 'n': return n.s ?? String(n.v);
      case 'v': return n.v;
      case 'c': return n.v === 'e' ? 'e' : '\\pi';
      case '+': return `${tex(n.a)} + ${n.b.t === 'neg' ? P(tex(n.b)) : tex(n.b)}`;
      case '-': return `${tex(n.a)} - ${isSum(n.b) || n.b.t === 'neg' ? P(tex(n.b)) : tex(n.b)}`;
      case '*': {
        const A = isSum(n.a) ? P(tex(n.a)) : tex(n.a);
        const B = isSum(n.b) || n.b.t === 'neg' ? P(tex(n.b)) : tex(n.b);
        const times = /^[0-9.]/.test(B);
        return A + (times ? ' \\times ' : ' ') + B;
      }
      case '/': return `\\dfrac{${tex(n.a)}}{${tex(n.b)}}`;
      case '^': {
        const atom = n.a.t === 'n' || n.a.t === 'v' || n.a.t === 'c' || (n.a.t === 'f' && (n.a.f === 'abs' || n.a.f === 'sqrt'));
        return `${atom ? tex(n.a) : P(tex(n.a))}^{${tex(n.b)}}`;
      }
      case 'neg': return `-${isSum(n.a) || n.a.t === 'neg' ? P(tex(n.a)) : tex(n.a)}`;
      case 'f':
        if (n.f === 'sqrt') return `\\sqrt{${tex(n.a)}}`;
        if (n.f === 'cbrt') return `\\sqrt[3]{${tex(n.a)}}`;
        if (n.f === 'abs') return `\\left|${tex(n.a)}\\right|`;
        if (n.f === 'exp') return `e^{${tex(n.a)}}`;
        if (n.f === 'cosec' || n.f === 'csc') return `\\operatorname{cosec}${P(tex(n.a))}`;
        if (n.f === 'cis') return `\\operatorname{cis}${P(tex(n.a))}`;
        return `\\${n.f}${P(tex(n.a))}`;
      case 'lb': return `\\log_{${tex(n.b)}}${P(tex(n.a))}`;
      case 'fact': return `${n.a.t === 'n' ? tex(n.a) : P(tex(n.a))}!`;
    }
    return '';
  }

  /* ---- helpers ---- */
  const afterEquals = s => { const i = s.lastIndexOf('='); return i >= 0 ? s.slice(i + 1) : s; };

  function readConst(raw) {
    const s = normalise(raw);
    const tree = parse(s);
    if (hasVar(tree)) throw err('This answer should be a number, with no letters.');
    const v = ev(tree, {});
    if (!isFinite(v)) throw err("That value isn't defined (for example, the log of zero or a negative number).");
    return { v, tree };
  }

  // how well does value a match the correct value c?
  function numMatch(a, c) {
    const d = Math.abs(a - c);
    if (d <= 1e-9 * Math.max(1, Math.abs(c))) return 'exact';
    if (c === 0) return d < 0.005 ? '3sf' : 'no';
    const unit = Math.pow(10, Math.floor(Math.log10(Math.abs(c))) - 2);
    if (d <= 0.5 * unit + 1e-12) return '3sf';
    if (d <= 0.02 * Math.abs(c)) return 'close';
    return 'no';
  }

  /* ---- inequality reading ---- */
  // interval notation (IB): [a, b], ]a, b[, [a, b[ or (a, b), with ∞ or inf for an open end
  const INFTY = /^([+-]?)\s*(∞|inf|infinity)$/i;
  function readEnd(t) { const m = t.trim().match(INFTY); if (m) return { v: m[1] === '-' ? -Infinity : Infinity }; const r = readConst(t); return { v: r.v, t: tex(r.tree) }; }
  function readInterval(s) {
    const m = s.replace(/^[a-z]\s*(∈|\bin\b)\s*/i, '').match(/^([\[\]\(])\s*([^,]+?)\s*,\s*([^,]+?)\s*([\[\]\)])$/);
    if (!m) return null;
    const a = readEnd(m[2]), b = readEnd(m[3]);
    if (!(a.v < b.v)) throw err('In interval notation the smaller number comes first, e.g. ]−3, 4].');
    return { lo: a.v, loInc: m[1] === '[' && isFinite(a.v), hi: b.v, hiInc: m[4] === ']' && isFinite(b.v), ne: null, label: '', interval: true, loT: a.t, hiT: b.t };
  }
  function readIneq(raw) {
    let s = normalise(raw).replace(/\s+/g, ' ').trim();
    const iv = readInterval(s); if (iv) return iv;
    // |x| < k means −k < x < k (an interval of validity)
    const ab = s.match(/^\|\s*([a-z])\s*\|\s*(<=|<)\s*(.+)$/i);
    if (ab) s = `-(${ab[3]}) ${ab[2]} ${ab[1]} ${ab[2]} ${ab[3]}`;
    s = s.replace(/,?\s*\b[a-z]\s*(∈|\bin\b)\s*(r|ℝ)\b\s*,?/gi, ' ').trim();
    const parts = s.split(/(<=|>=|!=|<|>)/).map(x => x.trim());
    const isConst = str => { try { readConst(str); return true; } catch (e) { return false; } };
    const res = { lo: -Infinity, loInc: false, hi: Infinity, hiInc: false, ne: null, label: '' };
    const apply = (op, v) => {
      if (op === '<') { res.hi = v; res.hiInc = false; }
      else if (op === '<=') { res.hi = v; res.hiInc = true; }
      else if (op === '>') { res.lo = v; res.loInc = false; }
      else if (op === '>=') { res.lo = v; res.loInc = true; }
    };
    const flip = { '<': '>', '<=': '>=', '>': '<', '>=': '<=', '!=': '!=' };
    if (parts.length === 3) {
      const [A, op, B] = parts;
      if (!A && !B) throw err('Write it like x > 1.');
      let label, v, o;
      let vt;
      if (isConst(B) && !isConst(A)) { label = A; vt = readConst(B); o = op; }
      else if (isConst(A) && !isConst(B)) { label = B; vt = readConst(A); o = flip[op]; }
      else if (!A) { label = ''; vt = readConst(B); o = op; }
      else throw err("I can't tell which side is the variable.");
      v = vt.v; res.label = label;
      if (o === '!=') { res.ne = v; res.neT = tex(vt.tree); } else { apply(o, v); if (o === '<' || o === '<=') res.hiT = tex(vt.tree); else res.loT = tex(vt.tree); }
      return res;
    }
    if (parts.length === 5) {
      const [A, o1, L, o2, C] = parts;
      if (!isConst(A) || !isConst(C)) throw err('Write a double inequality like 2 < x < 5.');
      const ra = readConst(A), rc = readConst(C), a = ra.v, c = rc.v;
      const up = ['<', '<='], down = ['>', '>='];
      if (up.includes(o1) && up.includes(o2)) { res.lo = a; res.loInc = o1 === '<='; res.hi = c; res.hiInc = o2 === '<='; res.loT = tex(ra.tree); res.hiT = tex(rc.tree); }
      else if (down.includes(o1) && down.includes(o2)) { res.hi = a; res.hiInc = o1 === '>='; res.lo = c; res.loInc = o2 === '>='; res.hiT = tex(ra.tree); res.loT = tex(rc.tree); }
      else throw err('Both inequality signs should point the same way.');
      res.label = L;
      return res;
    }
    if (parts.length === 1) throw err('Use an inequality, e.g. x > 1.');
    throw err("I can't read that inequality.");
  }
  function ineqTeX(r) {
    const L = r.label || '\\square';
    const f = v => String(Math.round(v * 1e6) / 1e6);
    const LO = r.loT || f(r.lo), HI = r.hiT || f(r.hi);
    if (r.ne !== null) return `${L} \\neq ${r.neT || f(r.ne)}`;
    const lo = isFinite(r.lo), hi = isFinite(r.hi);
    if (lo && hi) return `${LO} ${r.loInc ? '\\leqslant' : '<'} ${L} ${r.hiInc ? '\\leqslant' : '<'} ${HI}`;
    if (lo) return `${L} ${r.loInc ? '\\geqslant' : '>'} ${LO}`;
    if (hi) return `${L} ${r.hiInc ? '\\leqslant' : '<'} ${HI}`;
    return L;
  }
  // APPROX: set while an inequality part with approx: true is checked, so GDC values match to 3 s.f. (e.g. 1.505 for 1.51)
  let APPROX = false;
  const same = (a, b) => (a === b) || (isFinite(a) && isFinite(b) && (Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(b)) || (APPROX && numMatch(a, b) === '3sf')));
  const withApprox = (part, fn) => { const was = APPROX; APPROX = !!part.approx; try { return fn(); } finally { APPROX = was; } };

  /* ---- list reading (x = ±4, 1 ± √2, ...) ---- */
  function splitList(raw) {
    const s = normalise(raw).replace(/[{}]/g, ' ');   // a set may be typed with braces: {6, 12}
    const items = s.split(/,|;|\bor\b|\band\b/i).map(x => afterEquals(x).trim()).filter(Boolean);
    const out = [];
    const expand = it => {
      const i = it.indexOf('±');
      if (i < 0) { out.push(it); return; }
      expand(it.slice(0, i) + '+' + it.slice(i + 1));
      expand(it.slice(0, i) + '-' + it.slice(i + 1));
    };
    items.forEach(it => expand(it.replace(/^\+/, '')));
    return out;
  }

  /* ---- checkers: return {status, msg} where status in correct|partial|wrong|invalid|empty ---- */
  const R = (status, msg = '') => ({ status, msg });

  function checkNum(input, part) {
    const s = afterEquals(normalise(input));
    const r = readConst(s);
    const c = readConst(part.a).v;
    const m = numMatch(r.v, c);
    for (const w of part.wrong || []) { const wm = numMatch(r.v, readConst(w.v).v); if ((wm === 'exact' || (w.sf && wm === '3sf')) && m !== 'exact') return R('wrong', w.msg); }
    // optional form check (e.g. "7.00", "a single logarithm"), tested once the value is right
    const formOK = () => !part.form || (typeof part.form.re === 'string' ? new RegExp(part.form.re) : part.form.re).test(s.replace(/\s+/g, ''));
    // within: an estimate read from a graph, accepted within this distance of the answer
    if (part.within != null && Math.abs(r.v - c) <= part.within + 1e-9) return formOK() ? R('correct') : R('partial', part.form.msg);
    // simplest: a fraction must be in its lowest terms (also in a mixed number)
    const lowest = () => !part.simplest || ![...s.matchAll(/(\d+)\s*\/\s*(\d+)/g)].some(x => { let a = +x[1], b = +x[2]; while (b) [a, b] = [b, a % b]; return a > 1; });
    if (m === 'exact' && !lowest()) return R('partial', 'Right value. Now simplify the fraction fully.');
    if (m === 'exact') return formOK() ? R('correct') : R('partial', part.form.msg);
    if (m === '3sf') return part.exact ? R('partial', 'Right value. Now give it exactly, without rounding.') : formOK() ? R('correct') : R('partial', part.form.msg);
    if (m === 'close') return R('partial', 'Very close. Check your rounding: give your answer to 3 significant figures.');
    return R('wrong');
  }

  function checkList(input, part) {
    const items = splitList(input);
    if (!items.length) throw err('Nothing to read.');
    const vals = items.map(it => readConst(it));
    const exp = part.a.map(a => readConst(a).v);
    const used = new Array(vals.length).fill(false);
    let matched = 0, decimalUsed = false, closeOnly = false;
    for (const c of exp) {
      let found = -1, kind = '';
      for (let i = 0; i < vals.length; i++) {
        if (used[i]) continue;
        const m = numMatch(vals[i].v, c);
        if (m === 'exact' || m === '3sf') { found = i; kind = m; break; }
      }
      if (found < 0) {
        for (let i = 0; i < vals.length; i++) if (!used[i] && numMatch(vals[i].v, c) === 'close') { found = i; kind = 'close'; break; }
      }
      if (found >= 0) {
        used[found] = true; matched++;
        if (kind === '3sf' && part.exact) decimalUsed = true;
        if (kind === 'close') closeOnly = true;
      }
    }
    const extras = vals.filter((v, i) => !used[i]);
    for (const [rv, msg] of Object.entries(part.reject || {})) {
      if (extras.some(e => numMatch(e.v, readConst(rv).v) === 'exact')) return R(matched === exp.length ? 'partial' : 'wrong', msg);
    }
    for (const w of part.wrong || []) {
      if (extras.some(e => numMatch(e.v, readConst(w.v).v) === 'exact')) return R('wrong', w.msg);
    }
    const n = exp.length;
    if (matched === n && !extras.length) {
      if (decimalUsed) return R('partial', 'Right value. Now give it exactly, without rounding.');
      if (closeOnly) return R('partial', 'Very close. Check your rounding: give your answer to 3 significant figures.');
      return R('correct');
    }
    if (matched === 0) return R('wrong', n > 1 ? `There should be ${n} values.` : '');
    const bits = [];
    if (matched < n) bits.push(`${matched} of ${n} values correct. Some are missing.`);
    else bits.push(`All ${n} correct values are there…`);
    if (extras.length) bits.push(extras.length === 1 ? 'but one value is wrong.' : `but ${extras.length} values are wrong.`);
    return R('partial', bits.join(' '));
  }

  function sameFn(t1, t2, vars, dom, tol = 1e-6) {
    let ok = 0, bad = 0, close = 0;
    const N = 41;
    for (let i = 0; i < N; i++) {
      const env = {};
      vars.forEach((v, k) => { const f = ((i * (k * 7 + 3) * 0.6180339) + 0.37 + k * 0.29) % 1; env[v] = dom[0] + (dom[1] - dom[0]) * f; });
      const c = ev(t2, env); if (!isFinite(c)) continue;
      const v = ev(t1, env);
      const d = Math.abs(v - c);
      if (isFinite(v) && d <= tol * Math.max(1, Math.abs(c))) ok++;
      else { bad++; if (isFinite(v) && d <= 0.01 * Math.max(1, Math.abs(c))) close++; }
    }
    return { equal: ok >= 5 && bad === 0, close: ok + close >= 5 && bad === close && bad > 0 };
  }
  const listVars = vs => vs.length === 1 ? vs[0] : vs.slice(0, -1).join(', ') + ' and ' + vs[vs.length - 1];
  function checkExpr(input, part) { return withVars(part.vars, () => checkExpr1(input, part)); }
  function checkExpr1(input, part) {
    let s = afterEquals(normalise(input));
    let missingC = false;
    if (part.plusC) {
      // the constant of integration: accept + c, + C, + k or + A at the end
      const m = s.match(/^(.*?)\s*\+\s*[ckCKA]\s*$/);
      if (m) s = m[1]; else missingC = true;
    }
    const t = parse(s);
    const ans = parse(normalise(part.a));
    const vars = part.vars || ['x'];
    const used = [...varsIn(t)];
    const bad = used.filter(v => !vars.includes(v));
    if (bad.length) return R('invalid', `Use only ${listVars(vars)} in your answer.`);
    if (!used.length && hasVar(ans)) return R('wrong', `Your answer should be in terms of ${listVars(vars)}.`);
    const dom = part.dom || [-3, 3];
    let cmp = sameFn(t, ans, vars, dom);
    if (part.plusC && !cmp.equal) {
      // allow a different constant: compare after removing the value at a fixed point
      const x0 = (dom[0] + dom[1]) / 2 + 0.123, env0 = {}; vars.forEach(v => env0[v] = x0);
      const shift = ev(t, env0) - ev(ans, env0);
      if (isFinite(shift)) { const c2 = sameFn({ t: '-', a: t, b: { t: 'n', v: shift } }, ans, vars, dom); if (c2.equal) cmp = c2; }
    }
    if (cmp.equal && missingC) return R('partial', 'Right integral. Don\'t forget the constant of integration, + c.');
    if (cmp.equal) {
      if (part.form && !(typeof part.form.re === 'string' ? new RegExp(part.form.re) : part.form.re).test(s.replace(/\s+/g, ''))) return R('partial', part.form.msg);
      return R('correct');
    }
    for (const h of part.hints || []) {
      if (sameFn(t, parse(normalise(h.e)), vars, dom).equal) return R('wrong', h.msg);
    }
    if (cmp.close) return R('partial', 'Very close. Use exact values (fractions, ln, e) rather than rounded decimals.');
    return R('wrong');
  }

  function checkIneq(input, part) {
    const r = readIneq(input);
    const a = readIneq(part.a);
    const valuesMatch = same(r.lo, a.lo) && same(r.hi, a.hi) && ((r.ne === null && a.ne === null) || (r.ne !== null && a.ne !== null && same(r.ne, a.ne)));
    if (valuesMatch) {
      const incOk = (r.loInc === a.loInc || !isFinite(a.lo)) && (r.hiInc === a.hiInc || !isFinite(a.hi));
      if (!incOk) return R('wrong', r.interval ? 'Right end values. Check which way each bracket faces: [ includes the end, ] at the start (or [ at the end) leaves it out.' : 'Right boundary value. Check whether it should be included (> or ⩾).');
      if (part.interval && !r.interval) return R('partial', 'Right. Now write it in interval notation, e.g. ]−3, 4] or ]−∞, 2].');
      return R('correct');
    }
    return R('wrong');
  }

  // unions: "x < -2 or x > 3"
  function readIneqSet(raw) {
    const s = normalise(raw);
    const pieces = s.split(/\bor\b|∪|,|;/i).map(x => x.trim()).filter(Boolean);
    if (!pieces.length) throw err('Nothing to read.');
    return pieces.map(readIneq);
  }
  const sameIv = (r, a) => same(r.lo, a.lo) && same(r.hi, a.hi) && (r.loInc === a.loInc || !isFinite(a.lo)) && (r.hiInc === a.hiInc || !isFinite(a.hi)) && ((r.ne === null && a.ne === null) || (r.ne !== null && a.ne !== null && same(r.ne, a.ne)));
  const sameEnds = (r, a) => same(r.lo, a.lo) && same(r.hi, a.hi);
  function checkIneqSet(input, part) {
    const got = readIneqSet(input);
    const exp = part.a.map(readIneq);
    const used = new Array(got.length).fill(false);
    let full = 0, ends = 0;
    for (const e of exp) {
      let k = got.findIndex((g, i) => !used[i] && sameIv(g, e));
      if (k >= 0) { used[k] = true; full++; continue; }
      k = got.findIndex((g, i) => !used[i] && sameEnds(g, e));
      if (k >= 0) { used[k] = true; ends++; }
    }
    const extra = used.filter(u => !u).length;
    if (full === exp.length && !extra) return R('correct');
    if (full + ends === exp.length && !extra) return R('partial', 'Right critical values. Check whether each end should be included (< or ⩽).');
    if (exp.length === 2 && got.length === 1 && isFinite(got[0].lo) && isFinite(got[0].hi)) {
      const lo = exp.map(e => e.hi).filter(isFinite), hi = exp.map(e => e.lo).filter(isFinite);
      if (lo.length && hi.length && same(got[0].lo, lo[0]) && same(got[0].hi, hi[0])) return R('wrong', 'Right critical values, but the wrong region: the answer is the two outside parts, not the part in between.');
    }
    if (exp.length === 1 && got.length === 2 && isFinite(exp[0].lo) && isFinite(exp[0].hi)) {
      const g = got.map(x => isFinite(x.hi) ? x.hi : x.lo);
      if (g.some(v => same(v, exp[0].lo)) && g.some(v => same(v, exp[0].hi))) return R('wrong', 'Right critical values, but the wrong region: the answer is the part in between.');
    }
    if (full + ends > 0) return R('partial', `${full + ends} of ${exp.length} parts right.`);
    return R('wrong');
  }
  // several coordinate pairs: "(3, 4), (-4, -3)"
  function groups(s) {
    const out = []; let depth = 0, start = -1;
    for (let i = 0; i < s.length; i++) {
      const c = s[i];
      if (c === '(') { if (depth === 0) start = i; depth++; }
      else if (c === ')') { depth--; if (depth === 0 && start >= 0) { out.push(s.slice(start + 1, i)); start = -1; } if (depth < 0) throw err('There is an extra ")".'); }
    }
    if (depth !== 0) throw err('A bracket is missing ")".');
    return out;
  }
  function splitTop(g) {
    let depth = 0;
    for (let i = 0; i < g.length; i++) { const c = g[i]; if (c === '(') depth++; else if (c === ')') depth--; else if (c === ',' && depth === 0) return [g.slice(0, i), g.slice(i + 1)]; }
    throw err('Write each point like (3, 4).');
  }
  function readPoints(raw) {
    const s = normalise(raw);
    const gs = groups(s);
    if (!gs.length) throw err('Write each point in brackets, like (3, 4), (−4, −3).');
    return gs.map(g => splitTop(g).map(t => readConst(t)));
  }
  function checkPoints(input, part) {
    const got = readPoints(input);
    const exp = part.a.map(a => readPoints(a)[0].map(p => p.v));
    const good = (a, c) => { const m = numMatch(a, c); return m === 'exact' || (m === '3sf' && !part.exact); };
    const used = new Array(got.length).fill(false);
    let n = 0, swapped = 0, half = 0;
    for (const [cx, cy] of exp) {
      let k = got.findIndex((g, i) => !used[i] && good(g[0].v, cx) && good(g[1].v, cy));
      if (k >= 0) { used[k] = true; n++; continue; }
      k = got.findIndex((g, i) => !used[i] && good(g[0].v, cy) && good(g[1].v, cx));
      if (k >= 0) { used[k] = true; swapped++; continue; }
      k = got.findIndex((g, i) => !used[i] && (good(g[0].v, cx) || good(g[1].v, cy)));
      if (k >= 0) { used[k] = true; half++; }
    }
    const extra = used.filter(u => !u).length;
    if (n === exp.length && !extra) return R('correct');
    if (swapped) return R('wrong', 'Some coordinates look the wrong way round. Write each point as (x, y).');
    if (n + half === exp.length && !extra && half) return R('partial', 'One coordinate is wrong in at least one point. Find each y-value from the LINEAR equation.');
    if (n > 0) return R('partial', `${n} of ${exp.length} points correct.` + (extra ? ' One or more points are wrong.' : ' A point is missing.'));
    return R('wrong', exp.length > 1 ? `There should be ${exp.length} points.` : '');
  }

  function readPoint(raw) {
    const s = normalise(raw);
    const m = s.match(/^\(\s*([^,]+?)\s*,\s*([^,]+?)\s*\)$/) || s.match(/^([^,()]+?)\s*,\s*([^,()]+?)$/);
    if (!m) throw err('Write coordinates like (3, 4).');
    return [readConst(m[1]), readConst(m[2])];
  }
  function checkPoint(input, part) {
    const [x, y] = readPoint(input);
    const [cx, cy] = readPoint(part.a).map(p => p.v);
    const mx = numMatch(x.v, cx), my = numMatch(y.v, cy);
    const good = m => m === 'exact' || (m === '3sf' && !part.exact);
    if (mx === 'exact' && my === 'exact') return R('correct');
    if (good(mx) && good(my)) return R('correct');
    if ((mx === 'exact' || mx === '3sf') && (my === 'exact' || my === '3sf')) return R('partial', 'Right point. Now give the coordinates exactly (for example, using ln).');
    if (good(mx) || good(my)) return R('partial', good(mx) ? 'The x-coordinate is right. Check the y-coordinate.' : 'The y-coordinate is right. Check the x-coordinate.');
    if (good(numMatch(x.v, cy)) && good(numMatch(y.v, cx))) return R('wrong', 'The coordinates look the wrong way round. Write (x, y).');
    return R('wrong');
  }

  function readLine(raw) {
    const s = normalise(raw).replace(/\s+/g, '').toLowerCase();
    const m = s.match(/^([xy])=(.+)$/);
    if (!m) throw err('Write the equation of the line, e.g. y = 3 or x = −2.');
    return { v: m[1], c: readConst(m[2]).v };
  }
  function checkLine(input, part) {
    const r = readLine(input), a = readLine(part.a);
    if (r.v === a.v && same(r.c, a.c)) return R('correct');
    if (r.v !== a.v && same(r.c, a.c)) return R('wrong', a.v === 'y' ? 'This asymptote is horizontal, so its equation is y = …' : 'This asymptote is vertical, so its equation is x = …');
    return R('wrong');
  }

  /* ---- equations in x and y: lines and circles ---- */
  function readEqn(raw) {
    const s = normalise(raw);
    const bits = s.split('=');
    if (bits.length !== 2 || !bits[0].trim() || !bits[1].trim()) throw err('Write an equation with one "=" sign, e.g. y = 2x + 3.');
    const L = parse(bits[0]), Rt = parse(bits[1]);
    const used = [...varsIn(L), ...varsIn(Rt)].filter(v => v !== 'x' && v !== 'y');
    if (used.length) throw err('Use only x and y in the equation.');
    return { t: 'eq', a: L, b: Rt };
  }
  const F = (e, x, y) => ev(e.a, { x, y }) - ev(e.b, { x, y });
  // coefficients of A x^2 + B y^2 + C xy + D x + E y + G, found by sampling (exact for these shapes)
  function coeffs(e) {
    const f = (x, y) => F(e, x, y);
    const G = f(0, 0), A = (f(1, 0) + f(-1, 0)) / 2 - G, D = (f(1, 0) - f(-1, 0)) / 2;
    const B = (f(0, 1) + f(0, -1)) / 2 - G, E = (f(0, 1) - f(0, -1)) / 2;
    const C = f(1, 1) - A - B - D - E - G;
    // check the shape really is at most quadratic
    const ok = [[2, 3], [-1.5, 0.7], [0.3, -2.2]].every(([x, y]) => Math.abs(f(x, y) - (A * x * x + B * y * y + C * x * y + D * x + E * y + G)) < 1e-7 * Math.max(1, Math.abs(f(x, y))));
    return ok ? { A, B, C, D, E, G } : null;
  }
  function sameEqn(e1, e2) {
    const c1 = coeffs(e1), c2 = coeffs(e2);
    if (!c1 || !c2) return false;
    const k1 = ['A', 'B', 'C', 'D', 'E', 'G'], big = k1.reduce((m, k) => Math.abs(c2[k]) > Math.abs(c2[m]) ? k : m, 'A');
    if (Math.abs(c1[big]) < 1e-12) return false;
    const r = c1[big] / c2[big];
    return k1.every(k => Math.abs(c1[k] - r * c2[k]) <= 1e-7 * Math.max(1, Math.abs(c1[k])));
  }
  function checkEqn(input, part) {
    const e = readEqn(input), a = readEqn(part.a);
    if (sameEqn(e, a)) {
      if (part.form && !(typeof part.form.re === 'string' ? new RegExp(part.form.re) : part.form.re).test(normalise(input).replace(/\s+/g, ''))) return R('partial', part.form.msg);
      return R('correct');
    }
    for (const h of part.hints || []) if (sameEqn(e, readEqn(h.e))) return R('wrong', h.msg);
    const c = coeffs(e), k = coeffs(a);
    if (c && k) {
      const lin = q => Math.abs(q.A) < 1e-9 && Math.abs(q.B) < 1e-9 && Math.abs(q.C) < 1e-9;
      if (lin(k) && lin(c)) {
        if (Math.abs(c.E) < 1e-12 && Math.abs(k.E) < 1e-12) return R('wrong');
        const m1 = Math.abs(c.E) < 1e-12 ? Infinity : -c.D / c.E, m2 = Math.abs(k.E) < 1e-12 ? Infinity : -k.D / k.E;
        if (same(m1, m2)) return R('wrong', 'Right gradient, but the line does not go through the right point.');
        if (part.through) { const [px, py] = part.through.map(v => readConst(String(v)).v); if (Math.abs(F(e, px, py)) < 1e-7) return R('wrong', 'Your line goes through the right point, but the gradient is wrong.'); }
        return R('wrong');
      }
      const circ = q => Math.abs(q.A) > 1e-9 && Math.abs(q.A - q.B) < 1e-9 && Math.abs(q.C) < 1e-9;
      if (circ(k)) {
        if (!circ(c)) return R('wrong', 'The equation of a circle has x² and y² with the same coefficient, and no xy term.');
        const cen = q => [-q.D / (2 * q.A), -q.E / (2 * q.A)], rad = q => { const [a1, b1] = cen(q); return a1 * a1 + b1 * b1 - q.G / q.A; };
        const [a1, b1] = cen(c), [a2, b2] = cen(k);
        const cOk = same(a1, a2) && same(b1, b2), rOk = same(rad(c), rad(k));
        if (cOk && !rOk) return R('partial', 'Right centre. Check the radius: the number on the right is r², not r.');
        if (rOk && !cOk) return R('partial', same(a1, -a2) && same(b1, -b2) ? 'Right radius, but the centre has the wrong signs: (x − a)² means the centre has x-coordinate a.' : 'Right radius. Check the centre.');
      }
    }
    return R('wrong');
  }

  /* ==================== AA HL answer types ==================== */

  /* ---- complex numbers: i is the imaginary unit; a + bi, r cis θ, re^(iθ), r(cos θ + i sin θ) ---- */
  const cmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
  const cdiv = (a, b) => { const d = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d]; };
  const cexp = a => { const r = Math.exp(a[0]); return [r * Math.cos(a[1]), r * Math.sin(a[1])]; };
  const clog = a => [Math.log(Math.hypot(a[0], a[1])), Math.atan2(a[1], a[0])];
  const realC = a => Math.abs(a[1]) <= 1e-12 * Math.max(1, Math.abs(a[0]));
  function cpow(a, b) {
    if (realC(b) && Number.isInteger(b[0]) && Math.abs(b[0]) <= 200) {
      let r = [1, 0]; const base = b[0] < 0 ? cdiv([1, 0], a) : a;
      for (let k = 0; k < Math.abs(b[0]); k++) r = cmul(r, base);
      return r;
    }
    if (realC(a) && realC(b) && a[0] >= 0) return [Math.pow(a[0], b[0]), 0];
    if (a[0] === 0 && a[1] === 0) return [0, 0];
    return cexp(cmul(b, clog(a)));
  }
  const CFN = {
    sqrt: a => realC(a) && a[0] >= 0 ? [Math.sqrt(a[0]), 0] : cpow(a, [0.5, 0]),
    exp: cexp, ln: clog, abs: a => [Math.hypot(a[0], a[1]), 0],
    cis: a => cexp(cmul([0, 1], a)),
    sin: a => [Math.sin(a[0]) * Math.cosh(a[1]), Math.cos(a[0]) * Math.sinh(a[1])],
    cos: a => [Math.cos(a[0]) * Math.cosh(a[1]), -Math.sin(a[0]) * Math.sinh(a[1])]
  };
  function evC(n, env) {
    env = env || {};
    switch (n.t) {
      case 'n': return [n.v, 0];
      case 'v': return n.v === 'i' ? [0, 1] : [env[n.v] !== undefined ? env[n.v] : NaN, 0];
      case 'c': return [n.v === 'e' ? Math.E : Math.PI, 0];
      case '+': { const a = evC(n.a, env), b = evC(n.b, env); return [a[0] + b[0], a[1] + b[1]]; }
      case '-': { const a = evC(n.a, env), b = evC(n.b, env); return [a[0] - b[0], a[1] - b[1]]; }
      case '*': return cmul(evC(n.a, env), evC(n.b, env));
      case '/': return cdiv(evC(n.a, env), evC(n.b, env));
      case '^': {
        const a = evC(n.a, env), b = evC(n.b, env);
        if (n.a.t === 'c' && n.a.v === 'e') return cexp(b);
        return cpow(a, b);
      }
      case 'neg': { const a = evC(n.a, env); return [-a[0], -a[1]]; }
      case 'f': {
        const a = evC(n.a, env);
        if (CFN[n.f]) return CFN[n.f](a);
        return realC(a) ? [FN[n.f](a[0]), 0] : [NaN, NaN];
      }
      default: return [ev(n, env), 0];
    }
  }
  const hasI = n => varsIn(n).has('i');
  function sumTerms(n, out = []) {
    if (n.t === '+') { sumTerms(n.a, out); sumTerms(n.b, out); }
    else if (n.t === '-') { sumTerms(n.a, out); sumTerms(n.b, out); }
    else if (n.t === 'neg') sumTerms(n.a, out);
    else out.push(n);
    return out;
  }
  // a + bi: each term is real, or (real) × i, or i/(real)
  function cartTerm(n) {
    if (!hasI(n)) return true;
    if (n.t === 'v') return true;
    if (n.t === 'neg') return cartTerm(n.a);
    if (n.t === '*') return (!hasI(n.a) && cartTerm(n.b)) || (!hasI(n.b) && cartTerm(n.a));
    if (n.t === '/') return !hasI(n.b) && cartTerm(n.a);
    return false;
  }
  function isCart(t) {
    if (t.t === '/' && !hasI(t.b)) return isCart(t.a);
    if (t.t === 'neg') return isCart(t.a);
    return sumTerms(t).every(cartTerm);
  }
  // r cis θ, re^(iθ) or r(cos θ + i sin θ): returns { r, th } or null
  function readPolar(t) {
    let r = 1, core = t;
    if (t.t === 'neg') return null;
    if (t.t === '*' && !hasI(t.a)) { r = ev(t.a, {}); core = t.b; }
    if (core.t === 'f' && core.f === 'cis' && !hasI(core.a)) return { r, th: ev(core.a, {}) };
    if (core.t === '^' && core.a.t === 'c' && core.a.v === 'e') {
      const x = evC(core.b, {});
      return Math.abs(x[0]) < 1e-12 ? { r, th: x[1] } : null;
    }
    if (core.t === '+') {
      const A = core.a, B = core.b;
      const sinPart = n => n.t === '*' ? ((n.a.t === 'v' && n.a.v === 'i' && n.b.t === 'f' && n.b.f === 'sin') ? n.b : (n.b.t === 'v' && n.b.v === 'i' && n.a.t === 'f' && n.a.f === 'sin') ? n.a : null) : null;
      const sp = sinPart(B);
      if (A.t === 'f' && A.f === 'cos' && sp && !hasI(A.a) && Math.abs(ev(A.a, {}) - ev(sp.a, {})) < 1e-12) return { r, th: ev(A.a, {}) };
    }
    return null;
  }
  // √3i means (√3)i and √2e^(iπ/4) means (√2)e^(iπ/4): a root of a number stops before a letter
  const cplxRoots = s => s.replace(/(sqrt)\s*(\d+(?:\.\d+)?)(?=\s*[a-z(])/gi, '$1($2)');
  function readCplx(raw) {
    const s = cplxRoots(afterEquals(normalise(raw)));
    const t = parse(s);
    if ([...varsIn(t)].some(v => v !== 'i')) throw err('Use only numbers and i, e.g. 3 − 2i.');
    const v = evC(t, {});
    if (!isFinite(v[0]) || !isFinite(v[1])) throw err("That value isn't defined.");
    return { v, t };
  }
  function cMatch(a, c) {
    const r = numMatch(a[0], c[0]), m = numMatch(a[1], c[1]);
    if (r === 'exact' && m === 'exact') return 'exact';
    if (r !== 'no' && r !== 'close' && m !== 'no' && m !== 'close') return '3sf';
    if (r !== 'no' && m !== 'no') return 'close';
    return 'no';
  }
  const PI = Math.PI;
  function cplxForm(item, part) {
    if (part.form === 'cart' && !isCart(item.t)) return 'Right number. Now write it in the form a + bi.';
    if (part.form === 'polar') {
      const p = readPolar(item.t) || (!hasI(item.t) && ev(item.t, {}) > 0 ? { r: ev(item.t, {}), th: 0 } : null);
      if (!p) return 'Right number. Now write it in the form r cis θ, e.g. 2cis(π/3).';
      if (part.principal && !(p.th > -PI + 1e-9 && p.th <= PI + 1e-9)) return 'Right number. Now give the argument θ with −π < θ ⩽ π.';
      if (!(p.r > 0)) return 'Right number, but the modulus r should be positive.';
    }
    if (part.form === 'euler') {
      const p = readPolar(item.t);
      if (!p || !/e\^/.test(normalise(item.raw || ''))) return 'Right number. Now write it in the form re^(iθ).';
      if (part.principal && !(p.th > -PI + 1e-9 && p.th <= PI + 1e-9)) return 'Right number. Now give the argument θ with −π < θ ⩽ π.';
    }
    return null;
  }
  function checkCplx(input, part) {
    if (!Array.isArray(part.a)) {
      const it = readCplx(input); it.raw = input;
      const c = readCplx(part.a).v, m = cMatch(it.v, c);
      if (m === 'exact' || (m === '3sf' && !part.exact)) { const f = cplxForm(it, part); return f ? R('partial', f) : R('correct'); }
      if (m === '3sf') return R('partial', 'Right value. Now give it exactly, without rounding.');
      if (m === 'close') return R('partial', 'Very close. Check your rounding: give your answer to 3 significant figures.');
      for (const w of part.wrong || []) if (cMatch(it.v, readCplx(w.v).v) === 'exact') return R('wrong', w.msg);
      if (Math.abs(c[1]) > 1e-9 && cMatch(it.v, [c[0], -c[1]]) === 'exact') return R('wrong', 'That is the conjugate. Check the sign of the imaginary part.');
      if (cMatch(it.v, [-c[0], -c[1]]) === 'exact') return R('wrong', 'Check the signs: your answer is the negative of the right one.');
      return R('wrong');
    }
    const items = splitList(input).map(x => { const r = readCplx(x); r.raw = x; return r; });
    if (!items.length) throw err('Nothing to read.');
    const exp = part.a.map(a => readCplx(a).v);
    const used = new Array(items.length).fill(false);
    let matched = 0, approx = false, form = null;
    for (const c of exp) {
      const k = items.findIndex((it, i) => !used[i] && ['exact', '3sf'].includes(cMatch(it.v, c)));
      if (k >= 0) {
        used[k] = true; matched++;
        if (cMatch(items[k].v, c) === '3sf' && part.exact) approx = true;
        form = form || cplxForm(items[k], part);
      }
    }
    const extra = used.filter(u => !u).length, n = exp.length;
    if (matched === n && !extra) {
      if (approx) return R('partial', 'Right values. Now give them exactly, without rounding.');
      return form ? R('partial', form.replace('Right number', 'Right numbers').replace('write it', 'write each one')) : R('correct');
    }
    if (!matched) return R('wrong', n > 1 ? `There should be ${n} answers.` : '');
    return R('partial', matched < n ? `${matched} of ${n} answers correct. Some are missing.` + (extra ? ' One or more are wrong.' : '') : `All ${n} answers are there, but ${extra === 1 ? 'one value is' : extra + ' values are'} wrong.`);
  }

  /* ---- vectors in 2 or 3 dimensions: (3, −4, 1), 3i − 4j + k, or a number times a bracket: (1/√21)(1, 4, −2) ---- */
  function splitAll(g) {
    const out = []; let depth = 0, last = 0;
    for (let i = 0; i < g.length; i++) { const c = g[i]; if (c === '(') depth++; else if (c === ')') depth--; else if (c === ',' && depth === 0) { out.push(g.slice(last, i)); last = i + 1; } }
    out.push(g.slice(last));
    return out;
  }
  // the last top-level bracket, if it holds a comma and closes the string: [prefix, inside]
  function lastTuple(s) {
    s = s.trim();
    if (!s.endsWith(')')) return null;
    let depth = 0;
    for (let i = s.length - 1; i >= 0; i--) {
      if (s[i] === ')') depth++;
      else if (s[i] === '(') { depth--; if (depth === 0) { const inside = s.slice(i + 1, -1); return splitAll(inside).length > 1 ? [s.slice(0, i), inside] : null; } }
    }
    return null;
  }
  // the first top-level bracket that holds a comma: [before, inside, after]
  function firstTuple(s) {
    let depth = 0, start = -1;
    for (let i = 0; i < s.length; i++) {
      if (s[i] === '(') { if (depth === 0) start = i; depth++; }
      else if (s[i] === ')') { depth--; if (depth === 0 && splitAll(s.slice(start + 1, i)).length > 1) return [s.slice(0, start), s.slice(start + 1, i), s.slice(i + 1)]; }
    }
    return null;
  }
  function readVecS(s) {
    s = s.trim();
    const ft = firstTuple(s);
    if (ft) {
      const comps = splitAll(ft[1]).map(x => readConst(x).v);
      if (comps.length < 2 || comps.length > 3) throw err('A vector has 2 or 3 components, e.g. (3, −4, 1).');
      let k = 1;
      const pre = ft[0].trim().replace(/\*$/, '').trim(), post = ft[2].trim();
      if (pre === '-') k = -1;
      else if (pre && pre !== '+') k = readConst(pre).v;
      if (post) {
        const m = post.match(/^([*/])(.+)$/);
        if (!m) throw err('Write the vector like (3, −4, 1), or a number times a bracket, e.g. (1/3)(1, 2, 2).');
        const q = readConst(m[2]).v; k = m[1] === '/' ? k / q : k * q;
      }
      return comps.map(c => k * c);
    }
    const t = withVars(['k'], () => parse(s));
    const vs = [...varsIn(t)];
    if (vs.some(v => !['i', 'j', 'k'].includes(v))) throw err('Use only i, j and k, e.g. 3i − 4j + k, or write (3, −4, 1).');
    if (!vs.length) throw err('Write the vector like 3i − 4j + k, or as (3, −4, 1).');
    const at = (i, j, k) => ev(t, { i, j, k });
    const c0 = at(0, 0, 0), a = at(1, 0, 0) - c0, b = at(0, 1, 0) - c0, c = at(0, 0, 1) - c0;
    if (Math.abs(c0) > 1e-9 || Math.abs(at(2, 3, 5) - (2 * a + 3 * b + 5 * c)) > 1e-7) throw err('Write the vector like 3i − 4j + k.');
    return vs.includes('k') ? [a, b, c] : [a, b];
  }
  function readVec(raw) { return readVecS(afterEquals(normalise(raw))); }
  function checkVec(input, part) {
    const v = readVec(input), cv = readVec(part.a);
    const good = (x, c) => { const m = numMatch(x, c); return m === 'exact' || (m === '3sf' && !part.exact); };
    const near = (x, c) => { const m = numMatch(x, c); return m === 'exact' || m === '3sf'; };
    if (v.length !== cv.length) return R('wrong', `This vector has ${cv.length} components.`);
    const all = (u, sgn) => u.every((x, i) => good(x, sgn * cv[i]));
    if (all(v, 1) || (part.pm && all(v, -1))) return R('correct');
    if (part.exact && (v.every((x, i) => near(x, cv[i])) || (part.pm && v.every((x, i) => near(x, -cv[i]))))) return R('partial', 'Right vector. Now give it exactly, without rounding.');
    if (all(v, -1) && cv.some(c => c)) return R('wrong', 'That is the vector the other way round. Check the direction: AB = b − a.');
    if (part.par) {   // right direction, wrong length
      const k = cv.findIndex(c => Math.abs(c) > 1e-12), r = v[k] / cv[k];
      if (isFinite(r) && r && v.every((x, i) => Math.abs(x - r * cv[i]) < 1e-7 * Math.max(1, Math.abs(x)))) return R('partial', part.par);
    }
    const names = cv.length === 2 ? ['i', 'j'] : ['first', 'second', 'third'];
    const ok = v.map((x, i) => good(x, cv[i]));
    if (ok.some(Boolean)) return R('partial', cv.length === 2 ? (ok[0] ? 'The i-component is right. Check the j-component.' : 'The j-component is right. Check the i-component.') : `${ok.filter(Boolean).length} of 3 components are right.`);
    return R('wrong');
  }

  /* ---- points in 3D: (1, 2, −3) ---- */
  function checkPoint3(input, part) {
    const s = afterEquals(normalise(input)).trim();
    const g = s.startsWith('(') && s.endsWith(')') && groups(s).length === 1 ? s.slice(1, -1) : s;
    const P = splitAll(g).map(x => readConst(x).v), C = splitAll(normalise(part.a).replace(/^\(|\)$/g, '')).map(x => readConst(x).v);
    if (P.length !== C.length) return R('wrong', `Give all ${C.length} coordinates, like (1, 2, −3).`);
    const good = (x, c) => { const m = numMatch(x, c); return m === 'exact' || (m === '3sf' && !part.exact); };
    const ok = P.map((x, i) => good(x, C[i]));
    if (ok.every(Boolean)) return R('correct');
    if (part.exact && P.every((x, i) => ['exact', '3sf'].includes(numMatch(x, C[i])))) return R('partial', 'Right point. Now give the coordinates exactly.');
    if (ok.some(Boolean)) return R('partial', `${ok.filter(Boolean).length} of ${C.length} coordinates are right.`);
    return R('wrong');
  }

  /* ---- lines in 3D: r = (1, 2, 3) + λ(2, −1, 4), parametric (1 + 2λ, 2 − λ, 3 + 4λ), or Cartesian (x − 1)/2 = (y − 2)/−1 = (z − 3)/4 ---- */
  const cross = (u, v) => [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
  const dot = (u, v) => u.reduce((s, x, i) => s + x * v[i], 0);
  const norm = u => Math.sqrt(dot(u, u));
  const pad3 = u => u.length === 2 ? [u[0], u[1], 0] : u;
  const PARAM = /λ|μ|lambda|mu|(?<![a-z])[ts](?![a-z])/gi;
  function readVLine(raw) {
    let s = normalise(raw).replace(/^\s*r\s*=\s*/i, '').trim();
    const eqs = s.split('=');
    if (eqs.length === 3) {   // Cartesian form
      const p = [0, 0, 0], d = [0, 0, 0], seen = new Set();
      for (const piece of eqs) {
        const t = withVars(['z'], () => parse(piece));
        const vs = [...varsIn(t)];
        if (vs.length !== 1 || !['x', 'y', 'z'].includes(vs[0]) || seen.has(vs[0])) throw err('Write the Cartesian form like (x − 1)/2 = (y + 2)/1 = (z − 3)/−1.');
        const k = { x: 0, y: 1, z: 2 }[vs[0]]; seen.add(vs[0]);
        const f = v => ev(t, { [vs[0]]: v }), v0 = f(0), m = f(1) - v0;
        if (!(Math.abs(m) > 1e-12) || Math.abs(f(2.5) - (v0 + 2.5 * m)) > 1e-7) throw err('Each part should be linear, like (x − 1)/2.');
        d[k] = 1 / m; p[k] = -v0 / m;
      }
      return { p, d };
    }
    // x = λ, y = 3 − 2λ, z = λ
    const xyz = s.match(/^x\s*=([^,]+),\s*y\s*=([^,]+),\s*z\s*=([^,]+)$/i);
    if (xyz) s = `(${xyz[1]}, ${xyz[2]}, ${xyz[3]})`;
    else if (eqs.length !== 1) throw err('Write the line like r = (1, 2, 3) + λ(2, −1, 4).');
    const marks = s.match(PARAM) || [];
    if (!marks.length) throw err('Use a parameter, e.g. r = (1, 2, 3) + λ(2, −1, 4). Type λ as lambda, or use t.');
    s = s.replace(PARAM, '§');
    if (marks.length === 1) {
      const i = s.indexOf('§');
      let before = s.slice(0, i).trim(), after = s.slice(i + 1).trim().replace(/^\*/, '').trim();
      let sign = 1;
      if (/[+]$/.test(before)) before = before.slice(0, -1);
      else if (/-$/.test(before)) { before = before.slice(0, -1); sign = -1; }
      else throw err('Write the line like r = (1, 2, 3) + λ(2, −1, 4).');
      if (!after) throw err('Put the direction vector after the parameter: + λ(2, −1, 4).');
      return { p: pad3(readVecS(before)), d: pad3(readVecS(after)).map(x => sign * x) };
    }
    // parametric components: (1 + 2λ, 2 − λ, 3 + 4λ)
    const lt = lastTuple(s);
    if (lt && !lt[0].trim()) {
      const comps = splitAll(lt[1]).map(c => parse(c.replace(/§/g, 'q')));
      const p = comps.map(t => ev(t, { q: 0 })), d = comps.map((t, k) => ev(t, { q: 1 }) - p[k]);
      if (comps.some((t, k) => Math.abs(ev(t, { q: 2.5 }) - (p[k] + 2.5 * d[k])) > 1e-7)) throw err('Each component should be linear in the parameter.');
      return { p: pad3(p), d: pad3(d) };
    }
    throw err('Write the line like r = (1, 2, 3) + λ(2, −1, 4).');
  }
  function checkVLine(input, part) {
    const L = readVLine(input), A = readVLine(part.a);
    if (norm(L.d) < 1e-12) return R('wrong', 'The direction vector can\'t be zero.');
    const tol = part.approx ? 2e-3 : 1e-7;
    const par = norm(cross(L.d, A.d)) <= tol * norm(L.d) * norm(A.d);
    const w = L.p.map((x, k) => x - A.p[k]);
    const on = norm(cross(w, A.d)) <= tol * Math.max(1, norm(w)) * norm(A.d);
    if (par && on) {
      if (part.form && !(typeof part.form.re === 'string' ? new RegExp(part.form.re) : part.form.re).test(normalise(input).replace(/\s+/g, ''))) return R('partial', part.form.msg);
      return R('correct');
    }
    if (par) return R('wrong', 'Right direction, but your line does not pass through the right point.');
    if (on) return R('wrong', 'Your line passes through a right point, but its direction is wrong.');
    return R('wrong');
  }

  /* ---- planes: 2x − y + 4z = 12, or r·(2, −1, 4) = 12 ---- */
  function readPlane(raw) {
    const s = normalise(raw).trim();
    const m = s.match(/^r\s*[*.]\s*(\(.*\))\s*=\s*(.+)$/i);
    if (m) {
      const n = readVecS(m[1]);
      let rhs = m[2].trim(), d;
      const dm = rhs.match(/^(\(.*?\))\s*[*.]\s*(\(.*\))$/);
      if (dm) d = dot(readVecS(dm[1]), readVecS(dm[2])); else d = readConst(rhs).v;
      if (n.length !== 3) throw err('The normal vector needs 3 components.');
      return { n, d };
    }
    const bits = s.split('=');
    if (bits.length !== 2) throw err('Write the plane like 2x − y + 4z = 12.');
    const t = withVars(['z'], () => ({ t: '-', a: parse(bits[0]), b: parse(bits[1]) }));
    if ([...varsIn(t)].some(v => !['x', 'y', 'z'].includes(v))) throw err('Use only x, y and z, e.g. 2x − y + 4z = 12.');
    const f = (x, y, z) => ev(t, { x, y, z });
    const F0 = f(0, 0, 0), n = [f(1, 0, 0) - F0, f(0, 1, 0) - F0, f(0, 0, 1) - F0];
    if (Math.abs(f(2, -3, 5) - (F0 + 2 * n[0] - 3 * n[1] + 5 * n[2])) > 1e-7 * Math.max(1, Math.abs(F0))) throw err('A plane has a linear equation, like 2x − y + 4z = 12.');
    return { n, d: -F0 };
  }
  function checkPlane(input, part) {
    const P = readPlane(input), A = readPlane(part.a);
    if (norm(P.n) < 1e-12) return R('wrong');
    const par = norm(cross(P.n, A.n)) <= 1e-7 * norm(P.n) * norm(A.n);
    if (!par) return R('wrong');
    const k = dot(P.n, A.n) / dot(A.n, A.n);
    if (Math.abs(P.d - k * A.d) <= 1e-7 * Math.max(1, Math.abs(P.d))) {
      if (part.form && !(typeof part.form.re === 'string' ? new RegExp(part.form.re) : part.form.re).test(normalise(input).replace(/\s+/g, ''))) return R('partial', part.form.msg);
      return R('correct');
    }
    return R('wrong', 'Right normal vector, but your plane does not pass through the right point.');
  }

  /* ---- general solutions of dy/dx = f(x, y): any form, with one arbitrary constant (C, A, B or k) ----
     The answer is G(x, y, C) = 0. At sample points (x0, y0), solve for C, then check that the curve through
     (x0, y0) has gradient f(x0, y0): Gx + Gy·f = 0. So y = x ln|x| + Cx, y/x = ln|x| + C and Ax = y − x ln x all pass. */
  const CONSTS = ['C', 'A', 'B', 'K'];
  function readOde(raw, vars) {
    let s = normalise(raw);
    if (!s.includes('=')) s = 'y=' + s;
    const bits = s.split('=');
    if (bits.length !== 2 || !bits[0].trim() || !bits[1].trim()) throw err('Write your answer as an equation, e.g. y = x ln x + Cx.');
    const all = ['x', 'y', ...CONSTS, ...(vars || [])];
    const t = withVars(all, () => ({ t: '-', a: parse(bits[0]), b: parse(bits[1]) }));
    const used = [...varsIn(t)];
    const bad = used.filter(v => !all.includes(v));
    if (bad.length) throw err(`Use only x, y and a constant such as C.`);
    const cs = used.filter(v => CONSTS.includes(v));
    if (cs.length > 1) throw err('Use just one arbitrary constant, e.g. C.');
    return { t, c: cs[0] || null };
  }
  function checkOde(input, part) {
    const G = readOde(input, part.vars), f = parse(normalise(part.f));
    const xd = part.dom || [0.4, 2.6], yd = part.ydom || [0.6, 2.4];
    const env = (x, y, C) => { const e = { x, y }; if (G.c) e[G.c] = C; return e; };
    const g = (x, y, C) => ev(G.t, env(x, y, C));
    let ok = 0, bad = 0;
    for (let k = 0; k < 24; k++) {
      const x0 = xd[0] + (xd[1] - xd[0]) * (((k * 0.618034) + 0.13) % 1), y0 = yd[0] + (yd[1] - yd[0]) * (((k * 0.381966) + 0.29) % 1);
      let C = 0;
      if (G.c) {   // solve G(x0, y0, C) = 0 for C (secant method)
        let c0 = 0.3, c1 = 1.7, g0 = g(x0, y0, c0), g1 = g(x0, y0, c1);
        for (let it = 0; it < 60 && isFinite(g1) && Math.abs(g1) > 1e-13; it++) {
          if (g1 === g0) break;
          const c2 = c1 - g1 * (c1 - c0) / (g1 - g0); c0 = c1; g0 = g1; c1 = c2; g1 = g(x0, y0, c1);
        }
        if (!isFinite(g1) || Math.abs(g1) > 1e-9) continue;
        C = c1;
      } else if (!(Math.abs(g(x0, y0, 0)) < 1e-9)) continue;
      const h = 1e-5;
      const Gx = (g(x0 + h, y0, C) - g(x0 - h, y0, C)) / (2 * h), Gy = (g(x0, y0 + h, C) - g(x0, y0 - h, C)) / (2 * h);
      const fv = ev(f, { x: x0, y: y0 });
      if (!isFinite(Gx) || !isFinite(Gy) || !isFinite(fv)) continue;
      if (Math.abs(Gy) < 1e-8) { bad++; continue; }
      if (Math.abs(Gx + Gy * fv) <= 1e-4 * (Math.abs(Gx) + Math.abs(Gy * fv) + 1e-9)) ok++; else bad++;
    }
    if (!G.c) {
      return R('wrong', 'The general solution needs an arbitrary constant, such as C.');
    }
    if (ok >= 5 && !bad) return R('correct');
    if (ok >= 5 && bad <= 2) return R('correct');
    return R('wrong');
  }

  /* ---- fill-in-the-boxes: values is an array, one per slot ---- */
  function checkSlot(val, slot) {
    if (val == null || String(val).trim() === '') return 'empty';
    try {
      if (slot.t === 'expr') return checkExpr(val, slot).status;
      const r = readConst(afterEquals(normalise(val)));
      const c = readConst(slot.a).v, m = numMatch(r.v, c);
      // approx: 3 s.f. is enough (e.g. regression coefficients); within: an estimate from a graph
      if (m === 'exact' || (slot.approx && m === '3sf') || (slot.within != null && Math.abs(r.v - c) <= slot.within + 1e-9)) return 'correct';
      return 'wrong';
    } catch (e) { return 'invalid'; }
  }
  function checkFill(values, part) {
    const slots = part.slots;
    const st = slots.map((s, i) => checkSlot(values && values[i], s));
    if (st.every(s => s === 'empty')) return { status: 'empty', msg: '', slots: st };
    if (st.every(s => s === 'correct')) return { status: 'correct', msg: '', slots: st };
    const c = st.filter(s => s === 'correct').length, empty = st.filter(s => s === 'empty').length;
    if (st.includes('invalid')) return { status: 'invalid', msg: "I can't read one of the boxes. Type a number, e.g. 3, −2 or 1/8.", slots: st };
    let msg = '';
    if (part.wrongs) for (const w of part.wrongs) if (w.v.every((v, i) => v == null || checkSlot(values[i], { a: v }) === 'correct')) { msg = w.msg; break; }
    if (!msg) msg = empty ? `Fill in every box (${empty} still empty).` : `${c} of ${slots.length} boxes are correct.`;
    return { status: c ? 'partial' : 'wrong', msg, slots: st };
  }

  function check(input, part) {
    if (part.t === 'fill') return checkFill(input, part);
    if (input == null || String(input).trim() === '') return R('empty');
    try {
      switch (part.t) {
        case 'num': return checkNum(input, part);
        case 'list': return checkList(input, part);
        case 'expr': return checkExpr(input, part);
        case 'ineq': return withApprox(part, () => checkIneq(input, part));
        case 'ineqs': return withApprox(part, () => checkIneqSet(input, part));
        case 'points': return checkPoints(input, part);
        case 'point': return checkPoint(input, part);
        case 'line': return checkLine(input, part);
        case 'eqn': return checkEqn(input, part);
        case 'vec': return checkVec(input, part);
        case 'point3': return checkPoint3(input, part);
        case 'cplx': return checkCplx(input, part);
        case 'vline': return checkVLine(input, part);
        case 'plane': return checkPlane(input, part);
        case 'ode': return checkOde(input, part);
        case 'choice': return R(+input === part.a ? 'correct' : 'wrong');
      }
    } catch (e) {
      if (e instanceof ReadError) return R('invalid', e.message);
      return R('invalid', "I can't read that answer.");
    }
    return R('invalid');
  }

  /* ---- live "reads as" preview: returns {tex} or {error} or null ---- */
  function preview(input, part) {
    if (!input || !String(input).trim()) return null;
    try {
      switch (part.t) {
        case 'num': { const r = readConst(afterEquals(normalise(input))); return { tex: tex(r.tree) }; }
        case 'expr': {
          let s = afterEquals(normalise(input)), c = '';
          const m = part.plusC && s.match(/^(.*?)\s*\+\s*([ckCKA])\s*$/); if (m) { s = m[1]; c = ' + ' + m[2]; }
          return { tex: withVars(part.vars, () => tex(parse(s))) + c };
        }
        case 'list': {
          const items = splitList(input);
          const trees = items.map(it => tex(readConst(it).tree));
          return { tex: (part.noX ? '' : (part.letter || 'x') + ' = ') + trees.join(',\\ \\ ') };
        }
        case 'ineq': return { tex: ineqTeX(readIneq(input)) };
        case 'ineqs': return { tex: readIneqSet(input).map(ineqTeX).join('\\ \\text{ or }\\ ') };
        case 'points': return { tex: readPoints(input).map(([x, y]) => `\\left(${tex(x.tree)},\\ ${tex(y.tree)}\\right)`).join(',\\ \\ ') };
        case 'point': { const [x, y] = readPoint(input); return { tex: `\\left(${tex(x.tree)},\\ ${tex(y.tree)}\\right)` }; }
        case 'line': { const r = readLine(input); return { tex: `${r.v} = ${Math.round(r.c * 1e6) / 1e6}` }; }
        case 'eqn': { const e = readEqn(input); return { tex: `${tex(e.a)} = ${tex(e.b)}` }; }
        case 'vec': { const v = readVec(input); return { tex: `\\begin{pmatrix}${v.map(a => +a.toFixed(6)).join('\\\\')}\\end{pmatrix}` }; }
        case 'cplx': return { tex: splitList(input).map(it => tex(parse(afterEquals(normalise(it))))).join(',\\ \\ ') };
        case 'ode': { const s = normalise(input), b = s.includes('=') ? s.split('=') : ['y', s]; return { tex: withVars(['x', 'y', ...CONSTS], () => `${tex(parse(b[0]))} = ${tex(parse(b[1]))}`) }; }
      }
    } catch (e) {
      return { error: e instanceof ReadError ? e.message : "I can't read that yet." };
    }
    return null;
  }
  function previewSlot(input, slot) {
    if (!input || !String(input).trim()) return null;
    try {
      const t = withVars(slot.vars, () => parse(afterEquals(normalise(input))));
      if (slot.t !== 'expr' && hasVar(t)) return { error: 'This box needs a number.' };
      return { tex: tex(t) };
    } catch (e) { return { error: e instanceof ReadError ? e.message : "I can't read that yet." }; }
  }

  /* ---------- plotting a graph: key points ---------- */
  // Grid the points snap to: every 0.5 across (0.25 if a key point needs it), and half a y grid step up.
  function plotSnap(g) {
    const keys = g.pts || [];
    if (g.snap) return { x: g.snap[0], y: g.snap[1] };
    const on = (v, st) => Math.abs(v / st - Math.round(v / st)) < 1e-9;
    // a key point at a quarter (such as x = 7/4) needs the finer grid; irrational ones such as ln 5 don't count
    return { x: keys.some(k => on(k[0], 0.25) && !on(k[0], 0.5)) ? 0.25 : 0.5, y: (g.ystep || g.step || 1) / 2 };
  }
  // pts: [[x, y], ...] placed by the student. Returns {status, msg, marks: ['ok'|'no', ...]}.
  // A point is right if it is on the curve to within half a snap step up, or is the nearest grid point
  // to a key point (key points such as (ln 5, 0) are not on the grid). At least MIN_PTS points show the shape.
  const MIN_PTS = 3;
  function checkPlot(pts, g) {
    const sn = plotSnap(g), ty = sn.y / 2 + 1e-9, tx = sn.x / 2 - 1e-9;
    const curves = g.fns.filter(fn => !fn.dash);
    const keys = g.pts || [];
    const nearKey = (x, y, k) => Math.abs(x - k[0]) <= tx && Math.abs(y - k[1]) <= ty;
    const onCurve = (x, y) => keys.some(k => nearKey(x, y, k)) || curves.some(fn => {
      const [a, b] = fn.dom || g.x; return x >= a - 1e-9 && x <= b + 1e-9 && Math.abs(fn.f(x) - y) <= ty; });
    pts = pts || [];
    const onAxis = k => Math.abs(k[0]) < 1e-9 || Math.abs(k[1]) < 1e-9;
    const where = g.keys || ('where it meets the axes' + (keys.some(k => !onAxis(k)) ? ' and the vertex' : ''));
    if (!pts.length) return { status: 'empty', msg: `Tap the grid to plot the key points: ${where}.`, marks: [] };
    const marks = pts.map(([x, y]) => onCurve(x, y) ? 'ok' : 'no');
    const wrong = marks.filter(m => m === 'no').length;
    const missing = keys.filter(k => !pts.some(([x, y]) => nearKey(x, y, k))).length;
    if (wrong) return { status: 'wrong', marks, msg: `${wrong} of your points ${wrong > 1 ? 'are' : 'is'} not on the graph (highlighted). Check ${wrong > 1 ? 'them' : 'it'} with the equation.` };
    if (missing) return { status: 'partial', marks, msg: `All your points are on the graph. There ${missing > 1 ? 'are' : 'is'} still ${missing} key point${missing > 1 ? 's' : ''} to plot: look for ${where}.` };
    if (pts.length < MIN_PTS) return { status: 'partial', marks, msg: `Your key point${keys.length > 1 ? 's are' : ' is'} right. Plot ${MIN_PTS - pts.length > 1 ? MIN_PTS - pts.length + ' more points' : 'one more point'} on the graph to show its shape.` };
    return { status: 'correct', marks, msg: `Well done! Your points are all on the graph.` };
  }

  /* ---------- typing examples in instructions ("Type a root like sqrt3/2.") ----------
     markTyping(text) finds the examples in "Type ..." sentences and returns a list of pieces:
     plain strings, and {typed, shown, tex} for each example. shown is how the answer box tidies it
     as it is typed (x^2 -> x², sqrt -> √, pi -> π, >= -> ⩾); tex is the typeset answer, given only when the
     example has a fraction or a power that stays as ^, so students can see what it will look like. */
  const SUPT = { 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' };
  const PLAINT = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-' };
  function tidyStep(pre) {   // the same rules as the answer boxes, applied as each character is typed
    let m;
    if ((m = pre.match(/\^(\d)$/))) return pre.slice(0, -2) + SUPT[m[1]];
    if (/\^-$/.test(pre)) return pre.slice(0, -2) + '⁻';
    if ((m = pre.match(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻](\d)$/))) return pre.slice(0, -1) + SUPT[m[1]];
    if ((m = pre.match(/([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)([a-zA-Z(.\/])$/))) return pre.slice(0, -(m[1].length + 1)) + '^' + [...m[1]].map(c => PLAINT[c]).join('') + m[2];
    if (/sqrt$/i.test(pre)) return pre.slice(0, -4) + '√';
    if (/(^|[^a-z])pi$/i.test(pre)) return pre.slice(0, -2) + 'π';
    if (/>=$/.test(pre)) return pre.slice(0, -2) + '⩾';
    if (/<=$/.test(pre)) return pre.slice(0, -2) + '⩽';
    if (/!=$/.test(pre)) return pre.slice(0, -2) + '≠';
    if (/\+-$/.test(pre)) return pre.slice(0, -2) + '±';
    return null;
  }
  function tidyTyped(raw) { let out = ''; for (const ch of raw) { out += ch; const t = tidyStep(out); if (t !== null) out = t; } return out; }
  function typedTex(raw) {
    if (!/\/|\^(?!\d(?![\d.\/a-zA-Z(]))/.test(raw) || /…|[<>]|^\^$/.test(raw)) return null;
    const tries = /=/.test(raw) ? [{ t: 'eqn' }] : [{ t: 'expr', vars: ['x', 'y', 'a', 'b', 'i', 'j', 'k', 't'], plusC: /\+\s*c\b/.test(raw) }, { t: 'num', exact: true }];
    for (const part of tries) { try { const r = preview(raw, part); if (r && !r.error && r.tex) return r.tex; } catch (e) {} }
    return null;
  }
  const ENGLISH = /^(a|an|the|your|all|each|both|it|its|use|using|three|two|one|this|that|them|and|for|in|natural|between|separated|answer|answers|numbers?|solutions?|vectors?|fractions?|roots?|powers?)\b/i;
  const looksTyped = z => /[\d^\/=<>√π()±+\-−×!|]/.test(z) || /^(pi|e|ln\w*|lg\w*|log\w*|sin|cos|tan|sec|cosec|cot|cbrt)\b/i.test(z);
  function markTyping(text) {
    text = String(text);
    if (!/\b[Tt]ype\b/.test(text)) return [text];
    const pieces = []; let last = 0;
    // sentences that contain "type"; "e.g." and decimal points don't end a sentence
    const re = /(?:^|(?<=[.!?:(]\s*)|(?<=,\s))(?:[^.!?]|!(?==))*?\b[Tt]ype\b(?:[^.!?]|!(?==)|\.(?=\S)|\.(?=\s?[a-z0-9(])|(?<=\.\.)\.\s)*[.!?]?/g;
    let m;
    while ((m = re.exec(text))) {
      if (!m[0]) { re.lastIndex++; continue; }
      const sent = m[0], start = m.index;
      const zones = [];   // [from, to] inside sent
      const trig = /\b(e\.g\.|like|as|with)\s+/g; let t, hasTrig = false;
      const cut = (from) => {   // a zone ends at the next trigger, a sentence end, or ", " + an English word
        const rest = sent.slice(from);
        const e = rest.search(/,?\s+(e\.g\.|like)\s|,\s+(separated|then|giving|with|using|e\.g\.)\b|,\s*$|(?<![.…])\.(?![.])\s*$|(?<![.…])\.(?![.])\s/);
        let to = from + (e < 0 ? rest.length : e);
        // a closing bracket that isn't part of the example, as in "(type 1/2)."
        const z = sent.slice(from, to), bal = (z.match(/\(/g) || []).length - (z.match(/\)/g) || []).length;
        if (bal < 0 && z.endsWith(')')) to -= 1;
        return to;
      };
      while ((t = trig.exec(sent))) {
        if (!/\b[Tt]ype\b/.test(sent.slice(0, t.index))) continue;
        hasTrig = true; const from = t.index + t[0].length; zones.push([from, cut(from)]);
      }
      if (!hasTrig) { const k = sent.search(/\b[Tt]ype\s+/); const from = k + sent.slice(k).match(/^[Tt]ype\s+/)[0].length; zones.push([from, cut(from)]); }
      const quotedOr = /"or"/.test(sent);
      // "Type π as pi", "<= or >= for ⩽": the sentence explains the keys, so show exactly what to type
      const rawMode = /\b[Tt]ype\s+([^\sA-Za-z0-9]{1,2}|§)\s+as\b/.test(sent) || /\sfor\s+[⩽⩾<>≠]/.test(sent) || /\(or type\b/.test(sent);
      zones.sort((a, b) => a[0] - b[0]);
      let pos = 0; const out = [];
      zones.forEach(([from, to]) => {
        if (from < pos) return;
        let zone = sent.slice(from, to);
        // "type "or" between them": the quoted word is what to type
        const q = zone.match(/^"([^"]+)"/);
        out.push(sent.slice(pos, from));
        if (q) { out.push({ raw: q[1], keep: true }); out.push(zone.slice(q[0].length)); pos = to; return; }
        const alts = quotedOr ? [zone] : zone.split(/(\s+or\s+|,\s+and\s+|\s+and\s+(?=[<>]))/);
        alts.forEach((a, i) => {
          if (i % 2 === 1) { out.push(a); return; }
          const tail = a.match(/\s+(for|between|key|in terms)\b.*$/); const core = tail ? a.slice(0, tail.index) : a;
          if (core && looksTyped(core) && !ENGLISH.test(core)) {
            // "5sqrt2 or 5√2" look the same once tidied: show one of them
            const prev = out[out.length - 2];
            if (!rawMode && prev && typeof prev === 'object' && tidyTyped(prev.raw) === tidyTyped(core) && /^\s+or\s+$/.test(out[out.length - 1])) out.pop();
            else out.push({ raw: core, keep: rawMode });
            if (tail) out.push(tail[0]);
          }
          else out.push(a);
        });
        pos = to;
      });
      out.push(sent.slice(pos));
      pieces.push(text.slice(last, start)); out.forEach(o => pieces.push(o)); last = start + sent.length;
    }
    pieces.push(text.slice(last));
    return pieces.filter(p => p !== '').map(p => typeof p === 'string' ? p : (() => {
      const raw = p.raw.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
      return p.keep ? { typed: true, raw, shown: raw, tex: null } : { typed: true, raw, shown: tidyTyped(raw), tex: typedTex(raw) };
    })());
  }

  // typingHTML(text, math, escape): the text as HTML, with each typing example as a keyboard chip
  // (and its typeset form, if useful). math(tex) renders maths; escape(plain) prepares plain text.
  // $...$ is maths as usual, and \$ is a dollar sign.
  const escH = x => String(x).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  function typingHTML(text, math, escape) {
    const segs = [];
    const t = String(text == null ? '' : text).replace(/\\\$/g, '').replace(/\$[^$]+\$/g, m => '' + (segs.push(m.slice(1, -1)) - 1) + '');
    const back = x => x.replace(/(\d+)/g, (_, i) => math(segs[+i])).replace(//g, '$');
    return markTyping(t).map(p => typeof p === 'string' ? back(escape(p))
      : `<span class="typed"><kbd>${escH(p.shown)}</kbd>${p.tex ? `<span class="typed-as"> → ${math(p.tex)}</span>` : ''}</span>`).join('');
  }
  return { check, preview, previewSlot, parse, ev, normalise, tex, readConst, checkPlot, plotSnap, markTyping, tidyTyped, typingHTML };
})();
if (typeof module !== 'undefined') module.exports = Engine;
