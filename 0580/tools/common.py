r"""Shared helpers for the 0580 booklet specs (same spec format as aa-sl/tools/specs_*.py).

Text fields use $...$ for maths and <b>...</b> for bold; 'rows' and 'show' are LaTeX without $
(except for 'self' parts, whose 'show' is text with $...$). 'chk' is an independent numeric check.
Diagrams copied from the PDFs are PNGs in 0580/figs/ (made by tools/make_figs.py); img() shows one.
"""

LIST = "Type all the answers, separated by commas."
NUMS = "Type the numbers, separated by commas."
EXP = r"^(?:[^(]|\^\()*$"                                    # fully expanded
TOP = r"^-?(?:[^()+\-]|\((?:[^()]|\([^()]*\))*\))*$"          # a product: no + or - outside brackets
PRIMES = r"^((2|3|5|7|11|13|17|19)(\^\(?[0-9]+\)?)?\*)*(2|3|5|7|11|13|17|19)(\^\(?[0-9]+\)?)?$"
PF_MSG = "Right value. Now write it as a product of prime factors, e.g. 2^2 × 3."
FULLY = "Right expression, but not fully factorised."
SIMP = "Right value. Now simplify it fully."
FRAC = r"^-?[0-9]+/[0-9]+$|^-?[0-9]+$"                       # a single fraction (or a whole number)
FRAC_MSG = "Right value. Now write it as a single fraction."
MIXED = r"^-?[0-9]+(\s+[0-9]+/[0-9]+)?$|^-?[0-9]+/[0-9]+$"
NOCALC_NOTE = "No calculator for this one."


def sf(a, k, unit=''):
    """Standard form a × 10^k, typed in two boxes."""
    return {"t": "fill", "pieces": [{"s": 0}, {"tex": "\\times10"}, {"s": 1, "sup": True}] + ([{"tex": "\\text{ " + unit + "}"}] if unit else []),
            "slots": [{"a": str(a)}, {"a": str(k)}], "show": f"{a}\\times10^{{{k}}}" + (f"\\text{{ {unit}}}" if unit else '')}


def bounds(lo, hi, var='x', unit=''):
    """Lower and upper bounds in two boxes: lo ⩽ x < hi."""
    u = f"\\text{{ {unit}}}" if unit else ''
    return {"t": "fill", "pieces": [{"tex": "\\text{lower }"}, {"s": 0}, {"tex": u + "\\qquad\\text{upper }"}, {"s": 1}, {"tex": u}],
            "slots": [{"a": str(lo)}, {"a": str(hi)}], "show": f"\\text{{lower }}{lo}{u},\\ \\text{{upper }}{hi}{u}"}


def surd(k, n):
    kk = '' if k == 1 else str(k)
    return {"re": f"^{kk}\\*?sqrt\\(?{n}\\)?$", "msg": "Right value. Now simplify it to the form $k\\sqrt{n}$."}


def fact(extra=None, msg=FULLY):
    return {"re": extra or TOP, "msg": msg}


def frac_form(msg=FRAC_MSG):
    return {"re": FRAC, "msg": msg}


def img(name, alt, w=300):
    """A diagram copied from the PDF (0580/figs/<name>.png)."""
    return f'<img class="qimg" src="figs/{name}.png" alt="{alt}" style="width:{w}px;max-width:100%">'


def choice(opts, a, show=None):
    return {"t": "choice", "opts": opts, "a": a, "show": show or ("\\text{" + opts[a].replace('%', '\\%') + "}")}


def venn2(a_only, both, b_only, out, A='A', B='B'):
    """Numbers in the four regions of a two-set Venn diagram."""
    return {"t": "fill", "pieces": [{"tex": f"{A}\\text{{ only}}="}, {"s": 0}, {"tex": "\\quad\\text{both}="}, {"s": 1},
                                    {"tex": f"\\quad {B}\\text{{ only}}="}, {"s": 2}, {"tex": "\\quad\\text{neither}="}, {"s": 3}],
            "slots": [{"a": str(a_only)}, {"a": str(both)}, {"a": str(b_only)}, {"a": str(out)}],
            "show": f"{A}\\text{{ only }}{a_only},\\ \\text{{both }}{both},\\ {B}\\text{{ only }}{b_only},\\ \\text{{neither }}{out}"}


def hm(h, m):
    """A time or duration in hours and minutes, in two boxes."""
    return {"t": "fill", "pieces": [{"s": 0}, {"tex": "\\text{ h }"}, {"s": 1}, {"tex": "\\text{ min}"}],
            "slots": [{"a": str(h)}, {"a": str(m)}], "show": f"{h}\\text{{ h }}{m}\\text{{ min}}"}


def clock(h, m):
    """A 24-hour clock time, in two boxes."""
    return {"t": "fill", "pieces": [{"s": 0, "ph": "hh"}, {"tex": ":"}, {"s": 1, "ph": "mm"}],
            "slots": [{"a": str(h)}, {"a": str(m)}], "show": f"{h:02d}\\,{m:02d}"}


def ratio(*xs):
    pieces = []
    for i in range(len(xs)):
        if i:
            pieces.append({"tex": ":"})
        pieces.append({"s": i})
    return {"t": "fill", "pieces": pieces, "slots": [{"a": str(x)} for x in xs], "show": ":".join(str(x) for x in xs)}

SURDS = r"^(?:[^()]|sqrt\(?[0-9]+\)?)*$"                      # no brackets, except round a number under a root
RAT = r"^(?!.*/\s*\(?[^)]*sqrt).*$"                          # no surd in the denominator
SURD_MSG = "Right value. Now expand and simplify fully."
RAT_MSG = "Right value. Now rationalise the denominator."


def money(a, unit='$'):
    """A money answer to the cent: '2.50' must have two decimal places."""
    return {"t": "num", "a": a, "show": f"\\{unit}{a}" if unit == '$' else f"{unit}{a}",
            "form": {"re": r"^-?[0-9]+(\.[0-9]{2})?$", "msg": "Money needs two decimal places, e.g. 4.80."}}

ONEFRAC = r"^[^/]*/[^/]*$"                                   # a single fraction
ONEFRAC_MSG = "Right expression. Now write it as a single fraction."
COMPSQ = r"^-?[0-9.]*\*?\(x[-+][^()]*\)\^\(?2\)?([-+][^()]+)?$"   # a(x + p)^2 + q
COMPSQ_MSG = "Right expression, but not in completed-square form."
EXPANDED = r"^(?:[^(]|\^\()*$"
EXP_MSG = "Right expression. Now expand the brackets and simplify."
