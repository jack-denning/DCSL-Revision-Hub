/* Answer boxes for the diagnostic and exam pages: the same typing tidy-up, symbol keys, maths preview
   and "How to type answers" help as the booklets (shared/ui.js). Exposes window.AnswerBox. */
const AnswerBox = (function () {
  const SUPD = { 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' };
  const PLAIN = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-' };
  function tidyEnd(pre) {
    let m;
    if ((m = pre.match(/\^(\d)$/))) return pre.slice(0, -2) + SUPD[m[1]];
    if (/\^-$/.test(pre)) return pre.slice(0, -2) + '⁻';
    if ((m = pre.match(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻](\d)$/))) return pre.slice(0, -1) + SUPD[m[1]];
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
  const NEEDS_MATHS = /[\/^√]|sqrt|log_|[⁰¹²³⁴⁵⁶⁷⁸⁹]{2}/i;
  const KEYSETS = {
    x2: ['x²', '²'], pow: ['xⁿ', '^'], sqrt: ['√', '√()', 1], exp: ['eˣ', 'e^('], ln: ['ln', 'ln('], lg: ['lg', 'lg('], log: ['log', 'log('], abs: ['|x|', '||', 1], logb: ['logₐ', 'log_'],
    br: ['( )', '()', 1], le: ['⩽', '⩽'], ge: ['⩾', '⩾'], ne: ['≠', '≠'], pm: ['±', '±'], pi: ['π', 'π'], sin: ['sin', 'sin('], cos: ['cos', 'cos('], tan: ['tan', 'tan('],
    deg: ['°', '°'], i: ['i', 'i'], j: ['j', 'j'], c: ['+ c', ' + c'], fact: ['n!', '!'], frac: ['a/b', '/'],
    k: ['k', 'k'], z: ['z', 'z'], lam: ['λ', 'λ'], cis: ['cis', 'cis('], arcsin: ['arcsin', 'arcsin('], arccos: ['arccos', 'arccos('], arctan: ['arctan', 'arctan('], C: ['+ C', ' + C'],
    vec3: ['( , , )', '(,,)', 3], ei: ['e^(iθ)', 'e^(i)', 1], cbrt: ['∛', 'cbrt()', 1]
  };
  const DEFAULT_KEYS = ['x2', 'pow', 'sqrt', 'exp', 'ln', 'lg', 'logb', 'br', 'le', 'ge', 'ne', 'pm'];
  const HELP = `<table>
    <tr><td>Fractions</td><td><code>1/8</code> · <code>(x+2)/5</code></td></tr>
    <tr><td>Powers</td><td><code>x^2</code> · <code>e^(2x+1)</code> · <code>2^-3</code></td></tr>
    <tr><td>Roots</td><td><code>sqrt(30)</code> or <code>√30</code> · <code>2±√3</code></td></tr>
    <tr><td>Logs</td><td><code>ln5</code> · <code>lg(40)</code> · <code>log_2(7)</code> for log<sub>2</sub>7</td></tr>
    <tr><td>Several answers</td><td>separate with commas: <code>x = 2, -4</code></td></tr>
    <tr><td>Coordinates</td><td><code>(3, 4)</code> · several points: <code>(3, 4), (-4, -3)</code></td></tr>
    <tr><td>Inequalities</td><td><code>x &gt;= 3</code> · <code>-2 &lt; x &lt; 5</code> · <code>x &lt; -2 or x &gt; 3</code></td></tr>
    <tr><td>Factorised form</td><td><code>(x-1)(x+2)(x-3)</code></td></tr>
  </table>
  <p style="margin:8px 0 0">As you type, <code>x^2</code> becomes x², <code>sqrt</code> becomes √ and <code>&gt;=</code> becomes ⩾. Fractions, roots and longer powers are also shown as written maths under the box, so you can check them.</p>`;

  // Insert a key's text at the cursor of an input; 'back' moves the cursor back inside brackets.
  function insert(inp, k) {
    const [, ins, back] = KEYSETS[k];
    const st0 = inp.selectionStart ?? inp.value.length, en = inp.selectionEnd ?? st0;
    inp.value = inp.value.slice(0, st0) + ins + inp.value.slice(en);
    const pos = st0 + ins.length - (back || 0);
    inp.focus(); inp.setSelectionRange(pos, pos);
  }

  return { tidy, NEEDS_MATHS, KEYSETS, DEFAULT_KEYS, HELP, insert };
})();
if (typeof module !== 'undefined') module.exports = AnswerBox;
