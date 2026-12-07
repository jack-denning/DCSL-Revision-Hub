/* Site navigation bar: Practice · Diagnostic · Exam style.
   Include straight after <body>:  <script src="shared/nav.js" data-base="" data-active="practice"></script>
   data-base is the path back to the site root ("" or "../"); data-active is practice, diagnostic or exam. */
(function () {
  const me = document.currentScript;
  const base = (me && me.dataset.base) || '';
  const active = (me && me.dataset.active) || '';
  const links = [
    { k: 'practice', label: 'Practice', href: base + 'index.html' },
    { k: 'diagnostic', label: 'Diagnostic', href: base + 'diagnostic/index.html' },
    { k: 'exam', label: 'Exam style', href: base + 'exam/index.html' }
  ];
  const css = `
.sitenav{display:block;position:relative;z-index:20;margin:0;padding:0;border:0;border-radius:0;box-shadow:none;background:#1f4e79;color:#fff;font:600 14px/1 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.sitenav .sn-in{background:none;border:0;box-shadow:none;max-width:1120px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:6px;min-height:44px}
.sitenav .sn-brand{color:#c9dcef;font-size:13px;letter-spacing:.02em;margin-right:auto;text-decoration:none;white-space:nowrap}
.sitenav .sn-brand:hover{color:#fff}
.sitenav a.sn-l{color:#e3edf7;text-decoration:none;padding:8px 12px;border-radius:8px;white-space:nowrap}
.sitenav a.sn-l:hover{background:rgba(255,255,255,.12);color:#fff}
.sitenav a.sn-l.sn-on{background:#fff;color:#1f4e79}
.sitenav a.sn-l:focus-visible{outline:3px solid #9fc0e3;outline-offset:1px}
@media (max-width:600px){.sitenav .sn-in{padding:0 10px;gap:2px}.sitenav .sn-brand{display:none}.sitenav .sn-in{justify-content:center}.sitenav a.sn-l{padding:8px 10px}}`;
  const st = document.createElement('style');
  st.textContent = css;
  document.head.appendChild(st);
  const nav = document.createElement('nav');
  nav.className = 'sitenav';
  nav.setAttribute('aria-label', 'Site');
  nav.innerHTML = `<div class="sn-in"><a class="sn-brand" href="${base}index.html">Additional Mathematics 0606</a>` +
    links.map(l => `<a class="sn-l${l.k === active ? ' sn-on' : ''}" href="${l.href}"${l.k === active ? ' aria-current="page"' : ''}>${l.label}</a>`).join('') + '</div>';
  if (me && me.parentNode === document.body) document.body.insertBefore(nav, me);
  else document.body.insertBefore(nav, document.body.firstChild);
})();
