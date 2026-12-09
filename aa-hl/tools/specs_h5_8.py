r"""AA HL booklets H5-H8, from the department's AA HL revision booklets (same questions and numbering).

Online, each PDF section is a tab with its rules box, a worked example and the questions; the
exam-style questions form the last tab, "Exam style". Calculator instructions are for the TI-Nspire CX (non-CAS).
"""
from math import sqrt, pi, log, exp, acos, asin, atan, sin, cos, tan

EXP = r"^(?:[^(]|\^\()*$"
FACT = {"re": r"^-?\d*(\([^()^]+\)(\^\d)?)+$", "msg": "Right expression. Now write it fully factorised, as a product of brackets."}
LIST = "Type all the answers, separated by commas."
POLYROOTS = ("On the TI-Nspire CX: in a Calculator page use <b>menu → Algebra → Polynomial Tools → Real Roots of Polynomial</b>, "
             "or graph $y=p(x)$ and use <b>menu → Analyze Graph → Zero</b>.")
INTERSECT = ("On the TI-Nspire CX: graph both sides in a Graphs page and use <b>menu → Analyze Graph → Intersection</b>. "
             "Then read off where one graph is above the other.")
ODD3 = ["odd", "even", "neither"]


def bis(f, a, b):
    fa = f(a)
    for _ in range(200):
        m = (a + b) / 2
        if (f(m) < 0) == (fa < 0):
            a, fa = m, f(m)
        else:
            b = m
    return (a + b) / 2


P7 = lambda x: x ** 4 - 3 * x ** 3 - 2 * x ** 2 + 5 * x + 1
H5Q7 = [bis(P7, -2, -1), bis(P7, -0.5, 0), bis(P7, 1, 2), bis(P7, 2.5, 4)]
H7Q3 = [bis(lambda x: exp(x) - x - 3, -4, -2), bis(lambda x: exp(x) - x - 3, 1, 2)]
G7 = lambda x: abs(3 * x * acos(x)) - 1
H7Q7 = [bis(G7, -0.5, -0.1), bis(G7, 0.1, 0.5), bis(G7, 0.8, 0.99)]
H7Q10 = [bis(lambda x: log(x) - (x - 2) ** 2, 1, 2), bis(lambda x: log(x) - (x - 2) ** 2, 2.5, 3.5)]
_a, _b, _n = 1 - sqrt(3), -1 + sqrt(5), 100000
H7Q11 = sum((3 - x * x) - abs(2 * x - 1) for x in (_a + (_b - _a) * (k + .5) / _n for k in range(_n))) * (_b - _a) / _n

BOOKLETS = [
# ================================================================ H5
{
 "id": "H5", "file": "booklets/H05-polynomials.js", "pdf": "pdfs/AA-HL-H05-polynomial-functions.pdf",
 "name": "Polynomial functions",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "i", "pm"],
 "graphs": {
  "ex3": {"x": [-3, 3], "y": [-6, 6], "step": 1, "ystep": 2, "fns": [{"f": "(x+2)*(x-1)*(x-1)", "label": "y = (x + 2)(x − 1)²"}],
          "pts": [[-2, 0, "(−2, 0)"], [1, 0, "(1, 0)"], [0, 2, "(0, 2)"]]},
  "q6a": {"x": [-2, 5], "y": [-20, 16], "step": 1, "ystep": 4, "fns": [{"f": "(x+1)*(x+1)*(x-2)*(x-4)", "dom": [-1.6, 4.4], "label": "y = (x + 1)²(x − 2)(x − 4)"}],
          "pts": [[-1, 0, "(−1, 0)"], [2, 0, "(2, 0)"], [4, 0, "(4, 0)"], [0, 8, "(0, 8)"]], "keys": "the intercepts with the axes"},
  "q10e": {"x": [-2.5, 2.5], "y": [-12, 12], "step": 0.5, "ystep": 2, "fns": [{"f": "(x*x-2*x+2)*(x*x-3)", "dom": [-2.2, 2.5], "label": "y = p(x)"}],
           "pts": [[-sqrt(3), 0, "(−√3, 0)"], [sqrt(3), 0, "(√3, 0)"], [0, -6, "(0, −6)"]], "keys": "the intercepts with the axes"}},
 "sections": [
  {"id": "factor", "tab": "Factor theorem", "title": "Factor and remainder theorems",
   "note": {"text": "The remainder when $p(x)$ is divided by $(x-a)$ is $p(a)$. $(x-a)$ is a factor if and only if $p(a)=0$. Divide by a factor to reduce the degree."},
   "examples": [{"q": "$p(x)=x^3+2x^2-5x-6$. Show that $(x+1)$ is a factor, and factorise $p(x)$ fully.",
     "rows": [["p(-1)=-1+2+5-6=0", "so $(x+1)$ is a factor"],
              ["p(x)=(x+1)\\left(x^2+x-6\\right)", "divide, or compare coefficients"],
              ["=(x+1)(x+3)(x-2)", "factorise the quadratic"]]},
    {"q": "Find the remainder when $x^3-4x+7$ is divided by $(x-2)$.",
     "rows": [["p(2)=8-8+7=7", "the remainder theorem: no division needed"]]}],
   "qs": [
    {"stem": "$p(x)=x^3-4x^2+x+6$.", "calc": False,
     "hint": "(a) The remainder is $p(1)$. (b) Work out $p(2)$. (c) Divide by $(x-2)$ to get a quadratic, then factorise it.",
     "parts": [
      {"l": "a", "q": "Find the remainder when $p(x)$ is divided by $(x-1)$.", "t": "num", "a": "4", "show": "p(1)=4", "chk": 1 - 4 + 1 + 6},
      {"l": "b", "q": "Show that $(x-2)$ is a factor of $p(x)$.", "t": "self", "show": "$p(2)=8-16+2+6=0$, so $(x-2)$ is a factor."},
      {"l": "c", "q": "Factorise $p(x)$ fully.", "t": "expr", "a": "(x-2)(x-3)(x+1)", "show": "(x-2)(x-3)(x+1)", "form": FACT},
      {"l": "c", "q": "Solve $p(x)=0$.", "t": "list", "a": ["-1", "2", "3"], "show": "x=-1,\\ 2,\\ 3", "web": LIST}]},
    {"stem": "$p(x)=2x^3+ax^2+bx-6$. $(x+2)$ is a factor of $p(x)$, and the remainder when $p(x)$ is divided by $(x-1)$ is 6.", "calc": False,
     "hint": "$p(-2)=0$ gives $2a-b=11$, and $p(1)=6$ gives $a+b=10$. Solve them simultaneously.",
     "parts": [{"l": "", "q": "Find $a$ and $b$.", "t": "fill", "pieces": [{"tex": "a="}, {"s": 0}, {"tex": ",\\ \\ b="}, {"s": 1}], "slots": [{"a": "7"}, {"a": "3"}],
                "show": "a=7,\\ b=3", "chk": [7, 3]}]},
    {"stem": "$2x^3+3x^2-5x+4$ is divided by $(x+2)$.", "calc": False,
     "hint": "Use polynomial division, or write $2x^3+3x^2-5x+4\\equiv(x+2)\\left(2x^2+bx+c\\right)+R$ and compare coefficients. The remainder is $p(-2)$.",
     "parts": [
      {"l": "", "q": "Find the quotient.", "t": "expr", "a": "2x^2-x-3", "show": "2x^2-x-3"},
      {"l": "", "q": "Find the remainder.", "t": "num", "a": "10", "show": "10", "chk": 2 * (-8) + 3 * 4 + 10 + 4}]}]},
  {"id": "roots", "tab": "Sum and product", "title": "Sum and product of roots",
   "note": {"text": "From the formula booklet, for $a_nx^n+a_{n-1}x^{n-1}+\\cdots+a_0=0$:",
            "laws": ["\\text{sum of roots}=-\\dfrac{a_{n-1}}{a_n}\\qquad\\text{product of roots}=\\dfrac{(-1)^na_0}{a_n}"]},
   "examples": [{"q": "$\\alpha$ and $\\beta$ are the roots of $x^2-4x+7=0$. Find $\\alpha^2+\\beta^2$.",
     "rows": [["\\alpha+\\beta=4,\\ \\ \\alpha\\beta=7", "sum and product of the roots"],
              ["\\alpha^2+\\beta^2=(\\alpha+\\beta)^2-2\\alpha\\beta", "write it using the sum and product"],
              ["=16-14=2", ""]]}],
   "qs": [
    {"stem": "Write down the sum and the product of the roots of", "calc": False, "hint": "Sum $=-\\dfrac{a_{n-1}}{a_n}$; product $=\\dfrac{(-1)^na_0}{a_n}$. For a cubic, $(-1)^3=-1$.",
     "parts": [
      {"l": "a", "q": "$2x^3-5x^2+4x+3=0$", "t": "fill", "pieces": [{"tex": "\\text{sum}="}, {"s": 0}, {"tex": ",\\ \\ \\text{product}="}, {"s": 1}],
       "slots": [{"a": "5/2"}, {"a": "-3/2"}], "show": "\\tfrac52;\\ -\\tfrac32", "chk": [5 / 2, -3 / 2]},
      {"l": "b", "q": "$x^4-3x^3+2x-7=0$", "t": "fill", "pieces": [{"tex": "\\text{sum}="}, {"s": 0}, {"tex": ",\\ \\ \\text{product}="}, {"s": 1}],
       "slots": [{"a": "3"}, {"a": "-7"}], "show": "3;\\ -7"}]},
    {"stem": "$\\alpha$ and $\\beta$ are the roots of $2x^2-3x+5=0$. Find", "calc": False,
     "hint": "$\\alpha+\\beta=\\tfrac32$ and $\\alpha\\beta=\\tfrac52$. (a) $\\alpha^2+\\beta^2=(\\alpha+\\beta)^2-2\\alpha\\beta$. (b) $\\dfrac1\\alpha+\\dfrac1\\beta=\\dfrac{\\alpha+\\beta}{\\alpha\\beta}$. (c) The new roots have sum $2(\\alpha+\\beta)$ and product $4\\alpha\\beta$.",
     "parts": [
      {"l": "a", "q": "$\\alpha^2+\\beta^2$", "t": "num", "a": "-11/4", "show": "-\\tfrac{11}{4}", "chk": 1.5 ** 2 - 2 * 2.5},
      {"l": "b", "q": "$\\dfrac1\\alpha+\\dfrac1\\beta$", "t": "num", "a": "3/5", "show": "\\tfrac35", "chk": 1.5 / 2.5},
      {"l": "c", "q": "a quadratic equation with roots $2\\alpha$ and $2\\beta$", "t": "eqn", "a": "x^2-3x+10=0", "show": "x^2-3x+10=0", "web": "Type an equation, e.g. x^2 - 5x + 6 = 0."}]}]},
  {"id": "graphs", "tab": "Graphs", "title": "Graphs of polynomials",
   "note": {"text": "At a single root the graph crosses the axis; at a repeated root it touches; at a triple root it crosses with a horizontal tangent. The leading term decides the end behaviour."},
   "examples": [{"q": "Sketch $y=(x+2)(x-1)^2$.",
     "rows": [["x=-2:\\ \\text{crosses};\\ \\ x=1:\\ \\text{touches}", "single root and repeated root"],
              ["x=0:\\ y=2\\times1=2", "the $y$-intercept"],
              ["\\text{positive }x^3\\text{ term}", "so it goes from bottom left to top right"]], "graph": "ex3"}],
   "qs": [
    {"stem": None, "calc": False,
     "hint": "(a) $x=-1$ is a repeated root, so the graph touches there; it crosses at 2 and 4. Put $x=0$ for the $y$-intercept. (b) Write $y=k(x+2)(x-1)(x-3)$ and use $(0,\\ 12)$ to find $k$.",
     "parts": [
      {"l": "a", "q": "Sketch $y=(x+1)^2(x-2)(x-4)$, showing the intercepts with the axes", "t": "graph", "g": "q6a", "show": "\\text{touches at }-1;\\ \\text{crosses at }2\\text{ and }4;\\ y\\text{-intercept }8"},
      {"l": "b", "q": "Find the equation of the cubic that crosses the $x$-axis at $-2$, 1 and 3 and the $y$-axis at 12.", "t": "expr", "a": "2(x+2)(x-1)(x-3)", "show": "y=2(x+2)(x-1)(x-3)"}]},
    {"stem": None, "calc": True, "hint": POLYROOTS, "web": LIST + " Give them to 3 significant figures.",
     "parts": [{"l": "", "q": "Solve $x^4-3x^3-2x^2+5x+1=0$.", "t": "list", "a": [repr(r) for r in H5Q7], "show": "x=-1.26,\\ -0.190,\\ 1.36,\\ 3.09"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "$p(x)=x^3+ax^2-10x+b$. $(x-2)$ is a factor of $p(x)$, and the remainder when $p(x)$ is divided by $(x+1)$ is $-12$.", "calc": False,
     "hint": "(a) $p(2)=0$ gives $4a+b=12$; $p(-1)=-12$ gives $a+b=-21$. (b) Divide by $(x-2)$, then use the quadratic formula.",
     "parts": [
      {"l": "a", "q": "Find $a$ and $b$.", "t": "fill", "pieces": [{"tex": "a="}, {"s": 0}, {"tex": ",\\ \\ b="}, {"s": 1}], "slots": [{"a": "11"}, {"a": "-32"}], "show": "a=11,\\ b=-32", "marks": 4},
      {"l": "b", "q": "Solve $p(x)=0$, giving exact answers.", "t": "list", "a": ["2", "(-13+sqrt(105))/2", "(-13-sqrt(105))/2"], "exact": True, "show": "2,\\ \\dfrac{-13\\pm\\sqrt{105}}{2}", "marks": 3,
       "web": LIST, "chk": [2, (-13 + sqrt(105)) / 2, (-13 - sqrt(105)) / 2]}]},
    {"stem": "The roots of $x^3-6x^2+kx-6=0$ form an arithmetic sequence.", "calc": False,
     "hint": "Call the roots $a-d$, $a$ and $a+d$. Their sum is 6, so the middle root is 2. Then $p(2)=0$ gives $k$.",
     "parts": [
      {"l": "", "q": "Find the roots.", "t": "list", "a": ["1", "2", "3"], "show": "1,\\ 2,\\ 3", "marks": 3, "web": LIST},
      {"l": "", "q": "Find the value of $k$.", "t": "num", "a": "11", "show": "k=11", "marks": 2, "chk": 1 * 2 + 2 * 3 + 1 * 3}]},
    {"stem": "$p(x)=x^4-2x^3-x^2+6x-6$.", "calc": False,
     "hint": "(a) $(1+i)^2=2i$, $(1+i)^3=-2+2i$, $(1+i)^4=-4$. (b) Real coefficients, so conjugate pairs. (c) $1\\pm i$ give the factor $x^2-2x+2$; divide to find the other quadratic factor.",
     "parts": [
      {"l": "a", "q": "Show that $1+i$ is a zero of $p$.", "t": "self", "marks": 3, "show": "$(1+i)^2=2i$, $(1+i)^3=-2+2i$, $(1+i)^4=-4$, so $p(1+i)=-4-2(-2+2i)-2i+6(1+i)-6=0$."},
      {"l": "b", "q": "Write down another complex zero of $p$.", "t": "cplx", "a": "1-i", "form": "cart", "show": "1-i", "marks": 1},
      {"l": "c", "q": "Find the other two zeros of $p$.", "t": "list", "a": ["sqrt(3)", "-sqrt(3)"], "exact": True, "show": "p(x)=\\left(x^2-2x+2\\right)\\left(x^2-3\\right);\\ \\pm\\sqrt3", "marks": 4, "web": LIST},
      {"l": "d", "q": "Verify that the sum and the product of the four zeros agree with the formulas.", "t": "self", "marks": 2,
       "show": "Sum: $(1+i)+(1-i)+\\sqrt3-\\sqrt3=2=-\\dfrac{-2}{1}$. Product: $(1+i)(1-i)\\times\\left(-3\\right)=2\\times(-3)=-6=\\dfrac{(-1)^4(-6)}{1}$."},
      {"l": "e", "q": "Sketch $y=p(x)$, showing the intercepts with the axes", "t": "graph", "g": "q10e", "marks": 2, "show": "\\text{crosses at }\\pm\\sqrt3;\\ y\\text{-intercept }-6"}]}]}
 ]},
# ================================================================ H6
{
 "id": "H6", "file": "booklets/H06-rational-further-graphs.js", "pdf": "pdfs/AA-HL-H06-rational-functions-and-further-graphs.pdf",
 "name": "Rational functions and further graphs",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "abs", "ge", "pm"],
 "graphs": {
  "ex1": {"x": [-4, 6], "y": [-4, 10], "step": 1, "ystep": 2, "fns": [{"f": "x+1+1/(x-2)", "label": "y = (x² − x − 1)/(x − 2)"}, {"f": "x+1", "dash": True, "label": "y = x + 1"}],
          "lines": [{"x": 2}], "pts": [[1, 1, "(1, 1)"], [3, 5, "(3, 5)"], [0, 0.5, "(0, ½)"]]},
  "q1": {"x": [-6, 7], "y": [-4, 4], "step": 1, "fns": [{"f": "(2*x+1)/((x-3)*(x+2))", "label": "y = f(x)"}], "lines": [{"x": 3}, {"x": -2}, {"y": 0}],
         "pts": [[-0.5, 0, "(−½, 0)"], [0, -1/6, "(0, −⅙)"]], "snap": [0.5, 0.5], "keys": "the intercepts with the axes, and one point in each of the three parts of the graph"},
  "ex3": {"x": [-4, 4], "y": [-3, 5], "step": 1, "fns": [{"f": "Math.abs(x*x-1)", "label": "y = |x² − 1|"}, {"f": "x*x-1", "dash": True, "label": "y = x² − 1"}],
          "pts": [[-1, 0, "(−1, 0)"], [1, 0, "(1, 0)"], [0, 1, "(0, 1)"]]},
  "q5a": {"x": [-1, 5], "y": [-2, 5], "step": 1, "snap": [0.5, 0.5], "fns": [{"f": "Math.abs((x-1)*(x-3))", "label": "y = |f(x)|"}], "pts": [[1, 0, "(1, 0)"], [3, 0, "(3, 0)"], [2, 1, "(2, 1)"], [0, 3, "(0, 3)"]],
          "keys": "the zeros, the vertex and the y-intercept"},
  "q5b": {"x": [-5, 5], "y": [-2, 9], "step": 1, "snap": [0.5, 0.5], "fns": [{"f": "(Math.abs(x)-1)*(Math.abs(x)-3)", "label": "y = f(|x|)"}],
          "pts": [[-3, 0, "(−3, 0)"], [-1, 0, "(−1, 0)"], [1, 0, "(1, 0)"], [3, 0, "(3, 0)"], [0, 3, "(0, 3)"], [-2, -1, "(−2, −1)"], [2, -1, "(2, −1)"]],
          "keys": "the zeros, the two minimum points and the y-intercept"},
  "q5c": {"x": [-2, 6], "y": [-4, 4], "step": 1, "snap": [0.5, 0.5], "fns": [{"f": "1/((x-1)*(x-3))", "label": "y = 1/f(x)"}], "lines": [{"x": 1}, {"x": 3}, {"y": 0}],
          "pts": [[2, -1, "(2, −1)"], [0, 1/3, "(0, ⅓)"]], "keys": "the local maximum, the y-intercept and one point in each of the outer parts of the graph"},
  "q5d": {"x": [-1, 5], "y": [-1, 10], "step": 1, "snap": [0.5, 0.5], "fns": [{"f": "((x-1)*(x-3))**2", "dom": [-0.3, 4.3], "label": "y = [f(x)]²"}],
          "pts": [[1, 0, "(1, 0)"], [3, 0, "(3, 0)"], [2, 1, "(2, 1)"], [0, 9, "(0, 9)"]], "keys": "where it touches the x-axis, the local maximum and the y-intercept"},
  "q5e": {"x": [-1, 4], "y": [-2, 9], "step": 1, "snap": [0.5, 0.5], "fns": [{"f": "(2*x-2)*(2*x-4)", "dom": [-0.25, 3.25], "label": "y = f(2x − 1)"}],
          "pts": [[1, 0, "(1, 0)"], [2, 0, "(2, 0)"], [1.5, -1, "(3/2, −1)"], [0, 8, "(0, 8)"]], "keys": "the zeros, the vertex and the y-intercept"},
  "q8c": {"x": [-4, 6], "y": [-3, 4], "step": 1, "snap": [0.5, 0.25], "fns": [{"f": "(x-3)/(3*x-4)", "label": "y = 1/f(x)"}], "lines": [{"x": 4/3}, {"y": 1/3}],
          "pts": [[3, 0, "(3, 0)"], [0, 0.75, "(0, ¾)"]], "keys": "the intercepts with the axes, and a point on the other part of the graph"},
  "q8d": {"x": [-7, 7], "y": [-4, 9], "step": 1, "snap": [0.5, 0.5], "fns": [{"f": "(3*Math.abs(x)-4)/(Math.abs(x)-3)", "label": "y = f(|x|)"}], "lines": [{"x": 3}, {"x": -3}, {"y": 3}],
          "pts": [[-4/3, 0, "(−4/3, 0)"], [4/3, 0, "(4/3, 0)"], [0, 4/3, "(0, 4/3)"]], "keys": "the intercepts with the axes, and a point on each outer part of the graph"}},
 "sections": [
  {"id": "rational", "tab": "Rational functions", "title": "Rational functions",
   "note": {"text": "Vertical asymptotes where the denominator is zero. If the numerator has lower degree, the horizontal asymptote is $y=0$. "
                    "If the numerator has degree one higher, divide to find the oblique asymptote."},
   "examples": [{"q": "$f(x)=\\dfrac{x^2-x-1}{x-2}$. Find the asymptotes of $y=f(x)$.",
     "rows": [["x^2-x-1=(x-2)(x+1)+1", "divide by $x-2$"],
              ["f(x)=x+1+\\dfrac{1}{x-2}", ""],
              ["x=2\\ \\text{ and }\\ y=x+1", "vertical where $x-2=0$; oblique: the part left when $\\tfrac{1}{x-2}\\to0$"]], "graph": "ex1"}],
   "qs": [
    {"stem": "$f(x)=\\dfrac{2x+1}{x^2-x-6}$.", "calc": False,
     "hint": "Factorise the denominator: $(x-3)(x+2)$. The numerator has lower degree, so $y=0$ is an asymptote. Put $y=0$ and $x=0$ for the intercepts.",
     "parts": [
      {"l": "", "q": "Find the equations of the vertical asymptotes.", "t": "list", "a": ["3", "-2"], "show": "x=3,\\ x=-2", "web": "Type the x-values, e.g. x = 1, -4."},
      {"l": "", "q": "Find the equation of the horizontal asymptote.", "t": "line", "a": "y=0", "show": "y=0"},
      {"l": "", "q": "Find the intercepts with the axes.", "t": "points", "a": ["(-1/2,0)", "(0,-1/6)"], "show": "\\left(-\\tfrac12,\\ 0\\right),\\ \\left(0,\\ -\\tfrac16\\right)", "web": "Type points like (3, 0), (0, −2)."},
      {"l": "", "q": "Sketch the graph", "t": "graph", "g": "q1", "show": "\\text{three branches, between and beyond } x=-2 \\text{ and } x=3"}]},
    {"stem": "$f(x)=\\dfrac{x^2+3x-2}{x-1}$.", "calc": False,
     "hint": "Divide: $x^2+3x-2=(x-1)(x+4)+2$. The oblique asymptote is the linear part.",
     "parts": [
      {"l": "a", "q": "Write $f(x)$ in the form $ax+b+\\dfrac{c}{x-1}$.", "t": "expr", "a": "x+4+2/(x-1)", "show": "x+4+\\dfrac{2}{x-1}", "dom": [1.5, 4],
       "form": {"re": r"^[^/]+[+-]\d*/\(x-1\)$|^\d*/\(x-1\)[+-][^/]+$", "msg": "Right expression. Now write it in the form ax + b + c/(x − 1)."}},
      {"l": "b", "q": "State the equation of the vertical asymptote.", "t": "line", "a": "x=1", "show": "x=1"},
      {"l": "b", "q": "State the equation of the oblique asymptote.", "t": "eqn", "a": "y=x+4", "show": "y=x+4"}]}]},
  {"id": "symmetry", "tab": "Odd and even", "title": "Odd, even and self-inverse functions",
   "note": {"text": "Even: $f(-x)=f(x)$, symmetrical about the $y$-axis. Odd: $f(-x)=-f(x)$, rotational symmetry of order 2 about $O$. "
                    "Self-inverse: $f\\big(f(x)\\big)=x$, symmetrical about $y=x$."},
   "examples": [{"q": "Is $f(x)=x^2\\sin x$ odd, even or neither?",
     "rows": [["f(-x)=(-x)^2\\sin(-x)=-x^2\\sin x", "$\\sin(-x)=-\\sin x$"],
              ["=-f(x)", "so $f$ is odd"]]},
    {"q": "Find the inverse of $g(x)=x^2+2x$ for $x\\geqslant-1$.",
     "rows": [["y=(x+1)^2-1", "complete the square"],
              ["x=-1+\\sqrt{y+1}", "take the positive root, because $x\\geqslant-1$"],
              ["g^{-1}(x)=-1+\\sqrt{x+1},\\ x\\geqslant-1", "the domain of $g^{-1}$ is the range of $g$"]]}],
   "qs": [
    {"stem": "State whether each function is odd, even or neither.", "calc": False, "hint": "Work out $f(-x)$. If it equals $f(x)$ the function is even; if it equals $-f(x)$ it is odd.",
     "parts": [
      {"l": "a", "q": "$x^3-x$", "t": "choice", "opts": ODD3, "a": 0, "show": "\\text{odd}"},
      {"l": "b", "q": "$x^2+\\cos x$", "t": "choice", "opts": ODD3, "a": 1, "show": "\\text{even}"},
      {"l": "c", "q": "$e^x$", "t": "choice", "opts": ODD3, "a": 2, "show": "\\text{neither}"},
      {"l": "d", "q": "$x\\sin x$", "t": "choice", "opts": ODD3, "a": 1, "show": "\\text{even}"},
      {"l": "e", "q": "$\\dfrac{\\sin x}{x}$", "t": "choice", "opts": ODD3, "a": 1, "show": "\\text{even}"},
      {"l": "f", "q": "$x^3+1$", "t": "choice", "opts": ODD3, "a": 2, "show": "\\text{neither}"}]},
    {"stem": None, "calc": False,
     "hint": "(a) Substitute $f(x)$ into $f$ and simplify the fraction. (b) Complete the square: $x^2-4x=(x-2)^2-4$, then take the positive root because $x\\geqslant2$.",
     "parts": [
      {"l": "a", "q": "Show that $f(x)=\\dfrac{2x+5}{x-2}$, $x\\neq2$, is self-inverse.", "t": "self",
       "show": "$f\\big(f(x)\\big)=\\dfrac{2\\frac{2x+5}{x-2}+5}{\\frac{2x+5}{x-2}-2}=\\dfrac{2(2x+5)+5(x-2)}{(2x+5)-2(x-2)}=\\dfrac{9x}{9}=x$."},
      {"l": "b", "q": "$g(x)=x^2-4x$ for $x\\geqslant2$. Find $g^{-1}(x)$.", "t": "expr", "a": "2+sqrt(x+4)", "show": "g^{-1}(x)=2+\\sqrt{x+4}", "dom": [-3, 5],
       "hints": [{"e": "2-sqrt(x+4)", "msg": "Use the positive square root: the range of $g^{-1}$ is $x\\geqslant2$."}]},
      {"l": "b", "q": "State the domain of $g^{-1}$.", "t": "ineq", "a": "x>=-4", "show": "x\\geqslant-4", "hint": "The domain of $g^{-1}$ is the range of $g$: its minimum is $g(2)=-4$."}]}]},
  {"id": "transformations", "tab": "Transformations", "title": "Transformations of graphs",
   "note": {"text": "$|f(x)|$: reflect the parts below the $x$-axis. $f(|x|)$: keep $x\\geqslant0$ and reflect it in the $y$-axis. "
                    "$\\dfrac{1}{f(x)}$: zeros become vertical asymptotes, and maxima and minima swap. $[f(x)]^2$: non-negative, touching the axis at the zeros."},
   "examples": [{"q": "Sketch $y=\\left|x^2-1\\right|$.",
     "rows": [["y=x^2-1:\\ \\text{zeros }\\pm1,\\ \\text{vertex }(0,-1)", "start from $y=f(x)$"],
              ["\\text{reflect the part between }-1\\text{ and }1", "the part below the $x$-axis"],
              ["\\text{vertex becomes }(0,\\ 1)", ""]], "graph": "ex3"}],
   "qs": [
    {"stem": "$f(x)=(x-1)(x-3)$. Sketch, showing key features,", "calc": False,
     "hint": "$y=f(x)$ has zeros 1 and 3, vertex $(2,\\ -1)$ and $y$-intercept 3. Apply each transformation to these key points. For (e), solve $2x-1=1$, $2x-1=3$ and $2x-1=2$.",
     "parts": [
      {"l": "a", "q": "$y=|f(x)|$", "t": "graph", "g": "q5a", "show": "\\text{vertex }(2,\\ 1);\\ \\text{touches }0\\text{ at }1\\text{ and }3"},
      {"l": "b", "q": "$y=f(|x|)$", "t": "graph", "g": "q5b", "show": "\\text{zeros }\\pm1,\\ \\pm3;\\ y\\text{-intercept }3"},
      {"l": "c", "q": "$y=\\dfrac{1}{f(x)}$", "t": "graph", "g": "q5c", "show": "x=1,\\ x=3,\\ y=0;\\ \\text{local max }(2,\\ -1);\\ y\\text{-intercept }\\tfrac13"},
      {"l": "d", "q": "$y=[f(x)]^2$", "t": "graph", "g": "q5d", "show": "\\text{touches at }1\\text{ and }3;\\ \\text{local max }(2,\\ 1);\\ y\\text{-intercept }9"},
      {"l": "e", "q": "$y=f(2x-1)$", "t": "graph", "g": "q5e", "show": "\\text{zeros }1,\\ 2;\\ \\text{vertex }\\left(\\tfrac32,\\ -1\\right)"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 6–7 are Section A (short) and question 8 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 6, "stem": "$f(x)=\\dfrac{x^2-4}{x^2-9}$.", "calc": False,
     "hint": "The degrees are equal, so the horizontal asymptote is the ratio of the leading coefficients. (c) Replace $x$ with $-x$.",
     "parts": [
      {"l": "a", "q": "Find the equations of the vertical asymptotes.", "t": "list", "a": ["3", "-3"], "show": "x=\\pm3", "marks": 1, "web": "Type the x-values, e.g. x = 1, -4."},
      {"l": "a", "q": "Find the equation of the horizontal asymptote.", "t": "line", "a": "y=1", "show": "y=1", "marks": 1},
      {"l": "b", "q": "Find the intercepts with the axes.", "t": "points", "a": ["(2,0)", "(-2,0)", "(0,4/9)"], "show": "(\\pm2,\\ 0),\\ \\left(0,\\ \\tfrac49\\right)", "marks": 2},
      {"l": "c", "q": "Show that $f$ is an even function.", "t": "self", "marks": 1, "show": "$f(-x)=\\dfrac{(-x)^2-4}{(-x)^2-9}=\\dfrac{x^2-4}{x^2-9}=f(x)$."}]},
    {"stem": "$f(x)=\\dfrac{x^2+x+4}{x+1}$, $x\\neq-1$.", "calc": False,
     "hint": "Write $f(x)=x+\\dfrac{4}{x+1}$. Then $f'(x)=1-\\dfrac{4}{(x+1)^2}=0$ when $x+1=\\pm2$. The range leaves out the values between the two stationary values.",
     "parts": [
      {"l": "a", "q": "Find the equation of the vertical asymptote.", "t": "line", "a": "x=-1", "show": "x=-1", "marks": 1},
      {"l": "a", "q": "Find the equation of the oblique asymptote.", "t": "eqn", "a": "y=x", "show": "f(x)=x+\\dfrac{4}{x+1},\\text{ so }y=x", "marks": 2},
      {"l": "b", "q": "Find the coordinates of the stationary points.", "t": "points", "a": ["(1,3)", "(-3,-5)"], "show": "(1,\\ 3),\\ (-3,\\ -5)", "marks": 2},
      {"l": "b", "q": "Hence find the range of $f$.", "t": "ineqs", "a": ["y<=-5", "y>=3"], "show": "f(x)\\leqslant-5\\text{ or }f(x)\\geqslant3", "marks": 2,
       "web": "Type it like f(x) <= -5 or f(x) >= 3."}]},
    {"stem": "$f(x)=\\dfrac{3x-4}{x-3}$, $x\\neq3$.", "calc": False,
     "hint": "(c) $\\dfrac{1}{f(x)}=\\dfrac{x-3}{3x-4}$: its vertical asymptote is where $3x-4=0$. (d) Take the part of $y=f(x)$ for $x\\geqslant0$ and reflect it in the $y$-axis.",
     "parts": [
      {"l": "a", "q": "Write down the equation of the vertical asymptote of $y=f(x)$.", "t": "line", "a": "x=3", "show": "x=3", "marks": 1},
      {"l": "a", "q": "Write down the equation of the horizontal asymptote of $y=f(x)$.", "t": "line", "a": "y=3", "show": "y=3", "marks": 1},
      {"l": "b", "q": "Show that $f$ is self-inverse.", "t": "self", "marks": 3, "show": "$f\\big(f(x)\\big)=\\dfrac{3\\frac{3x-4}{x-3}-4}{\\frac{3x-4}{x-3}-3}=\\dfrac{3(3x-4)-4(x-3)}{(3x-4)-3(x-3)}=\\dfrac{5x}{5}=x$."},
      {"l": "c", "q": "Sketch $y=\\dfrac{1}{f(x)}$", "t": "graph", "g": "q8c", "marks": 2, "show": "\\dfrac{x-3}{3x-4}:\\ (3,\\ 0),\\ \\left(0,\\ \\tfrac34\\right)"},
      {"l": "c", "q": "State the equation of the vertical asymptote of $y=\\dfrac{1}{f(x)}$.", "t": "line", "a": "x=4/3", "show": "x=\\tfrac43", "marks": 1},
      {"l": "c", "q": "State the equation of the horizontal asymptote of $y=\\dfrac{1}{f(x)}$.", "t": "line", "a": "y=1/3", "show": "y=\\tfrac13", "marks": 1},
      {"l": "d", "q": "Sketch $y=f(|x|)$", "t": "graph", "g": "q8d", "marks": 2, "show": "\\text{the part of }y=f(x)\\text{ for }x\\geqslant0\\text{, reflected in the }y\\text{-axis}"}]}]}
 ]},
# ================================================================ H7
{
 "id": "H7", "file": "booklets/H07-inequalities-modulus.js", "pdf": "pdfs/AA-HL-H07-inequalities-and-modulus-equations.pdf",
 "name": "Inequalities and modulus equations",
 "keys": ["x2", "pow", "sqrt", "frac", "abs", "ge", "le", "arccos", "pm"],
 "graphs": {
  "ex2": {"x": [-2, 5], "y": [-1, 6], "step": 1, "fns": [{"f": "Math.abs(x-1)", "label": "y = |x − 1|"}, {"f": "2*x-5", "label": "y = 2x − 5", "c": 2}], "pts": [[4, 3, "(4, 3)"]]},
  "q11": {"x": [-3, 3], "y": [-4, 6], "step": 1, "snap": [0.25, 0.5], "fns": [{"f": "Math.abs(2*x-1)", "label": "y = f(x)"}, {"f": "3-x*x", "label": "y = g(x)", "c": 2}],
          "pts": [[0.5, 0, "(½, 0)"], [0, 3, "(0, 3)"], [1 - sqrt(3), 2 * sqrt(3) - 1, "(1 − √3, 2√3 − 1)"], [-1 + sqrt(5), 2 * sqrt(5) - 3, "(−1 + √5, 2√5 − 3)"]],
          "keys": "the vertex of y = f(x), the maximum of y = g(x) and the points where the graphs meet"}},
 "sections": [
  {"id": "polynomial", "tab": "Inequalities", "title": "Polynomial and rational inequalities",
   "note": {"text": "Rearrange to $\\cdots\\gtrless0$ and find the critical values (zeros of the numerator and the denominator). Use a sign diagram. "
                    "Never multiply both sides by an expression that could be negative."},
   "examples": [{"q": "Solve $\\dfrac{x+1}{x-3}\\geqslant2$.",
     "rows": [["\\dfrac{x+1}{x-3}-2\\geqslant0\\;\\Rightarrow\\;\\dfrac{7-x}{x-3}\\geqslant0", "get 0 on one side and combine"],
              ["\\text{critical values }3\\text{ and }7", "where the top or the bottom is zero"],
              ["3<x\\leqslant7", "sign diagram: positive between them; $x=3$ is not allowed"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "hint": "Find the critical values, then test the sign of the expression in each interval. For (b), write $x^3-4x=x(x-2)(x+2)\\geqslant0$.",
     "web": "Type answers like -2 < x < 1 or x > 4.",
     "parts": [
      {"l": "a", "q": "$(x-1)(x+2)(x-4)>0$", "t": "ineqs", "a": ["-2<x<1", "x>4"], "show": "-2<x<1\\text{ or }x>4"},
      {"l": "b", "q": "$x^3\\geqslant4x$", "t": "ineqs", "a": ["-2<=x<=0", "x>=2"], "show": "-2\\leqslant x\\leqslant0\\text{ or }x\\geqslant2"}]},
    {"stem": "Solve", "calc": False,
     "hint": "Subtract to get 0 on one side and combine into one fraction. The denominator's zero is a critical value but is never included. "
             "(b) $\\dfrac{2x-1}{x+1}-1=\\dfrac{x-2}{x+1}$. (c) $\\dfrac{3}{x-1}-(x+1)=\\dfrac{4-x^2}{x-1}$.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{x+3}{x-2}\\leqslant0$", "t": "ineq", "a": "-3<=x<2", "show": "-3\\leqslant x<2"},
      {"l": "b", "q": "$\\dfrac{2x-1}{x+1}>1$", "t": "ineqs", "a": ["x<-1", "x>2"], "show": "x<-1\\text{ or }x>2"},
      {"l": "c", "q": "$\\dfrac{3}{x-1}<x+1$", "t": "ineqs", "a": ["-2<x<1", "x>2"], "show": "-2<x<1\\text{ or }x>2"},
      {"l": "d", "q": "$\\dfrac{x^2-x-2}{x-3}\\leqslant0$", "t": "ineqs", "a": ["x<=-1", "2<=x<3"], "show": "x\\leqslant-1\\text{ or }2\\leqslant x<3"}]},
    {"stem": None, "calc": True, "hint": INTERSECT, "web": "Give the critical values to 3 significant figures.",
     "parts": [{"l": "", "q": "Solve $e^x>x+3$.", "t": "ineqs", "a": [f"x<{H7Q3[0]!r}", f"x>{H7Q3[1]!r}"], "approx": True, "show": "x<-2.95\\text{ or }x>1.51"}]}]},
  {"id": "modulus", "tab": "Modulus", "title": "Modulus equations and inequalities",
   "note": {"text": "$|A|=B\\Rightarrow A=B$ or $A=-B$; check that $B\\geqslant0$. $|A|=|B|$ or $|A|<|B|$: square both sides. $|A|<k\\Leftrightarrow-k<A<k$."},
   "examples": [{"q": "Solve $|x-1|=2x-5$.",
     "rows": [["x-1=2x-5\\;\\Rightarrow\\;x=4", "the positive case"],
              ["x-1=-(2x-5)\\;\\Rightarrow\\;x=2", "the negative case"],
              ["x=2:\\ 2x-5=-1<0", "reject: a modulus can't equal a negative number"],
              ["x=4", ""]], "graph": "ex2"}],
   "qs": [
    {"stem": "Solve", "calc": False,
     "hint": "(a) $2x-3=\\pm5$. (b) $x+1=\\pm(2x-4)$. (c) $x^2-4=\\pm3x$, then reject any answer that makes $3x$ negative.", "web": LIST,
     "parts": [
      {"l": "a", "q": "$|2x-3|=5$", "t": "list", "a": ["4", "-1"], "show": "x=4,\\ -1"},
      {"l": "b", "q": "$|x+1|=|2x-4|$", "t": "list", "a": ["5", "1"], "show": "x=5,\\ 1"},
      {"l": "c", "q": "$\\left|x^2-4\\right|=3x$", "t": "list", "a": ["1", "4"], "show": "x=1,\\ 4\\ (-1\\text{ and }-4\\text{ rejected})",
       "reject": {"-1": "$x=-1$ doesn't work: $3x$ would be negative, but a modulus can't be.", "-4": "$x=-4$ doesn't work: $3x$ would be negative, but a modulus can't be."}}]},
    {"stem": "Solve", "calc": False, "hint": "(a) $-2<x-3<2$. (b) $3x+1\\geqslant4$ or $3x+1\\leqslant-4$. (c) Square both sides: $(x-1)^2>(x+3)^2$.",
     "parts": [
      {"l": "a", "q": "$|x-3|<2$", "t": "ineq", "a": "1<x<5", "show": "1<x<5"},
      {"l": "b", "q": "$|3x+1|\\geqslant4$", "t": "ineqs", "a": ["x<=-5/3", "x>=1"], "show": "x\\leqslant-\\tfrac53\\text{ or }x\\geqslant1"},
      {"l": "c", "q": "$|x-1|>|x+3|$", "t": "ineq", "a": "x<-1", "show": "x<-1"}]},
    {"stem": None, "calc": False,
     "hint": "You need $-(x+1)<x^2-5<x+1$. Solve $x^2-x-6<0$ and $x^2+x-4>0$, and keep the values that satisfy both (with $x+1>0$).",
     "parts": [{"l": "", "q": "Solve $\\left|x^2-5\\right|<x+1$, giving your answer in exact form.", "t": "ineq", "a": "(-1+sqrt(17))/2<x<3", "show": "\\dfrac{-1+\\sqrt{17}}{2}<x<3"}]},
    {"stem": None, "calc": True, "hint": "Graph $y=|3x\\arccos x|$ and $y=1$ for $-1\\leqslant x\\leqslant1$. " + INTERSECT,
     "web": "Type it like -1 <= x < -0.189 or 0.254 < x < 0.937, with the critical values to 3 s.f.",
     "parts": [{"l": "", "q": "Solve $|3x\\arccos x|>1$ for $-1\\leqslant x\\leqslant1$.", "t": "ineqs", "a": [f"-1<=x<{H7Q7[0]!r}", f"{H7Q7[1]!r}<x<{H7Q7[2]!r}"], "approx": True,
                "show": "-1\\leqslant x<-0.189\\text{ or }0.254<x<0.937"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": None, "calc": False, "hint": "Consider $x<2$, where $|x-2|=2-x$, and $x\\geqslant2$, where $|x-2|=x-2$, separately.",
     "parts": [{"l": "", "q": "Solve $|x-2|\\geqslant2x+1$.", "t": "ineq", "a": "x<=1/3", "show": "x\\leqslant\\tfrac13", "marks": 4}]},
    {"stem": None, "calc": False, "hint": "The critical values are $-3$, $3$ (top) and $-1$ (bottom). Use a sign diagram; $x=-1$ is never included.",
     "parts": [{"l": "", "q": "Solve $\\dfrac{x^2-9}{x+1}\\geqslant0$.", "t": "ineqs", "a": ["-3<=x<-1", "x>=3"], "show": "-3\\leqslant x<-1\\text{ or }x\\geqslant3", "marks": 5}]},
    {"stem": None, "calc": True, "hint": INTERSECT, "web": "Give the critical values to 3 s.f.",
     "parts": [{"l": "", "q": "Solve $\\ln x\\geqslant(x-2)^2$.", "t": "ineq", "a": f"{H7Q10[0]!r}<=x<={H7Q10[1]!r}", "approx": True, "show": "1.41\\leqslant x\\leqslant3.06", "marks": 3}]},
    {"stem": "$f(x)=|2x-1|$ and $g(x)=3-x^2$.", "calc": True,
     "hint": "(b) For $x\\geqslant\\tfrac12$ solve $2x-1=3-x^2$; for $x<\\tfrac12$ solve $1-2x=3-x^2$. Check each answer is in the right range. "
             "(d) Integrate $g(x)-f(x)$ between the two answers to (b), using your GDC.",
     "parts": [
      {"l": "a", "q": "Sketch $y=f(x)$ and $y=g(x)$ on the same axes", "t": "graph", "g": "q11", "marks": 3, "show": "V\\text{-shape with vertex }\\left(\\tfrac12,\\ 0\\right);\\ \\text{parabola with maximum }(0,\\ 3)"},
      {"l": "b", "q": "Solve $f(x)=g(x)$, giving exact answers.", "t": "list", "a": ["1-sqrt(3)", "-1+sqrt(5)"], "exact": True, "show": "x=1-\\sqrt3\\text{ and }x=-1+\\sqrt5", "marks": 4, "web": LIST,
       "reject": {"1+sqrt(3)": "$x=1+\\sqrt3$ comes from the wrong piece: for $x\\geqslant\\tfrac12$ use $2x-1$.", "-1-sqrt(5)": "$x=-1-\\sqrt5$ comes from the wrong piece: for $x\\geqslant\\tfrac12$ the only root is $-1+\\sqrt5$."}},
      {"l": "c", "q": "Hence solve $f(x)<g(x)$.", "t": "ineq", "a": "1-sqrt(3)<x<-1+sqrt(5)", "show": "1-\\sqrt3<x<-1+\\sqrt5", "marks": 2},
      {"l": "d", "q": "Find the area of the region enclosed by the two graphs.", "t": "num", "a": repr(H7Q11), "show": "3.08", "marks": 3, "chk": 3.0843282, "tol": 1e-5}]}]}
 ]},
# ================================================================ H8
{
 "id": "H8", "file": "booklets/H08-further-trigonometry.js", "pdf": "pdfs/AA-HL-H08-further-trigonometry.pdf",
 "name": "Further trigonometry",
 "keys": ["pi", "sqrt", "frac", "sin", "cos", "tan", "arcsin", "arctan", "br", "pm"],
 "graphs": {
  "q3a": {"x": [-1.5, 1.5], "y": [-0.5, 3.5], "step": 0.5, "ystep": 0.5, "snap": [0.5, 0.25], "fns": [{"f": "Math.acos(x)", "dom": [-1, 1], "label": "y = arccos x"}],
          "pts": [[-1, pi, "(−1, π)"], [0, pi / 2, "(0, π/2)"], [1, 0, "(1, 0)"]], "keys": "the end points and the y-intercept"},
  "q3b": {"x": [-5, 5], "y": [-2, 2], "step": 1, "ystep": 0.5, "snap": [1, 0.25], "fns": [{"f": "Math.atan(x)", "label": "y = arctan x"}], "lines": [{"y": pi / 2}, {"y": -pi / 2}],
          "pts": [[0, 0, "(0, 0)"]], "keys": "the origin, and points on both sides of it"}},
 "sections": [
  {"id": "reciprocal", "tab": "Reciprocal and inverse", "title": "Reciprocal and inverse functions",
   "note": {"text": "$\\sec\\theta=\\dfrac{1}{\\cos\\theta}$, $\\operatorname{cosec}\\theta=\\dfrac{1}{\\sin\\theta}$, $\\cot\\theta=\\dfrac{\\cos\\theta}{\\sin\\theta}$. "
                    "Ranges: $\\arcsin$: $\\left[-\\tfrac\\pi2,\\ \\tfrac\\pi2\\right]$; $\\arccos$: $[0,\\ \\pi]$; $\\arctan$: $\\left]-\\tfrac\\pi2,\\ \\tfrac\\pi2\\right[$. "
                    "From the formula booklet: $1+\\tan^2\\theta=\\sec^2\\theta$ and $1+\\cot^2\\theta=\\operatorname{cosec}^2\\theta$."},
   "examples": [{"q": "$\\sin\\theta=-\\tfrac{5}{13}$ and $\\pi<\\theta<\\tfrac{3\\pi}{2}$. Find $\\sec\\theta$ and $\\cot\\theta$.",
     "rows": [["\\cos\\theta=-\\tfrac{12}{13}", "a 5, 12, 13 triangle; cos is negative in the third quadrant"],
              ["\\sec\\theta=-\\tfrac{13}{12}", "$\\dfrac{1}{\\cos\\theta}$"],
              ["\\cot\\theta=\\dfrac{-12/13}{-5/13}=\\tfrac{12}{5}", "tan and cot are positive in the third quadrant"]]},
    {"q": "Solve $\\tan^2x+\\sec x=1$ for $0\\leqslant x<2\\pi$.",
     "rows": [["\\sec^2x-1+\\sec x=1", "use $\\tan^2x=\\sec^2x-1$"],
              ["(\\sec x+2)(\\sec x-1)=0", "a quadratic in $\\sec x$"],
              ["\\cos x=-\\tfrac12\\text{ or }\\cos x=1", ""],
              ["x=0,\\ \\tfrac{2\\pi}{3},\\ \\tfrac{4\\pi}{3}", ""]]}],
   "qs": [
    {"stem": "Find the exact value of", "calc": False, "hint": "Work out sin, cos or tan of the angle first, then take the reciprocal. For arcsin, arccos and arctan, give the angle in the right range.",
     "web": "Type π as pi, e.g. 2pi/3.",
     "parts": [
      {"l": "a", "q": "$\\sec\\tfrac\\pi3$", "t": "num", "a": "2", "show": "2", "chk": 1 / cos(pi / 3)},
      {"l": "b", "q": "$\\operatorname{cosec}\\tfrac{5\\pi}{6}$", "t": "num", "a": "2", "show": "2", "chk": 1 / sin(5 * pi / 6)},
      {"l": "c", "q": "$\\cot\\tfrac{3\\pi}{4}$", "t": "num", "a": "-1", "show": "-1", "chk": 1 / tan(3 * pi / 4)},
      {"l": "d", "q": "$\\arcsin\\dfrac{\\sqrt3}{2}$", "t": "num", "a": "pi/3", "exact": True, "show": "\\tfrac\\pi3", "chk": asin(sqrt(3) / 2)},
      {"l": "e", "q": "$\\arccos\\left(-\\tfrac12\\right)$", "t": "num", "a": "2pi/3", "exact": True, "show": "\\tfrac{2\\pi}{3}", "chk": acos(-0.5)},
      {"l": "f", "q": "$\\arctan(-1)$", "t": "num", "a": "-pi/4", "exact": True, "show": "-\\tfrac\\pi4", "chk": atan(-1),
       "wrong": [{"v": "3pi/4", "msg": "arctan gives an angle between $-\\tfrac\\pi2$ and $\\tfrac\\pi2$."}]}]},
    {"stem": "$\\tan\\theta=\\tfrac34$ and $\\pi<\\theta<\\tfrac{3\\pi}{2}$.", "calc": False,
     "hint": "Use a 3, 4, 5 triangle. In the third quadrant, sin and cos are negative and tan is positive.",
     "parts": [{"l": "", "q": "Find the exact values of $\\sec\\theta$, $\\operatorname{cosec}\\theta$ and $\\cot\\theta$.", "t": "fill",
                "pieces": [{"tex": "\\sec\\theta="}, {"s": 0}, {"tex": ",\\ \\ \\operatorname{cosec}\\theta="}, {"s": 1}, {"tex": ",\\ \\ \\cot\\theta="}, {"s": 2}],
                "slots": [{"a": "-5/4"}, {"a": "-5/3"}, {"a": "4/3"}], "show": "-\\tfrac54,\\ -\\tfrac53,\\ \\tfrac43",
                "chk": [1 / cos(pi + atan(0.75)), 1 / sin(pi + atan(0.75)), 1 / tan(pi + atan(0.75))]}]},
    {"stem": None, "calc": False, "hint": "$\\arccos$ runs from $(-1,\\ \\pi)$ down to $(1,\\ 0)$. $\\arctan$ passes through the origin and levels off towards $y=\\pm\\tfrac\\pi2$.",
     "parts": [
      {"l": "", "q": "Sketch $y=\\arccos x$", "t": "graph", "g": "q3a", "show": "\\text{from }(-1,\\ \\pi)\\text{ through }\\left(0,\\ \\tfrac\\pi2\\right)\\text{ to }(1,\\ 0)"},
      {"l": "", "q": "State the domain and range of $y=\\arccos x$.", "t": "self", "show": "Domain $[-1,\\ 1]$; range $[0,\\ \\pi]$."},
      {"l": "", "q": "Sketch $y=\\arctan x$", "t": "graph", "g": "q3b", "show": "\\text{through }(0,\\ 0),\\ \\text{asymptotes }y=\\pm\\tfrac\\pi2"},
      {"l": "", "q": "State the domain, range and asymptotes of $y=\\arctan x$.", "t": "self", "show": "Domain $\\mathbb{R}$; range $\\left]-\\tfrac\\pi2,\\ \\tfrac\\pi2\\right[$; asymptotes $y=\\pm\\tfrac\\pi2$."}]},
    {"stem": None, "calc": True,
     "hint": "Use $\\sec^2x=1+\\tan^2x$ to get $\\tan^2x-3\\tan x+2=0$, so $\\tan x=1$ or $\\tan x=2$. Each gives two angles in $[0,\\ 2\\pi]$: add $\\pi$. "
             "On the TI-Nspire CX, in radian mode, enter tan⁻¹(2).",
     "web": LIST + " Give exact values where you can, and the others to 3 s.f.",
     "parts": [{"l": "", "q": "Solve $\\sec^2x-3\\tan x+1=0$ for $0\\leqslant x\\leqslant2\\pi$.", "t": "list", "a": ["pi/4", "5pi/4", repr(atan(2)), repr(atan(2) + pi)],
                "show": "x=\\tfrac\\pi4,\\ 1.11,\\ \\tfrac{5\\pi}{4},\\ 4.25"}]}]},
  {"id": "compound", "tab": "Compound angles", "title": "Compound angle identities",
   "note": {"text": "From the formula booklet:",
            "laws": ["\\sin(A\\pm B)=\\sin A\\cos B\\pm\\cos A\\sin B\\qquad\\cos(A\\pm B)=\\cos A\\cos B\\mp\\sin A\\sin B",
                     "\\tan(A\\pm B)=\\dfrac{\\tan A\\pm\\tan B}{1\\mp\\tan A\\tan B}\\qquad\\tan2\\theta=\\dfrac{2\\tan\\theta}{1-\\tan^2\\theta}"]},
   "examples": [{"q": "Find the exact value of $\\cos75^\\circ$.",
     "rows": [["\\cos(45^\\circ+30^\\circ)", "write 75° using angles you know"], ["=\\cos45^\\circ\\cos30^\\circ-\\sin45^\\circ\\sin30^\\circ", "the compound angle identity"],
              ["=\\tfrac{\\sqrt2}{2}\\cdot\\tfrac{\\sqrt3}{2}-\\tfrac{\\sqrt2}{2}\\cdot\\tfrac12=\\dfrac{\\sqrt6-\\sqrt2}{4}", ""]]}],
   "qs": [
    {"stem": "Find the exact value of", "calc": False, "hint": "$75^\\circ=45^\\circ+30^\\circ$, $\\tfrac{\\pi}{12}=\\tfrac\\pi3-\\tfrac\\pi4$ and $15^\\circ=45^\\circ-30^\\circ$.",
     "parts": [
      {"l": "a", "q": "$\\sin75^\\circ$", "t": "num", "a": "(sqrt(6)+sqrt(2))/4", "exact": True, "show": "\\dfrac{\\sqrt6+\\sqrt2}{4}", "chk": sin(75 * pi / 180)},
      {"l": "b", "q": "$\\cos\\tfrac{\\pi}{12}$", "t": "num", "a": "(sqrt(6)+sqrt(2))/4", "exact": True, "show": "\\dfrac{\\sqrt6+\\sqrt2}{4}", "chk": cos(pi / 12)},
      {"l": "c", "q": "$\\tan15^\\circ$", "t": "num", "a": "2-sqrt(3)", "exact": True, "show": "2-\\sqrt3", "chk": tan(15 * pi / 180)}]},
    {"stem": "Prove that", "calc": False, "hint": "Use $\\cos2\\theta=1-2\\sin^2\\theta$ or $2\\cos^2\\theta-1$, and $\\sin2\\theta=2\\sin\\theta\\cos\\theta$. For (c), $\\sin\\pi=0$ and $\\cos\\pi=-1$.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{1-\\cos2\\theta}{\\sin2\\theta}\\equiv\\tan\\theta$", "t": "self", "show": "LHS $=\\dfrac{2\\sin^2\\theta}{2\\sin\\theta\\cos\\theta}=\\dfrac{\\sin\\theta}{\\cos\\theta}=\\tan\\theta$."},
      {"l": "b", "q": "$\\operatorname{cosec}2x+\\cot2x\\equiv\\cot x$", "t": "self", "show": "LHS $=\\dfrac{1+\\cos2x}{\\sin2x}=\\dfrac{2\\cos^2x}{2\\sin x\\cos x}=\\dfrac{\\cos x}{\\sin x}=\\cot x$."},
      {"l": "c", "q": "$\\sin(\\pi-\\theta)\\equiv\\sin\\theta$, using a compound angle identity", "t": "self", "show": "$\\sin\\pi\\cos\\theta-\\cos\\pi\\sin\\theta=0-(-1)\\sin\\theta=\\sin\\theta$."}]},
    {"stem": None, "calc": False,
     "hint": "Expand: $\\tfrac{\\sqrt3}{2}\\sin x+\\tfrac12\\cos x=2\\cos x$, so $\\tfrac{\\sqrt3}{2}\\sin x=\\tfrac32\\cos x$ and $\\tan x=\\sqrt3$.", "web": LIST,
     "parts": [{"l": "", "q": "Solve $\\sin\\left(x+\\tfrac\\pi6\\right)=2\\cos x$ for $0\\leqslant x\\leqslant2\\pi$.", "t": "list", "a": ["pi/3", "4pi/3"], "exact": True, "show": "x=\\tfrac\\pi3,\\ \\tfrac{4\\pi}{3}"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "$A$ and $B$ are acute angles with $\\sin A=\\tfrac35$ and $\\cos B=\\tfrac{5}{13}$. Find the exact value of", "calc": False,
     "hint": "$\\cos A=\\tfrac45$ and $\\sin B=\\tfrac{12}{13}$, so $\\tan A=\\tfrac34$ and $\\tan B=\\tfrac{12}{5}$.",
     "parts": [
      {"l": "a", "q": "$\\sin(A+B)$", "t": "num", "a": "63/65", "show": "\\tfrac{63}{65}", "marks": 3, "chk": sin(asin(0.6) + acos(5 / 13))},
      {"l": "b", "q": "$\\tan(A-B)$", "t": "num", "a": "-33/56", "show": "-\\tfrac{33}{56}", "marks": 3, "chk": tan(asin(0.6) - acos(5 / 13))}]},
    {"stem": None, "calc": False,
     "hint": "Use $\\cot^2x=\\operatorname{cosec}^2x-1$: $2\\operatorname{cosec}^2x+3\\operatorname{cosec}x-2=0$. Only $\\operatorname{cosec}x=-2$ is possible, so $\\sin x=-\\tfrac12$.", "web": LIST,
     "parts": [{"l": "", "q": "Solve $2\\cot^2x+3\\operatorname{cosec}x=0$ for $0\\leqslant x\\leqslant2\\pi$.", "t": "list", "a": ["7pi/6", "11pi/6"], "exact": True, "show": "\\operatorname{cosec}x=-2;\\ x=\\tfrac{7\\pi}{6},\\ \\tfrac{11\\pi}{6}", "marks": 5}]},
    {"stem": None, "calc": False,
     "hint": "(a) Write $\\cos3x=\\cos(2x+x)$. (b) The equation is $\\cos3x=\\tfrac12$ with $0\\leqslant3x\\leqslant3\\pi$. (c) The three answers to (b) give the three roots $c=\\cos x$ of $4c^3-3c-\\tfrac12=0$: use the product of the roots.",
     "parts": [
      {"l": "a", "q": "Use compound and double angle identities to show that $\\cos3x\\equiv4\\cos^3x-3\\cos x$.", "t": "self", "marks": 4,
       "show": "$\\cos(2x+x)=\\cos2x\\cos x-\\sin2x\\sin x=\\left(2\\cos^2x-1\\right)\\cos x-2\\sin^2x\\cos x=2\\cos^3x-\\cos x-2\\left(1-\\cos^2x\\right)\\cos x=4\\cos^3x-3\\cos x$."},
      {"l": "b", "q": "Hence solve $4\\cos^3x-3\\cos x=\\tfrac12$ for $0\\leqslant x\\leqslant\\pi$.", "t": "list", "a": ["pi/9", "5pi/9", "7pi/9"], "exact": True, "show": "\\cos3x=\\tfrac12;\\ x=\\tfrac\\pi9,\\ \\tfrac{5\\pi}{9},\\ \\tfrac{7\\pi}{9}", "marks": 3, "web": LIST},
      {"l": "c", "q": "Hence show that $\\cos\\tfrac\\pi9\\cos\\tfrac{5\\pi}{9}\\cos\\tfrac{7\\pi}{9}=\\tfrac18$.", "t": "self", "marks": 3,
       "show": "$\\cos\\tfrac\\pi9$, $\\cos\\tfrac{5\\pi}{9}$ and $\\cos\\tfrac{7\\pi}{9}$ are the three roots of $4c^3-3c-\\tfrac12=0$, so their product is $\\dfrac{(-1)^3\\left(-\\frac12\\right)}{4}=\\tfrac18$."}]}]}
 ]},
]
