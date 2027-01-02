/* ===== Page UI ===== */
(() => {
  const W = WORKSHEET;
  // The Challenge tab (challenges.js next to booklet.html: one harder question per topic) goes after Exam style.
  // It is extension work, so it doesn't count towards the topic's progress.
  if (typeof CHALLENGES !== 'undefined' && CHALLENGES[W.id] && !W.sections.some(s => s.id === 'challenge'))
    W.sections.push(Object.assign({ id: 'challenge', tab: 'Challenge', num: '★', isChallenge: true }, CHALLENGES[W.id]));
  // Other courses (e.g. aa-sl/) set STORE and COURSE_SHORT in their topics.js; 0606 has neither.
  const PREFIX = typeof STORE !== 'undefined' ? STORE : '0606-';
  const SHORT = typeof COURSE_SHORT !== 'undefined' ? COURSE_SHORT : '0606';
  const STORE_KEY = PREFIX + 'answers-' + W.id;
  // Learn units (aa-sl/learn-unit.html) set learn: true. They add stepped examples, guided questions whose steps open one
  // at a time, progress for each lesson, and 'look again at' links after a unit check. Nothing changes for booklets.
  const LEARN = !!W.learn;
  const state = { values: {}, self: {}, status: {}, unlocked: {}, checked: {}, done: {}, tries: {}, shown: {} };
  try { Object.assign(state, JSON.parse(localStorage.getItem(STORE_KEY) || '{}')); state.status = {}; state.unlocked = state.unlocked || {}; state.checked = state.checked || {}; ['done', 'tries', 'shown'].forEach(k => { state[k] = state[k] || {}; }); } catch (e) {}
  const save = () => { try { localStorage.setItem(STORE_KEY, JSON.stringify({ values: state.values, self: state.self, unlocked: state.unlocked, checked: state.checked, ...(LEARN ? { done: state.done, tries: state.tries, shown: state.shown } : {}) })); } catch (e) {} };

  // page header
  const TOPIC = W.topic.replace(/:\s*learning booklet$/i, '');
  document.title = `${W.num} ${TOPIC} · ${SHORT}`;
  const setText = (id, t) => { const n = document.getElementById(id); if (n) n.textContent = t; };
  setText('tnum', W.num); setText('ttitle', TOPIC);
  const pdfLink = document.getElementById('pdf'); if (pdfLink && W.pdf) pdfLink.href = W.pdf;

  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const K = (tex, display) => { try { return katex.renderToString(tex, { throwOnError: false, displayMode: !!display }); } catch (e) { return esc(tex); } };
  // text with $…$ maths; plain HTML tags such as <b>, <br> and <div> are allowed through
  // text with $maths$; \$ is a dollar sign, and typing examples ("Type a root like sqrt3/2") become keyboard chips
  const rich = s => Engine.typingHTML(s || '', K, t => t);
  // graph labels are written as plain text ("y = x² − 6x + 5", "y = e²ˣ − 4"): show them as typeset maths
  const SUPL = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-', 'ˣ': 'x', 'ʸ': 'y' };
  const labelTex = l => String(l).replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻ˣʸ]+/g, m => '^{' + [...m].map(c => SUPL[c]).join('') + '}')
    .replace(/−/g, '-').replace(/\b(ln|lg|sin|cos|tan)\b\s*/g, '\\$1 ');
  const labelHTML = l => String(l).startsWith('text:') ? esc(String(l).slice(5)) : K(labelTex(l));   // 'text:…' labels are plain words
  // Rules boxes: each rule is shown as its own card, so it's clear where one formula ends and the next begins.
  // A line such as "$a^m\times a^n=a^{m+n}\qquad a^m\div a^n=a^{m-n}$" is split at its top-level \qquad / \quad gaps
  // into separate rules, and the cards wrap onto the next line, so the rules never need a scroll bar.
  // A piece that carries on the one before (it starts with +, −, =, \cdots, or is a \text{…} condition such as
  // "only when −1 < r < 1") stays in the same card. Commas left over between rules are dropped.
  function splitFormula(tex) {
    const disp = /^\s*\\displaystyle\s*/.test(tex), body = tex.replace(/^\s*\\displaystyle\s*/, '');
    const out = []; let depth = 0, cur = '';
    for (let i = 0; i < body.length; i++) {
      const ch = body[i];
      if (ch === '{') depth++; else if (ch === '}') depth--;
      const m = depth === 0 && body.slice(i).match(/^\\q?quad(?![a-zA-Z])\s*/);
      if (m) { out.push(cur); cur = ''; i += m[0].length - 1; continue; }
      cur += ch;
    }
    out.push(cur);
    return out.map(x => x.trim().replace(/(?:\\[,;: ]|~|\s)*,(?:\\[,;: ]|~|\s)*$/, '').trim()).filter(Boolean).map(x => (disp ? '\\displaystyle ' : '') + x);
  }
  const CONT = /^(?:\\displaystyle\s*)?(?:[+\-=<>]|\\cdots|\\dots|\\ldots|\\le|\\ge|\\neq|\\approx)/;
  const COND = /^(?:\\displaystyle\s*)?(?:\\text|\\mathrm\{(?:for|when|where|if)|\(\\text)/;
  function ruleCards(formulas) {
    const cards = [];
    for (const f of formulas) {
      if (cards.length && CONT.test(f)) cards[cards.length - 1].push({ f, k: 'cont' });
      else if (cards.length && COND.test(f)) cards[cards.length - 1].push({ f, k: 'cond' });
      else cards.push([{ f, k: '' }]);
    }
    return cards.map(c => c.length === 1 ? `<span class="rule" data-tex="${encodeURIComponent(c[0].f)}">$${c[0].f}$</span>`
      : `<span class="rule multi">${c.map(x => `<span class="rl${x.k ? ' ' + x.k : ''}">$${x.f}$</span>`).join('')}</span>`).join('');
  }
  const wrapRules = html => String(html || '').replace(/(<div class="dm[^"]*">)([\s\S]*?)(<\/div>)/g, (all, open, inner, close) => {
    // a box holding only formulas becomes one set of cards; anything else keeps its words, with each formula carded
    if (/^\s*(?:\$[^$]+\$\s*)+$/.test(inner)) {
      const fs = [...inner.matchAll(/\$([^$]+)\$/g)].flatMap(m => splitFormula(m[1]));
      return open + `<span class="dmrow">${ruleCards(fs)}</span>` + close;
    }
    return open + inner.replace(/\$([^$]+)\$/g, (m, tex) => `<span class="dmrow">${ruleCards(splitFormula(tex))}</span>`) + close;
  });

  // Rules boxes: the words under the formulas are shown as bullet points, one per sentence, so each point is
  // separate. Maths ($…$) and tags are kept whole; abbreviations such as "e.g." and "s.f." don't end a sentence.
  // A lead-in ending with a colon ("From the formula booklet:") stays as a line above the list.
  const ABBR = /(?:\b(?:e\.g|i\.e|etc|s\.f|d\.p|cf|approx|vs|no|fig|eq|max|min)|\b[A-Za-z])\.$/i;
  function sentences(html) {
    // a line break, or a calculator instruction, always starts a new point (even after maths with no full stop)
    const chunks = String(html).split(/\s*<br\s*\/?>\s*|\s+(?=On the TI-Nspire)/i).filter(c => c.trim());
    // numbered steps ("<b>1</b> Rearrange …") become plain bullets: the number is dropped
    return chunks.flatMap(c => sentences1(c)).map(x => x.replace(/^(?:<b>\s*\d+\s*<\/b>|\d+[.)]|Step\s+\d+:?)\s*/i, ''));
  }
  function sentences1(html) {
    const keep = [];
    const t = html.replace(/\$[^$]*\$|<[^>]+>/g, m => { keep.push(m); return `\u0001${keep.length - 1}\u0002`; });
    const out = []; let cur = '';
    const parts = t.split(/(?<=[.!?])\s+/);
    parts.forEach((p, i) => {
      cur += (cur ? ' ' : '') + p;
      const next = parts[i + 1];
      const startsNew = next != null && /^(?:[A-Z"“‘(]|\u0001)/.test(next);
      if (next == null || (startsNew && !ABBR.test(cur.replace(/\u0001\d+\u0002/g, '#')))) { out.push(cur); cur = ''; }
    });
    if (cur) out.push(cur);
    return out.map(x => x.replace(/\u0001(\d+)\u0002/g, (m, k) => keep[k]).trim()).filter(Boolean);
  }
  // Notes written by hand (booklet 06) have loose text and formula rows: put them in the same shape as the others first.
  function tidyNote(html) {
    html = String(html || '').replace(/(?:\s*<span class="lawrow">(\$[^$]+\$)<\/span>)+/g, m =>
      '<div class="dm laws">' + [...m.matchAll(/<span class="lawrow">(\$[^$]+\$)<\/span>/g)].map(x => x[1]).join(' ') + '</div>');
    return html.split(/(<div class="(?:dm|kp)[^"]*">[\s\S]*?<\/div>)/).map(seg =>
      /^<div class="(?:dm|kp)/.test(seg) || !seg.trim() ? seg : `<div class="kp">${seg.trim()}</div>`).join('');
  }
  const bulletNotes = html => tidyNote(html).replace(/<div class="kp">([\s\S]*?)<\/div>/g, (all, inner) => {
    const ss = sentences(inner);
    // every sentence is a bullet, except a short line ending in a colon that introduces formulas
    let lead = '', tail = '';
    if (ss.length > 1 && /:\s*$/.test(ss[0]) && ss[0].length < 60) lead = ss.shift();
    if (ss.length > 1 && /:\s*$/.test(ss[ss.length - 1]) && ss[ss.length - 1].length < 60) tail = ss.pop();
    // a lone line ending in a colon, or carrying on from the formulas above ("where l is the last term"), stays plain
    if (!ss.length || (ss.length === 1 && !lead && !tail && (/:\s*$/.test(ss[0]) || /^(?:where|so|and|or|for)\b/.test(ss[0])))) return all;
    return `<div class="kp">${lead ? `<div class="kpl-lead">${lead}</div>` : ''}<ul class="kpl">${ss.map(x => `<li>${x}</li>`).join('')}</ul>${tail ? `<div class="kpl-lead">${tail}</div>` : ''}</div>`;
  });

  const CALC = '<svg viewBox="0 0 24 24" fill="none" stroke="#3d4650" stroke-width="1.6"><rect x="5" y="2.5" width="14" height="19" rx="2"/><rect x="7.5" y="5" width="9" height="4" rx=".6"/><g fill="#3d4650" stroke="none"><circle cx="9" cy="12.5" r="1"/><circle cx="12" cy="12.5" r="1"/><circle cx="15" cy="12.5" r="1"/><circle cx="9" cy="15.7" r="1"/><circle cx="12" cy="15.7" r="1"/><circle cx="15" cy="15.7" r="1"/><circle cx="9" cy="18.9" r="1"/><circle cx="12" cy="18.9" r="1"/><circle cx="15" cy="18.9" r="1"/></g></svg>';
  const NOCALC = CALC.replace('</svg>', '<line x1="3" y1="22" x2="21" y2="2" stroke="#c0392b" stroke-width="2"/></svg>').replace(/#3d4650/g, '#8a939d');

  const PLACEHOLDER = {
    num: 'Your answer', expr: 'Your answer', list: 'Your answer(s), separated by commas',
    ineq: 'e.g. x > 1', ineqs: 'e.g. -2 < x < 5, or x < -2 or x > 3', point: '( , )', points: '(x, y), (x, y)', line: 'e.g. y = 3 or x = −2', eqn: 'e.g. y = 2x + 3', vec: 'e.g. 3i − 4j',
    point3: '(x, y, z)', cplx: 'e.g. 3 − 2i', vline: 'e.g. r = (1, 2, 3) + λ(2, −1, 4)', plane: 'e.g. 2x − y + 4z = 12', ode: 'e.g. y = … + C'
  };

  const tabsEl = document.getElementById('tabs');
  const main = document.getElementById('main');
  const panels = {}; const tabBtns = {}; const registry = {};
  let lastInput = null;
  let exNo = 0;

  function buildExample(ex) {
    exNo++;
    const d = el('details', 'ex');   // starts closed; students open the examples they need
    d.appendChild(el('summary', '', `Worked example ${exNo}${ex.title ? ' ' + esc(ex.title) : ''}`));
    const inner = el('div', 'ex-in');
    if (ex.q) inner.appendChild(el('div', 'ex-q', rich(ex.q)));
    const tbl = el('table');
    ex.rows.forEach(r => {
      const tr = el('tr');
      if (ex.cols === 3) {
        tr.appendChild(el('td', 'm', K(r[0])));
        tr.appendChild(el('td', 'm', K('\\displaystyle ' + r[1])));
        tr.appendChild(el('td', 'c', r[2] ? rich(r[2]) : ''));
      } else {
        tr.appendChild(el('td', 'm', K('\\displaystyle ' + r[0])));
        tr.appendChild(el('td', 'c', r[1] ? rich(r[1]) : ''));
      }
      tbl.appendChild(tr);
    });
    const sc = el('div', 'ex-scroll'); sc.appendChild(tbl); inner.appendChild(sc);
    if (ex.graph) inner.appendChild(plot(GRAPHS[ex.graph], 'ex' + exNo));
    d.appendChild(inner);
    return d;
  }

  // Learn: a worked example that students step through. Each step asks a question first, then shows the working.
  function buildSteps(ex) {
    const d = el('article', 'steps');
    d.appendChild(el('div', 'steps-q', rich(ex.q)));
    if (ex.fig) d.appendChild(el('div', 'qfig', ex.fig));
    if (ex.graph) d.appendChild(plot(GRAPHS[ex.graph], 'st' + (++exNo)));
    const list = el('ol', 'steps-l'); d.appendChild(list);
    const ask = el('div', 'steps-ask'); d.appendChild(ask);
    let k = 0;
    const draw = focus => {
      list.innerHTML = '';
      ex.steps.slice(0, k).forEach(s => list.appendChild(el('li', '', `<div class="st-a">${rich(s[0])}</div><div class="st-m">${K('\\displaystyle ' + s[1])}</div>${s[2] ? `<div class="st-n">${rich(s[2])}</div>` : ''}`)));
      ask.innerHTML = '';
      const done = k >= ex.steps.length;
      if (!done) ask.appendChild(el('div', 'st-next', `<b>Step ${k + 1}.</b> ${rich(ex.steps[k][0])}`));
      const b = el('button', 'btn' + (done ? ' small' : ' primary'), done ? 'Start again' : 'Show this step'); b.type = 'button';
      b.addEventListener('click', () => { k = done ? 0 : k + 1; draw(true); });
      ask.appendChild(b);
      if (focus) b.focus({ preventScroll: true });
    };
    draw(false);
    return d;
  }
  // Learn: open the steps of a guided question one at a time. A step stays open once it has been reached.
  const isDone = id => state.status[id] === 'correct' || state.done[id] || state.shown[id];
  function gate(q) {
    if (!q || !q.guided) return;
    let open = true;
    q.parts.forEach((p, pi) => { const r = registry[`${q.id}-${pi}`]; if (!r) return; r.row.hidden = !open; if (!isDone(`${q.id}-${pi}`)) open = false; });
  }
  function showStep(id) {
    const r = registry[id]; if (!r.stepBox) return;
    r.stepBox.innerHTML = `<span class="hint-k">This step</span> ${K(r.part.showStep || r.part.show)}${r.part.why ? '<div>' + rich(r.part.why) + '</div>' : ''}`;
    r.stepBox.hidden = false; r.stepBtn.hidden = true;
  }

  /* ---------- build ---------- */
  W.sections.forEach(sec => {
    const b = el('button', 'tab', `<span class="tab-num">${sec.num}</span><span class="tab-label">${esc(sec.tab)}</span><span class="badge" hidden></span>`);
    b.setAttribute('role', 'tab'); b.dataset.id = sec.id;
    if (sec.isChallenge) b.classList.add('chal');
    b.addEventListener('click', () => { location.hash = sec.id; });
    tabsEl.appendChild(b); tabBtns[sec.id] = b;

    const panel = el('section', 'panel'); panel.id = 'panel-' + sec.id; panel.setAttribute('role', 'tabpanel');
    panel.appendChild(el('h2', 'sec-title', `<span class="sec-num">${sec.num}</span>${esc(sec.title)}`));
    if (sec.intro) panel.appendChild(el('p', 'lsn-links', sec.intro));
    if (sec.note) panel.appendChild(el('div', 'note', rich(wrapRules(bulletNotes(sec.note)))));
    if (sec.noteGraph) { const g = el('div', 'notegraph'); g.appendChild(plot(GRAPHS[sec.noteGraph], 'n' + sec.id)); panel.appendChild(g); }
    const exs = sec.examples || [];
    if (LEARN && exs.length) panel.appendChild(el('h3', 'lsn-h', 'Step through an example'));
    exs.filter(e => !e.at).forEach(e => panel.appendChild(e.steps ? buildSteps(e) : buildExample(e)));
    let prevKind = null;

    sec.qs.forEach(q => {
      exs.filter(e => e.at === q.n).forEach(e => panel.appendChild(buildExample(e)));
      if (LEARN && !sec.isCheck) {
        const kind = q.guided ? 'g' : 'p';
        if (kind !== prevKind) panel.appendChild(el('h3', 'lsn-h', q.guided ? 'Try one with help' : 'Practice'));
        prevKind = kind;
      }
      const qd = el('article', 'q' + (q.guided ? ' guided' : ''));
      qd.appendChild(el('div', 'qn', `<span>${q.n}</span><span class="calc" title="${q.calc ? 'Calculator allowed' : 'No calculator'}">${q.calc ? CALC : NOCALC}</span>`));
      const body = el('div', 'qbody');
      if (q.stem) body.appendChild(el('div', 'stem', rich(q.stem)));
      if (q.fig) body.appendChild(el('div', 'qfig', q.fig));   // a diagram given in the question (SVG)
      if (q.graph) { const g = el('div', 'notegraph'); g.appendChild(plot(GRAPHS[q.graph], q.id || 'q' + q.n)); body.appendChild(g); }   // a graph given in the question
      const partsEl = el('div', 'parts');
      let prevL = null;
      q.parts.forEach((p, pi) => {
        const id = `${q.id || 'q' + q.n}-${pi}`;
        const showLabel = p.l && p.l !== prevL; prevL = p.l;
        partsEl.appendChild(buildPart(p, q, id, showLabel, sec.id));
      });
      body.appendChild(partsEl);
      qd.appendChild(body);
      panel.appendChild(qd);
      gate(q);
    });

    const bar = el('div', 'actions');
    bar.innerHTML = `
      <button class="btn primary" data-act="check">Check answers</button>
      <button class="btn ghost" data-act="clear">Clear tab</button>
      <div class="score" aria-live="polite"></div>`;
    bar.addEventListener('click', e => {
      const act = e.target.closest('button')?.dataset.act; if (!act) return;
      if (act === 'check') checkSection(sec.id, true);
      if (act === 'clear') clearSection(sec.id, e.target.closest('button'));
    });
    if (LEARN) {
      const next = W.sections[W.sections.indexOf(sec) + 1];
      panel.appendChild(el('div', 'lookback'));
      if (sec.outro) panel.appendChild(el('p', 'lsn-links', sec.outro));
      const nb = el('a', 'btn nextl', next ? `Next<span class="nl">: ${esc(next.tab)}</span> →` : 'Back to all units'); nb.href = next ? '#' + next.id : 'learn.html';
      bar.insertBefore(nb, bar.querySelector('.score'));
    }
    panel.appendChild(bar);
    panels[sec.id] = panel; main.appendChild(panel);
  });

  /* ---------- tidying the box as you type: x^2 → x², sqrt → √, >= → ⩾ ---------- */
  const SUPD = { 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' };
  const PLAIN = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-' };
  const SUPS = '⁰¹²³⁴⁵⁶⁷⁸⁹⁻';
  function tidyEnd(pre) {
    let m;
    // a power: ^ then a digit (or a minus sign) becomes a superscript, and following digits stay up
    if ((m = pre.match(/\^(\d)$/))) return pre.slice(0, -2) + SUPD[m[1]];
    if (/\^-$/.test(pre)) return pre.slice(0, -2) + '⁻';
    if ((m = pre.match(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻](\d)$/))) return pre.slice(0, -1) + SUPD[m[1]];
    // a letter, bracket, point or slash straight after a superscript: put it back as ^… so e^2x and x^0.5 read as typed
    if ((m = pre.match(/([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)([a-zA-Z(.\/])$/))) return pre.slice(0, -(m[1].length + 1)) + '^' + [...m[1]].map(c => PLAIN[c]).join('') + m[2];
    if (/sqrt$/i.test(pre)) return pre.slice(0, -4) + '√';
    if (/(^|[^a-z])pi$/i.test(pre)) return pre.slice(0, -2) + 'π';
    if (/>=$/.test(pre)) return pre.slice(0, -2) + '⩾';
    if (/<=$/.test(pre)) return pre.slice(0, -2) + '⩽';
    if (/!=$/.test(pre)) return pre.slice(0, -2) + '≠';
    if (/\+-$/.test(pre)) return pre.slice(0, -2) + '±';
    if (/\*$/.test(pre) && !/\*\*$/.test(pre)) return pre.slice(0, -1) + '×';
    return null;
  }
  function tidy(inp, e) {
    if (!e || e.inputType !== 'insertText' || inp.selectionStart !== inp.selectionEnd) return;
    const c = inp.selectionStart, pre = inp.value.slice(0, c), post = inp.value.slice(c);
    const t = tidyEnd(pre);
    if (t === null || t === pre) return;
    inp.value = t + post; inp.setSelectionRange(t.length, t.length);
  }

  function hookInput(inp, id, secId, onChange) {
    inp.type = 'text'; inp.autocomplete = 'off'; inp.spellcheck = false;
    inp.setAttribute('autocapitalize', 'off'); inp.setAttribute('autocorrect', 'off');
    inp.addEventListener('focus', () => { lastInput = inp; });
    inp.addEventListener('input', e => { tidy(inp, e); onChange(e); });
    inp.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); checkPart(id); updateScore(secId, false); saveProgress(); } });
  }

  function buildPart(p, q, id, showLabel, secId) {
    const row = el('div', 'part t-' + p.t); row.dataset.id = id;
    row.appendChild(el('div', 'pl', showLabel ? `(${p.l})` : ''));
    const pb = el('div', 'pbody');
    const head = el('div', 'phead');
    const pq = el('div', 'pq', (p.t === 'graph' ? (p.q ? rich(p.q) : (GRAPHS[p.g].fns[0].label ? `Plot ${labelHTML(GRAPHS[p.g].fns[0].label)}` : 'Plot the graph')) + ' by tapping the grid to place its key points.' : rich(p.q)) + (p.marks ? ` <span class="marks">[${p.marks}]</span>` : ''));
    head.appendChild(pq);
    const ctrl = el('div', 'pctrl');
    head.appendChild(ctrl);
    pb.appendChild(head);
    const pv = el('div', 'pv'); const fb = el('div', 'fb');
    const reg = registry[id] = { part: p, q, row, secId, pv, fb };

    if (['num', 'expr', 'list', 'ineq', 'ineqs', 'point', 'points', 'line', 'eqn', 'vec', 'point3', 'cplx', 'vline', 'plane', 'ode'].includes(p.t)) {
      const wrap = el('div', 'inwrap');
      const inp = el('input', 'in');
      inp.placeholder = p.ph ? p.ph : (p.t === 'expr' && p.vars) ? `Your answer, in terms of ${p.vars.join(' and ')}` : PLACEHOLDER[p.t];
      inp.setAttribute('aria-label', `Question ${q.n} ${p.l ? '(' + p.l + ')' : ''} answer`);
      inp.value = state.values[id] || '';
      hookInput(inp, id, secId, () => { state.values[id] = inp.value; save(); setStatus(id, null); updatePreview(id, inp.value); });
      wrap.appendChild(inp);
      wrap.appendChild(el('span', 'icon', ''));
      ctrl.appendChild(wrap);
      reg.input = inp;
      if (inp.value) setTimeout(() => updatePreview(id, inp.value));
    } else if (p.t === 'fill' && p.grid) {
      // answer table: a header row (e.g. the classes or x values) over a row of boxes, like the table in the question.
      // grid: { head: [row label, ...column labels], label: label of the answer row }  (labels are text with $maths$, like a data table)
      row.classList.add('has-grid');
      const vals = Array.isArray(state.values[id]) ? state.values[id] : [];
      reg.slots = [];
      const box = el('div', 'fgrid');
      const tb = document.createElement('table'); tb.className = 'ftab';
      const tr1 = document.createElement('tr'), tr2 = document.createElement('tr');
      p.grid.head.forEach((h, i) => { const c = document.createElement('th'); c.innerHTML = rich(h); if (i === 0) c.className = 'rl'; tr1.appendChild(c); });
      const lab = document.createElement('th'); lab.className = 'rl'; lab.innerHTML = rich(p.grid.label); tr2.appendChild(lab);
      p.slots.forEach((sl, si) => {
        const c = document.createElement('td');
        const inp = el('input', 'slot');
        inp.setAttribute('aria-label', `Question ${q.n} ${p.l ? '(' + p.l + ')' : ''} column ${si + 1}`);
        inp.value = vals[si] || '';
        hookInput(inp, id, secId, () => {
          const v = Array.isArray(state.values[id]) ? state.values[id] : [];
          v[si] = inp.value; state.values[id] = v; save(); setStatus(id, null); updateSlotPreview(id, si, inp.value);
        });
        reg.slots[si] = inp;
        c.appendChild(inp); tr2.appendChild(c);
      });
      tb.appendChild(tr1); tb.appendChild(tr2);
      box.appendChild(tb);
      const wrap = el('div', 'fill');
      wrap.appendChild(box);
      wrap.appendChild(el('span', 'icon', ''));
      ctrl.appendChild(wrap);
    } else if (p.t === 'fill') {
      const wrap = el('div', 'fill');
      const vals = Array.isArray(state.values[id]) ? state.values[id] : [];
      reg.slots = [];
      p.pieces.forEach(pc => {
        if (pc.tex !== undefined) { wrap.appendChild(el('span', 'tx', K(pc.tex))); return; }
        const inp = el('input', 'slot' + (pc.sub ? ' sub' : '') + (pc.sup ? ' sup' : '') + (pc.wide ? ' wide' : ''));
        inp.setAttribute('aria-label', `Question ${q.n} ${p.l ? '(' + p.l + ')' : ''} box ${pc.s + 1}`);
        inp.value = vals[pc.s] || '';
        hookInput(inp, id, secId, () => {
          const v = Array.isArray(state.values[id]) ? state.values[id] : [];
          v[pc.s] = inp.value; state.values[id] = v; save(); setStatus(id, null); updateSlotPreview(id, pc.s, inp.value);
        });
        reg.slots[pc.s] = inp;
        wrap.appendChild(inp);
      });
      wrap.appendChild(el('span', 'icon', ''));
      ctrl.appendChild(wrap);
    } else if (p.t === 'choice') {
      const wrap = el('div', 'choices');
      p.opts.forEach((o, oi) => {
        const b = el('button', 'choice', esc(o)); b.type = 'button';
        if (String(state.values[id]) === String(oi)) b.classList.add('on');
        b.addEventListener('click', () => {
          state.values[id] = oi; save();
          wrap.querySelectorAll('.choice').forEach(x => x.classList.toggle('on', x === b));
          setStatus(id, null);
        });
        wrap.appendChild(b);
      });
      wrap.appendChild(el('span', 'icon', ''));
      ctrl.appendChild(wrap);
    } else if (p.t === 'self') {
      const ta = el('textarea', 'selfin'); ta.rows = 2; ta.placeholder = 'Write your explanation, then compare it with the model answer';
      ta.value = state.values[id] || '';
      ta.addEventListener('input', () => { state.values[id] = ta.value; save(); });
      pb.appendChild(ta);
      const sb = el('div', 'selfbar');
      const show = el('button', 'btn small', 'Compare with model answer'); show.type = 'button';
      const model = el('div', 'model', `<div class="model-ans">${rich(p.show)}</div><div class="selfmark"><span>Did you get it?</span><button type="button" class="btn small yes" data-v="y">✓ Yes</button><button type="button" class="btn small no" data-v="n">Not yet</button><span class="icon"></span></div>`);
      model.hidden = true;
      show.addEventListener('click', () => {
        if (!ta.value.trim() && model.hidden) { setStatus(id, { status: 'empty', msg: 'Write your own explanation first, then compare it with the model answer.' }); return; }
        model.hidden = !model.hidden; show.textContent = model.hidden ? 'Compare with model answer' : 'Hide model answer';
      });
      model.addEventListener('click', e => {
        const v = e.target.closest('button')?.dataset.v; if (!v) return;
        state.self[id] = v; save();
        state.checked[id] = 1; save();
        setStatus(id, { status: v === 'y' ? 'correct' : 'wrong', msg: '' }); updateScore(secId, false); saveProgress();
      });
      sb.appendChild(show); pb.appendChild(sb); pb.appendChild(model);
      reg.model = model; reg.showBtn = show;
      if (state.self[id]) setTimeout(() => setStatus(id, { status: state.self[id] === 'y' ? 'correct' : 'wrong' }));
    } else if (p.t === 'graph') {
      // plot the key points on a grid; the real graph appears once they are all right
      const G = GRAPHS[p.g], sn = Engine.plotSnap(G);
      const box = el('div', 'graph');
      const bar = el('div', 'plotbar', `<span class="snap">Points snap to every ${G.snapLabel || sn.x} across and every ${sn.y} up. Tap a point again to remove it.</span>`);
      const undo = el('button', 'btn small', 'Undo'); undo.type = 'button';
      const clr = el('button', 'btn small ghost', 'Clear'); clr.type = 'button';
      const chk = el('button', 'btn small primary', 'Check'); chk.type = 'button';
      bar.append(undo, clr, chk, el('span', 'icon', ''));
      pb.appendChild(box); pb.appendChild(bar);
      reg.graph = box; reg.G = G; reg.snap = sn; reg.marks = [];
      if (!Array.isArray(state.values[id])) state.values[id] = [];
      reg.draw = () => {
        box.innerHTML = '';
        box.appendChild(plot(G, id, { curve: state.status[id] === 'correct', snap: sn, user: state.values[id], marks: reg.marks }));
      };
      const changed = () => { reg.marks = []; save(); setStatus(id, null); reg.draw(); };
      box.addEventListener('click', e => {
        const svg = box.querySelector('svg'); if (!svg) return;
        const gm = geom(G), rc = svg.getBoundingClientRect();
        const X = (e.clientX - rc.left) / rc.width * gm.Wd, Y = (e.clientY - rc.top) / rc.height * gm.Ht;
        if (X < gm.pl - 8 || X > gm.Wd - gm.pr + 8 || Y < gm.pt - 8 || Y > gm.Ht - gm.pbm + 8) return;
        const snapTo = (v, st, lo, hi) => Math.min(hi, Math.max(lo, +(Math.round(v / st) * st).toFixed(4)));
        const x = snapTo(gm.ix(X), sn.x, gm.x0, gm.x1), y = snapTo(gm.iy(Y), sn.y, gm.y0, gm.y1);
        const P = state.values[id], j = P.findIndex(q => q[0] === x && q[1] === y);
        if (j >= 0) P.splice(j, 1); else { const k = G.free ? -1 : P.findIndex(q => q[0] === x); if (k >= 0) P.splice(k, 1); P.push([x, y]); }
        changed();
      });
      undo.addEventListener('click', () => { state.values[id].pop(); changed(); });
      clr.addEventListener('click', () => { state.values[id] = []; changed(); });
      chk.addEventListener('click', () => { checkPart(id); updateScore(secId, false); saveProgress(); });
      reg.draw();
    }

    pb.appendChild(pv); pb.appendChild(fb);

    // hint: only offered after the student has had a go and got it wrong
    const hintText = p.hint || q.hint;
    if (hintText) {
      const hb = el('div', 'hintbar'); hb.hidden = true;
      const btn = el('button', 'hintbtn', '💡 Need a hint?'); btn.type = 'button';
      const box = el('div', 'hint', `<span class="hint-k">Hint</span> ${rich(hintText)}`); box.hidden = true;
      btn.addEventListener('click', () => { box.hidden = !box.hidden; btn.textContent = box.hidden ? '💡 Need a hint?' : 'Hide hint'; });
      hb.appendChild(btn); pb.appendChild(hb); pb.appendChild(box);
      reg.hintBar = hb; reg.hintBox = box; reg.hintBtn = btn;
      if (state.unlocked[id]) hb.hidden = false;
    }
    if (q.guided) {
      const gb = el('div', 'gbar');
      if (p.t !== 'graph' && p.t !== 'self') {
        const cb = el('button', 'btn small primary', 'Check this step'); cb.type = 'button';
        cb.addEventListener('click', () => { checkPart(id); updateScore(secId, false); saveProgress(); });
        gb.appendChild(cb);
      }
      const sb = el('button', 'btn small', 'Show me this step'); sb.type = 'button'; sb.hidden = true;
      const box = el('div', 'hint'); box.hidden = true;
      reg.stepBtn = sb; reg.stepBox = box;
      sb.addEventListener('click', () => { state.shown[id] = 1; save(); showStep(id); gate(q); });
      gb.appendChild(sb); pb.appendChild(gb); pb.appendChild(box);
      if (state.shown[id]) showStep(id); else if ((state.tries[id] || 0) >= 2 && !state.done[id]) sb.hidden = false;
    }
    row.appendChild(pb);
    return row;
  }

  /* ---------- preview, checking, scoring ---------- */
  // The "Reads as" line under answer boxes. Set to true to bring it back.
  const SHOW_READS_AS = false;
  // Show the answer as typeset maths, but only when it holds something plain text shows badly:
  // a fraction, a power that is not a single superscript, a root or a log base. Set to false to switch it off.
  const SHOW_MATHS = true;
  const NEEDS_MATHS = /[\/^√]|sqrt|log_|[⁰¹²³⁴⁵⁶⁷⁸⁹]{2}/i;
  function showMaths(r, res) {
    if (!res || res.error) { r.pv.innerHTML = ''; r.pv.className = 'pv'; return; }
    r.pv.className = 'pv look'; r.pv.innerHTML = K(res.tex);
  }
  function updatePreview(id, val) {
    const r = registry[id];
    if (!SHOW_READS_AS) {
      if (SHOW_MATHS && val && NEEDS_MATHS.test(val)) showMaths(r, Engine.preview(val, r.part));
      else { r.pv.innerHTML = ''; r.pv.className = 'pv'; }
      return;
    }
    const res = Engine.preview(val, r.part);
    if (!res) { r.pv.innerHTML = ''; r.pv.className = 'pv'; return; }
    if (res.error) { r.pv.className = 'pv err'; r.pv.textContent = res.error; return; }
    r.pv.className = 'pv'; r.pv.innerHTML = `<span class="pv-k">Reads as</span> ${K(res.tex)}`;
  }
  function updateSlotPreview(id, si, val) {
    const r = registry[id]; const slot = r.part.slots[si];
    if (!SHOW_READS_AS) {
      if (SHOW_MATHS && val && NEEDS_MATHS.test(val)) showMaths(r, Engine.previewSlot(val, slot));
      else { r.pv.innerHTML = ''; r.pv.className = 'pv'; }
      return;
    }
    // only show a preview where the box holds something more than a plain number
    if (!val || /^\s*-?\d+(\.\d+)?\s*$/.test(val)) { r.pv.innerHTML = ''; r.pv.className = 'pv'; return; }
    const res = Engine.previewSlot(val, slot);
    if (!res) { r.pv.innerHTML = ''; return; }
    if (res.error) { r.pv.className = 'pv err'; r.pv.textContent = res.error; return; }
    r.pv.className = 'pv'; r.pv.innerHTML = `<span class="pv-k">Reads as</span> ${K(res.tex)}`;
  }

  const ICON = { correct: '✓', partial: '~', wrong: '✗', invalid: '?', empty: '–' };
  const LABEL = { correct: 'Correct', partial: 'Nearly', wrong: 'Not quite', invalid: "Can't read this", empty: 'Not answered' };
  function setStatus(id, res) {
    const r = registry[id];
    r.row.classList.remove('s-correct', 's-partial', 's-wrong', 's-invalid', 's-empty');
    const icon = r.row.querySelector('.inwrap .icon, .fill .icon, .choices .icon, .selfmark .icon, .plotbar .icon');
    if (r.slots) r.slots.forEach(s => s && s.classList.remove('ok', 'no', 'bad'));
    if (!res) { delete state.status[id]; if (icon) icon.textContent = ''; r.fb.innerHTML = ''; return; }
    state.status[id] = res.status;
    r.row.classList.add('s-' + res.status);
    if (icon) { icon.textContent = ICON[res.status]; icon.title = LABEL[res.status]; }
    if (r.slots && res.slots) res.slots.forEach((st, i) => { const s = r.slots[i]; if (!s) return; if (st === 'correct') s.classList.add('ok'); else if (st === 'wrong') s.classList.add('no'); else if (st === 'invalid') s.classList.add('bad'); });
    if ((res.status === 'wrong' || res.status === 'partial') && r.hintBar) { r.hintBar.hidden = false; state.unlocked[id] = 1; save(); }
    if (res.status === 'correct' && r.hintBar) { r.hintBar.hidden = true; r.hintBox.hidden = true; r.hintBtn.textContent = '💡 Need a hint?'; }
    if (r.part.t === 'self') { r.fb.innerHTML = res.status === 'empty' ? `<span class="fb-k">${LABEL.empty}</span> ${rich(res.msg)}` : ''; return; }
    const txt = res.msg ? rich(res.msg) : (res.status === 'wrong' ? 'Have another go.' : '');
    r.fb.innerHTML = ((res.status === 'correct' && r.part.t !== 'graph') || (res.status === 'empty' && !res.msg)) ? '' : `<span class="fb-k">${LABEL[res.status]}</span> ${txt}`;
    if (LEARN) {
      if (res.status === 'correct') {
        if (r.part.why) r.fb.innerHTML = `<span class="fb-k">Correct</span> ${rich(r.part.why)}`;
        if (r.q.guided) { if (!state.done[id]) { state.done[id] = 1; save(); } r.stepBtn.hidden = true; r.stepBox.hidden = true; gate(r.q); }
      } else if (!restoring && (res.status === 'wrong' || res.status === 'partial')) {
        state.tries[id] = (state.tries[id] || 0) + 1; save();
        if (r.q.guided && state.tries[id] >= 2 && !state.shown[id]) r.stepBtn.hidden = false;
      }
    }
  }
  let restoring = false;
  function checkPart(id) {
    const r = registry[id]; const p = r.part;
    if (p.t === 'graph') {
      const res = Engine.checkPlot(state.values[id], r.G);
      r.marks = res.marks; setStatus(id, res); r.draw();
      if (res.status === 'empty') delete state.checked[id]; else state.checked[id] = 1;
      save(); return;
    }
    if (p.t === 'self') { if (state.self[id]) setStatus(id, { status: state.self[id] === 'y' ? 'correct' : 'wrong' }); else setStatus(id, { status: 'empty', msg: 'Write your explanation, then compare it with the model answer.' }); return; }
    let v;
    if (p.t === 'choice') v = state.values[id];
    else if (p.t === 'fill') v = r.slots.map(s => s.value);
    else v = r.input.value;
    const res = Engine.check(v === undefined ? '' : v, p);
    setStatus(id, res);
    if (res.status === 'empty') delete state.checked[id]; else state.checked[id] = 1;
    save();
  }
  function saveProgress() {
    const all = Object.keys(registry);
    const ids = all.filter(id => registry[id].secId !== 'challenge');   // the Challenge tab is not part of the progress
    const chIds = all.filter(id => registry[id].secId === 'challenge');
    const c = ids.filter(id => state.status[id] === 'correct').length;
    const tried = ids.filter(id => state.checked[id]).length;
    const rec = { c, t: ids.length, tried, at: Date.now() };
    if (chIds.length) rec.ch = { c: chIds.filter(id => state.status[id] === 'correct').length, t: chIds.length };
    if (LEARN) { rec.sec = {}; W.sections.forEach(s => { const l = partsOf(s.id); rec.sec[s.id] = { c: l.filter(id => state.status[id] === 'correct').length, t: l.length, tried: l.filter(id => state.checked[id]).length }; }); }
    try { localStorage.setItem(PREFIX + 'progress-' + W.id, JSON.stringify(rec)); } catch (e) {}
  }
  function partsOf(secId) { return Object.keys(registry).filter(id => registry[id].secId === secId); }
  function checkSection(secId) {
    partsOf(secId).forEach(checkPart);
    updateScore(secId, true);
    saveProgress();
    if (LEARN) lookBack(secId);
  }
  // Learn: after checking a unit check, link to the lessons behind the answers that aren't right yet
  function lookBack(secId) {
    const sec = W.sections.find(s => s.id === secId), box = panels[secId].querySelector('.lookback');
    if (!sec || !sec.isCheck) return;
    const miss = new Map();
    partsOf(secId).forEach(id => { const q = registry[id].q; if (q.from && state.status[id] !== 'correct') miss.set(q.from.href, q.from.name); });
    box.innerHTML = miss.size ? `<b>Look again at:</b> ${[...miss].map(([h, n]) => `<a href="${h}">${esc(n)}</a>`).join('')}` : '';
  }
  function updateScore(secId, announce) {
    const ids = partsOf(secId);
    const st = ids.map(id => state.status[id]);
    const checked = st.filter(Boolean).length;
    const c = st.filter(s => s === 'correct').length, pz = st.filter(s => s === 'partial').length;
    const panel = panels[secId]; const box = panel.querySelector('.score');
    if (!checked) { box.innerHTML = ''; tabBtns[secId].querySelector('.badge').hidden = true; return; }
    box.innerHTML = `<b>${c}</b> / ${ids.length} correct${pz ? ` <span class="sc-p">· ${pz} nearly</span>` : ''}`;
    const bd = tabBtns[secId].querySelector('.badge'); bd.hidden = false; bd.textContent = `${c}/${ids.length}`;
    bd.classList.toggle('full', c === ids.length);
    if (announce && c === ids.length) box.innerHTML += ' <span class="sc-all">— all correct!</span>';
  }
  function clearSection(secId, btn) {
    if (!btn.classList.contains('confirm')) {
      btn.classList.add('confirm'); btn.textContent = 'Click again to clear';
      setTimeout(() => { btn.classList.remove('confirm'); btn.textContent = 'Clear tab'; }, 3000);
      return;
    }
    btn.classList.remove('confirm'); btn.textContent = 'Clear tab';
    Object.keys(registry).filter(id => registry[id].secId === secId).forEach(id => {
      const r = registry[id];
      delete state.values[id]; delete state.self[id]; delete state.unlocked[id]; delete state.checked[id]; delete state.done[id]; delete state.tries[id]; delete state.shown[id]; setStatus(id, null);
      if (r.input) { r.input.value = ''; updatePreview(id, ''); }
      if (r.slots) { r.slots.forEach(s => { if (s) s.value = ''; }); r.pv.innerHTML = ''; }
      if (r.graph) { state.values[id] = []; r.marks = []; r.draw(); }
      if (r.hintBar) { r.hintBar.hidden = true; r.hintBox.hidden = true; r.hintBtn.textContent = '💡 Need a hint?'; }
      r.row.querySelectorAll('.choice.on').forEach(b => b.classList.remove('on'));
      const ta = r.row.querySelector('textarea'); if (ta) ta.value = '';
      if (r.stepBtn) { r.stepBtn.hidden = true; r.stepBox.hidden = true; gate(r.q); }
    });
    if (LEARN) panels[secId].querySelector('.lookback').innerHTML = '';
    save(); updateScore(secId, false); saveProgress();
  }

  /* ---------- tabs ---------- */
  function show(id) {
    if (!panels[id]) id = W.sections[0].id;
    const sec = W.sections.find(x => x.id === id);
    try { localStorage.setItem(PREFIX + (LEARN ? 'learn-last' : 'last'), JSON.stringify({ t: W.id, sec: id, title: sec ? `${sec.num} ${sec.title}` : '' })); } catch (e) {}
    Object.entries(panels).forEach(([k, p]) => { p.hidden = k !== id; tabBtns[k].classList.toggle('on', k === id); tabBtns[k].setAttribute('aria-selected', k === id); });
    window.scrollTo(0, 0);
    try { tabBtns[id].scrollIntoView({ block: 'nearest', inline: 'center' }); } catch (e) {}
    fitRules(panels[id]);
  }
  // A rule card too wide for the screen (a long formula on a phone): first break the formula onto more lines at a
  // top-level = or + / −, then, if it still doesn't fit, make its maths a little smaller.
  function breakTex(tex, parts) {
    const disp = /^\s*\\displaystyle\s*/.test(tex);
    // \left| … \right| can't be split across lines, so use plain large bars instead
    const body = tex.replace(/^\s*\\displaystyle\s*/, '').replace(/\\left\|/g, '\\Big|').replace(/\\right\|/g, '\\Big|');
    const cuts = []; let d = 0;
    for (let i = 0; i < body.length; i++) {
      const ch = body[i];
      if (ch === '{' || ch === '(' || ch === '[') d++; else if (ch === '}' || ch === ')' || ch === ']') d--;
      else if (i > 0 && d === 0 && (ch === '=' || ch === '+' || ch === '-') && !/[\\^_{(=]/.test(body[i - 1])) cuts.push(i);
    }
    if (!cuts.length) return null;
    const out = []; let start = 0;
    for (let k = 1; k < parts; k++) {
      const target = start + (body.length - start) / (parts - k + 1);
      const c = cuts.filter(x => x > start + 2).reduce((b, x) => Math.abs(x - target) < Math.abs(b - target) ? x : b, Infinity);
      if (!isFinite(c)) break;
      out.push(body.slice(start, c)); start = c;
    }
    out.push(body.slice(start));
    return out.map(x => (disp ? '\\displaystyle ' : '') + x.trim());
  }
  function fitRules(panel) {
    if (!panel) return;
    panel.querySelectorAll('.note .rule').forEach(r => {
      const box = r.closest('.note'); if (!box) return;
      const cs = getComputedStyle(box), room = () => box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      const tex = r.dataset.tex ? decodeURIComponent(r.dataset.tex) : null;
      if (tex) { r.className = 'rule'; r.innerHTML = K(tex); }   // start again from one line (the screen may have grown)
      r.style.fontSize = '';
      if (tex && r.scrollWidth > room() * 1.05 + 1) {
        for (let n = 2; n <= 4; n++) {
          const bits = breakTex(tex, n); if (!bits) break;
          r.className = 'rule multi';
          r.innerHTML = bits.map((b, i) => `<span class="rl${i ? ' cont' : ''}">${K(b)}</span>`).join('');
          if (r.scrollWidth <= room() + 1) break;
        }
      }
      const over = () => r.scrollWidth > Math.min(room(), r.clientWidth) + 1;
      for (let f = 0.95; f >= 0.6 && over(); f -= 0.05) r.style.fontSize = f.toFixed(2) + 'em';
    });
  }
  let fitT = null;
  const refit = () => Object.values(panels).forEach(p => { if (!p.hidden) fitRules(p); });
  window.addEventListener('resize', () => { clearTimeout(fitT); fitT = setTimeout(refit, 150); });
  try { document.fonts.ready.then(refit); } catch (e) {}   // the maths fonts change the widths once they have loaded
  window.addEventListener('load', refit);
  window.addEventListener('hashchange', () => show(location.hash.slice(1)));
  show(location.hash.slice(1));

  /* ---------- restore ticks and crosses from earlier visits ---------- */
  setTimeout(() => {
    restoring = true;
    Object.keys(state.checked).forEach(id => { if (registry[id]) checkPart(id); });
    restoring = false;
    W.sections.forEach(sec => updateScore(sec.id, false));
    saveProgress();
  });

  /* ---------- symbol keys ---------- */
  // a booklet can choose its own keys with keys: [...] in its WORKSHEET; each key is [label, text to insert, cursor steps back]
  const KEYSETS = {
    x2: ['x²', '²'], pow: ['xⁿ', '^'], sqrt: ['√', '√()', 1], exp: ['eˣ', 'e^('], ln: ['ln', 'ln('], lg: ['lg', 'lg('], log: ['log', 'log('], abs: ['|x|', '||', 1], logb: ['logₐ', 'log_'],
    br: ['( )', '()', 1], ge: ['⩾', '⩾'], ne: ['≠', '≠'], pm: ['±', '±'], pi: ['π', 'π'], sin: ['sin', 'sin('], cos: ['cos', 'cos('], tan: ['tan', 'tan('],
    deg: ['°', '°'], i: ['i', 'i'], j: ['j', 'j'], a: ['a', 'a'], b: ['b', 'b'], c: ['+ c', ' + c'], fact: ['n!', '!'], frac: ['a/b', '/'],
    // AA HL
    k: ['k', 'k'], z: ['z', 'z'], lam: ['λ', 'λ'], cis: ['cis', 'cis('], arcsin: ['arcsin', 'arcsin('], arccos: ['arccos', 'arccos('], arctan: ['arctan', 'arctan('],
    C: ['+ C', ' + C'], le: ['⩽', '⩽'], cbrt: ['∛', 'cbrt()', 1], vec3: ['( , , )', '(,,)', 3], ei: ['e^(iθ)', 'e^(i)', 1], abs2: ['|x|', '||', 1]
  };
  const KEYS = (W.keys || ['x2', 'pow', 'sqrt', 'exp', 'ln', 'lg', 'logb', 'br', 'ge', 'ne', 'pm']).map(k => KEYSETS[k]);
  const keysEl = document.getElementById('keys');
  KEYS.forEach(([label, ins, back]) => {
    const b = el('button', 'key', esc(label)); b.type = 'button'; b.tabIndex = -1;
    b.addEventListener('mousedown', e => e.preventDefault());
    b.addEventListener('click', () => {
      const inp = lastInput; if (!inp || !document.body.contains(inp)) return;
      const s = inp.selectionStart ?? inp.value.length, e2 = inp.selectionEnd ?? s;
      inp.value = inp.value.slice(0, s) + ins + inp.value.slice(e2);
      const pos = s + ins.length - (back || 0);
      inp.focus(); inp.setSelectionRange(pos, pos);
      inp.dispatchEvent(new Event('input'));
    });
    keysEl.insertBefore(b, document.getElementById('helpbtn'));
  });
  const help = document.getElementById('help'), helpBtn = document.getElementById('helpbtn');
  helpBtn.addEventListener('click', () => { help.hidden = !help.hidden; helpBtn.setAttribute('aria-expanded', !help.hidden); });

  /* ---------- graph plotting ---------- */
  // o.curve === false hides the curve and its labels; o.snap draws a faint snap grid; o.user is the student's points
  function geom(g) {
    const Wd = 420, Ht = 320, pl = 34, pr = 14, pt = 14, pbm = 26;
    const [x0, x1] = g.x, [y0, y1] = g.y;
    const sx = x => pl + (x - x0) / (x1 - x0) * (Wd - pl - pr);
    const sy = y => Ht - pbm - (y - y0) / (y1 - y0) * (Ht - pt - pbm);
    const ix = X => x0 + (X - pl) / (Wd - pl - pr) * (x1 - x0);
    const iy = Y => y0 + (Ht - pbm - Y) / (Ht - pt - pbm) * (y1 - y0);
    return { Wd, Ht, pl, pr, pt, pbm, x0, x1, y0, y1, sx, sy, ix, iy };
  }
  function plot(g, uid, o = {}) {
    const { Wd, Ht, pl, pr, pt, pbm, x0, x1, y0, y1, sx, sy } = geom(g);
    const showCurve = o.curve !== false;
    const COL = ['#1f4e79', '#c0392b'];
    let s = `<svg viewBox="0 0 ${Wd} ${Ht}" class="plot" role="img" aria-label="Graph"><defs><clipPath id="c${uid}"><rect x="${pl}" y="${pt}" width="${Wd - pl - pr}" height="${Ht - pt - pbm}"/></clipPath></defs>`;
    const xs = g.step, ys = g.ystep || g.step;
    if (o.snap) {
      for (let x = Math.ceil(x0 / o.snap.x) * o.snap.x; x <= x1 + 1e-9; x += o.snap.x) s += `<line x1="${sx(x)}" y1="${pt}" x2="${sx(x)}" y2="${Ht - pbm}" class="gs"/>`;
      for (let y = Math.ceil(y0 / o.snap.y) * o.snap.y; y <= y1 + 1e-9; y += o.snap.y) s += `<line x1="${pl}" y1="${sy(y)}" x2="${Wd - pr}" y2="${sy(y)}" class="gs"/>`;
    }
    // g.xticks: [[x, 'label'], ...] replaces the evenly spaced x grid, e.g. multiples of π for trig graphs
    const XT = g.xticks || (() => { const a = []; for (let x = Math.ceil(x0 / xs) * xs; x <= x1 + 1e-9; x += xs) a.push([x, String(+x.toFixed(2))]); return a; })();
    XT.forEach(([x]) => { s += `<line x1="${sx(x)}" y1="${pt}" x2="${sx(x)}" y2="${Ht - pbm}" class="gl"/>`; });
    for (let y = Math.ceil(y0 / ys) * ys; y <= y1 + 1e-9; y += ys) s += `<line x1="${pl}" y1="${sy(y)}" x2="${Wd - pr}" y2="${sy(y)}" class="gl"/>`;
    const ax = Math.min(Math.max(0, y0), y1), ay = Math.min(Math.max(0, x0), x1);
    s += `<line x1="${pl}" y1="${sy(ax)}" x2="${Wd - pr}" y2="${sy(ax)}" class="ax"/><line x1="${sx(ay)}" y1="${pt}" x2="${sx(ay)}" y2="${Ht - pbm}" class="ax"/>`;
    XT.forEach(([x, lab]) => { if (Math.abs(x) > 1e-9) s += `<text x="${sx(x)}" y="${Math.min(sy(ax) + 13, Ht - 6)}" class="tk" text-anchor="middle">${esc(lab)}</text>`; });
    for (let y = Math.ceil(y0 / ys) * ys; y <= y1 + 1e-9; y += ys) if (Math.abs(y) > 1e-9) s += `<text x="${Math.max(sx(ay) - 5, pl - 4)}" y="${sy(y) + 4}" class="tk" text-anchor="end">${+y.toFixed(2)}</text>`;
    const [axX, axY] = g.axes || ['x', 'y'];
    s += `<text x="${Wd - pr - 2}" y="${sy(ax) - 5}" class="axl" text-anchor="end">${esc(axX)}</text><text x="${sx(ay) + 6}" y="${pt + 10}" class="axl">${esc(axY)}</text>`;
    s += `<g clip-path="url(#c${uid})">`;
    if (showCurve) (g.lines || []).forEach(L => {
      if (L.x !== undefined) s += `<line x1="${sx(L.x)}" y1="${pt}" x2="${sx(L.x)}" y2="${Ht - pbm}" class="asy"/>`;
      else s += `<line x1="${pl}" y1="${sy(L.y)}" x2="${Wd - pr}" y2="${sy(L.y)}" class="asy"/>`;
    });
    const legend = [];
    if (showCurve) g.fns.forEach(fn => {
      const [a, b] = fn.dom || [x0, x1]; const N = 700; let d = '', pen = false;
      const lim = (y1 - y0) * 3;
      for (let k = 0; k <= N; k++) {
        const x = a + (b - a) * k / N, y = fn.f(x);
        if (!isFinite(y) || y > y1 + lim || y < y0 - lim) { pen = false; continue; }
        d += `${pen ? 'L' : 'M'}${sx(x).toFixed(1)},${sy(y).toFixed(1)}`; pen = true;
      }
      const color = fn.color || COL[(fn.c || 1) - 1];
      const cv = fn.color ? 'cx' : 'c' + (fn.c || 1);   // class lets the black & white theme recolour curves
      s += `<path d="${d}" class="cv ${cv}" fill="none" stroke="${color}" stroke-width="${fn.dash ? 1.4 : 2.4}" ${fn.dash ? 'stroke-dasharray="5 4"' : ''} stroke-linejoin="round"/>`;
      legend.push([fn.label, color, fn.dash, cv]);
    });
    s += `</g>`;
    if (showCurve) (g.pts || []).forEach(([x, y, lab]) => {
      const X = sx(x), Y = sy(y);
      const right = X < Wd - 90;
      s += `<circle cx="${X}" cy="${Y}" r="3.6" class="pt"/><text x="${X + (right ? 7 : -7)}" y="${Y - 7}" class="ptl" text-anchor="${right ? 'start' : 'end'}">${esc(lab)}</text>`;
    });
    (o.user || []).forEach(([x, y], i) => { s += `<circle cx="${sx(x)}" cy="${sy(y)}" r="6" class="up ${(o.marks || [])[i] || ''}"/>`; });
    s += `</svg>`;
    const wrap = el('div', 'plotwrap' + (o.user ? ' board' : ''), s);
    const lg = el('div', 'legend', legend.map(([l, c, dash, cv]) => `<span><i class="${cv}" style="border-color:${c};${dash ? 'border-top-style:dashed' : ''}"></i>${l ? labelHTML(l) : ''}</span>`).join('') + (g.lines ? '<span><i class="asyi"></i>asymptote</span>' : ''));
    if (legend.length) wrap.appendChild(lg);
    return wrap;
  }
})();
