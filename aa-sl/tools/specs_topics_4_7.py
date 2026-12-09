r"""AA SL topic booklets 4, 4B, 5, 6 and 7 (Functions), from the department's revision booklets
(same questions and numbering). Same format as specs_topics.py.

Sketch questions use 'graph' parts: students tap the grid to place the key points, and the
correct graph appears once they are right. GRAPHS entries ('graphs' in each booklet) give each
curve as a JavaScript expression in x; 'pts' are the key points to plot, 'keys' says what they are.
Coordinates found with a GDC are to 3 s.f., as in the PDF answers.
Calculator instructions are for the TI-Nspire CX (non-CAS): write "enter", never "type".
"""
from math import e, exp, log, sqrt, pi

LIST = "Type all the answers, separated by commas."
PTS = "Type each point like (3, 4), separated by commas."
EXP = r"^(?:[^(]|\^\()*$"                                                   # fully expanded
ONEFRAC = r"^[^/]*/[^/]*$"                                                  # a single fraction
MXC = {"re": r"^y=[^()]*$", "msg": "Right line. Now write it in the form y = mx + c."}
GEN = {"re": r"^-?[0-9]*x[+-][0-9]*y([+-][0-9]+)?=0$", "msg": "Right line. Now write it in the form ax + by + d = 0, with integers."}
VERTEX = {"re": r"^-?[0-9./]*\*?\(x[+-][0-9./]+\)\^\(?2\)?([+-][0-9./]+)?$", "msg": "Right expression. Now write it in the form a(x − h)² + k."}
FACTOR = {"re": r"^-?[0-9]*\*?\(x[+-][0-9./]+\)\*?\(x[+-][0-9./]+\)$", "msg": "Right expression. Now write it in the form a(x − p)(x − q)."}
EXPAND = {"re": EXP, "msg": "Right expression. Now expand it fully."}

GRAPH = ("On the TI-Nspire CX: in a Graphs page enter the function, then use <b>menu → Window/Zoom</b> so that every key feature shows. "
         "<b>menu → Analyze Graph</b> has Zero, Minimum, Maximum and Intersection.")
INTERSECT = "On the TI-Nspire CX: graph both sides in a Graphs page and use <b>menu → Analyze Graph → Intersection</b>."
TRANS = ["Translation", "Reflection", "Stretch"]


def asym(xv, yv, xs=None, ys=None):
    """Fill-in boxes x = □, y = □ for a pair of asymptotes."""
    return {"t": "fill", "pieces": [{"tex": "x="}, {"s": 0}, {"tex": ",\\quad y="}, {"s": 1}],
            "slots": [{"a": xv}, {"a": yv}], "show": f"x={xs or xv},\\ y={ys or yv}"}


def hermite_js(pts, slopes):
    """A smooth curve through pts (piecewise cubic, with the given gradients), as a JavaScript expression in x."""
    segs = []
    for (x0, y0), (x1, y1), m0, m1 in zip(pts, pts[1:], slopes, slopes[1:]):
        h = x1 - x0
        c = (3 * (y1 - y0) / h - 2 * m0 - m1) / h
        d = (m0 + m1 - 2 * (y1 - y0) / h) / h ** 2
        t = f'(x-({x0}))'
        segs.append((x1, f'{y0}+({m0})*{t}+({c:.6g})*{t}*{t}+({d:.6g})*{t}*{t}*{t}'))
    expr = segs[-1][1]
    for x1, ex in reversed(segs[:-1]):
        expr = f'x<={x1}?{ex}:{expr}'
    return expr


def zigzag(v='x', k=1):
    """The graph in Topic 5 Q8, through (-3, 0), (-1, 2), (2, -2), (4, 0), as JavaScript in v, times k."""
    return f'{k}*(({v})<=-1?({v})+3:({v})<=2?2-4/3*(({v})+1):({v})-4)'


FINV_15 = "Math.cbrt(5*x-5+Math.sqrt(25*(1-x)*(1-x)+1000/27))+Math.cbrt(5*x-5-Math.sqrt(25*(1-x)*(1-x)+1000/27))"   # inverse of 0.1x^3+x+1

BOOKLETS = [
# ================================================================ Topic 4
{
 "id": "4", "file": "booklets/04-straight-lines-functions.js", "pdf": "pdfs/AA-SL-04-straight-lines-and-functions.pdf",
 "name": "Straight lines and functions",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ge", "ne", "pm"],
 "sections": [
  {"id": "lines", "tab": "Straight lines", "title": "Straight lines",
   "note": {"text": "These forms are in the formula booklet:", "laws": ["y=mx+c\\qquad ax+by+d=0\\qquad y-y_1=m(x-x_1)"],
            "after": "Parallel lines have equal gradients, $m_1=m_2$. Perpendicular lines have $m_1\\times m_2=-1$."},
   "examples": [{"q": "Find the equation of the line through $(-2,\\ 5)$ that is perpendicular to $y=\\tfrac23x-1$. Give it in the form $ax+by+d=0$.",
     "rows": [["m=-\\tfrac32", "the negative reciprocal of $\\tfrac23$"],
              ["y-5=-\\tfrac32(x+2)", "use $y-y_1=m(x-x_1)$"],
              ["2y-10=-3x-6\\;\\Rightarrow\\;3x+2y-4=0", "multiply by 2 to clear the fraction"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Rearrange to $y=mx+c$ to read off the gradient. Put $x=0$ for the $y$-intercept and $y=0$ for the $x$-intercept.",
     "parts": [{"l": "", "q": "Find the gradient and both intercepts of the line $3x-4y+12=0$.", "t": "fill",
                "pieces": [{"tex": "\\text{gradient}="}, {"s": 0}, {"tex": ",\\quad y\\text{-intercept}="}, {"s": 1}, {"tex": ",\\quad x\\text{-intercept}="}, {"s": 2}],
                "slots": [{"a": "3/4"}, {"a": "3"}, {"a": "-4"}], "show": "\\tfrac34;\\ 3;\\ -4", "chk": [0.75, 3, -4],
                "web": "Give each intercept as a number."}]},
    {"stem": "Find the equation of the line", "calc": False,
     "hint": "Find the gradient first, then use $y-y_1=m(x-x_1)$. Perpendicular to a gradient of $m$ means a gradient of $-\\tfrac1m$.",
     "web": "Type equations like y = 2x + 3.",
     "parts": [
      {"l": "a", "q": "through $(2,\\ -1)$ and $(6,\\ 7)$, in the form $y=mx+c$", "t": "eqn", "a": "y=2x-5", "show": "y=2x-5", "form": MXC, "through": ["2", "-1"]},
      {"l": "b", "q": "parallel to $y=-3x+1$ through $(1,\\ 4)$", "t": "eqn", "a": "y=-3x+7", "show": "y=-3x+7", "through": ["1", "4"]},
      {"l": "c", "q": "perpendicular to $2x+5y=10$ through $(4,\\ 0)$, in the form $ax+by+d=0$", "t": "eqn", "a": "5x-2y-20=0", "show": "5x-2y-20=0", "form": GEN, "through": ["4", "0"],
       "hint": "$2x+5y=10$ has gradient $-\\tfrac25$, so the perpendicular gradient is $\\tfrac52$."}]},
    {"stem": None, "calc": False, "hint": "Substitute $y=2x-1$ into $3x+y=9$.",
     "parts": [{"l": "", "q": "Find the point of intersection of $y=2x-1$ and $3x+y=9$.", "t": "point", "a": "(2, 3)", "show": "(2,\\ 3)"}]}]},
  {"id": "functions", "tab": "Domain and range", "title": "Functions, domain and range",
   "note": {"text": "The domain is the set of allowed inputs; the range is the set of outputs. Look out for square roots of negative numbers and division by zero. Sketch the graph to find the range."},
   "examples": [{"q": "State the largest possible domain and the range of $f(x)=\\sqrt{x+1}-2$.",
     "rows": [["x+1\\geqslant0\\;\\Rightarrow\\;x\\geqslant-1", "you can't take the square root of a negative number"],
              ["\\sqrt{x+1}\\geqslant0\\;\\Rightarrow\\;f(x)\\geqslant-2", "the smallest output is when $x=-1$"]]}],
   "qs": [
    {"stem": None, "calc": False,
     "hint": "Square roots need what is inside to be $\\geqslant0$; fractions need the bottom $\\neq0$. For (d), complete the square: $x^2+4x=(x+2)^2-4$.",
     "web": "Type domains and ranges like x >= 2, f(x) >= 0 or x != −3.",
     "parts": [
      {"l": "a", "q": "$f(x)=2x^2-3$. Find $f(-2)$.", "t": "num", "a": "5", "show": "5"},
      {"l": "a", "q": "Solve $f(x)=15$.", "t": "list", "a": ["3", "-3"], "show": "x=\\pm3", "web": LIST},
      {"l": "b", "q": "State the largest possible domain of $f(x)=\\sqrt{x-2}$.", "t": "ineq", "a": "x>=2", "show": "x\\geqslant2"},
      {"l": "b", "q": "State its range.", "t": "ineq", "a": "y>=0", "show": "f(x)\\geqslant0"},
      {"l": "c", "q": "State the largest possible domain of $g(x)=\\dfrac{1}{x+3}$.", "t": "ineq", "a": "x!=-3", "show": "x\\neq-3"},
      {"l": "c", "q": "State its range.", "t": "ineq", "a": "y!=0", "show": "g(x)\\neq0", "hint": "A fraction with 1 on top can never equal 0."},
      {"l": "d", "q": "Find the range of $h(x)=x^2+4x$ for $x\\in\\mathbb{R}$.", "t": "ineq", "a": "y>=-4", "show": "h(x)\\geqslant-4"}]}]},
  {"id": "inverse", "tab": "Inverse", "title": "Inverse functions",
   "note": {"text": "$f^{-1}$ undoes $f$. Write $y=f(x)$, make $x$ the subject, then swap $x$ and $y$. The graph of $f^{-1}$ is the reflection of the graph of $f$ in $y=x$, and the domain of $f^{-1}$ is the range of $f$. "
                    "$f^{-1}(x)$ is not $\\dfrac{1}{f(x)}$."},
   "examples": [{"q": "Find $f^{-1}(x)$ for $f(x)=\\dfrac{x}{x+2}$, $x\\neq-2$.",
     "rows": [["y(x+2)=x\\;\\Rightarrow\\;xy+2y=x", "clear the fraction"],
              ["xy-x=-2y\\;\\Rightarrow\\;x(y-1)=-2y", "collect the $x$ terms and factorise"],
              ["x=\\dfrac{2y}{1-y}\\;\\Rightarrow\\;f^{-1}(x)=\\dfrac{2x}{1-x},\\ x\\neq1", "swap $x$ and $y$"]]}],
   "qs": [
    {"stem": "Find $f^{-1}(x)$.", "calc": False,
     "hint": "Write $y=f(x)$, make $x$ the subject, then swap $x$ and $y$. In (c), get $x-1$ on its own first.",
     "web": "Type a cube root as cbrt(…), and a fraction like 2/(x−3) + 1.",
     "parts": [
      {"l": "a", "q": "$f(x)=\\dfrac{3x-1}{2}$", "t": "expr", "a": "(2x+1)/3", "show": "\\dfrac{2x+1}{3}",
       "hints": [{"e": "2/(3x-1)", "msg": "That is $\\dfrac{1}{f(x)}$. The inverse undoes $f$: make $x$ the subject of $y=\\dfrac{3x-1}{2}$."}]},
      {"l": "b", "q": "$f(x)=4-x^3$", "t": "expr", "a": "cbrt(4-x)", "show": "\\sqrt[3]{4-x}", "dom": [-3, 3.5]},
      {"l": "c", "q": "$f(x)=\\dfrac{2}{x-1}+3$, $x\\neq1$", "t": "expr", "a": "2/(x-3)+1", "show": "\\dfrac{2}{x-3}+1,\\ x\\neq3", "dom": [-3, 2.5]}]},
    {"stem": "$f(x)=5x-2$.", "calc": False, "hint": "$f^{-1}(8)=b$ means $f(b)=8$. For (b), $f^{-1}(x)=\\dfrac{x+2}{5}$; or, since $f$ is increasing, solve $f(x)=x$.",
     "parts": [
      {"l": "a", "q": "Find $f^{-1}(8)$ without finding $f^{-1}(x)$.", "t": "num", "a": "2", "show": "5x-2=8\\;\\Rightarrow\\;2"},
      {"l": "b", "q": "Solve $f(x)=f^{-1}(x)$.", "t": "num", "a": "1/2", "show": "x=\\tfrac12", "chk": 0.5}]}]},
  {"id": "composite", "tab": "Composite", "title": "Composite functions",
   "note": {"text": "$(f\\circ g)(x)=f\\bigl(g(x)\\bigr)$: apply $g$ first. $(f\\circ f^{-1})(x)=x$."},
   "examples": [{"q": "$f(x)=x+3$ and $g(x)=2x^2$. Find $(f\\circ g)(x)$ and $(g\\circ f)(x)$.",
     "rows": [["(f\\circ g)(x)=f(2x^2)=2x^2+3", "apply $g$ first, then add 3"],
              ["(g\\circ f)(x)=g(x+3)=2(x+3)^2", "apply $f$ first, then square and double"]]}],
   "qs": [
    {"stem": "$f(x)=3x-1$ and $g(x)=x^2+2$.", "calc": False, "hint": "Work from the inside out. $(f\\circ g)(x)=3(x^2+2)-1=3x^2+5$.",
     "parts": [
      {"l": "a", "q": "Find $(f\\circ g)(1)$.", "t": "num", "a": "8", "show": "f(3)=8"},
      {"l": "b", "q": "Find $(g\\circ f)(x)$.", "t": "expr", "a": "9x^2-6x+3", "show": "9x^2-6x+3", "form": EXPAND,
       "hints": [{"e": "3x^2+5", "msg": "That is $(f\\circ g)(x)$. $(g\\circ f)(x)$ means apply $f$ first: $g(3x-1)$."}]},
      {"l": "c", "q": "Solve $(f\\circ g)(x)=26$.", "t": "list", "a": ["sqrt(7)", "-sqrt(7)"], "exact": True, "show": "3x^2+5=26;\\ x=\\pm\\sqrt7", "web": LIST}]},
    {"stem": None, "calc": False, "hint": "For (a), ask: what is done to $x$ first, and what is done last? For (b), $(f\\circ f)(x)=\\dfrac{1}{\\frac{1}{x-2}-2}$: multiply the top and bottom by $x-2$.",
     "parts": [
      {"l": "a", "q": "Write $h(x)=\\sqrt{2x+1}$ as $(f\\circ g)(x)$, stating $f$ and $g$.", "t": "self",
       "show": "$f(x)=\\sqrt x$ and $g(x)=2x+1$: double and add 1 first, then square root. (Other answers work too, e.g. $f(x)=\\sqrt{x+1}$, $g(x)=2x$.)"},
      {"l": "b", "q": "$f(x)=\\dfrac{1}{x-2}$, $x\\neq2$. Find $(f\\circ f)(x)$ in its simplest form.", "t": "expr", "a": "(x-2)/(5-2x)", "show": "\\dfrac{x-2}{5-2x}", "dom": [-3, 1.5],
       "form": {"re": ONEFRAC, "msg": "Right value. Now simplify it to a single fraction."}}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 9–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": "The line $L_1$ passes through $A(-1,\\ 3)$ and $B(3,\\ 11)$.", "calc": False,
     "hint": "The gradient of $L_2$ is $-\\tfrac12$. For (c), put $y=0$ in the equation of $L_2$.",
     "parts": [
      {"l": "a", "q": "Find the gradient of $L_1$.", "t": "num", "a": "2", "show": "2", "marks": 1},
      {"l": "b", "q": "The line $L_2$ is perpendicular to $L_1$ and passes through $B$. Find the equation of $L_2$.", "t": "eqn", "a": "y=-x/2+25/2",
       "show": "y=-\\tfrac12x+\\tfrac{25}{2}", "marks": 3, "through": ["3", "11"], "web": "Type it like y = −x/2 + 4."},
      {"l": "c", "q": "$L_2$ meets the $x$-axis at $C$. Find the coordinates of $C$.", "t": "point", "a": "(25, 0)", "show": "(25,\\ 0)", "marks": 2}]},
    {"stem": "$f(x)=2x+3$ and $g(x)=\\dfrac{x-1}{2}$.", "calc": False,
     "hint": "For (c), $(f^{-1}\\circ g)(x)=0$ means $g(x)=f(0)=3$.",
     "parts": [
      {"l": "a", "q": "Find $(g\\circ f)(x)$.", "t": "expr", "a": "x+1", "show": "x+1", "marks": 2},
      {"l": "b", "q": "Find $f^{-1}(x)$.", "t": "expr", "a": "(x-3)/2", "show": "\\dfrac{x-3}{2}", "marks": 2,
       "hints": [{"e": "1/(2x+3)", "msg": "That is $\\dfrac{1}{f(x)}$. The inverse undoes $f$: subtract 3, then halve."}]},
      {"l": "c", "q": "Solve $(f^{-1}\\circ g)(x)=0$.", "t": "num", "a": "7", "show": "g(x)=3,\\ x=7", "marks": 2}]},
    {"stem": "$f(x)=x^2-6x+10$ for $x\\geqslant3$.", "calc": False,
     "hint": "Complete the square: $f(x)=(x-3)^2+1$. The domain of $f^{-1}$ is the range of $f$. For (d), $(f\\circ g)(x)$ is defined when $g(x)$ is in the domain of $f$, so $2x-4\\geqslant3$.",
     "parts": [
      {"l": "a", "q": "Find the range of $f$.", "t": "ineq", "a": "y>=1", "show": "f(x)\\geqslant1", "marks": 2},
      {"l": "b", "q": "Find $f^{-1}(x)$.", "t": "expr", "a": "3+sqrt(x-1)", "show": "3+\\sqrt{x-1}", "dom": [1.5, 6], "marks": 3,
       "hints": [{"e": "3-sqrt(x-1)", "msg": "Take the positive square root: the range of $f^{-1}$ is the domain of $f$, $x\\geqslant3$."}]},
      {"l": "b", "q": "State its domain.", "t": "ineq", "a": "x>=1", "show": "x\\geqslant1", "marks": 1},
      {"l": "c", "q": "Solve $f(x)=f^{-1}(x)$.", "t": "list", "a": ["5"], "show": "x^2-7x+10=0;\\ x=5\\ (x=2\\text{ rejected})", "marks": 3,
       "reject": {"2": "$x=2$ is not in the domain of $f$ ($x\\geqslant3$). Reject it."}, "hint": "The graphs meet on $y=x$, so solve $f(x)=x$: $x^2-7x+10=0$."},
      {"l": "d", "q": "$g(x)=2x-4$. Find $(f\\circ g)(x)$.", "t": "expr", "a": "4x^2-28x+50", "show": "4x^2-28x+50", "form": EXPAND, "marks": 2},
      {"l": "d", "q": "State the values of $x$ for which it is defined.", "t": "ineq", "a": "x>=3.5", "show": "x\\geqslant3.5", "marks": 1}]}]}
 ]},
# ================================================================ Topic 4B
{
 "id": "4B", "file": "booklets/04B-straight-lines-functions-further.js", "pdf": "pdfs/AA-SL-04B-straight-lines-and-functions-further-practice.pdf",
 "name": "Straight lines and functions: further practice",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ge", "ne", "pm"],
 "graphs": {
  "ex2": {"x": [-4, 6], "y": [-3, 6], "step": 1, "fns": [{"f": "(x+2)*(x+2)-1", "dom": [-2, 0.6], "label": "y = f(x)"}, {"f": "-2+Math.sqrt(x+1)", "dom": [-1, 6], "label": "y = f⁻¹(x)", "c": 2},
          {"f": "x", "dash": True, "label": "y = x"}], "pts": [[-2, -1, "(−2, −1)"], [-1, -2, "(−1, −2)"]]},
  "q5c": {"x": [-1, 9], "y": [-1, 9], "step": 1, "fns": [{"f": "x*x-4*x+7", "dom": [2, 4.6], "label": "y = f(x)"}, {"f": "2+Math.sqrt(x-3)", "dom": [3, 9], "label": "y = f⁻¹(x)", "c": 2},
          {"f": "x", "dash": True, "label": "y = x"}], "pts": [[2, 3, "(2, 3)"], [3, 2, "(3, 2)"]], "keys": "the end point of each graph"},
  "q6a": {"x": [-3, 7], "y": [-3, 9], "step": 1, "fns": [{"f": hermite_js([(-2, 8), (0, 4), (1, 0), (3, -2), (5, 0), (6, 3)], [-1.5, -3.5, -2.5, 0, 2, 4]), "dom": [-2, 6], "label": "y = f(x)"}],
          "pts": [[-2, 8, "(−2, 8)"], [0, 4, "(0, 4)"], [1, 0, "(1, 0)"], [3, -2, "(3, −2)"], [5, 0, "(5, 0)"], [6, 3, "(6, 3)"]], "keys": "the points you are given"},
  "q7a": {"x": [0, 40], "y": [0, 60], "step": 5, "ystep": 10, "snap": [1, 5], "fns": [{"f": "x<=8?5*x:x<=10?40:x<=30?50:40-40/6*(x-30)", "dom": [0, 36], "label": "text:depth (cm) against time (minutes)"}],
          "pts": [[0, 0, "(0, 0)"], [8, 40, "(8, 40)"], [36, 0, "(36, 0)"]], "keys": "where the bath starts, where the taps are turned off, and where it is empty"},
  "q8a": {"x": [-2.5, 4.5], "y": [-12, 8], "step": 1, "ystep": 2, "snap": [0.5, 1], "fns": [{"f": "0.5*x*x*x-2*x*x+x+3", "dom": [-2, 4], "label": "y = f(x)"}],
          "pts": [[-0.920, 0, "(−0.920, 0)"], [0, 3, "(0, 3)"], [0.279, 3.13, "(0.279, 3.13)"], [2.39, 0.792, "(2.39, 0.792)"], [-2, -11, "(−2, −11)"], [4, 7, "(4, 7)"]],
          "keys": "the intercepts, the turning points and the end points"},
  "q9c": {"x": [-5, 6], "y": [-6, 8], "step": 1, "fns": [{"f": "2+3/(x-1)", "label": "y = g(x)"}], "lines": [{"x": 1}, {"y": 2}],
          "pts": [[0, -1, "(0, −1)"], [-0.5, 0, "(−0.5, 0)"]], "keys": "where the graph meets the axes"},
  "q10a": {"x": [-3.5, 3.5], "y": [-6, 7], "step": 1, "fns": [{"f": "4-x*x+Math.sqrt(x+3)", "dom": [-3, 3], "label": "y = f(x) + g(x)"}],
           "pts": [[0.141, 5.75, "(0.141, 5.75)"], [-2.21, 0, "(−2.21, 0)"], [2.52, 0, "(2.52, 0)"], [-3, -5, "(−3, −5)"], [3, -2.55, "(3, −2.55)"]],
           "keys": "the maximum point, the zeros and the end points"},
  "q15c": {"x": [-5, 7], "y": [-5, 7], "step": 1, "fns": [{"f": "0.1*x*x*x+x+1", "dom": [-3, 3], "label": "y = f(x)"}, {"f": FINV_15, "dom": [-4.7, 6.7], "label": "y = f⁻¹(x)", "c": 2},
           {"f": "x", "dash": True, "label": "y = x"}], "pts": [[-3, -4.7, "(−3, −4.7)"], [3, 6.7, "(3, 6.7)"], [-4.7, -3, "(−4.7, −3)"], [6.7, 3, "(6.7, 3)"]],
           "keys": "the end points of both graphs"}},
 "sections": [
  {"id": "lines", "tab": "Straight lines", "title": "Straight lines",
   "note": {"text": "The midpoint of $AB$ is $\\left(\\dfrac{x_1+x_2}{2},\\ \\dfrac{y_1+y_2}{2}\\right)$. The perpendicular bisector of $AB$ goes through the midpoint and is perpendicular to $AB$. "
                    "In a linear model $y=mx+c$, $m$ is the rate of change and $c$ is the starting value."},
   "examples": [{"q": "$A$ is $(1,\\ 2)$ and $B$ is $(5,\\ -4)$. Find the equation of the perpendicular bisector of $AB$ in the form $ax+by+d=0$.",
     "rows": [["M=(3,\\ -1),\\quad m_{AB}=\\dfrac{-6}{4}=-\\tfrac32", "midpoint and gradient of $AB$"],
              ["m=\\tfrac23:\\quad y+1=\\tfrac23(x-3)", "perpendicular gradient, through $M$"],
              ["3y+3=2x-6\\;\\Rightarrow\\;2x-3y-9=0", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "The midpoint is $(1,\\ 1)$ and the gradient of $AB$ is $-\\tfrac43$, so the perpendicular gradient is $\\tfrac34$.",
     "parts": [{"l": "", "q": "$A$ is $(-2,\\ 5)$ and $B$ is $(4,\\ -3)$. Find the equation of the perpendicular bisector of $AB$ in the form $ax+by+d=0$.", "t": "eqn",
                "a": "3x-4y+1=0", "show": "3x-4y+1=0", "form": GEN, "through": ["1", "1"]}]},
    {"stem": "The lines $L_1$ and $L_2$ have equations $2x+ky=6$ and $(k-1)x+3y=4$. Find the value(s) of $k$ for which", "calc": False,
     "hint": "The gradients are $-\\dfrac2k$ and $-\\dfrac{k-1}{3}$. Parallel: set them equal. Perpendicular: their product is $-1$.",
     "parts": [
      {"l": "a", "q": "$L_1$ and $L_2$ are parallel", "t": "list", "a": ["3", "-2"], "show": "k(k-1)=6;\\ k=3\\text{ or }k=-2", "web": LIST},
      {"l": "b", "q": "$L_1$ and $L_2$ are perpendicular.", "t": "num", "a": "2/5", "show": "\\dfrac{2(k-1)}{3k}=-1;\\ k=\\tfrac25", "chk": 0.4}]},
    {"stem": "A taxi company charges a fixed fee plus a cost per km. A 4 km journey costs 9 800 won and a 10 km journey costs 17 000 won.", "calc": False,
     "hint": "The cost per km is the gradient: $\\dfrac{17000-9800}{10-4}$. For (c), set the two formulas equal.",
     "parts": [
      {"l": "a", "q": "Find a formula for the cost $C$ won of a journey of $d$ km.", "t": "expr", "a": "1200d+5000", "vars": ["d"], "show": "C=1200d+5000", "web": "Type it like C = 500d + 100."},
      {"l": "b", "q": "Interpret the gradient and the $C$-intercept in this context.", "t": "self",
       "show": "The gradient is the cost per km (1 200 won). The $C$-intercept is the fixed fee (5 000 won)."},
      {"l": "c", "q": "A second company charges a fixed fee of 3 500 won plus 1 500 won per km. Find the length of journey for which both companies charge the same.", "t": "num", "a": "5",
       "show": "1200d+5000=1500d+3500;\\ d=5\\text{ km}", "web": "Give your answer in km."},
      {"l": "c", "q": "Which company is cheaper for longer journeys?", "t": "choice", "opts": ["The first company", "The second company"], "a": 0,
       "show": "\\text{the first company (it charges less per km)}"}]}]},
  {"id": "sketching", "tab": "Sketching", "title": "Functions and sketching",
   "note": {"text": "A function gives exactly one output for each input: any vertical line meets its graph at most once. $f^{-1}$ exists only if $f$ is one-to-one: any horizontal line meets its graph at most once. "
                    "On a sketch, label intercepts, turning points, end points and asymptotes."},
   "examples": [{"q": "$f(x)=(x+2)^2-1$ for $x\\geqslant k$. Find the smallest $k$ for which $f^{-1}$ exists, and find $f^{-1}(x)$.",
     "rows": [["k=-2", "the vertex is at $x=-2$; to the right of it $f$ is one-to-one"],
              ["y=(x+2)^2-1\\;\\Rightarrow\\;x=-2+\\sqrt{y+1}", "take the positive root, since $x\\geqslant-2$"],
              ["f^{-1}(x)=-2+\\sqrt{x+1},\\ x\\geqslant-1", "the domain of $f^{-1}$ is the range of $f$"]], "graph": "ex2"}],
   "qs": [
    {"stem": "For each relation, state whether $y$ is a function of $x$. If it is, state whether it has an inverse function.", "calc": False,
     "hint": "Sketch it. Vertical line test: is there one $y$ for each $x$? Horizontal line test: is there one $x$ for each $y$? $y^2=x+4$ gives $y=\\pm\\sqrt{x+4}$.",
     "parts": [
      {"l": "a", "q": "$y=x^3+1$", "t": "choice", "opts": ["Function, with an inverse", "Function, no inverse", "Not a function"], "a": 0, "show": "\\text{function; inverse exists}"},
      {"l": "b", "q": "$y^2=x+4$", "t": "choice", "opts": ["Function, with an inverse", "Function, no inverse", "Not a function"], "a": 2, "show": "\\text{not a function}"},
      {"l": "c", "q": "$y=x^2-4x$", "t": "choice", "opts": ["Function, with an inverse", "Function, no inverse", "Not a function"], "a": 1, "show": "\\text{function; no inverse}"},
      {"l": "d", "q": "$x^2+y^2=9,\\ y\\geqslant0$", "t": "choice", "opts": ["Function, with an inverse", "Function, no inverse", "Not a function"], "a": 1, "show": "\\text{function; no inverse}",
       "hint": "This is the top half of a circle. Is there one $x$ for each $y$?"}]},
    {"stem": "$f(x)=x^2-4x+7$, for $x\\geqslant k$.", "calc": False,
     "hint": "Complete the square: $f(x)=(x-2)^2+3$. For (d), solve $f(x)=x$ and look at the discriminant.",
     "parts": [
      {"l": "a", "q": "Find the smallest value of $k$ for which $f^{-1}$ exists.", "t": "num", "a": "2", "show": "k=2"},
      {"l": "b", "q": "For this value of $k$, find $f^{-1}(x)$.", "t": "expr", "a": "2+sqrt(x-3)", "show": "2+\\sqrt{x-3}", "dom": [3.5, 8]},
      {"l": "b", "q": "State its domain.", "t": "ineq", "a": "x>=3", "show": "x\\geqslant3"},
      {"l": "c", "q": "Sketch $y=f(x)$ and $y=f^{-1}(x)$ on the same axes", "t": "graph", "g": "q5c",
       "show": "f\\text{ starts at }(2,\\ 3)\\text{ and }f^{-1}\\text{ at }(3,\\ 2)\\text{: reflections in }y=x",
       "hint": "$f$ starts at its vertex $(2,\\ 3)$. Swap the coordinates to get points on $f^{-1}$, e.g. $(3,\\ 4)$ on $f$ gives $(4,\\ 3)$ on $f^{-1}$."},
      {"l": "d", "q": "Show that the graphs of $y=f(x)$ and $y=f^{-1}(x)$ do not meet.", "t": "self",
       "show": "The graphs could only meet on $y=x$. $f(x)=x$ gives $x^2-5x+7=0$, and the discriminant is $25-28=-3<0$, so there are no solutions."}]},
    {"stem": "The function $f$ has domain $-2\\leqslant x\\leqslant6$. Its graph passes through $(-2,\\ 8)$ and $(0,\\ 4)$, has zeros at $x=1$ and $x=5$, has a minimum point at $(3,\\ -2)$ and ends at $(6,\\ 3)$. $f$ is decreasing for $x<3$ and increasing for $x>3$.", "calc": False,
     "hint": "Plot every point you are given, then join them with a smooth curve. For (d), the domain of $f^{-1}$ is the range of $f$ on $3\\leqslant x\\leqslant6$, and $f^{-1}(0)$ is the $x$ where $f(x)=0$.",
     "parts": [
      {"l": "a", "q": "Sketch the graph of $y=f(x)$", "t": "graph", "g": "q6a", "show": "\\text{through }(-2,8),\\ (0,4),\\ (1,0),\\ \\min(3,-2),\\ (5,0),\\ \\text{end }(6,3)"},
      {"l": "b", "q": "State the range of $f$.", "t": "ineq", "a": "-2<=y<=8", "show": "-2\\leqslant f(x)\\leqslant8"},
      {"l": "c", "q": "Explain why $f^{-1}$ does not exist.", "t": "self", "show": "$f$ is not one-to-one: for example $f(1)=f(5)=0$."},
      {"l": "d", "q": "The domain of $f$ is now restricted to $3\\leqslant x\\leqslant6$. State the domain of $f^{-1}$.", "t": "ineq", "a": "-2<=x<=3", "show": "-2\\leqslant x\\leqslant3"},
      {"l": "d", "q": "State the range of $f^{-1}$.", "t": "ineq", "a": "3<=y<=6", "show": "3\\leqslant f^{-1}(x)\\leqslant6"},
      {"l": "d", "q": "Write down $f^{-1}(0)$.", "t": "num", "a": "5", "show": "5"}]},
    {"stem": "A bath is filled at a constant rate, reaching a depth of 40 cm after 8 minutes. The taps are turned off. At $t=10$ minutes someone gets in and the level quickly rises to 50 cm. They get out at $t=30$ minutes, the level drops back to 40 cm, and the plug is pulled. The bath empties at a constant rate in 6 minutes.", "calc": False,
     "hint": "Constant rates give straight lines. The graph is flat while nothing changes. The bath is empty at $t=30+6$.",
     "parts": [
      {"l": "a", "q": "Sketch a graph of the depth $d$ cm against time $t$ minutes (time across, depth up)", "t": "graph", "g": "q7a",
       "show": "(0,0)\\text{ to }(8,40);\\ \\text{flat to }t=10;\\ \\text{up to }50;\\ \\text{flat to }t=30;\\ \\text{down to }40;\\ \\text{straight to }(36,0)"},
      {"l": "b", "q": "State the domain of this function.", "t": "ineq", "a": "0<=t<=36", "show": "0\\leqslant t\\leqslant36"},
      {"l": "b", "q": "State its range.", "t": "ineq", "a": "0<=y<=50", "show": "0\\leqslant d\\leqslant50"},
      {"l": "c", "q": "Explain why $d$ is a function of $t$, but this function has no inverse.", "t": "self",
       "show": "There is exactly one depth at each time, so $d$ is a function of $t$. But some depths, such as 40 cm, happen at more than one time, so it is not one-to-one and has no inverse."}]}]},
  {"id": "technology", "tab": "Technology", "title": "Graphs with technology",
   "note": {"text": "Choose a window that shows every key feature. Copy the graph onto paper with labelled axes and give the coordinates of key points to 3 s.f. Use the zero, maximum/minimum and intersection tools. "
                    "To graph $f+g$, enter $y=f(x)+g(x)$.",
            "after": GRAPH},
   "examples": [{"q": "$f(x)=x^3-3x+1$ for $-2\\leqslant x\\leqslant2$. Find the turning points and the zeros of $f$.",
     "rows": [["\\text{max }(-1,\\ 3),\\quad\\text{min }(1,\\ -1)", "<b>menu → Analyze Graph → Maximum</b> (or Minimum), then move along the curve to either side of the turning point"],
              ["x=-1.88,\\ 0.347,\\ 1.53", "<b>menu → Analyze Graph → Zero</b>, once for each zero"],
              ["\\text{ends }(-2,\\ -1),\\ (2,\\ 3)", "put $x=-2$ and $x=2$ into $f$"]]}],
   "qs": [
    {"stem": "$f(x)=0.5x^3-2x^2+x+3$, for $-2\\leqslant x\\leqslant4$.", "calc": True,
     "hint": GRAPH + " For (d), $y=k$ is a horizontal line: it meets the graph three times when it is between the minimum and the maximum.",
     "parts": [
      {"l": "a", "q": "Sketch $y=f(x)$", "t": "graph", "g": "q8a",
       "show": "(0,3),\\ (-0.920,0);\\ \\max(0.279,3.13),\\ \\min(2.39,0.792);\\ \\text{ends }(-2,-11),\\ (4,7)"},
      {"l": "a", "q": "Write down the coordinates of the turning points.", "t": "points", "a": ["(0.279, 3.13)", "(2.39, 0.792)"], "show": "(0.279,\\ 3.13),\\ (2.39,\\ 0.792)", "web": PTS},
      {"l": "b", "q": "State the range of $f$.", "t": "ineq", "a": "-11<=y<=7", "show": "-11\\leqslant f(x)\\leqslant7"},
      {"l": "c", "q": "Solve $f(x)=2$.", "t": "list", "a": ["-0.481", "1.31", "3.17"], "show": "x=-0.481,\\ 1.31,\\ 3.17", "web": LIST,
       "chk": [-0.48119, 1.31111, 3.17009], "tol": 0.006},
      {"l": "d", "q": "Find the values of $k$ for which $f(x)=k$ has three solutions.", "t": "ineq", "a": "0.792<k<3.13", "show": "0.792<k<3.13", "web": "Use the 3 s.f. values, e.g. 1.23 < k < 4.56."}]},
    {"stem": "$g(x)=2+\\dfrac{3}{x-1}$, for $x\\neq1$.", "calc": True,
     "hint": "The vertical asymptote is where the denominator is 0; the horizontal one is the value $g(x)$ approaches as $x$ gets large. For (d), " + INTERSECT[0].lower() + INTERSECT[1:],
     "parts": [
      {"l": "a", "q": "Write down the equations of the asymptotes of the graph of $g$.", **asym("1", "2")},
      {"l": "b", "q": "Find the coordinates of the points where the graph of $g$ meets the axes.", "t": "points", "a": ["(0, -1)", "(-0.5, 0)"], "show": "(0,\\ -1),\\ (-0.5,\\ 0)", "web": PTS},
      {"l": "c", "q": "Sketch $y=g(x)$", "t": "graph", "g": "q9c", "show": "\\text{asymptotes }x=1,\\ y=2;\\ \\text{through }(0,-1),\\ (-0.5,0)"},
      {"l": "c", "q": "State the range of $g$.", "t": "ineq", "a": "y!=2", "show": "g(x)\\neq2"},
      {"l": "d", "q": "On the same axes, sketch $y=x^2-4$. Find the coordinates of all the points of intersection.", "t": "points",
       "a": ["(-2.25, 1.08)", "(0.480, -3.77)", "(2.77, 3.69)"], "show": "(-2.25,\\ 1.08),\\ (0.480,\\ -3.77),\\ (2.77,\\ 3.69)", "web": PTS}]},
    {"stem": "$f(x)=4-x^2$ and $g(x)=\\sqrt{x+3}$, for $-3\\leqslant x\\leqslant3$.", "calc": True,
     "hint": "Enter $y=4-x^2+\\sqrt{x+3}$ as one function. " + GRAPH,
     "parts": [
      {"l": "a", "q": "Sketch $y=f(x)+g(x)$", "t": "graph", "g": "q10a", "show": "\\max(0.141,\\ 5.75);\\ \\text{zeros }-2.21,\\ 2.52;\\ \\text{ends }(-3,-5),\\ (3,-2.55)"},
      {"l": "a", "q": "Write down the coordinates of the maximum point.", "t": "point", "a": "(0.141, 5.75)", "show": "(0.141,\\ 5.75)"},
      {"l": "a", "q": "Write down the zeros.", "t": "list", "a": ["-2.21", "2.52"], "show": "x=-2.21,\\ 2.52", "web": LIST, "chk": [-2.21095, 2.51981], "tol": 0.006},
      {"l": "b", "q": "Sketch $y=f(x)-g(x)$ and find its zeros.", "t": "list", "a": ["-1.69", "1.38"], "show": "x=-1.69,\\ 1.38", "web": LIST, "chk": [-1.68978, 1.38092], "tol": 0.006},
      {"l": "c", "q": "Explain what the zeros in (b) tell you about the graphs of $y=f(x)$ and $y=g(x)$.", "t": "self",
       "show": "They are the $x$-coordinates of the points where $y=f(x)$ and $y=g(x)$ meet, because $f(x)-g(x)=0$ means $f(x)=g(x)$."}]}]},
  {"id": "composite", "tab": "Composite", "title": "Composite and identity functions",
   "note": {"text": "The identity function is $I(x)=x$. $(f\\circ f^{-1})(x)=(f^{-1}\\circ f)(x)=x$. If $(f\\circ f)(x)=x$, then $f$ is self-inverse and its graph is symmetric in $y=x$. "
                    "$(f\\circ g)(x)$ is defined only when $g(x)$ is in the domain of $f$."},
   "examples": [{"q": "$f(x)=\\dfrac{2x+1}{x-2}$, $x\\neq2$. Show that $f$ is self-inverse.",
     "rows": [["(f\\circ f)(x)=\\dfrac{2\\cdot\\frac{2x+1}{x-2}+1}{\\frac{2x+1}{x-2}-2}", "put $f(x)$ into $f$"],
              ["=\\dfrac{2(2x+1)+(x-2)}{(2x+1)-2(x-2)}=\\dfrac{5x}{5}=x", "multiply the top and bottom by $x-2$"],
              ["\\text{so }f^{-1}(x)=f(x)=\\dfrac{2x+1}{x-2}", "$f\\circ f$ is the identity"]]}],
   "qs": [
    {"stem": "$f(x)=\\dfrac{x+4}{x-1}$, for $x\\neq1$.", "calc": False, "hint": "Put $f(x)$ into $f$, then multiply the top and bottom by $x-1$. If $f\\circ f$ is the identity, $f$ is its own inverse.",
     "parts": [
      {"l": "a", "q": "Show that $(f\\circ f)(x)$ is the identity function.", "t": "self",
       "show": "$(f\\circ f)(x)=\\dfrac{\\frac{x+4}{x-1}+4}{\\frac{x+4}{x-1}-1}=\\dfrac{(x+4)+4(x-1)}{(x+4)-(x-1)}=\\dfrac{5x}{5}=x$."},
      {"l": "b", "q": "Hence write down $f^{-1}(x)$.", "t": "expr", "a": "(x+4)/(x-1)", "show": "\\dfrac{x+4}{x-1},\\ x\\neq1", "dom": [-3, 0.8]},
      {"l": "c", "q": "Describe the symmetry of the graph of $y=f(x)$.", "t": "choice", "opts": ["Symmetric in the x-axis", "Symmetric in the y-axis", "Symmetric in the line y = x"], "a": 2,
       "show": "\\text{symmetric in the line }y=x"}]},
    {"stem": "$f(x)=ax+b$, and $(f\\circ f)(x)=9x-8$.", "calc": False, "hint": "$(f\\circ f)(x)=a(ax+b)+b=a^2x+ab+b$. Compare coefficients: $a^2=9$ and $ab+b=-8$.",
     "parts": [
      {"l": "a", "q": "Find the two possible pairs of values of $a$ and $b$.", "t": "points", "a": ["(3, -2)", "(-3, 4)"], "show": "a=3,\\ b=-2\\ \\text{ or }\\ a=-3,\\ b=4",
       "web": "Type each pair as (a, b), e.g. (5, −1), (−5, 2)."},
      {"l": "b", "q": "For the case $a>0$, find $f^{-1}(x)$.", "t": "expr", "a": "(x+2)/3", "show": "\\dfrac{x+2}{3}"},
      {"l": "b", "q": "Show that $(f^{-1}\\circ f)(x)=x$.", "t": "self", "show": "$(f^{-1}\\circ f)(x)=f^{-1}(3x-2)=\\dfrac{(3x-2)+2}{3}=x$."}]},
    {"stem": "$f(x)=\\sqrt{x-1}$, for $x\\geqslant1$, and $g(x)=x^2+2x$, for $x\\in\\mathbb{R}$.", "calc": False,
     "hint": "$f\\circ g$ needs $g(x)\\geqslant1$: solve $x^2+2x-1\\geqslant0$ with the quadratic formula and a sketch. $g\\circ f$ has the same domain as $f$.",
     "parts": [
      {"l": "a", "q": "Find $(f\\circ g)(x)$.", "t": "expr", "a": "sqrt(x^2+2x-1)", "show": "\\sqrt{x^2+2x-1}", "dom": [0.5, 3]},
      {"l": "b", "q": "Find the largest possible domain of $f\\circ g$. Give exact answers.", "t": "ineqs", "a": ["x<=-1-sqrt(2)", "x>=-1+sqrt(2)"],
       "show": "x\\leqslant-1-\\sqrt2\\ \\text{ or }\\ x\\geqslant-1+\\sqrt2", "web": "Type it like x <= −2 − √3 or x >= −2 + √3."},
      {"l": "c", "q": "Find $(g\\circ f)(x)$.", "t": "expr", "a": "x-1+2sqrt(x-1)", "show": "x-1+2\\sqrt{x-1}", "dom": [1.5, 5]},
      {"l": "c", "q": "State its domain.", "t": "ineq", "a": "x>=1", "show": "x\\geqslant1"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 14–15 are Section A (short) and question 16 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 14, "stem": "$f(x)=\\dfrac{ax+3}{x-2}$, for $x\\neq2$. The graph of $f$ passes through $(4,\\ 7.5)$.", "calc": False,
     "hint": "Put $x=4$, $f(x)=7.5$. For $y=\\dfrac{ax+b}{cx+d}$ the asymptotes are $x=-\\dfrac dc$ and $y=\\dfrac ac$. The range of $f$ is the domain of $f^{-1}$.",
     "parts": [
      {"l": "a", "q": "Show that $a=3$.", "t": "self", "marks": 2, "show": "$\\dfrac{4a+3}{2}=7.5$, so $4a+3=15$ and $a=3$."},
      {"l": "b", "q": "Write down the equations of the asymptotes of the graph of $f$.", **asym("2", "3"), "marks": 2},
      {"l": "c", "q": "Find $f^{-1}(x)$.", "t": "expr", "a": "(2x+3)/(x-3)", "show": "\\dfrac{2x+3}{x-3},\\ x\\neq3", "marks": 3, "dom": [-3, 2.5]},
      {"l": "d", "q": "Hence write down the range of $f$.", "t": "ineq", "a": "y!=3", "show": "f(x)\\neq3", "marks": 1}]},
    {"stem": "$f(x)=0.1x^3+x+1$, for $-3\\leqslant x\\leqslant3$.", "calc": True,
     "hint": "For (b), $f^{-1}(5)$ is the $x$ where $f(x)=5$: on the TI-Nspire CX use nSolve(0.1x^3+x+1=5,x) (<b>menu → Algebra → Numerical Solve</b>). The graph of $f^{-1}$ is the reflection of $f$ in $y=x$; swap the coordinates of the end points. For (d), solve $f(x)=x$.",
     "parts": [
      {"l": "a", "q": "Explain why $f^{-1}$ exists.", "t": "self", "marks": 1, "show": "$f$ is increasing for all $x$ (e.g. from its graph), so it is one-to-one."},
      {"l": "b", "q": "Find $f^{-1}(5)$.", "t": "num", "a": "2.48", "show": "2.48", "marks": 2, "chk": 2.478137, "tol": 0.003},
      {"l": "c", "q": "Sketch $y=f(x)$ and $y=f^{-1}(x)$ on the same axes", "t": "graph", "g": "q15c", "marks": 3,
       "show": "f:\\ (-3,-4.7)\\text{ to }(3,6.7);\\ f^{-1}:\\ (-4.7,-3)\\text{ to }(6.7,3)"},
      {"l": "d", "q": "Solve $f(x)=f^{-1}(x)$.", "t": "num", "a": "-10^(1/3)", "show": "0.1x^3+1=0;\\ x=-2.15", "marks": 2, "chk": -2.1544347, "tol": 1e-4}]},
    {"stem": "A ball is kicked from a point $O$ on level ground. Its height, in metres, is modelled by $h(x)=-0.05x^2+0.9x+0.5$, where $x$ is the horizontal distance in metres from $O$.", "calc": True,
     "hint": GRAPH + " For (e), solve $h(x)=4$ and find the distance between the two solutions. For (f), find where $y=h(x)$ meets $y=0.1x$.",
     "parts": [
      {"l": "a", "q": "Write down the height from which the ball is kicked.", "t": "num", "a": "0.5", "show": "0.5\\text{ m}", "marks": 1},
      {"l": "b", "q": "Find the maximum height of the ball and the horizontal distance at which it occurs.", "t": "fill", "marks": 2,
       "pieces": [{"tex": "\\text{height}="}, {"s": 0}, {"tex": "\\text{ m, at }x="}, {"s": 1}, {"tex": "\\text{ m}"}],
       "slots": [{"a": "4.55"}, {"a": "9"}], "show": "4.55\\text{ m at }x=9\\text{ m}", "chk": [-0.05 * 81 + 8.1 + 0.5, 9]},
      {"l": "c", "q": "Find the horizontal distance the ball travels before it hits the ground.", "t": "num", "a": "9+sqrt(91)", "show": "18.5\\text{ m}", "marks": 2, "chk": 18.5394, "tol": 1e-4},
      {"l": "d", "q": "State the domain of $h$ in this context.", "t": "ineq", "a": "0<=x<=18.5", "show": "0\\leqslant x\\leqslant18.5", "marks": 1, "web": "Use 3 s.f."},
      {"l": "d", "q": "State the range of $h$ in this context.", "t": "ineq", "a": "0<=y<=4.55", "show": "0\\leqslant h(x)\\leqslant4.55", "marks": 1},
      {"l": "e", "q": "Find the horizontal distance for which the ball is more than 4 m above the ground.", "t": "num", "a": "2*sqrt(11)", "show": "x=5.68\\text{ to }12.3;\\ 6.63\\text{ m}", "marks": 2, "chk": 6.63325, "tol": 1e-4},
      {"l": "f", "q": "The ball is kicked again in the same way, from $O$ towards a slope. The surface of the slope is modelled by $y=0.1x$ for $x\\geqslant0$. Find the coordinates of the point where the ball lands on the slope.",
       "t": "point", "a": "(8+sqrt(74), 0.8+0.1sqrt(74))", "show": "(16.6,\\ 1.66)", "marks": 3}]}]}
 ]},
# ================================================================ Topic 5
{
 "id": "5", "file": "booklets/05-graphs-transformations.js", "pdf": "pdfs/AA-SL-05-graphs-key-features-and-transformations.pdf",
 "name": "Graphs, key features and transformations",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "br", "ge", "ne", "pm"],
 "graphs": {
  "q1c": {"x": [-2.5, 4.5], "y": [-21, 11], "step": 1, "ystep": 5, "snap": [0.5, 1], "fns": [{"f": "x*x*x-4*x*x+x+6", "dom": [-2, 4], "label": "y = f(x)"}],
          "pts": [[-1, 0, "(−1, 0)"], [2, 0, "(2, 0)"], [3, 0, "(3, 0)"], [0, 6, "(0, 6)"], [0.131, 6.06, "(0.131, 6.06)"], [2.54, -0.879, "(2.54, −0.879)"]],
          "keys": "the zeros, the y-intercept and the turning points"},
  "q3": {"x": [-1.5, 5.5], "y": [-3, 1], "step": 1, "ystep": 0.5, "fns": [{"f": "x*Math.exp(-x)", "dom": [-1, 5], "label": "y = xe⁻ˣ"}],
         "pts": [[0, 0, "(0, 0)"], [1, 0.368, "(1, 0.368)"]], "keys": "where the graph meets the axes and the maximum point"},
  "q8": {"x": [-4, 5], "y": [-3, 3], "step": 1, "fns": [{"f": zigzag(), "dom": [-3, 4], "label": "y = f(x)"}],
         "pts": [[-3, 0, "(−3, 0)"], [-1, 2, "(−1, 2)"], [2, -2, "(2, −2)"], [4, 0, "(4, 0)"]]},
  "q8b": {"x": [-4, 5], "y": [-3, 3], "step": 1, "fns": [{"f": zigzag(k=-1), "dom": [-3, 4], "label": "y = −f(x)"}],
          "pts": [[-3, 0, "(−3, 0)"], [-1, -2, "(−1, −2)"], [2, 2, "(2, 2)"], [4, 0, "(4, 0)"]], "keys": "the images of the four labelled points"},
  "q8c": {"x": [-3, 6], "y": [-5, 5], "step": 1, "fns": [{"f": zigzag('x-1', 2), "dom": [-2, 5], "label": "y = 2f(x − 1)"}],
          "pts": [[-2, 0, "(−2, 0)"], [0, 4, "(0, 4)"], [3, -4, "(3, −4)"], [5, 0, "(5, 0)"]], "keys": "the images of the four labelled points"},
  "q9a": {"x": [-2.5, 3], "y": [-2, 4], "step": 1, "fns": [{"f": "Math.log(x+2)", "dom": [-1.98, 3], "label": "y = ln(x + 2)"}, {"f": "x*x-1", "label": "y = x² − 1", "c": 2}],
          "pts": [[-1, 0, "(−1, 0)"], [0, 0.693, "(0, ln 2)"], [1, 0, "(1, 0)"], [0, -1, "(0, −1)"]], "keys": "where each graph meets the axes"}},
 "sections": [
  {"id": "features", "tab": "Key features", "title": "Key features using technology",
   "note": {"text": "A sketch shows the shape and labels the key features: intercepts, maximum and minimum points, and asymptotes. Choose a suitable window and give coordinates to 3 significant figures.",
            "after": GRAPH},
   "examples": [{"q": "$f(x)=x^3-3x^2-x+3$. Find the zeros, the $y$-intercept and the turning points.",
     "rows": [["x=-1,\\ 1,\\ 3", "<b>menu → Analyze Graph → Zero</b>, once for each zero"],
              ["(0,\\ 3)", "put $x=0$"],
              ["\\max(-0.155,\\ 3.08),\\quad\\min(2.15,\\ -3.08)", "<b>menu → Analyze Graph → Maximum</b> and <b>Minimum</b>"]]}],
   "qs": [
    {"stem": "$f(x)=x^3-4x^2+x+6$.", "calc": True, "hint": GRAPH,
     "parts": [
      {"l": "a", "q": "Find the zeros of $f$.", "t": "list", "a": ["-1", "2", "3"], "show": "-1,\\ 2,\\ 3", "web": LIST},
      {"l": "a", "q": "Find the $y$-intercept.", "t": "point", "a": "(0, 6)", "show": "(0,\\ 6)"},
      {"l": "b", "q": "Find the coordinates of the local maximum point.", "t": "point", "a": "(0.131, 6.06)", "show": "(0.131,\\ 6.06)"},
      {"l": "b", "q": "Find the coordinates of the local minimum point.", "t": "point", "a": "(2.54, -0.879)", "show": "(2.54,\\ -0.879)"},
      {"l": "c", "q": "Sketch $y=f(x)$ for $-2\\leqslant x\\leqslant4$", "t": "graph", "g": "q1c", "show": "\\text{zeros }-1,\\ 2,\\ 3;\\ (0,6);\\ \\max(0.131,6.06),\\ \\min(2.54,-0.879)"}]},
    {"stem": None, "calc": True, "hint": INTERSECT + " Move the window to the left to find the first one.",
     "parts": [{"l": "", "q": "Find the coordinates of the points of intersection of $y=2^x$ and $y=x+3$.", "t": "points", "a": ["(-2.86, 0.137)", "(2.44, 5.44)"],
                "show": "(-2.86,\\ 0.137),\\ (2.44,\\ 5.44)", "web": PTS}]},
    {"stem": "Sketch $y=xe^{-x}$ for $-1\\leqslant x\\leqslant5$, giving the coordinates of the maximum point and the equation of the horizontal asymptote.", "calc": True,
     "hint": GRAPH + " As $x$ gets large, $e^{-x}$ shrinks much faster than $x$ grows, so $y\\to0$.",
     "parts": [
      {"l": "", "q": "Sketch $y=xe^{-x}$", "t": "graph", "g": "q3", "show": "\\text{through }(0,0);\\ \\max(1,\\ 0.368)"},
      {"l": "", "q": "Write down the coordinates of the maximum point.", "t": "point", "a": "(1, e^-1)", "show": "(1,\\ 0.368)"},
      {"l": "", "q": "Write down the equation of the horizontal asymptote.", "t": "line", "a": "y=0", "show": "y=0"}]}]},
  {"id": "transformations", "tab": "Transformations", "title": "Transformations",
   "note": {"text": "$f(x)+b$: up $b$. $f(x-a)$: right $a$. $-f(x)$: reflect in the $x$-axis. $f(-x)$: reflect in the $y$-axis. $pf(x)$: vertical stretch, scale factor $p$. $f(qx)$: horizontal stretch, scale factor $\\tfrac1q$. "
                    "Changes inside the bracket affect $x$ and work the opposite way to what you might expect."},
   "examples": [{"q": "The point $(2,\\ -3)$ lies on $y=f(x)$. Find its image on $y=-f(x+1)+2$.",
     "rows": [["x:\\ 2-1=1", "$f(x+1)$: left 1"],
              ["y:\\ -(-3)+2=5", "reflect in the $x$-axis, then up 2"],
              ["(1,\\ 5)", ""]]},
    {"q": "Describe the transformation that maps $y=f(x)$ onto $y=f\\left(\\tfrac x2\\right)$.",
     "rows": [["f(qx)\\text{ with }q=\\tfrac12", "the change is inside the bracket, so it acts on $x$"],
              ["\\text{horizontal stretch, scale factor }2", "the scale factor is $\\dfrac1q=2$"]]}],
   "qs": [
    {"stem": "Describe the transformation that maps $y=f(x)$ onto", "calc": False,
     "hint": "Outside the bracket acts on $y$ as you'd expect; inside the bracket acts on $x$ the opposite way.",
     "parts": [
      {"l": "a", "q": "$y=f(x-3)$", "t": "choice", "opts": ["Translation 3 units right", "Translation 3 units left", "Translation 3 units up", "Translation 3 units down"], "a": 0,
       "show": "\\text{translation }\\begin{pmatrix}3\\\\0\\end{pmatrix}"},
      {"l": "b", "q": "$y=f(x)-2$", "t": "choice", "opts": ["Translation 2 units up", "Translation 2 units down", "Translation 2 units right", "Translation 2 units left"], "a": 1,
       "show": "\\text{translation }\\begin{pmatrix}0\\\\-2\\end{pmatrix}"},
      {"l": "c", "q": "$y=-f(x)$", "t": "choice", "opts": ["Reflection in the x-axis", "Reflection in the y-axis", "Reflection in the line y = x"], "a": 0, "show": "\\text{reflection in the }x\\text{-axis}"},
      {"l": "d", "q": "$y=f(-x)$", "t": "choice", "opts": ["Reflection in the x-axis", "Reflection in the y-axis", "Reflection in the line y = x"], "a": 1, "show": "\\text{reflection in the }y\\text{-axis}"},
      {"l": "e", "q": "$y=3f(x)$", "t": "choice", "opts": ["Vertical stretch, scale factor 3", "Vertical stretch, scale factor 1/3", "Horizontal stretch, scale factor 3", "Horizontal stretch, scale factor 1/3"], "a": 0,
       "show": "\\text{vertical stretch, scale factor }3"},
      {"l": "f", "q": "$y=f(2x)$", "t": "choice", "opts": ["Horizontal stretch, scale factor 2", "Horizontal stretch, scale factor 1/2", "Vertical stretch, scale factor 2", "Vertical stretch, scale factor 1/2"], "a": 1,
       "show": "\\text{horizontal stretch, scale factor }\\tfrac12"}]},
    {"stem": "The point $(4,\\ 5)$ lies on the graph of $y=f(x)$. Find its image on", "calc": False,
     "hint": "Do the $x$ and $y$ changes separately. Inside the bracket: $f(x-1)$ adds 1 to $x$; $f(2x)$ halves $x$; $f\\left(\\frac x3\\right)$ multiplies $x$ by 3.",
     "parts": [
      {"l": "a", "q": "$y=2f(x-1)+3$", "t": "point", "a": "(5, 13)", "show": "(5,\\ 13)"},
      {"l": "b", "q": "$y=f(2x)-1$", "t": "point", "a": "(2, 4)", "show": "(2,\\ 4)"},
      {"l": "c", "q": "$y=-f\\left(\\dfrac x3\\right)$", "t": "point", "a": "(12, -5)", "show": "(12,\\ -5)"}]},
    {"stem": None, "calc": False, "hint": "Read it from the inside out: $x+2$ first, then multiply by 3, then subtract 5.",
     "parts": [{"l": "", "q": "Describe a sequence of transformations that maps $y=x^2$ onto $y=3(x+2)^2-5$.", "t": "self",
                "show": "Translation $\\begin{pmatrix}-2\\\\0\\end{pmatrix}$; vertical stretch, scale factor 3; translation $\\begin{pmatrix}0\\\\-5\\end{pmatrix}$."}]},
    {"stem": None, "calc": False, "hint": "Translating by $\\begin{pmatrix}3\\\\-1\\end{pmatrix}$ gives $f(x-3)-1$. Then reflecting in the $x$-axis makes the whole thing negative.",
     "parts": [{"l": "", "q": "$f(x)=x^2-2x$. The graph of $f$ is translated by $\\begin{pmatrix}3\\\\-1\\end{pmatrix}$ and then reflected in the $x$-axis to give the graph of $g$. Find $g(x)$ in the form $ax^2+bx+c$.",
                "t": "expr", "a": "-x^2+8x-14", "show": "g(x)=-x^2+8x-14", "form": EXPAND,
                "hints": [{"e": "-x^2+8x-16", "msg": "Close: the translation down 1 comes before the reflection, so $g(x)=-\\bigl(f(x-3)-1\\bigr)$."}]}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "The graph of $y=f(x)$ for $-3\\leqslant x\\leqslant4$ is shown.", "graph": "q8", "calc": False,
     "hint": "For $-f(x)$, change the sign of each $y$-coordinate. For $2f(x-1)$, add 1 to each $x$ and double each $y$.",
     "parts": [
      {"l": "a", "q": "Write down $f(2)$.", "t": "num", "a": "-2", "show": "-2", "marks": 1},
      {"l": "b", "q": "Sketch $y=-f(x)$", "t": "graph", "g": "q8b", "show": "(-3,0),\\ (-1,-2),\\ (2,2),\\ (4,0)", "marks": 2},
      {"l": "c", "q": "Sketch $y=2f(x-1)$, including the images of the four labelled points,", "t": "graph", "g": "q8c", "show": "(-2,0),\\ (0,4),\\ (3,-4),\\ (5,0)", "marks": 3}]},
    {"stem": None, "calc": True, "hint": INTERSECT + " For (c), $\\ln(x+2)>x^2-1$ where the log graph is above the parabola.",
     "parts": [
      {"l": "a", "q": "Sketch $y=\\ln(x+2)$ and $y=x^2-1$ on the same axes", "t": "graph", "g": "q9a", "show": "\\text{they meet at }(-1,\\ 0)\\text{ and }(1.50,\\ 1.25)", "marks": 2},
      {"l": "b", "q": "Find the coordinates of the points of intersection.", "t": "points", "a": ["(-1, 0)", "(1.50, 1.25)"], "show": "(-1,\\ 0),\\ (1.50,\\ 1.25)", "marks": 3, "web": PTS},
      {"l": "c", "q": "Hence solve $\\ln(x+2)>x^2-1$.", "t": "ineq", "a": "-1<x<1.50", "show": "-1<x<1.50", "marks": 1, "web": "Use 3 s.f."}]},
    {"stem": "$f(x)=(x-1)^2-4$ and $g(x)=-f(x+2)+3$.", "calc": False,
     "hint": "Move the vertex step by step: left 2, then reflect in the $x$-axis, then up 3. For (e), solve $-(x+1)^2+7=0$.",
     "parts": [
      {"l": "a", "q": "Write down the coordinates of the vertex of the graph of $f$.", "t": "point", "a": "(1, -4)", "show": "(1,\\ -4)", "marks": 1},
      {"l": "b", "q": "Describe a sequence of transformations that maps the graph of $f$ onto the graph of $g$.", "t": "self", "marks": 3,
       "show": "Translation $\\begin{pmatrix}-2\\\\0\\end{pmatrix}$; reflection in the $x$-axis; translation $\\begin{pmatrix}0\\\\3\\end{pmatrix}$."},
      {"l": "c", "q": "Find the coordinates of the vertex of the graph of $g$.", "t": "point", "a": "(-1, 7)", "show": "(-1,\\ 7)", "marks": 2,
       "hint": "$(1,\\ -4)\\to(-1,\\ -4)\\to(-1,\\ 4)\\to(-1,\\ 7)$."},
      {"l": "d", "q": "Write $g(x)$ in the form $ax^2+bx+c$.", "t": "expr", "a": "-x^2-2x+6", "show": "-x^2-2x+6", "marks": 2, "form": EXPAND},
      {"l": "e", "q": "Find the exact zeros of $g$.", "t": "list", "a": ["-1+sqrt(7)", "-1-sqrt(7)"], "exact": True, "show": "-1\\pm\\sqrt7", "marks": 2, "web": LIST}]}]}
 ]},
# ================================================================ Topic 6
{
 "id": "6", "file": "booklets/06-quadratic-functions.js", "pdf": "pdfs/AA-SL-06-quadratic-functions.pdf",
 "name": "Quadratic functions",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ge", "ne", "pm"],
 "sections": [
  {"id": "forms", "tab": "Forms", "title": "Forms of a quadratic",
   "note": {"text": "$ax^2+bx+c$: $y$-intercept $c$, axis of symmetry $x=-\\dfrac{b}{2a}$ (formula booklet). $a(x-p)(x-q)$: zeros $p$ and $q$. $a(x-h)^2+k$: vertex $(h,\\ k)$."},
   "examples": [{"q": "$f(x)=2x^2+4x-6$. Find the axis of symmetry, and write $f(x)$ in the forms $a(x-p)(x-q)$ and $a(x-h)^2+k$.",
     "rows": [["x=-\\dfrac{4}{2\\times2}=-1", "axis of symmetry"],
              ["2(x^2+2x-3)=2(x+3)(x-1)", "take out the 2, then factorise"],
              ["2\\bigl((x+1)^2-1\\bigr)-6=2(x+1)^2-8", "complete the square; the vertex is $(-1,\\ -8)$"]]}],
   "qs": [
    {"stem": "$f(x)=2x^2-8x+6$.", "calc": False, "hint": "Take out the factor 2 first: $2(x^2-4x+3)$. Then factorise, or complete the square: $x^2-4x=(x-2)^2-4$.",
     "parts": [
      {"l": "a", "q": "Write down the $y$-intercept.", "t": "num", "a": "6", "show": "6"},
      {"l": "b", "q": "Find the axis of symmetry.", "t": "line", "a": "x=2", "show": "x=2"},
      {"l": "c", "q": "Write $f(x)$ in the form $a(x-p)(x-q)$.", "t": "expr", "a": "2(x-1)(x-3)", "show": "2(x-1)(x-3)", "form": FACTOR},
      {"l": "d", "q": "Write $f(x)$ in the form $a(x-h)^2+k$.", "t": "expr", "a": "2(x-2)^2-2", "show": "2(x-2)^2-2", "form": VERTEX}]},
    {"stem": "Write in the form $a(x-h)^2+k$.", "calc": False,
     "hint": "Halve the coefficient of $x$: $x^2+bx=\\left(x+\\tfrac b2\\right)^2-\\left(\\tfrac b2\\right)^2$. For (b) and (c), take out the coefficient of $x^2$ first.",
     "web": "Type it like 2(x − 3)² + 1.",
     "parts": [
      {"l": "a", "q": "$x^2+6x+1$", "t": "expr", "a": "(x+3)^2-8", "show": "(x+3)^2-8", "form": VERTEX},
      {"l": "b", "q": "$3x^2-12x+5$", "t": "expr", "a": "3(x-2)^2-7", "show": "3(x-2)^2-7", "form": VERTEX,
       "hints": [{"e": "3(x-2)^2+1", "msg": "When you take out the 3, the $-4$ from completing the square is multiplied by 3 too: $3\\bigl((x-2)^2-4\\bigr)+5$."}]},
      {"l": "c", "q": "$-x^2+4x+1$", "t": "expr", "a": "-(x-2)^2+5", "show": "-(x-2)^2+5", "form": VERTEX}]},
    {"stem": "Find the equation of the quadratic", "calc": False,
     "hint": "(a) Start from $y=a(x+1)(x-4)$ and use the point to find $a$. (b) Start from $y=a(x-3)^2+5$.",
     "web": "Type it like y = 3(x − 1)(x + 2).",
     "parts": [
      {"l": "a", "q": "with zeros $-1$ and $4$, passing through $(0,\\ -8)$", "t": "expr", "a": "2(x+1)(x-4)", "show": "y=2(x+1)(x-4)"},
      {"l": "b", "q": "with vertex $(3,\\ 5)$, passing through $(1,\\ 13)$", "t": "expr", "a": "2(x-3)^2+5", "show": "y=2(x-3)^2+5"}]}]},
  {"id": "equations", "tab": "Equations", "title": "Equations and inequalities",
   "note": {"text": "From the formula booklet:", "laws": ["x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}"],
            "after": "For an inequality, find the roots, sketch the graph, then read off the region you need."},
   "examples": [{"q": "Solve $2x^2-3x-1=0$, giving exact answers.",
     "rows": [["x=\\dfrac{3\\pm\\sqrt{9+8}}{4}", "$a=2$, $b=-3$, $c=-1$"],
              ["=\\dfrac{3\\pm\\sqrt{17}}{4}", ""]]},
    {"q": "Solve $x^2-x-6\\geqslant0$.",
     "rows": [["(x-3)(x+2)=0\\;\\Rightarrow\\;x=-2,\\ 3", "find the roots"],
              ["x\\leqslant-2\\ \\text{ or }\\ x\\geqslant3", "the graph is above the axis outside the roots"]]}],
   "qs": [
    {"stem": "Solve, giving exact answers.", "calc": False, "hint": "Try to factorise first. If it doesn't factorise, use the formula.", "web": LIST,
     "parts": [
      {"l": "a", "q": "$x^2-x-12=0$", "t": "list", "a": ["4", "-3"], "show": "4,\\ -3"},
      {"l": "b", "q": "$2x^2+5x-3=0$", "t": "list", "a": ["1/2", "-3"], "show": "\\tfrac12,\\ -3"},
      {"l": "c", "q": "$x^2-6x+4=0$", "t": "list", "a": ["3+sqrt(5)", "3-sqrt(5)"], "exact": True, "show": "3\\pm\\sqrt5", "hint": "$x=\\dfrac{6\\pm\\sqrt{36-16}}{2}=\\dfrac{6\\pm2\\sqrt5}{2}$."}]},
    {"stem": None, "calc": True, "hint": "Use the formula with $a=3$, $b=-7$, $c=-2$. On the TI-Nspire CX you can also use <b>menu → Algebra → Polynomial Tools → Find Roots of Polynomial</b>.",
     "parts": [{"l": "", "q": "Solve $3x^2-7x-2=0$, giving your answers to 3 significant figures.", "t": "list", "a": ["(7+sqrt(73))/6", "(7-sqrt(73))/6"], "show": "2.59,\\ -0.257", "web": LIST}]},
    {"stem": "Solve", "calc": False, "hint": "Rearrange to $\\dots>0$ or $\\dots<0$, find the roots, then sketch. If $a>0$ the graph is below the axis between the roots.",
     "web": "Type it like −1 < x < 4, or x < −1 or x > 4.",
     "parts": [
      {"l": "a", "q": "$x^2-2x-15<0$", "t": "ineq", "a": "-3<x<5", "show": "-3<x<5"},
      {"l": "b", "q": "$2x^2\\geqslant3x+2$", "t": "ineqs", "a": ["x<=-1/2", "x>=2"], "show": "x\\leqslant-\\tfrac12\\ \\text{ or }\\ x\\geqslant2"},
      {"l": "c", "q": "$6-x-x^2>0$", "t": "ineq", "a": "-3<x<2", "show": "-3<x<2", "hint": "Multiply by $-1$ and reverse the sign: $x^2+x-6<0$."}]}]},
  {"id": "discriminant", "tab": "Discriminant", "title": "The discriminant",
   "note": {"text": "$\\Delta=b^2-4ac$ (formula booklet). $\\Delta>0$: two distinct real roots; $\\Delta=0$: two equal roots; $\\Delta<0$: no real roots. "
                    "A line is a tangent to a curve when substituting gives a quadratic with $\\Delta=0$."},
   "examples": [{"q": "Find the values of $k$ for which $kx^2+6x+k=0$ has two equal roots.",
     "rows": [["\\Delta=36-4k^2=0", "$a=k$, $b=6$, $c=k$"],
              ["k^2=9\\;\\Rightarrow\\;k=\\pm3", ""]]}],
   "qs": [
    {"stem": "State the nature of the roots.", "calc": False, "hint": "Work out $b^2-4ac$ and look at its sign.",
     "parts": [
      {"l": "a", "q": "$x^2+4x+7=0$", "t": "choice", "opts": ["Two distinct real roots", "Two equal roots", "No real roots"], "a": 2, "show": "\\Delta=-12<0:\\ \\text{no real roots}"},
      {"l": "b", "q": "$9x^2-12x+4=0$", "t": "choice", "opts": ["Two distinct real roots", "Two equal roots", "No real roots"], "a": 1, "show": "\\Delta=0:\\ \\text{two equal roots}"},
      {"l": "c", "q": "$2x^2-5x+1=0$", "t": "choice", "opts": ["Two distinct real roots", "Two equal roots", "No real roots"], "a": 0, "show": "\\Delta=17>0:\\ \\text{two distinct real roots}"}]},
    {"stem": "Find the values of $k$ for which", "calc": False,
     "hint": "Write down $\\Delta$, then set $\\Delta=0$, $\\Delta<0$ or $\\Delta>0$ and solve. For an inequality, sketch the quadratic in $k$.",
     "web": "Type answers like k = ±5, −1 < k < 4, or k < −1 or k > 4.",
     "parts": [
      {"l": "a", "q": "$kx^2-4x+k=0$ has two equal roots", "t": "list", "a": ["2", "-2"], "show": "16-4k^2=0;\\ k=\\pm2"},
      {"l": "b", "q": "$x^2+kx+9=0$ has no real roots", "t": "ineq", "a": "-6<k<6", "show": "k^2-36<0;\\ -6<k<6"},
      {"l": "c", "q": "$2x^2+(k-1)x+2=0$ has two distinct real roots", "t": "ineqs", "a": ["k<-3", "k>5"], "show": "(k-1)^2-16>0;\\ k<-3\\text{ or }k>5"}]},
    {"stem": None, "calc": False, "hint": "Set $x^2+1=mx-3$, rearrange to $x^2-mx+4=0$, then put $\\Delta=0$.",
     "parts": [{"l": "", "q": "Find the values of $m$ for which the line $y=mx-3$ is a tangent to the curve $y=x^2+1$.", "t": "list", "a": ["4", "-4"], "show": "x^2-mx+4=0;\\ m=\\pm4", "web": LIST}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 10–12 are Section A (short) and question 13 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 10, "stem": "The graph of $f(x)=a(x-h)^2+k$ has vertex $(-2,\\ 3)$ and passes through $(0,\\ -5)$.", "calc": False,
     "hint": "$f(x)=a(x+2)^2+3$. Put $x=0$: $4a+3=-5$. For (b), solve $-2(x+2)^2+3=0$.",
     "parts": [
      {"l": "a", "q": "Find $a$.", "t": "num", "a": "-2", "show": "a=-2", "marks": 3},
      {"l": "b", "q": "Find the exact zeros of $f$.", "t": "list", "a": ["-2+sqrt(6)/2", "-2-sqrt(6)/2"], "exact": True, "show": "-2\\pm\\dfrac{\\sqrt6}{2}", "marks": 3,
       "web": "Type both, e.g. −1 ± √5/2."}]},
    {"stem": None, "calc": False, "hint": "$\\Delta=(k+2)^2-4(2k+1)$. Simplify, then solve $\\Delta>0$ with a sketch.",
     "parts": [{"l": "", "q": "Find the values of $k$ for which $x^2+(k+2)x+2k+1=0$ has two distinct real roots.", "t": "ineqs", "a": ["k<0", "k>4"], "show": "k^2-4k>0;\\ k<0\\text{ or }k>4",
                "marks": 5, "web": "Type it like k < −1 or k > 4."}]},
    {"stem": "The height of a ball after $t$ seconds is $h(t)=-4.9t^2+14t+1.5$ metres.", "calc": True,
     "hint": "The maximum is at $t=-\\dfrac{b}{2a}$, or use <b>menu → Analyze Graph → Maximum</b>. The ball hits the ground when $h(t)=0$: use the positive root.",
     "parts": [
      {"l": "a", "q": "Find the maximum height of the ball.", "t": "num", "a": "11.5", "show": "11.5\\text{ m}", "marks": 3, "chk": 1.5 + 14 ** 2 / 19.6},
      {"l": "b", "q": "Find the time when the ball hits the ground.", "t": "num", "a": "(14+sqrt(225.4))/9.8", "show": "2.96\\text{ s}", "marks": 2, "chk": 2.96054, "tol": 1e-4}]},
    {"stem": "$f(x)=x^2-4x+3$.", "calc": False,
     "hint": "For (b), set $x^2-4x+3=mx-6$, so $x^2-(4+m)x+9=0$, and put $\\Delta=0$. For (d), $\\Delta<0$.",
     "parts": [
      {"l": "a", "q": "Write $f(x)$ in the form $(x-h)^2+k$.", "t": "expr", "a": "(x-2)^2-1", "show": "(x-2)^2-1", "form": VERTEX, "marks": 2},
      {"l": "b", "q": "The line $y=mx-6$ is a tangent to the graph of $f$. Find the possible values of $m$.", "t": "list", "a": ["2", "-10"], "show": "(4+m)^2-36=0;\\ m=2\\text{ or }-10", "marks": 4, "web": LIST},
      {"l": "c", "q": "For the positive value of $m$, find the point of contact.", "t": "point", "a": "(3, 0)", "show": "x^2-6x+9=0;\\ (3,\\ 0)", "marks": 2},
      {"l": "d", "q": "Find the values of $m$ for which the line $y=mx-6$ does not meet the graph of $f$.", "t": "ineq", "a": "-10<m<2", "show": "-10<m<2", "marks": 2}]}]}
 ]},
# ================================================================ Topic 7
{
 "id": "7", "file": "booklets/07-rational-exp-log-functions.js", "pdf": "pdfs/AA-SL-07-rational-exponential-and-logarithmic-functions.pdf",
 "name": "Rational, exponential and logarithmic functions",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "log", "logb", "br", "ge", "ne", "pm"],
 "graphs": {
  "ex1": {"x": [-6, 5], "y": [-5, 9], "step": 1, "fns": [{"f": "(3*x-2)/(x+1)", "label": "y = (3x − 2)/(x + 1)"}], "lines": [{"x": -1}, {"y": 3}],
          "pts": [[2 / 3, 0, "(⅔, 0)"], [0, -2, "(0, −2)"]]},
  "ex2": {"x": [-3, 4], "y": [-4, 4], "step": 1, "fns": [{"f": "3-Math.exp(-x)", "label": "y = 3 − e⁻ˣ"}], "lines": [{"y": 3}],
          "pts": [[-log(3), 0, "(−ln 3, 0)"], [0, 2, "(0, 2)"]]},
  "q2a": {"x": [-5, 9], "y": [-5, 8], "step": 1, "fns": [{"f": "(2*x+1)/(x-3)", "label": "y = (2x + 1)/(x − 3)"}], "lines": [{"x": 3}, {"y": 2}],
          "pts": [[-0.5, 0, "(−½, 0)"], [0, -1 / 3, "(0, −⅓)"]], "keys": "where the graph meets the axes"},
  "q2b": {"x": [-8, 6], "y": [-6, 5], "step": 1, "fns": [{"f": "(3-x)/(x+2)", "label": "y = (3 − x)/(x + 2)"}], "lines": [{"x": -2}, {"y": -1}],
          "pts": [[3, 0, "(3, 0)"], [0, 1.5, "(0, 3/2)"]], "keys": "where the graph meets the axes"},
  "q2c": {"x": [-4, 5], "y": [-6, 6], "step": 1, "fns": [{"f": "4/(2*x-1)", "label": "y = 4/(2x − 1)"}], "lines": [{"x": 0.5}, {"y": 0}],
          "pts": [[0, -4, "(0, −4)"]], "keys": "where the graph meets the axes"},
  "q4a": {"x": [-4, 3], "y": [-4, 5], "step": 1, "fns": [{"f": "Math.exp(x)-3", "label": "y = eˣ − 3"}], "lines": [{"y": -3}],
          "pts": [[0, -2, "(0, −2)"], [log(3), 0, "(ln 3, 0)"]], "keys": "where the graph meets the axes"},
  "q4b": {"x": [-3, 4], "y": [-1, 9], "step": 1, "fns": [{"f": "Math.pow(2,-x)+1", "label": "y = 2⁻ˣ + 1"}], "lines": [{"y": 1}],
          "pts": [[0, 2, "(0, 2)"]], "keys": "where the graph meets the y-axis"},
  "q4c": {"x": [-1, 8], "y": [-4, 3], "step": 1, "fns": [{"f": "Math.log(x-1)", "dom": [1.001, 8], "label": "y = ln(x − 1)"}], "lines": [{"x": 1}],
          "pts": [[2, 0, "(2, 0)"]], "keys": "where the graph meets the x-axis"},
  "q4d": {"x": [-10, 20], "y": [-5, 3], "step": 2, "ystep": 1, "snap": [1, 0.5], "fns": [{"f": "Math.log(x+9)/Math.log(3)-2", "dom": [-8.999, 20], "label": "y = log₃(x + 9) − 2"}],
          "lines": [{"x": -9}], "pts": [[0, 0, "(0, 0)"]], "keys": "where the graph meets the axes"}},
 "sections": [
  {"id": "rational", "tab": "Rational", "title": "Rational functions",
   "note": {"text": "For $y=\\dfrac{ax+b}{cx+d}$: vertical asymptote $x=-\\dfrac dc$; horizontal asymptote $y=\\dfrac ac$. Give asymptotes as equations. $y=\\dfrac1x$ is self-inverse."},
   "examples": [{"q": "Find the asymptotes and the intercepts of $y=\\dfrac{3x-2}{x+1}$, and sketch the graph.",
     "rows": [["x=-1,\\quad y=3", "the bottom is 0 when $x=-1$; $y\\to\\tfrac31$ for large $x$"],
              ["\\left(\\tfrac23,\\ 0\\right),\\ (0,\\ -2)", "put $y=0$ (the top is 0), then $x=0$"]], "graph": "ex1"}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Find the inverse of $y=\\dfrac1x$: make $x$ the subject, then swap $x$ and $y$.",
     "parts": [{"l": "", "q": "Explain why $f(x)=\\dfrac1x$ is its own inverse.", "t": "self",
                "show": "$y=\\dfrac1x\\Rightarrow x=\\dfrac1y$, so $f^{-1}(x)=\\dfrac1x=f(x)$. The graph is symmetrical about $y=x$."}]},
    {"stem": "Find the asymptotes and the intercepts with the axes, and sketch each graph.", "calc": False,
     "hint": "Vertical asymptote: where the bottom is 0. Horizontal: divide the $x$ coefficients ($y=0$ if there is no $x$ on top). Intercepts: put $x=0$, and set the top equal to 0.",
     "parts": [
      {"l": "a", "q": "$y=\\dfrac{2x+1}{x-3}$: asymptotes", **asym("3", "2")},
      {"l": "a", "q": "Find the intercepts with the axes.", "t": "points", "a": ["(-1/2, 0)", "(0, -1/3)"], "show": "\\left(-\\tfrac12,\\ 0\\right),\\ \\left(0,\\ -\\tfrac13\\right)", "web": PTS},
      {"l": "a", "q": "Sketch the graph", "t": "graph", "g": "q2a", "show": "x=3,\\ y=2;\\ \\left(-\\tfrac12,0\\right),\\ \\left(0,-\\tfrac13\\right)"},
      {"l": "b", "q": "$y=\\dfrac{3-x}{x+2}$: asymptotes", **asym("-2", "-1")},
      {"l": "b", "q": "Find the intercepts with the axes.", "t": "points", "a": ["(3, 0)", "(0, 3/2)"], "show": "(3,\\ 0),\\ \\left(0,\\ \\tfrac32\\right)", "web": PTS},
      {"l": "b", "q": "Sketch the graph", "t": "graph", "g": "q2b", "show": "x=-2,\\ y=-1;\\ (3,0),\\ \\left(0,\\tfrac32\\right)"},
      {"l": "c", "q": "$y=\\dfrac{4}{2x-1}$: asymptotes", **asym("1/2", "0", "\\tfrac12"), "hint": "There is no $x$ on top, so the horizontal asymptote is $y=0$, and the graph never meets the $x$-axis."},
      {"l": "c", "q": "Find the intercept with the axes.", "t": "points", "a": ["(0, -4)"], "show": "(0,\\ -4)"},
      {"l": "c", "q": "Sketch the graph", "t": "graph", "g": "q2c", "show": "x=\\tfrac12,\\ y=0;\\ (0,-4)"}]},
    {"stem": None, "calc": False, "hint": "$y(x-2)=x+1$, so $xy-x=2y+1$. Factorise. The domain of $f^{-1}$ is the range of $f$.",
     "parts": [
      {"l": "", "q": "$f(x)=\\dfrac{x+1}{x-2}$, $x\\neq2$. Find $f^{-1}(x)$.", "t": "expr", "a": "(2x+1)/(x-1)", "show": "\\dfrac{2x+1}{x-1}", "dom": [-3, 0.8]},
      {"l": "", "q": "State the domain of $f^{-1}$.", "t": "ineq", "a": "x!=1", "show": "x\\neq1"},
      {"l": "", "q": "State the range of $f^{-1}$.", "t": "ineq", "a": "y!=2", "show": "f^{-1}(x)\\neq2"}]}]},
  {"id": "explog", "tab": "Exp and log", "title": "Exponential and logarithmic functions",
   "note": {"text": "$y=a^x$ passes through $(0,\\ 1)$ with asymptote $y=0$. $y=\\log_a x$ passes through $(1,\\ 0)$ with asymptote $x=0$. Translations move the asymptotes too.",
            "laws": ["a^x=e^{x\\ln a}\\qquad \\log_a x=\\dfrac{\\ln x}{\\ln a}"]},
   "examples": [{"q": "Sketch $y=3-e^{-x}$, stating its asymptote and the exact coordinates of the intercepts.",
     "rows": [["y=3", "$e^{-x}\\to0$ as $x$ gets large"],
              ["(0,\\ 2)", "$3-e^0=2$"],
              ["e^{-x}=3\\;\\Rightarrow\\;x=-\\ln3:\\ (-\\ln3,\\ 0)", "put $y=0$"]], "graph": "ex2"}],
   "qs": [
    {"stem": "Sketch each graph, stating its asymptote and the exact coordinates of any intercepts.", "calc": False,
     "hint": "Start from $y=e^x$, $y=2^{-x}$, $y=\\ln x$ or $y=\\log_3 x$ and translate. Intercepts: put $x=0$, and put $y=0$. Exact answers may need ln.",
     "web": "Type points like (ln(3), 0).",
     "parts": [
      {"l": "a", "q": "$y=e^x-3$: asymptote", "t": "line", "a": "y=-3", "show": "y=-3"},
      {"l": "a", "q": "Find the intercepts with the axes.", "t": "points", "a": ["(0, -2)", "(ln(3), 0)"], "exact": True, "show": "(0,\\ -2),\\ (\\ln3,\\ 0)"},
      {"l": "a", "q": "Sketch the graph", "t": "graph", "g": "q4a", "show": "y=-3;\\ (0,-2),\\ (\\ln3,0)"},
      {"l": "b", "q": "$y=2^{-x}+1$: asymptote", "t": "line", "a": "y=1", "show": "y=1"},
      {"l": "b", "q": "Find the intercept with the axes.", "t": "points", "a": ["(0, 2)"], "show": "(0,\\ 2)"},
      {"l": "b", "q": "Sketch the graph", "t": "graph", "g": "q4b", "show": "y=1;\\ (0,2)"},
      {"l": "c", "q": "$y=\\ln(x-1)$: asymptote", "t": "line", "a": "x=1", "show": "x=1"},
      {"l": "c", "q": "Find the intercept with the axes.", "t": "points", "a": ["(2, 0)"], "show": "(2,\\ 0)"},
      {"l": "c", "q": "Sketch the graph", "t": "graph", "g": "q4c", "show": "x=1;\\ (2,0)"},
      {"l": "d", "q": "$y=\\log_3(x+9)-2$: asymptote", "t": "line", "a": "x=-9", "show": "x=-9"},
      {"l": "d", "q": "Find the intercepts with the axes.", "t": "points", "a": ["(0, 0)"], "show": "(0,\\ 0)", "hint": "Put $x=0$: $\\log_3 9-2=0$. So the graph meets both axes at the origin."},
      {"l": "d", "q": "Sketch the graph", "t": "graph", "g": "q4d", "show": "x=-9;\\ (0,0)"}]},
    {"stem": None, "calc": False, "hint": "$2=e^{\\ln2}$, so $2^x=e^{x\\ln2}$. For (b), $y=e^{2x}-1\\Rightarrow e^{2x}=y+1$, then take ln.",
     "parts": [
      {"l": "a", "q": "Write $2^x$ in the form $e^{kx}$.", "t": "expr", "a": "e^(x*ln(2))", "show": "e^{x\\ln2}", "form": {"re": r"^e\^", "msg": "Right value. Now write it as a power of e, e^(kx)."}, "web": "Type it like e^(xln5)."},
      {"l": "b", "q": "$f(x)=e^{2x}-1$. Find $f^{-1}(x)$.", "t": "expr", "a": "ln(x+1)/2", "show": "\\tfrac12\\ln(x+1)", "dom": [0, 3]},
      {"l": "b", "q": "State the domain of $f^{-1}$.", "t": "ineq", "a": "x>-1", "show": "x>-1"}]}]},
  {"id": "solving", "tab": "Solving", "title": "Solving equations",
   "note": {"text": "Look for a hidden quadratic, such as $e^{2x}=(e^x)^2$. Combine logarithms before removing them, and reject answers that make a log undefined. If there is no algebraic method, use your GDC to find the intersections.",
            "after": INTERSECT},
   "examples": [{"q": "Solve $e^{2x}-7e^x+12=0$.",
     "rows": [["(e^x-3)(e^x-4)=0", "a quadratic in $e^x$"],
              ["e^x=3\\text{ or }4\\;\\Rightarrow\\;x=\\ln3,\\ \\ln4", "take ln of each"]]},
    {"q": "Solve $\\log_3x+\\log_3(x+6)=3$.",
     "rows": [["\\log_3 x(x+6)=3\\;\\Rightarrow\\;x^2+6x=27", "combine the logs, then index form"],
              ["(x+9)(x-3)=0\\;\\Rightarrow\\;x=3", "$x=-9$ is rejected: $\\log_3(-9)$ is not defined"]]}],
   "qs": [
    {"stem": "Solve, giving exact answers.", "calc": False,
     "hint": "(a) Let $u=e^x$. (b) $2\\ln x=\\ln x^2$, so $x^2=x+6$. (c) $\\log_2 x(x-2)=3$, so $x(x-2)=8$. Check every answer in the original equation.",
     "web": LIST,
     "parts": [
      {"l": "a", "q": "$e^{2x}-5e^x+4=0$", "t": "list", "a": ["0", "ln(4)"], "exact": True, "show": "x=0,\\ \\ln4"},
      {"l": "b", "q": "$2\\ln x=\\ln(x+6)$", "t": "list", "a": ["3"], "show": "x=3\\ (x=-2\\text{ rejected})", "reject": {"-2": "$x=-2$ doesn't work: $\\ln(-2)$ is not defined. Reject it."}},
      {"l": "c", "q": "$\\log_2x+\\log_2(x-2)=3$", "t": "list", "a": ["4"], "show": "x=4\\ (x=-2\\text{ rejected})", "reject": {"-2": "$x=-2$ doesn't work: $\\log_2(-2)$ is not defined. Reject it."}}]},
    {"stem": "Solve", "calc": True, "hint": INTERSECT + " Or rearrange to $\\dots=0$ and use <b>menu → Analyze Graph → Zero</b>.", "web": LIST,
     "parts": [
      {"l": "a", "q": "$e^x=3-x^2$", "t": "list", "a": ["-1.68", "0.834"], "show": "x=-1.68,\\ 0.834", "chk": [-1.67723, 0.83449], "tol": 0.003},
      {"l": "b", "q": "$x^4+5x-4=0$", "t": "list", "a": ["-1.92", "0.740"], "show": "x=-1.92,\\ 0.740", "chk": [-1.92045, 0.74002], "tol": 0.003}]},
    {"stem": "The temperature of a cup of coffee $t$ minutes after it is made is $T=20+70e^{-0.1t}$ °C.", "calc": True,
     "hint": "Initial means $t=0$. For (c), $70e^{-0.1t}=20$, so $e^{-0.1t}=\\tfrac27$; take ln. As $t$ gets large, $e^{-0.1t}\\to0$.",
     "parts": [
      {"l": "a", "q": "Find the initial temperature.", "t": "num", "a": "90", "show": "90\\ ^\\circ\\text{C}"},
      {"l": "b", "q": "Find the temperature after 5 minutes.", "t": "num", "a": "20+70e^(-0.5)", "show": "62.5\\ ^\\circ\\text{C}", "chk": 62.45715, "tol": 1e-4},
      {"l": "c", "q": "Find the time taken for the temperature to fall to 40 °C.", "t": "num", "a": "10*ln(3.5)", "show": "12.5\\text{ minutes}", "chk": 12.52763, "tol": 1e-4},
      {"l": "d", "q": "State the equation of the horizontal asymptote.", "t": "fill", "pieces": [{"tex": "T="}, {"s": 0}], "slots": [{"a": "20"}], "show": "T=20"},
      {"l": "d", "q": "What does it represent?", "t": "self", "show": "The room temperature: the coffee cools towards 20 °C but never quite reaches it."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 9–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": "$f(x)=\\dfrac{ax+3}{x-b}$. The graph of $f$ has asymptotes $x=2$ and $y=4$.", "calc": False,
     "hint": "The vertical asymptote is $x=b$; the horizontal asymptote is $y=a$. Then $f(x)=\\dfrac{4x+3}{x-2}$.",
     "parts": [
      {"l": "a", "q": "Write down $a$ and $b$.", "t": "fill", "pieces": [{"tex": "a="}, {"s": 0}, {"tex": ",\\quad b="}, {"s": 1}], "slots": [{"a": "4"}, {"a": "2"}], "show": "a=4,\\ b=2", "marks": 2},
      {"l": "b", "q": "Find the $x$-intercept.", "t": "point", "a": "(-3/4, 0)", "show": "\\left(-\\tfrac34,\\ 0\\right)", "marks": 2},
      {"l": "c", "q": "Find $f^{-1}(x)$.", "t": "expr", "a": "(2x+3)/(x-4)", "show": "\\dfrac{2x+3}{x-4}", "marks": 3, "dom": [-3, 3.5]}]},
    {"stem": None, "calc": False, "hint": "$9^x=(3^x)^2$. Let $u=3^x$: $u^2-4u+3=0$.",
     "parts": [{"l": "", "q": "Solve $9^x-4(3^x)+3=0$.", "t": "list", "a": ["0", "1"], "show": "(3^x-1)(3^x-3)=0;\\ x=0,\\ 1", "marks": 5, "web": LIST}]},
    {"stem": "$f(x)=\\ln(x+3)$ for $x>-3$, and $g(x)=e^x-2$ for $x\\in\\mathbb{R}$.", "calc": True,
     "hint": "For (c), " + INTERSECT[0].lower() + INTERSECT[1:] + " For (d), $e^{\\ln(x+3)}=x+3$, and $g\\circ f$ has the same domain as $f$.",
     "parts": [
      {"l": "a", "q": "Find $f^{-1}(x)$.", "t": "expr", "a": "e^x-3", "show": "e^x-3", "marks": 2},
      {"l": "b", "q": "Write down the equation of the asymptote of the graph of $f$ and of the graph of $g$.", "t": "fill", "marks": 2,
       "pieces": [{"tex": "f:\\ x="}, {"s": 0}, {"tex": ",\\qquad g:\\ y="}, {"s": 1}], "slots": [{"a": "-3"}, {"a": "-2"}], "show": "f:\\ x=-3;\\quad g:\\ y=-2"},
      {"l": "c", "q": "Solve $f(x)=g(x)$.", "t": "list", "a": ["-2.86", "1.24"], "show": "x=-2.86,\\ 1.24", "marks": 3, "web": LIST, "chk": [-2.85666, 1.23656], "tol": 0.004},
      {"l": "d", "q": "Find $(g\\circ f)(x)$, simplifying your answer.", "t": "expr", "a": "x+1", "show": "x+1", "marks": 2, "dom": [-2, 3],
       "form": {"re": r"^(x\+1|1\+x)$", "msg": "Right value. Now simplify: $e^{\\ln(x+3)}=x+3$."}},
      {"l": "d", "q": "State its domain.", "t": "ineq", "a": "x>-3", "show": "x>-3", "marks": 1}]}]}
 ]},
]
