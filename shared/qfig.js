/* Question diagrams for the diagnostic and exam pages of every hub.
   A question, stem, part or diagnostic item can carry  fig: { src, alt, w, cap }
     src  path of the SVG or PNG, relative to the page
     alt  a text description (read by screen readers, shown if the image is missing)
     w    natural width in pixels (the figure never grows beyond it, and shrinks on small screens)
     cap  optional caption, e.g. 'NOT TO SCALE'
   QFig.html(fig) returns the HTML. The figure is drawn in one ink colour, so it suits the Black & white theme.
   The style also lets wide KaTeX tables scroll sideways on a phone instead of widening the page. */
(function () {
  const css = `.qfig{margin:10px 0 12px;padding:0}
.qfig img{display:block;width:100%;height:auto}
.qfig figcaption{margin-top:2px;font-size:11.5px;letter-spacing:.04em;color:#5d6874;text-align:right}
@media print{.qfig{break-inside:avoid}}
.katex:has(.mtable){display:inline-block;max-width:100%;overflow-x:auto;overflow-y:hidden;vertical-align:middle;padding-bottom:2px}`;
  const st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  function html(fig) {
    if (!fig || !fig.src) return '';
    const w = fig.w ? `max-width:${+fig.w}px` : 'max-width:420px';
    return `<figure class="qfig" style="${w}"><img src="${esc(fig.src)}" alt="${esc(fig.alt)}">${fig.cap ? `<figcaption>${esc(fig.cap)}</figcaption>` : ''}</figure>`;
  }
  window.QFig = { html };
})();
