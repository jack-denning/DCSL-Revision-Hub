"""Build the printable PDFs for the 0580 Foundations booklets (F1-F7) from tools/specs_F.py.

The web versions are made by build.py like every other booklet; this script only writes the PDFs
(0580/pdfs/0580-F*.pdf), using the same layout as the 0606 Foundations PDFs (tools/foundations/build.py).
Run from the repository folder:  python3 0580/tools/build_foundations.py   (needs pdflatex)
"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).parent
SITE = HERE.parent
sys.path.insert(0, str(HERE))
from specs_F import BOOKLETS  # noqa: E402

COURSE = 'Mathematics 0580'
UNI = {'−': '$-$', '×': '$\\times$', '÷': '$\\div$', '°': '$^\\circ$', '²': '$^2$', '³': '$^3$', '⩽': '$\\leqslant$', '⩾': '$\\geqslant$',
       '’': "'", '‘': '`', '“': '``', '”': "''", '→': '$\\to$', '–': '--', '…': '\\dots{}', 'π': '$\\pi$'}


def opts_tex(p):
    """Choice parts list their options in the PDF."""
    if p.get('t') != 'choice':
        return ''
    return ' \\quad(' + ' / '.join(tx(o.replace('−', '$-$').replace('×', '$\\times$').replace('⩽', '$\\leqslant$')) for o in p['opts']) + ')'


def table_tex(html):
    """A simple <table class="dtab"> (from a question's web text) as a LaTeX tabular."""
    rows = re.findall(r'<tr>(.*?)</tr>', html)
    cells = [re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', r) for r in rows]
    n = max(len(c) for c in cells)
    body = ' \\\\ \\hline '.join(' & '.join(tx(x) for x in c + [''] * (n - len(c))) for c in cells)
    return '{\\centering\\begin{tabular}{|l|' + 'c|' * (n - 1) + '}\\hline ' + body + ' \\\\ \\hline\\end{tabular}\\par}'


# ------------------------------------------------------------------ PDF
def tx(s):
    """Text with $maths$ and <b> to LaTeX."""
    if s is None:
        return ''
    out = []
    for k, chunk in enumerate(re.split(r'(\$[^$]*\$)', s)):
        if chunk.startswith('$'):
            out.append(chunk)
        else:
            chunk = chunk.replace('&', '\\&').replace('%', '\\%').replace('#', '\\#')
            chunk = chunk.replace('<b>', '\\textbf{').replace('</b>', '}')
            for u, l in UNI.items():
                chunk = chunk.replace(u, l)
            out.append(chunk)
    return ''.join(out)


def eqs_tex(eqs):
    return '\\begin{tabular}[t]{@{}l@{}}' + '\\\\'.join(f'${e}$' for e in eqs) + '\\end{tabular}'


def plain_len(s):
    s = re.sub(r'\\[a-zA-Z]+', 'x', s or '')
    return len(re.sub(r'[{}$\\^_ ]', '', s))


def parts_tex(parts):
    labelled = [p for p in parts if p['l']]
    if not labelled:
        p = parts[0]
        body = tx(p['q']) + opts_tex(p) + (('\\\\[2pt]' if p['q'] else '') + eqs_tex(p['eqs']) if p.get('eqs') else '')
        marks = f"\\hfill[{p['marks']}]" if p.get('marks') else ''
        return body + marks
    longest = max(plain_len(p['q']) + (8 if p.get('eqs') else 0) for p in labelled)
    cols = 3 if longest <= 16 else 2 if longest <= 34 else 1
    if any(p.get('marks') for p in labelled):
        cols = 1  # keep marks lined up on the right
    cells = []
    for p in labelled:
        body = tx(p['q']) + opts_tex(p)
        if p.get('eqs'):
            body = (body + ' ' if body else '') + eqs_tex(p['eqs'])
        marks = f"\\hfill[{p['marks']}]" if p.get('marks') else ''
        cells.append(f"\\makebox[1.9em][l]{{({p['l']})}}\\parbox[t]{{\\dimexpr\\linewidth-1.9em\\relax}}{{{body}{marks}}}")
    if cols == 1:
        return '\\\\[3pt]'.join(cells)
    w = f'\\dimexpr(\\linewidth-{cols - 1}\\tabcolsep*2)/{cols}\\relax'
    rows = []
    for i in range(0, len(cells), cols):
        row = cells[i:i + cols] + [''] * (cols - len(cells[i:i + cols]))
        rows.append(' & '.join(f'\\parbox[t]{{{w}}}{{{c}}}' for c in row))
    return ('\\begin{tabular}{@{}' + 'l' * cols + '@{}}' + '\\\\[6pt]'.join(rows) + '\\end{tabular}')


def answer_tex(q):
    bits = []
    for p in q['parts']:
        lab = f"({p['l']})\\ " if p['l'] else ''
        bits.append(f"\\mbox{{{lab}${p['show']}$}}" if p.get('t') != 'self' else lab + tx(p['show']))
    return '\\quad '.join(bits)


PREAMBLE = r"""\documentclass[11pt]{article}
\usepackage[a4paper,left=2.3cm,right=2.3cm,top=2.2cm,bottom=2.6cm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[scaled=0.92]{helvet}
\usepackage{amsmath,amssymb,xcolor,tikz,fancyhdr,multicol,array,needspace}
\usepackage[most]{tcolorbox}
\definecolor{acc}{HTML}{2A5A96}
\definecolor{kpbg}{HTML}{EEF1F5}
\definecolor{kpline}{HTML}{9AA6B2}
\definecolor{exbg}{HTML}{F3F6FA}
\definecolor{exbar}{HTML}{9FB3C8}
\definecolor{grey}{HTML}{8A939D}
\setlength{\parindent}{0pt}
\setlength{\parskip}{4pt}
\pagestyle{fancy}\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\sffamily\small\color{black!70}<<FOOT>>}
\fancyfoot[R]{\sffamily\small\bfseries\thepage}
\newcommand{\calcicon}{\tikz[baseline=-0.3ex]{\draw[line width=0.5pt] (0,-0.75ex) rectangle (1.25ex,1.25ex);\fill (0.2ex,0.55ex) rectangle (1.05ex,1.05ex);\foreach \x in {0.25,0.6,0.95}{\foreach \y in {-0.45,-0.05,0.3}{\fill (\x ex,\y ex) rectangle (\x ex+0.18ex,\y ex+0.18ex);}}}}
\newcommand{\nocalcicon}{\tikz[baseline=-0.3ex]{\draw[line width=0.5pt] (0,-0.75ex) rectangle (1.25ex,1.25ex);\fill (0.2ex,0.55ex) rectangle (1.05ex,1.05ex);\foreach \x in {0.25,0.6,0.95}{\foreach \y in {-0.45,-0.05,0.3}{\fill (\x ex,\y ex) rectangle (\x ex+0.18ex,\y ex+0.18ex);}}\draw[red!70!black,line width=0.7pt] (-0.35ex,-1ex)--(1.6ex,1.5ex);}}
\newcommand{\sect}[2]{\par\needspace{9\baselineskip}\vspace{10pt}{\sffamily\bfseries\large\color{acc}#1\quad #2}\par\vspace{2pt}}
\newtcolorbox{kp}{enhanced,colback=kpbg,colframe=kpbg,boxrule=0pt,arc=0pt,borderline north={0.6pt}{0pt}{kpline},left=6pt,right=6pt,top=5pt,bottom=5pt,before skip=6pt,after skip=8pt}
\newtcolorbox{wex}[1]{enhanced,breakable,colback=exbg,colframe=exbg,boxrule=0pt,arc=0pt,borderline west={2.2pt}{0pt}{exbar},left=10pt,right=8pt,top=5pt,bottom=6pt,before skip=4pt,after skip=10pt,title={\sffamily\bfseries\small\color{acc}Worked example #1},coltitle=acc,colbacktitle=exbg,attach title to upper={\par\vspace{2pt}}}
\newcommand{\question}[3]{\par\vspace{7pt}\noindent\begin{minipage}{\linewidth}\makebox[0pt][r]{#1\hspace{7pt}}\makebox[1.7em][l]{\textbf{#2}}\parbox[t]{\dimexpr\linewidth-1.7em\relax}{#3}\end{minipage}\par}
\begin{document}
"""


def pdf_booklet(b):
    name = b['name']
    L = [PREAMBLE.replace('<<FOOT>>', f"{b['id']} {name}: learning booklet")]
    L.append(f"{{\\sffamily\\small\\color{{acc}}{COURSE}\\ \\textperiodcentered\\ Foundations}}\\par\\vspace{{2pt}}")
    L.append(f"{{\\sffamily\\bfseries\\LARGE {b['id']}\\enspace {name}: learning booklet}}\\par\\vspace{{6pt}}\\hrule\\vspace{{8pt}}")
    L.append("{\\sffamily\\small\\calcicon\\ calculator\\qquad\\nocalcicon\\ no calculator}\\par\\vspace{4pt}")
    L.append("This booklet revises a Year 9 skill that the 0580 topics build on. Each section has a key idea, a worked example and a few questions; the last section shows how the skill turns up in 0580 questions. Answers are at the back, and you can check your answers online, where you can ask for a hint.\\par")
    n = 0
    answers = []
    for i, sec in enumerate(b['sections'], 1):
        L.append(f"\\sect{{{i}}}{{{tx(sec['title'])}}}")
        note = sec['note']
        body = tx(note['text'])
        if note.get('laws'):
            body += '\\par\\vspace{2pt}{\\centering ' + '\\\\[4pt]'.join(f'$\\displaystyle {l}$' for l in note['laws']) + '\\par}'
        L.append(f"\\begin{{kp}}{body}\\end{{kp}}")
        for ex in sec['examples']:
            n_ex = sum(len(s['examples']) for s in b['sections'][:i - 1]) + sec['examples'].index(ex) + 1
            q = tx(ex['q']) + ('\\\\[2pt]\\hspace*{1.5em}' + eqs_tex(ex['eqs']) if ex.get('eqs') else '')
            rows = '\\\\[4pt]'.join(f"$\\displaystyle {r[0]}$ & \\textcolor{{grey}}{{\\small {tx(r[1])}}}" for r in ex['rows'])
            L.append(f"\\begin{{wex}}{{{n_ex}}}{q}\\par\\vspace{{6pt}}\\hspace*{{1em}}{{\\renewcommand{{\\arraystretch}}{{1.35}}\\begin{{tabular}}{{@{{}}p{{0.52\\linewidth}}>{{\\raggedright\\arraybackslash}}p{{0.4\\linewidth}}@{{}}}}{rows}\\end{{tabular}}}}\\end{{wex}}")
        for q in sec['qs']:
            n += 1
            icon = '\\calcicon' if q['calc'] else '\\nocalcicon'
            stem = tx(q['stem']) if q['stem'] else ''
            if q.get('eqs'):
                stem += '\\\\[2pt]' + eqs_tex(q['eqs'])
            if q.get('web') and '<table' in q['web']:
                stem += '\\par\\vspace{3pt}' + table_tex(q['web'])
            body = (stem + '\\par\\vspace{3pt}' if stem else '') + parts_tex(q['parts'])
            L.append(f"\\question{{{icon}}}{{{n}}}{{{body}}}")
            answers.append(f"\\textbf{{{n}}}\\quad {answer_tex(q)}\\par\\vspace{{5pt}}")
    L.append("\\clearpage{\\sffamily\\bfseries\\Large Answers}\\par\\vspace{8pt}\\begin{multicols}{2}\\raggedright")
    L.extend(answers)
    L.append("\\end{multicols}\\end{document}")
    return '\n'.join(L)


def build_pdf(b, out_dir):
    tex = pdf_booklet(b)
    with tempfile.TemporaryDirectory() as d:
        src = pathlib.Path(d) / 'b.tex'
        src.write_text(tex)
        for _ in range(2):
            r = subprocess.run(['pdflatex', '-interaction=nonstopmode', '-halt-on-error', 'b.tex'], cwd=d, capture_output=True, text=True)
            if r.returncode:
                (out_dir / f"{b['id']}-error.tex").write_text(tex)
                sys.exit(f"pdflatex failed for {b['id']}:\n" + r.stdout[-2500:])
        shutil.copy(pathlib.Path(d) / 'b.pdf', SITE / b['pdf'])




def main():
    only = set(sys.argv[1:])
    for b in BOOKLETS:
        if only and b['id'] not in only:
            continue
        build_pdf(b, HERE)
        print('built', b['pdf'])


if __name__ == '__main__':
    main()
