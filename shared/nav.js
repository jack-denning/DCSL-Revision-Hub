/* Site navigation bar: Practice · Diagnostic · Exam style.
   Include straight after <body>:  <script src="shared/nav.js" data-base="" data-active="practice"></script>
   data-base is the path back to the site root ("" or "../"); data-active is practice, diagnostic or exam.
   It also holds the Black & white switch, which loads shared/theme-mono.css on every page. */
(function () {
  const me = document.currentScript;
  const base = (me && me.dataset.base) || '';
  const active = (me && me.dataset.active) || '';
  // Optional, for other courses in subfolders (e.g. aa-sl/): data-home is the path to that course's pages
  // (defaults to data-base), data-brand its name, data-links which links to show (e.g. "practice").
  const home = (me && me.dataset.home !== undefined) ? me.dataset.home : base;
  const brand = (me && me.dataset.brand) || 'Additional Mathematics 0606';
  const only = me && me.dataset.links ? me.dataset.links.split(',') : null;
  const links = [
    { k: 'practice', label: 'Practice', href: home + 'index.html' },
    { k: 'diagnostic', label: 'Diagnostic', href: home + 'diagnostic/index.html' },
    { k: 'exam', label: 'Exam style', href: home + 'exam/index.html' }
  ].filter(l => !only || only.includes(l.k));
  // ---------- Black & white theme: remembered on this device (key 'theme-0606', which Reset doesn't clear).
  // The class goes on <html> straight away; the page stays hidden until the theme stylesheet has loaded, so it never flashes.
  const THEME_KEY = 'theme-0606', THEME_V = '2026-12-08a';
  let mono = false;
  try { mono = localStorage.getItem(THEME_KEY) === 'mono'; } catch (e) {}
  const root = document.documentElement;
  if (mono) root.classList.add('mono');
  root.setAttribute('data-page', active);   // lets the theme tell the hub/booklets apart from the diagnostic and exam pages
  const link = document.createElement('link');
  link.rel = 'stylesheet'; link.href = base + 'shared/theme-mono.css?v=' + THEME_V;
  const ready = () => root.classList.add('theme-ready');
  link.onload = ready; link.onerror = ready; setTimeout(ready, 1500);
  document.head.appendChild(link);

  const css = `
html.mono:not(.theme-ready) body{visibility:hidden}
.sitenav{display:block;position:relative;z-index:20;margin:0;padding:0;border:0;border-radius:0;box-shadow:none;background:#1f4e79;color:#fff;font:600 14px/1 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.sitenav .sn-in{background:none;border:0;box-shadow:none;max-width:1120px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:6px;min-height:44px}
.sitenav .sn-brand{color:#c9dcef;font-size:13px;letter-spacing:.02em;margin-right:auto;text-decoration:none;white-space:nowrap}
.sitenav .sn-brand:hover{color:#fff}
.sitenav a.sn-l{color:#e3edf7;text-decoration:none;padding:8px 12px;border-radius:8px;white-space:nowrap}
.sitenav a.sn-l:hover{background:rgba(255,255,255,.12);color:#fff}
.sitenav a.sn-l.sn-on{background:#fff;color:#1f4e79}
.sitenav a.sn-l:focus-visible{outline:3px solid #9fc0e3;outline-offset:1px}
.sitenav .sn-theme{display:inline-flex;align-items:center;gap:8px;margin-left:10px;padding:6px 10px;border:1px solid rgba(255,255,255,.35);border-radius:999px;background:none;color:#fff;font:600 13px/1 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;cursor:pointer;white-space:nowrap}
.sitenav .sn-theme:hover{border-color:#fff}
.sitenav .sn-theme:focus-visible{outline:3px solid #9fc0e3;outline-offset:1px}
.sitenav .sn-sw{position:relative;flex:0 0 auto;width:28px;height:16px;border-radius:8px;background:rgba(255,255,255,.35);transition:background .15s}
.sitenav .sn-sw i{position:absolute;top:2px;left:2px;width:12px;height:12px;border-radius:50%;background:#fff;transition:left .15s}
.sitenav .sn-theme[aria-pressed=true]{border-color:#ffc68a;color:#ffc68a}
.sitenav .sn-theme[aria-pressed=true] .sn-sw{background:#ffc68a}
.sitenav .sn-theme[aria-pressed=true] .sn-sw i{left:14px;background:#111}
@media (max-width:600px){.sitenav .sn-theme{margin-left:4px;padding:6px}.sitenav .sn-theme .sn-tl{display:none}}
@media (max-width:600px){.sitenav .sn-in{padding:0 10px;gap:2px}.sitenav .sn-brand{display:none}.sitenav .sn-in{justify-content:center}.sitenav a.sn-l{padding:8px 10px}}`;
  const st = document.createElement('style');
  st.textContent = css;
  document.head.appendChild(st);
  const nav = document.createElement('nav');
  nav.className = 'sitenav';
  nav.setAttribute('aria-label', 'Site');
  nav.innerHTML = `<div class="sn-in"><a class="sn-brand" href="${home}index.html">${brand}</a>` +
    links.map(l => `<a class="sn-l${l.k === active ? ' sn-on' : ''}" href="${l.href}"${l.k === active ? ' aria-current="page"' : ''}>${l.label}</a>`).join('') +
    `<button type="button" class="sn-theme" aria-pressed="${mono}" aria-label="Black and white colours" title="Switch to black and white colours"><span class="sn-sw"><i></i></span><span class="sn-tl">Black &amp; white</span></button></div>`;
  nav.querySelector('.sn-theme').addEventListener('click', e => {
    mono = !mono;
    root.classList.toggle('mono', mono);
    e.currentTarget.setAttribute('aria-pressed', mono);
    try { if (mono) localStorage.setItem(THEME_KEY, 'mono'); else localStorage.removeItem(THEME_KEY); } catch (err) {}
  });
  if (me && me.parentNode === document.body) document.body.insertBefore(nav, me);
  else document.body.insertBefore(nav, document.body.firstChild);
})();
