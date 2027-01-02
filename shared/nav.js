/* Site navigation bar: course name with the course menu, then Practice · Diagnostic · Exam style.
   It also checks the IGCSE / IB choice made on welcome.html (see "Course lock" below).
   Include straight after <body>:  <script src="shared/nav.js" data-base="" data-active="practice"></script>
   data-base is the path back to the site root ("" or "../"); data-active is learn, practice, diagnostic or exam.
   It also holds the Black & white switch, which loads shared/theme-mono.css on every page. */
(function () {
  const me = document.currentScript;
  const base = (me && me.dataset.base) || '';
  const active = (me && me.dataset.active) || '';
  // Optional, for other courses in subfolders (e.g. aa-sl/): data-home is the path to that course's pages
  // (defaults to data-base), data-brand its name, data-links which links to show (e.g. "practice").
  const home = (me && me.dataset.home !== undefined) ? me.dataset.home : base;
  const brand = (me && me.dataset.brand) || 'Additional Mathematics 0606';
  const only = me && me.dataset.links !== undefined ? me.dataset.links.split(',') : null;
  // data-hub is the folder the top bar links point to, if that isn't data-home (the UKMT pages sit one level below Competitions).
  const hub = (me && me.dataset.hub !== undefined) ? me.dataset.hub : home;
  // data-course says which course the page belongs to: 0606 (default), 0580, aasl or comp (competitions, open to everyone).
  // data-short is a shorter name for the brand on phones.
  const course = (me && me.dataset.course) || '0606';
  const short = (me && me.dataset.short) || (course === '0606' ? '0606' : brand);

  // ---------- Course lock (see welcome.html). The choice is remembered on this device under TRACK_KEY:
  // 'igcse' or 'ib' for students, 'all' for teacher access (set on teacher.html). IGCSE pages send IB students
  // to their own hub, and the other way round. Pages with no choice yet go to the landing page first.
  // COURSE_LOCK switches the lock on or off. Off: no redirects, and every course menu lists IGCSE and IB.
  // Keep it the same as COURSE_LOCK in welcome.html.
  const COURSE_LOCK = false;
  const TRACK_KEY = 'dcsl-track';
  const TRACK_OF = { '0606': 'igcse', '0580': 'igcse', aasl: 'ib', aahl: 'ib' };
  const HOME_OF = { igcse: 'index.html', ib: 'aa-sl/index.html' };
  let track = null;
  try { track = localStorage.getItem(TRACK_KEY); } catch (e) {}
  if (track && !['igcse', 'ib', 'all'].includes(track)) track = null;
  if (!COURSE_LOCK) track = 'all';
  const pageTrack = TRACK_OF[course] || null;
  const go = url => { document.documentElement.style.visibility = 'hidden'; location.replace(url); };
  if (pageTrack && !track) {
    const rootUrl = new URL(base || './', location.href).href;
    const here = location.href.startsWith(rootUrl) ? location.href.slice(rootUrl.length) : '';
    go(base + 'welcome.html' + (here ? '?next=' + encodeURIComponent(here) : ''));
    return;
  }
  if (pageTrack && track !== 'all' && track !== pageTrack) { go(base + HOME_OF[track]); return; }
  // Courses with a Learn section (lessons in teaching order) get a Learn link, and Practice is called Revise there.
  const learn = course === 'aasl';
  const links = (learn ? [{ k: 'learn', label: 'Learn', href: hub + 'learn.html' }] : []).concat([
    { k: 'practice', label: learn ? 'Revise' : 'Practice', href: hub + 'index.html' },
    { k: 'diagnostic', label: 'Diagnostic', href: hub + 'diagnostic/index.html' },
    { k: 'exam', label: 'Exam style', href: hub + 'exam/index.html' }
  ]).filter(l => !only || only.includes(l.k));
  // ---------- Black & white theme: remembered on this device (key 'theme-0606', which Reset doesn't clear).
  // The class goes on <html> straight away; the page stays hidden until the theme stylesheet has loaded, so it never flashes.
  const THEME_KEY = 'theme-0606', THEME_V = '2026-12-08a';
  let mono = false;
  try { mono = localStorage.getItem(THEME_KEY) === 'mono'; } catch (e) {}
  const root = document.documentElement;
  if (mono) root.classList.add('mono');
  root.setAttribute('data-page', active === 'learn' ? 'practice' : active);   // lets the theme tell the hub/booklets apart from the diagnostic and exam pages
  const link = document.createElement('link');
  link.rel = 'stylesheet'; link.href = base + 'shared/theme-mono.css?v=' + THEME_V;
  const ready = () => root.classList.add('theme-ready');
  link.onload = ready; link.onerror = ready; setTimeout(ready, 1500);
  document.head.appendChild(link);

  const css = `
html.mono:not(.theme-ready) body{visibility:hidden}
.sitenav{display:block;position:relative;z-index:20;margin:0;padding:0;border:0;border-radius:0;box-shadow:none;background:#1f4e79;color:#fff;font:600 14px/1 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}
.sitenav .sn-in{background:none;border:0;box-shadow:none;max-width:1120px;margin:0 auto;padding:0 24px;display:flex;align-items:center;gap:6px;min-height:44px}
.sitenav .sn-crs{position:relative;display:flex;align-items:center;gap:2px;margin-right:auto}
.sitenav .sn-brand{color:#fff;font-size:14px;font-weight:650;text-decoration:none;white-space:nowrap;padding:7px 8px;border-radius:8px}
.sitenav .sn-brand:hover{background:rgba(255,255,255,.12)}
.sitenav .sn-brand:focus-visible,.sitenav .sn-arw:focus-visible{outline:3px solid #9fc0e3;outline-offset:1px}
.sitenav .sn-bs{display:none}
.sitenav .sn-arw{width:32px;height:32px;border:0;border-radius:8px;background:rgba(255,255,255,.14);display:grid;place-items:center;cursor:pointer;padding:0;color:#fff}
.sitenav .sn-arw:hover{background:rgba(255,255,255,.26)}
.sitenav .sn-arw svg{transition:transform .15s}
.sitenav .sn-arw[aria-expanded=true] svg{transform:rotate(180deg)}
.sitenav .sn-menu{position:absolute;top:40px;left:0;width:320px;max-width:calc(100vw - 20px);background:#fff;border:1px solid #e2e5e9;border-radius:12px;box-shadow:0 14px 36px rgba(0,0,0,.18);padding:6px;display:flex;flex-direction:column;z-index:30;line-height:1.3}
.sitenav .sn-menu[hidden]{display:none}
.sitenav .sn-mh{font-size:12px;font-weight:700;color:#6b7480;letter-spacing:.06em;padding:8px 12px 4px}
.sitenav .sn-mi{display:flex;align-items:center;gap:10px;padding:11px 12px;border-radius:8px;font-size:15px;font-weight:500;text-decoration:none;min-height:44px;box-sizing:border-box;color:#1d2733}
.sitenav a.sn-mi:hover,.sitenav a.sn-mi:focus{background:#f1f4f8;outline:none}
.sitenav a.sn-mi:focus-visible{box-shadow:inset 0 0 0 2px #1f4e79}
.sitenav .sn-mi.sn-cur{background:#e8eff6;color:#1f4e79;font-weight:650}
.sitenav .sn-mi .sn-ck{margin-left:auto;flex:0 0 auto}
.sitenav .sn-mi.sn-off{color:#6b7480}
.sitenav .sn-mi .sn-later{margin-left:auto;font-size:12px;font-weight:600;background:#f4f5f7;padding:3px 8px;border-radius:6px;white-space:nowrap}
.sitenav .sn-div{height:1px;background:#e2e5e9;margin:6px 4px}
html.mono .sitenav .sn-brand{color:var(--hl) !important}
html.mono .sitenav .sn-mi{color:#111 !important}
html.mono .sitenav .sn-mi.sn-cur{background:var(--hl-soft) !important}
html.mono .sitenav .sn-mi.sn-off{color:#6e6e6e !important}
html.mono .sitenav .sn-mi svg{stroke:#111 !important}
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
@media (max-width:860px){.sitenav.sn-four .sn-theme{margin-left:4px;padding:6px}.sitenav.sn-four .sn-theme .sn-tl{display:none}}
@media (max-width:600px){.sitenav .sn-theme{margin-left:4px;padding:6px}.sitenav .sn-theme .sn-tl{display:none}}
@media (max-width:600px){.sitenav .sn-in{padding:4px 10px;gap:2px;flex-wrap:wrap}.sitenav .sn-bl{display:none}.sitenav .sn-bs{display:inline}.sitenav a.sn-l{padding:8px 10px}.sitenav .sn-brand{padding:7px 6px}}
@media (max-width:420px){.sitenav .sn-in{padding:4px 6px;gap:0}.sitenav a.sn-l{padding:8px 6px}.sitenav .sn-theme{margin-left:2px}.sitenav .sn-arw{width:28px}}
@media (max-width:380px){.sitenav a.sn-l{font-size:13px;padding:8px 5px}.sitenav .sn-brand{font-size:13px}}`;
  const st = document.createElement('style');
  st.textContent = css;
  document.head.appendChild(st);
  const nav = document.createElement('nav');
  nav.className = 'sitenav' + (links.length > 3 ? ' sn-four' : '');
  nav.setAttribute('aria-label', 'Site');
  // ---------- Course menu: the small arrow next to the course name. Each track only lists its own courses.
  const CHECK = '<svg class="sn-ck" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"></path></svg>';
  const TROPHY = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ad520a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0V4z"></path><path d="M7 6H4v1a3 3 0 0 0 3 3M17 6h3v1a3 3 0 0 1-3 3"></path></svg>';
  const item = (k, label, href) => k === course
    ? `<a class="sn-mi sn-cur" role="menuitem" aria-current="page" href="${home}index.html">${label}${CHECK}</a>`
    : href ? `<a class="sn-mi" role="menuitem" href="${href}">${label}</a>`
    : `<span class="sn-mi sn-off" role="menuitem" aria-disabled="true">${label}<span class="sn-later">Coming later</span></span>`;
  const IGCSE = '<div class="sn-mh">IGCSE</div>' + item('0606', 'Additional Mathematics 0606', base + 'index.html') + item('0580', 'Mathematics 0580', base + '0580/index.html');
  const IB = '<div class="sn-mh">IB DIPLOMA</div>' + item('aasl', 'Analysis and Approaches SL', base + 'aa-sl/index.html') + item('aahl', 'Analysis and Approaches HL', base + 'aa-hl/index.html');
  const COMP = '<div class="sn-div"></div>' + item('comp', `<span style="display:flex;align-items:center;gap:10px">${TROPHY}Competitions</span>`, base + 'competitions/index.html');
  const menu = (track === 'igcse' ? IGCSE : track === 'ib' ? IB : track === 'all' ? IGCSE + IB
    : `<a class="sn-mi" role="menuitem" href="${base}welcome.html">Choose your course</a>`) + COMP;
  nav.innerHTML = `<div class="sn-in"><div class="sn-crs"><a class="sn-brand" href="${home}index.html"><span class="sn-bl">${brand}</span><span class="sn-bs">${short}</span></a>` +
    `<button type="button" class="sn-arw" aria-label="Switch course" aria-haspopup="menu" aria-expanded="false" aria-controls="sn-menu"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg></button>` +
    `<div class="sn-menu" id="sn-menu" role="menu" aria-label="Courses" hidden>${menu}</div></div>` +
    links.map(l => `<a class="sn-l${l.k === active ? ' sn-on' : ''}" href="${l.href}"${l.k === active ? ' aria-current="page"' : ''}>${l.label}</a>`).join('') +
    `<button type="button" class="sn-theme" aria-pressed="${mono}" aria-label="Black and white colours" title="Switch to black and white colours"><span class="sn-sw"><i></i></span><span class="sn-tl">Black &amp; white</span></button></div>`;
  nav.querySelector('.sn-theme').addEventListener('click', e => {
    mono = !mono;
    root.classList.toggle('mono', mono);
    e.currentTarget.setAttribute('aria-pressed', mono);
    try { if (mono) localStorage.setItem(THEME_KEY, 'mono'); else localStorage.removeItem(THEME_KEY); } catch (err) {}
  });
  const arw = nav.querySelector('.sn-arw'), panel = nav.querySelector('.sn-menu');
  const links2 = () => [...panel.querySelectorAll('a.sn-mi')];
  const setOpen = (open, focus) => {
    panel.hidden = !open;
    arw.setAttribute('aria-expanded', open);
    if (open && focus) (panel.querySelector('a.sn-cur') || links2()[0]).focus();
  };
  arw.addEventListener('click', () => setOpen(panel.hidden, true));
  document.addEventListener('click', e => { if (!panel.hidden && !nav.querySelector('.sn-crs').contains(e.target)) setOpen(false); });
  nav.addEventListener('keydown', e => {
    if (panel.hidden) return;
    if (e.key === 'Escape') { setOpen(false); arw.focus(); return; }
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      e.preventDefault();
      const l = links2(), i = l.indexOf(document.activeElement);
      l[(i + (e.key === 'ArrowDown' ? 1 : l.length - 1)) % l.length].focus();
    }
  });
  panel.addEventListener('focusout', e => { if (!nav.querySelector('.sn-crs').contains(e.relatedTarget)) setOpen(false); });
  if (me && me.parentNode === document.body) document.body.insertBefore(nav, me);
  else document.body.insertBefore(nav, document.body.firstChild);
})();
