"""Print the UKMT booklets and practice papers to competitions/ukmt/pdfs/ and fill in "pdf" in topics.js and the booklets.

Run after build.py, from the repository folder:  python3 competitions/ukmt/tools/pdfs.py
Needs Google Chrome and Playwright. KaTeX comes from shared/katex, and the diagrams from figs/.
"""
import html
import json
import pathlib
import re
import subprocess

from playwright.sync_api import sync_playwright

SITE = pathlib.Path(__file__).parent.parent
ROOT = SITE.parents[1]
OUT = SITE / 'pdfs'

CSS = '''
@page{size:A4;margin:17mm 17mm 18mm}
*{box-sizing:border-box}
body{margin:0;font:10.6pt/1.42 "Latin Modern Roman",Georgia,"Times New Roman",serif;color:#1a1a1a;-webkit-print-color-adjust:exact}
.sans,h1,h2,.k,.n,.band,.ex b.t{font-family:Inter,Helvetica,Arial,sans-serif}
.k{color:#1f4e79;font-size:9.5pt}
h1{font-size:18pt;margin:1mm 0 2.5mm;padding-bottom:2.5mm;border-bottom:1.2pt solid #1a1a1a;line-height:1.2}
h2{font-size:12pt;color:#1f4e79;margin:7mm 0 2.5mm;break-after:avoid}
h2.first{margin-top:4mm}
.note{background:#eef1f5;border-top:1pt solid #9db3c9;padding:2.2mm 3.2mm;break-inside:avoid}
.note ul{margin:0;padding-left:4.5mm}.note li{margin:.4mm 0}
.laws{text-align:center;margin-top:1.5mm}.laws>span{margin:0 3mm;display:inline-block}
.ex{background:#f4f7fb;border-left:2pt solid #8fb0d0;padding:2.4mm 3.4mm;margin:3mm 0 4mm;break-inside:avoid}
.ex b.t{color:#1f4e79;font-size:9.5pt;display:block;margin-bottom:.6mm}
.ex .r{display:grid;grid-template-columns:55% 1fr;gap:3mm;margin:1mm 0 0 3mm;align-items:center}
.ex .r i{font-style:normal;color:#666;font-size:9.5pt}
.q{display:grid;grid-template-columns:8mm 1fr;margin:3.6mm 0;break-inside:avoid}
.q .n{font-weight:700;font-size:10pt}
.ps{display:grid;gap:1.6mm 6mm;margin-top:1mm}
.ps.c2{grid-template-columns:1fr 1fr}.ps.c3{grid-template-columns:1fr 1fr 1fr}
.p{display:grid;grid-template-columns:7mm 1fr}
.p.x{display:block}
.opts{display:flex;flex-wrap:wrap;gap:1mm 9mm;margin-top:1.4mm}.opts b{font-family:Inter,Helvetica,Arial,sans-serif;font-size:9pt;margin-right:1mm}
.band{display:inline-block;font-size:7.8pt;font-weight:600;color:#555;border:.6pt solid #bbb;border-radius:3mm;padding:.1mm 2.2mm;margin-bottom:.6mm}
img{display:block;margin:1.5mm 0;max-width:100%;zoom:.76}
.katex{font-size:1.06em}
.new{break-before:page}
.ans{columns:3;column-gap:7mm;font-size:10pt}.ans div{break-inside:avoid;margin:0 0 1.5mm;display:grid;grid-template-columns:8mm 1fr}
.ans b{font-family:Inter,Helvetica,Arial,sans-serif;font-size:9.3pt}
.sol div.s{display:grid;grid-template-columns:8mm 8mm 1fr;margin:0 0 2mm;break-inside:avoid;font-size:10pt}
.sol b{font-family:Inter,Helvetica,Arial,sans-serif;font-size:9.3pt}
table{border-collapse:collapse;margin:3mm 0;font-size:10pt}td,th{border:.6pt solid #aaa;padding:1mm 4mm;text-align:center}
.key{columns:5}.key div{margin-bottom:1mm}
'''


def page(title, body):
    k = (ROOT / 'shared/katex').as_uri()
    return f'''<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>{html.escape(title)}</title><base href="{SITE.as_uri()}/"><link rel="stylesheet" href="{k}/katex.min.css"><style>{CSS}</style></head><body>{body}
<script src="{k}/katex.min.js"></script><script>
const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT), T = [];
while (w.nextNode()) if (w.currentNode.data.includes('$') && !w.currentNode.parentNode.closest('script')) T.push(w.currentNode);
T.forEach(n => {{ const s = document.createElement('span'); n.data.split('$').forEach((t, i) => {{ if (i % 2) {{ const m = document.createElement('span'); katex.render(t, m, {{ throwOnError: true }}); s.append(m); }} else s.append(t); }}); n.replaceWith(s); }});
document.fonts.ready.then(() => document.body.dataset.ready = 1);
</script></body></html>'''


# text is already HTML apart from < and > inside $...$
maths = lambda s: re.sub(r'\$([^$]*)\$', lambda m: '$' + html.escape(m.group(1), quote=False) + '$', s)


def bullets(text):
    laws = re.search(r'<div class="dm laws">(.*?)</div>', text)
    t = maths(re.search(r'<div class="kp">(.*?)</div>', text, re.S).group(1))
    items, buf, dollar = [], '', 0
    words = t.split(' ')
    for w, nxt in zip(words, words[1:] + ['']):
        buf += (' ' if buf else '') + w
        dollar += w.count('$')
        if dollar % 2 == 0 and not re.match('[a-z]', nxt) and re.search(r'[.?!”](</b>)?\$?$', w) and not w.endswith('…') and not w.endswith('..') and buf.count('<b>') == buf.count('</b>') and not (buf.startswith('<b>') and buf.endswith('</b>')):
            items.append(buf); buf = ''
    if buf:
        items.append(buf)
    out = '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
    if laws:
        out += '<div class="laws">' + ''.join(f'<span>${html.escape(x, quote=False)}$</span>' for x in re.findall(r'\$(.*?)\$', laws.group(1))) + '</div>'
    return f'<div class="note">{out}</div>'


def opts(o):
    out = ''
    for x in o:
        m = re.match(r'([A-E])\)\s+(.*)', x)
        out += f'<span>{f"<b>{m.group(1)}</b> {m.group(2)}" if m else x}</span>'
    return f'<div class="opts">{out}</div>'


def answer(p):
    if p['t'] == 'choice':
        x = p['opts'][p['a']]
        m = re.match(r'([A-E])\)\s+(.*)', x)
        return f'{m.group(1)} &nbsp;({m.group(2)})' if m else x
    s = str(p['a'])
    s = re.sub(r'sqrt\((\d+)\)', r'√\1', s).replace('pi', 'π').replace('*', ' × ')
    s = re.sub(r'\^(\d+)', r'<sup>\1</sup>', s)
    return s.replace('-', '−')


def on_paper(s):
    return re.sub(r'\s*Type (it like .*?|the number)\.(?=\s|$)', '', s or '')


def booklet(W):
    b, ans, e = [], [], 0
    kind = 'Problem-solving toolkit' if W['foundation'] else 'Skill topic'
    b.append(f'<div class="k">UKMT challenges · {kind}</div><h1>{W["num"]} &nbsp;{html.escape(W["topic"])}</h1><div>No calculator. Do your working on paper. The answers are on the last page. You can also check them online, where there are hints.</div>')
    for i, s in enumerate(W['sections']):
        b.append(f'<h2{" class=first" if not i else ""}>{s["num"]} &nbsp;{html.escape(s["title"])}</h2>{bullets(s["note"])}')
        for x in s['examples']:
            e += 1
            b.append(f'<div class="ex"><b class="t">Worked example {e}</b>{maths(x["q"])}' + ''.join(f'<div class="r"><span>${html.escape(r[0], quote=False)}$</span><i>{maths(r[1])}</i></div>' for r in x['rows']) + '</div>')
        for q in s['qs']:
            ps, plain = '', max(len(re.sub(r'\\[a-z]+|[${}]|<[^>]*>', '', p['q'])) for p in q['parts'])
            for p in q['parts']:
                o = opts(p['opts']) if p['t'] == 'choice' else ''
                ps += f'<div class="p"><span>({p["l"]})</span><div>{maths(on_paper(p["q"]))}{o}</div></div>' if p['l'] else f'<div class="p x">{maths(on_paper(p["q"]))}{o}</div>'
                ans.append((f'{q["n"]}{p["l"]}', answer(p)))
            c = 'c3' if len(q['parts']) > 2 and plain < 22 else 'c2' if len(q['parts']) > 1 and plain < 36 else ''
            b.append(f'<div class="q"><span class="n">{q["n"]}</span><div>{maths(on_paper(q["stem"]))}{q.get("fig", "")}<div class="ps {c}">{ps}</div></div></div>')
    b.append('<h2 class="new">Answers</h2><div class="ans">' + ''.join(f'<div><b>{n}</b><span>{a}</span></div>' for n, a in ans) + '</div>')
    return ''.join(b).replace('<br>', '<br>')


def paper(p):
    b = [f'<div class="k">UKMT challenges · Intermediate</div><h1>{p["name"]}</h1><div><b class="sans">60 minutes. 25 questions. No calculator.</b> Do your working on blank or lined paper. As in the real challenge, you can’t use squared paper, a ruler, a protractor or any other measuring instrument. Each question has five options, and only one of them is correct. All the questions are our own.</div>'
         '<table><tr><th>Questions</th><th>Right</th><th>Left blank</th><th>Wrong</th></tr><tr><td>1–15</td><td>5</td><td>0</td><td>0</td></tr><tr><td>16–20</td><td>6</td><td>0</td><td>−1</td></tr><tr><td>21–25</td><td>6</td><td>0</td><td>−2</td></tr></table>']
    for q in p['qs']:
        if q['n'] in (1, 16, 21):
            b.append('<h2>' + {1: 'Questions 1–15 (5 marks each)', 16: 'Questions 16–20 (6 marks each, −1 if wrong)', 21: 'Questions 21–25 (6 marks each, −2 if wrong)'}[q['n']] + '</h2>')
        b.append(f'<div class="q"><span class="n">{q["n"]}</span><div>{maths(q["q"])}{q.get("fig", "").replace("../figs", "figs")}' + opts([f'{"ABCDE"[i]})  {o}' for i, o in enumerate(q['opts'])]) + '</div></div>')
    b.append('<h2 class="new">Answers and solutions</h2><div class="sol">' + ''.join(f'<div class="s"><b>{q["n"]}</b><b>{"ABCDE"[q["a"]]}</b><span>{maths(q["sol"])}</span></div>' for q in p['qs']) + '</div>')
    return ''.join(b)


def main():
    OUT.mkdir(exist_ok=True)
    for f in OUT.glob('*.pdf'):
        f.unlink()
    js = lambda f, v: json.loads(subprocess.run(['node', '-e', f'process.stdout.write(JSON.stringify(new Function(require("fs").readFileSync({json.dumps(str(f))},"utf8")+";return {v};")()))'], capture_output=True, text=True, check=True).stdout)
    topics = (SITE / 'topics.js').read_text()
    jobs = []
    for f in sorted((SITE / 'booklets').glob('*.js')):
        W = js(f, 'WORKSHEET')
        name = f'pdfs/ukmt-{f.stem.lower()}.pdf'
        jobs.append((name, f'{W["num"]} {W["topic"]}', booklet(W)))
        f.write_text(re.sub(r'"pdf": "[^"]*"', f'"pdf": "{name}"', f.read_text(), count=1))
        topics = re.sub(r"(\{ id: '" + W['id'] + r"',[^\n]*?file: '[^']*')(, pdf: '[^']*')?", lambda m: f"{m.group(1)}, pdf: '{name}'", topics)
    (SITE / 'topics.js').write_text(topics)
    for p in js(SITE / 'exam/papers.js', 'IMC_PAPERS'):
        jobs.append((f'pdfs/ukmt-imc-practice-paper-{p["id"].lower()}.pdf', p['name'], paper(p)))
    tmp = SITE / 'pdfs/_page.html'
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = br.new_page()
        pg.on('pageerror', lambda e: (_ for _ in ()).throw(SystemExit(f'{e}')))
        for name, title, body in jobs:
            tmp.write_text(page(title, body))
            pg.goto(tmp.as_uri())
            pg.wait_for_selector('body[data-ready]')
            assert pg.evaluate('[...document.images].every(i => i.naturalWidth)'), name
            foot = f'<div style="font:8px Helvetica,Arial;width:100%;padding:0 17mm;display:flex;justify-content:space-between;color:#444"><span>{html.escape(title)}</span><b class="pageNumber"></b></div>'
            pg.pdf(path=str(SITE / name), prefer_css_page_size=True, print_background=True, display_header_footer=True, header_template='<i></i>', footer_template=foot)
        br.close()
    tmp.unlink()
    print(len(jobs), 'PDFs')


if __name__ == '__main__':
    main()
