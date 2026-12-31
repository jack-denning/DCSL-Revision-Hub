r"""Helpers for the UKMT booklet specs. Same spec format as 0580/tools/specs_*.py: text fields use $...$ for maths and
<b>...</b> for bold; 'rows' and 'show' are LaTeX without $. 'chk' is a second, independent working of the answer.
Every question is new. Never copy a UKMT question: this site is public."""
PI = "Give your answer in terms of $\\pi$."
EX = {"exact": True}


def fig(name, alt, w=300):
    return f'<img class="qimg" src="figs/{name}.svg" alt="{alt}" style="display:block;width:{w}px;max-width:100%;margin:8px 0">'


def num(l, q, a, show, chk, **k):
    return {"l": l, "q": q, "t": "num", "a": str(a), "show": show, "chk": chk, **k}


def one(stem, a, show, hint, chk, **k):
    """A question with a single unlabelled answer box."""
    return {"stem": stem, "calc": False, "hint": hint, "parts": [num("", "", a, show, chk, **k)]}


def parts(stem, hint, *ps):
    return {"stem": stem, "calc": False, "hint": hint, "parts": list(ps)}


def mcq(band, stem, opts, a, show, hint, chk, val):
    """Challenge-style question. band is the part of the paper it matches; a is the letter; val the value of that option."""
    i = "ABCDE".index(a)
    assert len(opts) == 5 and len(set(opts)) == 5
    return {"stem": f'<span class="band">Like Questions {band}</span><br>{stem}', "calc": False, "hint": hint,
            "parts": [{"l": "", "q": "", "t": "choice", "opts": [f"{x})  {o}" for x, o in zip("ABCDE", opts)], "a": i, "show": show, "chk": chk, "chkv": val}]}


RULES = ("No calculator. Choose one answer. "
         "In the real paper, a wrong answer to Questions 16–20 loses 1 mark and to Questions 21–25 loses 2 marks. ")


def challenge(tip, *qs):
    return {"id": "challenge-style", "tab": "Challenge style", "title": "Challenge style questions", "note": {"text": RULES + tip}, "examples": [], "qs": list(qs)}


def section(id, tab, title, text, example, *qs, **note):
    q, rows = example
    return {"id": id, "tab": tab, "title": title, "note": {"text": text, **note}, "examples": [{"q": q, "rows": [list(r) for r in rows]}], "qs": list(qs)}


def poly_area(P):
    return abs(sum(P[i - 1][0] * P[i][1] - P[i][0] * P[i - 1][1] for i in range(len(P)))) / 2


def optval(o):
    """The numerical value of an option such as '3/8', '6√2', '£1.20', '2¹⁹' or '45°'; None if it is words."""
    import math
    import re
    t = o.replace("£", "").replace("%", "").replace("°", "").replace("−", "-").replace(" ", "")
    t = re.sub("[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "**" + m.group(0).translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")), t)
    t = re.sub(r"√(\d+)", r"math.sqrt(\1)", t).replace("π", "math.pi")
    t = re.sub(r"(\d)(math)", r"\1*\2", t)
    try:
        return float(eval(t, {"math": math, "__builtins__": {}}))
    except Exception:
        return None


def auto(band, stem, opts, hint, chk, show=None):
    """mcq() that finds the right letter itself: exactly one option must equal the independent working chk."""
    vals = [optval(o) for o in opts]
    hit = [i for i, v in enumerate(vals) if v is not None and abs(v - chk) < 1e-9 * max(1, abs(chk))]
    assert len(hit) == 1, (stem, opts, chk)
    i = hit[0]
    return mcq(band, stem, opts, "ABCDE"[i], show or f"\\text{{{'ABCDE'[i]}}}", hint, chk, vals[i])


def pick(l, q, opts, i, show, chk, **k):
    """A choice part inside an ordinary question. chk is the index found by an independent working."""
    return {"l": l, "q": q, "t": "choice", "opts": opts, "a": i, "show": show, "chk": chk, "chkv": i, **k}


def pic(q, name, alt, w=300):
    return {**q, "fig": fig(name, alt, w)}
