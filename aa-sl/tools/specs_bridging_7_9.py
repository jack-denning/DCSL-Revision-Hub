r"""IB bridging booklets B7-B9, from the department's bridging PDFs. Same format as specs_bridging.py.

All sections are kept. The worked examples come from the PDFs. Sketch questions in B8 are 'graph'
parts (plot the key points), as in the topic booklets. Calculator instructions are for the
TI-Nspire CX: write "enter", never "type".
"""
from math import sqrt, pi, sin, cos, tan, atan, asin, acos, degrees, radians

LIST = "Type all the answers, separated by commas."
PTS = "Type each point like (3, 4), separated by commas."
LINE = "Type equations like y = 2x + 3."
DEG = "Give your answer in degrees, to 3 s.f."
MXC = {"re": r"^y=[^()]*$", "msg": "Right line. Now write it in the form y = mx + c."}
GEN = {"re": r"^-?[0-9]*x[+-][0-9]*y([+-][0-9]+)?=0$", "msg": "Right line. Now write it in the form ax + by + d = 0, with integers."}
VERTEX = {"re": r"^-?[0-9./]*\*?\(x[+-][0-9./]+\)\^\(?2\)?([+-][0-9./]+)?$", "msg": "Right expression. Now write it in the form a(x − h)² + k."}
MODE = ("On the TI-Nspire CX, check the angle mode is Degree: <b>on → Settings → Document Settings → Angle</b>. "
        "The <b>trig</b> key gives sin, cos, tan and their inverses.")
GRAPH = ("On the TI-Nspire CX: graph it in a Graphs page and use <b>menu → Analyze Graph</b> (Zero, Minimum, Maximum, Intersection).")
TRANS_OPTS = ["Translation 5 units down", "Translation 2 units left", "Translation 2 units right", "Vertical stretch, scale factor 3",
              "Horizontal stretch, scale factor 1/2", "Reflection in the x-axis", "Translation 1 right and 4 up"]


def asym(xv, yv, xs=None, ys=None):
    return {"t": "fill", "pieces": [{"tex": "x="}, {"s": 0}, {"tex": ",\\quad y="}, {"s": 1}],
            "slots": [{"a": xv}, {"a": yv}], "show": f"x={xs or xv},\\ y={ys or yv}"}


BOOKLETS = [
# ================================================================ B7
{
 "id": "B7", "file": "booklets/B7-straight-lines-coordinates.js", "pdf": "pdfs/IB-Bridging-B7-straight-lines-and-coordinates.pdf", "name": "Straight lines and coordinates",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "pm"],
 "sections": [
  {"id": "gradient", "tab": "Gradient and distance", "title": "Gradient, midpoint and distance",
   "note": {"text": "From the formula booklet:", "laws": ["m=\\dfrac{y_2-y_1}{x_2-x_1}\\qquad \\text{midpoint }\\left(\\dfrac{x_1+x_2}{2},\\ \\dfrac{y_1+y_2}{2}\\right)\\qquad d=\\sqrt{(x_1-x_2)^2+(y_1-y_2)^2}"]},
   "examples": [{"q": "$A(1,\\ 3)$ and $B(5,\\ 11)$. Find the gradient, the midpoint and the exact length of $AB$.",
     "rows": [["m=\\dfrac{11-3}{5-1}=2", ""],
              ["\\text{midpoint }(3,\\ 7)", ""],
              ["AB=\\sqrt{4^2+8^2}=\\sqrt{80}=4\\sqrt5", "simplify the surd"]]}],
   "qs": [
    {"stem": "For each pair of points, find the gradient of the line joining them, the midpoint, and the exact distance between them.", "calc": False,
     "hint": "Gradient: change in $y$ over change in $x$. Midpoint: average the coordinates. Distance: Pythagoras, then simplify the surd.",
     "web": "Type roots like 3√5 or 3sqrt(5).",
     "parts": [
      {"l": "a", "q": "$(1,\\ 3)$ and $(5,\\ 11)$: gradient", "t": "num", "a": "2", "show": "2"},
      {"l": "a", "q": "midpoint", "t": "point", "a": "(3, 7)", "show": "(3,\\ 7)"},
      {"l": "a", "q": "distance", "t": "num", "a": "4sqrt(5)", "exact": True, "show": "4\\sqrt5"},
      {"l": "b", "q": "$(-2,\\ 4)$ and $(4,\\ 1)$: gradient", "t": "num", "a": "-1/2", "show": "-\\tfrac12"},
      {"l": "b", "q": "midpoint", "t": "point", "a": "(1, 5/2)", "show": "\\left(1,\\ \\tfrac52\\right)"},
      {"l": "b", "q": "distance", "t": "num", "a": "3sqrt(5)", "exact": True, "show": "3\\sqrt5"},
      {"l": "c", "q": "$(-3,\\ -1)$ and $(2,\\ -1)$: gradient", "t": "num", "a": "0", "show": "0"},
      {"l": "c", "q": "midpoint", "t": "point", "a": "(-1/2, -1)", "show": "\\left(-\\tfrac12,\\ -1\\right)"},
      {"l": "c", "q": "distance", "t": "num", "a": "5", "show": "5"}]},
    {"stem": None, "calc": False, "hint": "(a) $M$ is halfway, so $Q$ is as far beyond $M$ as $P$ is before it. (b) $(5-2)^2+(3-k)^2=25$.",
     "parts": [
      {"l": "a", "q": "$M(4,\\ 1)$ is the midpoint of $PQ$, and $P$ is $(1,\\ -2)$. Find the coordinates of $Q$.", "t": "point", "a": "(7, 4)", "show": "(7,\\ 4)"},
      {"l": "b", "q": "The distance between $(2,\\ k)$ and $(5,\\ 3)$ is 5. Find the possible values of $k$.", "t": "list", "a": ["7", "-1"], "show": "(k-3)^2=16;\\ k=7\\text{ or }-1", "web": LIST}]}]},
  {"id": "equations", "tab": "Equations of lines", "title": "Equations of lines",
   "note": {"text": "$y=mx+c$: gradient $m$, $y$-intercept $c$. $y-y_1=m(x-x_1)$: gradient $m$ through $(x_1,\\ y_1)$ (formula booklet). "
                    "General form $ax+by+d=0$: IB often asks for integer values of $a$, $b$ and $d$. To find the gradient from this form, rearrange to $y=\\dots$"},
   "examples": [{"q": "Find the line through $(2,\\ 5)$ with gradient 3.",
     "rows": [["y-5=3(x-2)", ""],
              ["y=3x-1", ""],
              ["3x-y-1=0", "in general form"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Rearrange to $y=\\dots$ for (a). Use $y-y_1=m(x-x_1)$ for (b) and (c). For (d), multiply by 6. For (e), put $y=0$, then $x=0$.",
     "web": LINE,
     "parts": [
      {"l": "a", "q": "Find the gradient and $y$-intercept of $2x+3y=12$.", "t": "fill", "pieces": [{"tex": "\\text{gradient}="}, {"s": 0}, {"tex": ",\\quad y\\text{-intercept}="}, {"s": 1}],
       "slots": [{"a": "-2/3"}, {"a": "4"}], "show": "-\\tfrac23;\\ 4"},
      {"l": "b", "q": "Find the equation of the line through $(1,\\ -2)$ with gradient 4.", "t": "eqn", "a": "y=4x-6", "show": "y=4x-6", "through": ["1", "-2"]},
      {"l": "c", "q": "Find the equation of the line through $(-1,\\ 3)$ and $(3,\\ -5)$.", "t": "eqn", "a": "y=-2x+1", "show": "y=-2x+1", "through": ["-1", "3"]},
      {"l": "d", "q": "Write $y=\\tfrac23x-\\tfrac12$ in the form $ax+by+d=0$, where $a,\\ b,\\ d\\in\\mathbb{Z}$.", "t": "eqn", "a": "4x-6y-3=0", "show": "4x-6y-3=0", "form": GEN},
      {"l": "e", "q": "Find the points where $3x-4y=24$ crosses the axes.", "t": "points", "a": ["(8, 0)", "(0, -6)"], "show": "(8,\\ 0),\\ (0,\\ -6)", "web": PTS}]}]},
  {"id": "parallel", "tab": "Parallel and perpendicular", "title": "Parallel and perpendicular lines",
   "note": {"text": "Parallel lines have equal gradients: $m_1=m_2$. Perpendicular lines have $m_1\\times m_2=-1$, so $m_2=-\\dfrac{1}{m_1}$ (flip and change the sign)."},
   "examples": [{"q": "Find the line perpendicular to $y=2x+1$ through $(4,\\ 3)$.",
     "rows": [["m=-\\tfrac12", "flip and change the sign"],
              ["y-3=-\\tfrac12(x-4)", ""],
              ["y=-\\tfrac12x+5", ""]]}],
   "qs": [
    {"stem": "Find the equation of the line", "calc": False,
     "hint": "Find the gradient you need, then use $y-y_1=m(x-x_1)$. A perpendicular bisector goes through the midpoint.", "web": LINE,
     "parts": [
      {"l": "a", "q": "parallel to $y=3x-2$ through $(1,\\ 4)$", "t": "eqn", "a": "y=3x+1", "show": "y=3x+1", "through": ["1", "4"]},
      {"l": "b", "q": "perpendicular to $2x+5y=10$ through $(2,\\ -1)$", "t": "eqn", "a": "y=5x/2-6", "show": "y=\\tfrac52x-6", "through": ["2", "-1"],
       "hint": "$2x+5y=10$ has gradient $-\\tfrac25$."},
      {"l": "c", "q": "that is the perpendicular bisector of $A(1,\\ 3)$ and $B(5,\\ 11)$", "t": "eqn", "a": "y=-x/2+17/2", "show": "y=-\\tfrac12x+\\tfrac{17}{2}", "through": ["3", "7"]}]},
    {"stem": None, "calc": False, "hint": "Find the gradients of $OP$ and $OQ$ and multiply them.",
     "parts": [{"l": "", "q": "Show that the triangle with vertices $O(0,\\ 0)$, $P(4,\\ 2)$ and $Q(3,\\ -6)$ has a right angle at $O$.", "t": "self",
                "show": "Gradient of $OP=\\tfrac24=\\tfrac12$; gradient of $OQ=\\tfrac{-6}{3}=-2$. Their product is $-1$, so $OP$ is perpendicular to $OQ$."}]}]},
  {"id": "intersections", "tab": "Intersections", "title": "Intersections of lines",
   "note": {"text": "Solve the two equations simultaneously. The solution $(x,\\ y)$ is the point of intersection."},
   "examples": [{"q": "Find where $y=2x-3$ and $x+y=9$ meet.",
     "rows": [["x+2x-3=9", "substitute $y=2x-3$"],
              ["x=4,\\ y=5", ""],
              ["(4,\\ 5)", ""]]}],
   "qs": [
    {"stem": "Find the point of intersection of", "calc": False, "hint": "Substitute one equation into the other.",
     "parts": [
      {"l": "a", "q": "$y=2x-3$ and $x+y=9$", "t": "point", "a": "(4, 5)", "show": "(4,\\ 5)"},
      {"l": "b", "q": "$3x+2y=1$ and $y=x-2$", "t": "point", "a": "(1, -1)", "show": "(1,\\ -1)"}]},
    {"stem": None, "calc": False, "hint": "$A$: put $y=0$. $B$: put $x=0$. The triangle has a right angle at $O$.",
     "parts": [{"l": "", "q": "The line $y=-\\tfrac12x+4$ meets the $x$-axis at $A$ and the $y$-axis at $B$. Find the area of triangle $OAB$.", "t": "num", "a": "16", "show": "A(8,0),\\ B(0,4);\\ 16"}]}]},
  {"id": "exam", "tab": "IB style", "title": "IB-style questions",
   "note": {"text": "Questions 8–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "The line $L_1$ passes through $A(-1,\\ 2)$ and $B(3,\\ 10)$.", "calc": False,
     "hint": "$L_1$ has gradient 2, so $L_2$ has gradient $-\\tfrac12$. Multiply by 2 to clear the fraction. For (c), put $y=0$.",
     "parts": [
      {"l": "a", "q": "Find the equation of $L_1$ in the form $y=mx+c$.", "t": "eqn", "a": "y=2x+4", "show": "y=2x+4", "form": MXC, "marks": 3, "web": LINE},
      {"l": "b", "q": "$L_2$ is perpendicular to $L_1$ and passes through $B$. Find the equation of $L_2$ in the form $ax+by+d=0$, where $a,\\ b,\\ d\\in\\mathbb{Z}$.", "t": "eqn",
       "a": "x+2y-23=0", "show": "x+2y-23=0", "form": GEN, "through": ["3", "10"], "marks": 3},
      {"l": "c", "q": "Find the $x$-intercept of $L_2$.", "t": "num", "a": "23", "show": "23", "marks": 1}]},
    {"stem": "$P$ is $(2,\\ 1)$, $Q$ is $(6,\\ 4)$ and $R$ is $(k,\\ 9)$. $PR$ is perpendicular to $PQ$.", "calc": False,
     "hint": "The gradient of $PQ$ is $\\tfrac34$, so the gradient of $PR$ is $-\\tfrac43$: $\\dfrac{9-1}{k-2}=-\\tfrac43$. The right angle is at $P$, so the area is $\\tfrac12\\times PQ\\times PR$.",
     "parts": [
      {"l": "a", "q": "Find $k$.", "t": "num", "a": "-4", "show": "\\tfrac{8}{k-2}=-\\tfrac43;\\ k=-4", "marks": 3},
      {"l": "b", "q": "Find the area of triangle $PQR$.", "t": "num", "a": "25", "show": "PQ=5,\\ PR=10;\\ 25", "marks": 3}]},
    {"stem": "$A$ is $(-2,\\ 1)$, $B$ is $(4,\\ 4)$ and $C$ is $(2,\\ 8)$.", "calc": False,
     "hint": "Angle $ABC$ is between $BA$ and $BC$. In a rectangle $ABCD$, $D=A+(C-B)$.",
     "parts": [
      {"l": "a", "q": "Show that angle $ABC$ is a right angle.", "t": "self", "marks": 3, "show": "Gradient of $AB=\\tfrac36=\\tfrac12$; gradient of $BC=\\tfrac{4}{-2}=-2$. The product is $-1$, so $AB\\perp BC$."},
      {"l": "b", "q": "Find the exact length $AB$.", "t": "num", "a": "3sqrt(5)", "exact": True, "show": "3\\sqrt5", "marks": 1},
      {"l": "b", "q": "Find the exact length $BC$.", "t": "num", "a": "2sqrt(5)", "exact": True, "show": "2\\sqrt5", "marks": 1},
      {"l": "b", "q": "Hence find the area of triangle $ABC$.", "t": "num", "a": "15", "show": "\\tfrac12(3\\sqrt5)(2\\sqrt5)=15", "marks": 2},
      {"l": "c", "q": "$M$ is the midpoint of $AC$. Find the coordinates of $M$.", "t": "point", "a": "(0, 9/2)", "show": "\\left(0,\\ \\tfrac92\\right)", "marks": 1},
      {"l": "d", "q": "Show that $MA=MB$.", "t": "self", "marks": 2, "show": "$MA^2=2^2+3.5^2=16.25$ and $MB^2=4^2+0.5^2=16.25$, so $MA=MB=\\dfrac{\\sqrt{65}}{2}$."},
      {"l": "e", "q": "Find the coordinates of $D$ such that $ABCD$ is a rectangle.", "t": "point", "a": "(-4, 5)", "show": "(-4,\\ 5)", "marks": 2}]}]}
 ]},
# ================================================================ B8
{
 "id": "B8", "file": "booklets/B8-functions-graphs.js", "pdf": "pdfs/IB-Bridging-B8-functions-and-graphs.pdf", "name": "Functions and graphs",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "br", "ge", "ne", "pm"],
 "graphs": {
  "ex": {"x": [-3, 5], "y": [-5, 6], "step": 1, "fns": [{"f": "x*x-2*x-3", "label": "y = x² − 2x − 3"}], "pts": [[-1, 0, "(−1, 0)"], [3, 0, "(3, 0)"], [0, -3, "(0, −3)"], [1, -4, "(1, −4)"]]},
  "q6a": {"x": [-2, 5], "y": [-6, 5], "step": 1, "fns": [{"f": "2*x-4", "label": "y = 2x − 4"}], "pts": [[2, 0, "(2, 0)"], [0, -4, "(0, −4)"]], "keys": "where the line meets the axes"},
  "q6b": {"x": [-3, 5], "y": [-5, 6], "step": 1, "fns": [{"f": "x*x-2*x-3", "label": "y = x² − 2x − 3"}], "pts": [[-1, 0, "(−1, 0)"], [3, 0, "(3, 0)"], [0, -3, "(0, −3)"], [1, -4, "(1, −4)"]]},
  "q6c": {"x": [-1, 7], "y": [-6, 5], "step": 1, "fns": [{"f": "-(x-1)*(x-5)", "label": "y = −(x − 1)(x − 5)"}], "pts": [[1, 0, "(1, 0)"], [5, 0, "(5, 0)"], [0, -5, "(0, −5)"], [3, 4, "(3, 4)"]]},
  "q6d": {"x": [-5, 5], "y": [-5, 5], "step": 1, "fns": [{"f": "1/x", "label": "y = 1/x"}], "lines": [{"x": 0}, {"y": 0}],
          "pts": [[1, 1, "(1, 1)"], [-1, -1, "(−1, −1)"]], "keys": "points such as (1, 1) and (−1, −1), one on each branch"},
  "q6e": {"x": [-4, 4], "y": [-1, 9], "step": 1, "fns": [{"f": "Math.pow(2,x)", "label": "y = 2ˣ"}], "lines": [{"y": 0}], "pts": [[0, 1, "(0, 1)"], [1, 2, "(1, 2)"]],
          "keys": "where it meets the y-axis, and one more point such as (1, 2)"},
  "q6f": {"x": [-5, 5], "y": [-3, 7], "step": 1, "fns": [{"f": "1/x+2", "label": "y = 1/x + 2"}], "lines": [{"x": 0}, {"y": 2}],
          "pts": [[-0.5, 0, "(−½, 0)"], [1, 3, "(1, 3)"]], "keys": "where it meets the x-axis, and a point on the other branch such as (1, 3)"}},
 "sections": [
  {"id": "notation", "tab": "Function notation", "title": "Function notation",
   "note": {"text": "$f(x)=3x-2$ means \"$f$ multiplies by 3 and then subtracts 2\". $f(4)$ is the output when the input is 4. IB also writes $f:x\\mapsto3x-2$."},
   "examples": [{"q": "$f(x)=x^2-2x$. Find $f(-3)$ and $f(2a)$.",
     "rows": [["f(-3)=9+6=15", "brackets round $-3$"],
              ["f(2a)=(2a)^2-2(2a)=4a^2-4a", "replace every $x$ with $2a$"]]}],
   "qs": [
    {"stem": "$f(x)=3x-2$ and $g(x)=x^2-2x$. Find", "calc": False,
     "hint": "Replace every $x$ with the input, in brackets. For (g) and (h), solve the equation.",
     "parts": [
      {"l": "a", "q": "$f(4)$", "t": "num", "a": "10", "show": "10"},
      {"l": "b", "q": "$f(-1)$", "t": "num", "a": "-5", "show": "-5"},
      {"l": "c", "q": "$g(-3)$", "t": "num", "a": "15", "show": "15"},
      {"l": "d", "q": "$g\\left(\\tfrac12\\right)$", "t": "num", "a": "-3/4", "show": "-\\tfrac34"},
      {"l": "e", "q": "$f(a+1)$", "t": "expr", "a": "3a+1", "vars": ["a"], "show": "3a+1"},
      {"l": "f", "q": "$g(2x)$", "t": "expr", "a": "4x^2-4x", "show": "4x^2-4x"},
      {"l": "g", "q": "$x$ if $f(x)=7$", "t": "num", "a": "3", "show": "3"},
      {"l": "h", "q": "$x$ if $g(x)=3$", "t": "list", "a": ["3", "-1"], "show": "3,\\ -1", "web": LIST}]}]},
  {"id": "domain", "tab": "Domain and range", "title": "Domain and range",
   "note": {"text": "The domain is the set of allowed inputs ($x$-values). The range is the set of outputs ($y$-values). You cannot divide by zero or take the square root of a negative number. A sketch is the quickest way to find a range."},
   "examples": [{"q": "$f(x)=\\sqrt{x-2}$. Find the domain and range.",
     "rows": [["x-2\\geqslant0\\Rightarrow x\\geqslant2", "the domain"],
              ["f(x)\\geqslant0", "square roots are never negative"]]}],
   "qs": [
    {"stem": "State the largest possible domain and the range.", "calc": False,
     "hint": "Look for square roots and division. For (c) and (d), sketch the parabola: the range starts at the vertex.",
     "web": "Type domains and ranges like x >= 2, f(x) >= 0 or x != −3.",
     "parts": [
      {"l": "a", "q": "$f(x)=\\sqrt{x-2}$: domain", "t": "ineq", "a": "x>=2", "show": "x\\geqslant2"},
      {"l": "a", "q": "range", "t": "ineq", "a": "y>=0", "show": "f(x)\\geqslant0"},
      {"l": "b", "q": "$f(x)=\\dfrac{1}{x+3}$: domain", "t": "ineq", "a": "x!=-3", "show": "x\\neq-3"},
      {"l": "b", "q": "range", "t": "ineq", "a": "y!=0", "show": "f(x)\\neq0"},
      {"l": "c", "q": "$f(x)=x^2+1$: domain", "t": "choice", "opts": ["All real numbers", "x ⩾ 1", "x ⩾ 0"], "a": 0, "show": "x\\in\\mathbb{R}"},
      {"l": "c", "q": "range", "t": "ineq", "a": "y>=1", "show": "f(x)\\geqslant1"},
      {"l": "d", "q": "$f(x)=(x-4)^2-3$: domain", "t": "choice", "opts": ["All real numbers", "x ⩾ 4", "x ⩾ −3"], "a": 0, "show": "x\\in\\mathbb{R}"},
      {"l": "d", "q": "range", "t": "ineq", "a": "y>=-3", "show": "f(x)\\geqslant-3"}]},
    {"stem": "Find the range of", "calc": False, "hint": "Sketch the graph over the given domain. In (b) the lowest value is at $x=0$, not at an end.",
     "parts": [
      {"l": "a", "q": "$f(x)=2x+1$, $-1\\leqslant x\\leqslant3$", "t": "ineq", "a": "-1<=y<=7", "show": "-1\\leqslant f(x)\\leqslant7"},
      {"l": "b", "q": "$f(x)=x^2$, $-2\\leqslant x\\leqslant3$", "t": "ineq", "a": "0<=y<=9", "show": "0\\leqslant f(x)\\leqslant9",
       "hint": "$x=0$ is in the domain, so the smallest value is $0$, not $f(-2)=4$."}]}]},
  {"id": "composite", "tab": "Composite and inverse", "title": "Composite and inverse functions",
   "note": {"text": "$(f\\circ g)(x)=f\\bigl(g(x)\\bigr)$: apply $g$ first, then $f$. To find $f^{-1}$: write $y=f(x)$, make $x$ the subject, then swap $x$ and $y$. The graph of $f^{-1}$ is the reflection of the graph of $f$ in $y=x$."},
   "examples": [{"q": "$f(x)=2x+1$ and $g(x)=x^2$. Find $(f\\circ g)(x)$, $(g\\circ f)(x)$ and $f^{-1}(x)$.",
     "rows": [["(f\\circ g)(x)=2x^2+1,\\quad (g\\circ f)(x)=(2x+1)^2", ""],
              ["y=2x+1\\Rightarrow x=\\dfrac{y-1}{2}", "make $x$ the subject"],
              ["f^{-1}(x)=\\dfrac{x-1}{2}", "swap $x$ and $y$"]]}],
   "qs": [
    {"stem": "$f(x)=3x-1$ and $g(x)=x^2+2$. Find", "calc": False, "hint": "Work from the inside out. $(f\\circ f)(x)=3(3x-1)-1$.",
     "parts": [
      {"l": "a", "q": "$(f\\circ g)(2)$", "t": "num", "a": "17", "show": "17"},
      {"l": "b", "q": "$(g\\circ f)(2)$", "t": "num", "a": "27", "show": "27"},
      {"l": "c", "q": "$(f\\circ g)(x)$", "t": "expr", "a": "3x^2+5", "show": "3x^2+5"},
      {"l": "d", "q": "$(g\\circ f)(x)$", "t": "expr", "a": "9x^2-6x+3", "show": "9x^2-6x+3"},
      {"l": "e", "q": "$f^{-1}(x)$", "t": "expr", "a": "(x+1)/3", "show": "\\dfrac{x+1}{3}", "hints": [{"e": "1/(3x-1)", "msg": "That is $\\dfrac{1}{f(x)}$, not the inverse. Make $x$ the subject of $y=3x-1$."}]},
      {"l": "f", "q": "$(f\\circ f)(x)$", "t": "expr", "a": "9x-4", "show": "9x-4"}]},
    {"stem": "Find the inverse of each function.", "calc": False, "hint": "Write $y=f(x)$, make $x$ the subject, swap $x$ and $y$. For (c), clear the fraction, collect the $x$ terms and factorise.",
     "parts": [
      {"l": "a", "q": "$f(x)=\\dfrac{x+4}{3}$", "t": "expr", "a": "3x-4", "show": "3x-4"},
      {"l": "b", "q": "$f(x)=5-2x$", "t": "expr", "a": "(5-x)/2", "show": "\\dfrac{5-x}{2}"},
      {"l": "c", "q": "$f(x)=\\dfrac{2x+1}{x-3}$", "t": "expr", "a": "(3x+1)/(x-2)", "show": "\\dfrac{3x+1}{x-2}", "dom": [-3, 1.5]}]}]},
  {"id": "graphs", "tab": "Key graphs", "title": "Key graphs and using a GDC",
   "note": {"text": "For a sketch, show the shape and label the intercepts with the axes, any vertex or turning point, and any asymptotes. "
                    "$y=\\dfrac1x$: asymptotes $x=0$ and $y=0$. $y=a^x$ ($a>1$): passes through $(0,\\ 1)$, asymptote $y=0$. "
                    "On a GDC, use the zero, maximum/minimum and intersect tools. Write down coordinates to 3 s.f.",
            "after": GRAPH},
   "examples": [{"q": "Sketch $y=x^2-2x-3$.",
     "rows": [["y=(x-3)(x+1)", "factorise"],
              ["x\\text{-intercepts }-1\\text{ and }3;\\ y\\text{-intercept }-3", ""],
              ["\\text{vertex at }x=1:\\ (1,\\ -4)", "halfway between the roots"]], "graph": "ex"}],
   "qs": [
    {"stem": "Sketch, labelling the key features.", "calc": False,
     "hint": "Find where each graph meets the axes ($x=0$ and $y=0$), any vertex, and any asymptotes. Then plot a few more points to show the shape.",
     "parts": [
      {"l": "a", "q": "Sketch $y=2x-4$", "t": "graph", "g": "q6a", "show": "\\text{intercepts }(2,0),\\ (0,-4)"},
      {"l": "b", "q": "Sketch $y=x^2-2x-3$", "t": "graph", "g": "q6b", "show": "(-1,0),\\ (3,0),\\ (0,-3);\\ \\text{vertex }(1,-4)"},
      {"l": "c", "q": "Sketch $y=-(x-1)(x-5)$", "t": "graph", "g": "q6c", "show": "\\cap\\text{-shape};\\ (1,0),\\ (5,0),\\ (0,-5);\\ \\text{vertex }(3,4)"},
      {"l": "d", "q": "Sketch $y=\\dfrac1x$", "t": "graph", "g": "q6d", "show": "\\text{asymptotes }x=0,\\ y=0"},
      {"l": "d", "q": "Write down the equations of the asymptotes.", **asym("0", "0")},
      {"l": "e", "q": "Sketch $y=2^x$", "t": "graph", "g": "q6e", "show": "(0,1);\\ \\text{asymptote }y=0"},
      {"l": "e", "q": "Write down the equation of the asymptote.", "t": "line", "a": "y=0", "show": "y=0"},
      {"l": "f", "q": "Sketch $y=\\dfrac1x+2$", "t": "graph", "g": "q6f", "show": "\\text{asymptotes }x=0,\\ y=2;\\ x\\text{-intercept }-\\tfrac12"},
      {"l": "f", "q": "Write down the equations of the asymptotes.", **asym("0", "2")}]},
    {"stem": None, "calc": True, "hint": GRAPH + " For (b), graph $y=e^x$ and $y=3-x^2$ and find both intersections.",
     "parts": [
      {"l": "a", "q": "Find the coordinates of the minimum point of $y=x^3-3x+1$ for $x>0$.", "t": "point", "a": "(1, -1)", "show": "(1,\\ -1)"},
      {"l": "b", "q": "Solve $e^x=3-x^2$.", "t": "list", "a": ["-1.67723", "0.834487"], "show": "-1.68,\\ 0.834", "web": LIST}]}]},
  {"id": "transformations", "tab": "Transformations", "title": "Transformations of graphs",
   "note": {"text": "$f(x)+a$: up $a$. $f(x+a)$: left $a$. $af(x)$: vertical stretch, scale factor $a$. $f(ax)$: horizontal stretch, scale factor $\\tfrac1a$. "
                    "$-f(x)$: reflection in the $x$-axis. $f(-x)$: reflection in the $y$-axis. Changes inside the bracket affect $x$ and work \"the opposite way\"."},
   "examples": [{"q": "Describe how $y=(x-3)^2+2$ is related to $y=x^2$.",
     "rows": [["\\text{translation }\\begin{pmatrix}3\\\\2\\end{pmatrix}", "$x-3$: right 3; $+2$: up 2"],
              ["\\text{vertex }(3,\\ 2)", "the vertex of $y=x^2$ is $(0,\\ 0)$"]]}],
   "qs": [
    {"stem": "Describe the transformation that maps $y=x^2$ onto", "calc": False, "hint": "Outside the bracket acts on $y$; inside the bracket acts on $x$ the opposite way.",
     "parts": [
      {"l": "a", "q": "$y=x^2-5$", "t": "choice", "opts": TRANS_OPTS, "a": 0, "show": "\\text{down 5}"},
      {"l": "b", "q": "$y=(x+2)^2$", "t": "choice", "opts": TRANS_OPTS, "a": 1, "show": "\\text{left 2}"},
      {"l": "c", "q": "$y=3x^2$", "t": "choice", "opts": TRANS_OPTS, "a": 3, "show": "\\text{vertical stretch, s.f. }3"},
      {"l": "d", "q": "$y=(2x)^2$", "t": "choice", "opts": TRANS_OPTS, "a": 4, "show": "\\text{horizontal stretch, s.f. }\\tfrac12"},
      {"l": "e", "q": "$y=-x^2$", "t": "choice", "opts": TRANS_OPTS, "a": 5, "show": "\\text{reflection in the }x\\text{-axis}"},
      {"l": "f", "q": "$y=(x-1)^2+4$", "t": "choice", "opts": TRANS_OPTS, "a": 6, "show": "\\text{translation }\\begin{pmatrix}1\\\\4\\end{pmatrix}"}]},
    {"stem": "The point $(2,\\ 5)$ lies on $y=f(x)$. Find its image on", "calc": False,
     "hint": "Changes outside the bracket act on the $y$-coordinate; changes inside act on the $x$-coordinate the opposite way.",
     "parts": [
      {"l": "a", "q": "$y=f(x)+3$", "t": "point", "a": "(2, 8)", "show": "(2,\\ 8)"},
      {"l": "b", "q": "$y=f(x-1)$", "t": "point", "a": "(3, 5)", "show": "(3,\\ 5)"},
      {"l": "c", "q": "$y=2f(x)$", "t": "point", "a": "(2, 10)", "show": "(2,\\ 10)"},
      {"l": "d", "q": "$y=f(2x)$", "t": "point", "a": "(1, 5)", "show": "(1,\\ 5)"},
      {"l": "e", "q": "$y=-f(x)$", "t": "point", "a": "(2, -5)", "show": "(2,\\ -5)"},
      {"l": "f", "q": "$y=f(-x)$", "t": "point", "a": "(-2, 5)", "show": "(-2,\\ 5)"}]}]},
  {"id": "exam", "tab": "IB style", "title": "IB-style questions",
   "note": {"text": "Questions 10–11 are Section A (short) and question 12 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 10, "stem": "$f(x)=2x-3$ and $g(x)=x^2+1$.", "calc": False, "hint": "$(g\\circ f)(2)=g(f(2))=g(1)$. $(f\\circ g)(x)=2(x^2+1)-3$.",
     "parts": [
      {"l": "a", "q": "Find $(g\\circ f)(2)$.", "t": "num", "a": "2", "show": "g(1)=2", "marks": 2},
      {"l": "b", "q": "Find $(f\\circ g)(x)$.", "t": "expr", "a": "2x^2-1", "show": "2x^2-1", "marks": 2},
      {"l": "c", "q": "Find $f^{-1}(x)$.", "t": "expr", "a": "(x+3)/2", "show": "\\dfrac{x+3}{2}", "marks": 2},
      {"l": "d", "q": "Solve $(f\\circ g)(x)=7$.", "t": "list", "a": ["2", "-2"], "show": "x=\\pm2", "marks": 2, "web": LIST}]},
    {"stem": "The graph of $y=x^2$ is translated 3 units to the right, then stretched vertically by scale factor 2, then translated 5 units down.", "calc": False,
     "hint": "Right 3: $(x-3)^2$. Stretch: $2(x-3)^2$. Down 5: $2(x-3)^2-5$.",
     "parts": [
      {"l": "a", "q": "Write down the equation of the new graph in the form $y=a(x-h)^2+k$.", "t": "expr", "a": "2(x-3)^2-5", "show": "y=2(x-3)^2-5", "form": VERTEX, "marks": 3},
      {"l": "b", "q": "Write down the coordinates of its vertex.", "t": "point", "a": "(3, -5)", "show": "(3,\\ -5)", "marks": 1}]},
    {"stem": "$f(x)=x^2-6x+5$, $x\\geqslant3$.", "calc": False,
     "hint": "Complete the square: $(x-3)^2-4$. For (e), $(2x+1-3)^2-4=0$ gives $2x+1=1$ or $5$; but $g(x)$ must be in the domain of $f$ ($\\geqslant3$).",
     "parts": [
      {"l": "a", "q": "Write $f(x)$ in the form $(x-h)^2+k$.", "t": "expr", "a": "(x-3)^2-4", "show": "(x-3)^2-4", "form": VERTEX, "marks": 2},
      {"l": "b", "q": "Write down the range of $f$.", "t": "ineq", "a": "y>=-4", "show": "f(x)\\geqslant-4", "marks": 1},
      {"l": "c", "q": "Find $f^{-1}(x)$.", "t": "expr", "a": "3+sqrt(x+4)", "show": "3+\\sqrt{x+4}", "dom": [-3.5, 5], "marks": 3},
      {"l": "c", "q": "State its domain.", "t": "ineq", "a": "x>=-4", "show": "x\\geqslant-4", "marks": 1},
      {"l": "d", "q": "Explain why the domain of $f$ was restricted to $x\\geqslant3$.", "t": "self", "marks": 1, "show": "So that $f$ is one-to-one (the right-hand half of the parabola), and an inverse exists."},
      {"l": "e", "q": "$g(x)=2x+1$. Solve $(f\\circ g)(x)=0$.", "t": "list", "a": ["2"], "show": "2x+1=1\\text{ or }5;\\ x=2\\text{ only}", "marks": 3,
       "reject": {"0": "$x=0$ gives $g(0)=1$, which is not in the domain of $f$ ($x\\geqslant3$). Reject it."}},
      {"l": "e", "q": "Explain why only one solution is valid.", "t": "self", "marks": 1, "show": "$g(x)$ must be in the domain of $f$, so $2x+1\\geqslant3$. $x=0$ gives $g(0)=1<3$, so only $x=2$ works."}]}]}
 ]},
# ================================================================ B9
{
 "id": "B9", "file": "booklets/B9-trigonometry-mensuration.js", "pdf": "pdfs/IB-Bridging-B9-trigonometry-and-mensuration.pdf", "name": "Trigonometry and mensuration",
 "keys": ["x2", "pow", "sqrt", "frac", "pi", "br", "pm"],
 "sections": [
  {"id": "righttri", "tab": "Right-angled triangles", "title": "Right-angled triangles",
   "note": {"text": "$\\sin\\theta=\\dfrac{\\text{opp}}{\\text{hyp}}$, $\\cos\\theta=\\dfrac{\\text{adj}}{\\text{hyp}}$, $\\tan\\theta=\\dfrac{\\text{opp}}{\\text{adj}}$. Pythagoras: $a^2+b^2=c^2$, where $c$ is the hypotenuse. "
                    "Label the sides relative to the angle, choose the ratio that links what you know to what you want, and check your calculator is in degrees.",
            "after": MODE},
   "examples": [{"q": "A 6 m ladder makes an angle of $70^\\circ$ with the ground. How high up the wall does it reach?",
     "rows": [["h=6\\sin70^\\circ", "we have the hypotenuse and want the opposite side"],
              ["=5.64\\text{ m}", ""]]},
    {"q": "Find the length of the longest diagonal of a $4\\times3\\times12$ cuboid.",
     "rows": [["\\text{base diagonal}=\\sqrt{4^2+3^2}=5", ""],
              ["\\text{longest diagonal}=\\sqrt{5^2+12^2}=13", ""]]}],
   "qs": [
    {"stem": "In each right-angled triangle, find the required side or angle.", "calc": True, "hint": "Label opp, adj and hyp from the angle. Use $\\sin^{-1}$ to find an angle.", "web": "Give answers to 3 s.f.",
     "parts": [
      {"l": "a", "q": "The two shorter sides are 5 and 12. Find the hypotenuse.", "t": "num", "a": "13", "show": "13"},
      {"l": "b", "q": "The hypotenuse is 10 and one angle is $35^\\circ$. Find the side opposite this angle.", "t": "num", "a": "10sin(35pi/180)", "show": "5.74"},
      {"l": "c", "q": "The side adjacent to an angle of $52^\\circ$ is 8. Find the opposite side.", "t": "num", "a": "8tan(52pi/180)", "show": "10.2"},
      {"l": "d", "q": "The side opposite angle $\\theta$ is 7 and the hypotenuse is 11. Find $\\theta$.", "t": "num", "a": "39.5212", "show": "39.5^\\circ", "chk": degrees(asin(7 / 11)), "tol": 1e-3}]},
    {"stem": None, "calc": True, "hint": "$\\tan28^\\circ=\\dfrac{h}{40}$.",
     "parts": [{"l": "", "q": "From a point 40 m from the base of a tower, the angle of elevation of the top is $28^\\circ$. Find the height of the tower.", "t": "num", "a": "40tan(28pi/180)", "show": "21.3\\text{ m}"}]},
    {"stem": None, "calc": True, "hint": "Use the triangle with the height 12 and the base diagonal 5 from the worked example: $\\tan\\theta=\\tfrac{12}{5}$.",
     "parts": [{"l": "", "q": "For the $4\\times3\\times12$ cuboid in the worked example, where 12 is the height, find the angle between the longest diagonal and the base.", "t": "num", "a": "67.3801",
                "show": "\\tan\\theta=\\tfrac{12}{5};\\ 67.4^\\circ", "chk": degrees(atan(2.4)), "tol": 1e-3, "web": DEG}]}]},
  {"id": "exact", "tab": "Exact values", "title": "Exact values",
   "note": {"text": "These are not in the formula booklet. They come from half an equilateral triangle with sides 2, 1, $\\sqrt3$, and from a right isosceles triangle with sides 1, 1, $\\sqrt2$.",
            "laws": ["\\sin30^\\circ=\\tfrac12\\quad \\sin45^\\circ=\\tfrac{\\sqrt2}{2}\\quad \\sin60^\\circ=\\tfrac{\\sqrt3}{2}",
                     "\\cos30^\\circ=\\tfrac{\\sqrt3}{2}\\quad \\cos45^\\circ=\\tfrac{\\sqrt2}{2}\\quad \\cos60^\\circ=\\tfrac12",
                     "\\tan30^\\circ=\\tfrac{1}{\\sqrt3}\\quad \\tan45^\\circ=1\\quad \\tan60^\\circ=\\sqrt3"]},
   "examples": [{"q": "Find the exact value of $\\cos^2 30^\\circ+\\tan45^\\circ$.",
     "rows": [["\\left(\\tfrac{\\sqrt3}{2}\\right)^2+1", "from the table"],
              ["=\\tfrac34+1=\\tfrac74", ""]]}],
   "qs": [
    {"stem": "Find the exact value of", "calc": False, "hint": "Replace each ratio with its exact value from the table, then simplify.",
     "parts": [
      {"l": "a", "q": "$\\sin30^\\circ+\\cos60^\\circ$", "t": "num", "a": "1", "show": "1"},
      {"l": "b", "q": "$\\tan45^\\circ-\\sin^260^\\circ$", "t": "num", "a": "1/4", "show": "\\tfrac14"},
      {"l": "c", "q": "$4\\cos30^\\circ\\tan60^\\circ$", "t": "num", "a": "6", "show": "6"},
      {"l": "d", "q": "$\\dfrac{\\sin45^\\circ}{\\cos45^\\circ}$", "t": "num", "a": "1", "show": "1"}]},
    {"stem": None, "calc": False, "hint": "The side opposite $30^\\circ$ is $8\\sin30^\\circ$; the other side is $8\\cos30^\\circ$.",
     "parts": [{"l": "", "q": "A right-angled triangle has hypotenuse 8 and an angle of $30^\\circ$. Find the exact lengths of the other two sides.", "t": "list", "a": ["4", "4sqrt(3)"], "exact": True,
                "show": "4\\text{ and }4\\sqrt3", "web": "Type both, e.g. 3, 3√3."}]}]},
  {"id": "nonright", "tab": "Sine and cosine rules", "title": "Triangles without a right angle",
   "note": {"text": "From the formula booklet:", "laws": ["\\dfrac{a}{\\sin A}=\\dfrac{b}{\\sin B}=\\dfrac{c}{\\sin C}\\qquad c^2=a^2+b^2-2ab\\cos C\\qquad \\text{area}=\\tfrac12ab\\sin C"],
            "after": "Use the cosine rule when you know two sides and the angle between them, or all three sides. Otherwise use the sine rule."},
   "examples": [{"q": "$a=7$, $b=5$ and $C=40^\\circ$. Find $c$ and the area.",
     "rows": [["c^2=49+25-70\\cos40^\\circ=20.38", "two sides and the angle between them"],
              ["c=4.51", ""],
              ["\\text{area}=\\tfrac12\\times7\\times5\\times\\sin40^\\circ=11.2", ""]]}],
   "qs": [
    {"stem": "In triangle $ABC$,", "calc": True, "hint": "(a) Sine rule: $b=\\dfrac{12\\sin67^\\circ}{\\sin48^\\circ}$. (b) Cosine rule for $c$. (c) The largest angle is opposite 9.",
     "parts": [
      {"l": "a", "q": "$A=48^\\circ$, $B=67^\\circ$ and $a=12$. Find $b$.", "t": "num", "a": "14.8639", "show": "14.9", "chk": 12 * sin(radians(67)) / sin(radians(48)), "tol": 1e-3},
      {"l": "b", "q": "$a=8$, $b=11$ and $C=110^\\circ$. Find $c$.", "t": "num", "a": "15.6587", "show": "15.7", "chk": sqrt(64 + 121 - 176 * cos(radians(110))), "tol": 1e-3},
      {"l": "b", "q": "Find the area of the triangle.", "t": "num", "a": "41.3465", "show": "41.3", "chk": 44 * sin(radians(110)), "tol": 1e-3},
      {"l": "c", "q": "The sides are 5, 7 and 9. Find the largest angle.", "t": "num", "a": "95.7392", "show": "\\cos\\theta=-0.1;\\ 95.7^\\circ", "chk": degrees(acos(-0.1)), "tol": 1e-3, "web": DEG}]}]},
  {"id": "bearings", "tab": "Bearings", "title": "Bearings",
   "note": {"text": "Bearings are measured clockwise from north and written with three figures, such as $065^\\circ$. The back bearing differs by $180^\\circ$. Draw a north line at every point."},
   "examples": [{"q": "A boat sails 10 km on a bearing of $120^\\circ$. How far east and how far south of its start is it?",
     "rows": [["\\text{angle from the south line}=180^\\circ-120^\\circ=60^\\circ", "draw the north–south line"],
              ["\\text{east: }10\\sin60^\\circ=8.66\\text{ km}", ""],
              ["\\text{south: }10\\cos60^\\circ=5\\text{ km}", ""]]}],
   "qs": [
    {"stem": None, "calc": True,
     "hint": "(a) Add $180^\\circ$. (b) East $=12\\sin50^\\circ$, north $=12\\cos50^\\circ$. (c) At $B$, the back bearing to $A$ is $220^\\circ$, so angle $ABC=220^\\circ-130^\\circ$. Then Pythagoras, and the angle at $A$ is $\\tan^{-1}\\tfrac58$.",
     "parts": [
      {"l": "a", "q": "The bearing of $B$ from $A$ is $065^\\circ$. Find the bearing of $A$ from $B$.", "t": "num", "a": "245", "show": "245^\\circ"},
      {"l": "b", "q": "A ship sails 12 km on a bearing of $050^\\circ$. How far east has it travelled?", "t": "num", "a": "12sin(50pi/180)", "show": "9.19\\text{ km}"},
      {"l": "b", "q": "How far north has it travelled?", "t": "num", "a": "12cos(50pi/180)", "show": "7.71\\text{ km}"},
      {"l": "c", "q": "$B$ is 8 km from $A$ on a bearing of $040^\\circ$. $C$ is 5 km from $B$ on a bearing of $130^\\circ$. Show that angle $ABC=90^\\circ$.", "t": "self",
       "show": "The bearing of $A$ from $B$ is $220^\\circ$. Angle $ABC=220^\\circ-130^\\circ=90^\\circ$."},
      {"l": "c", "q": "Find the distance of $C$ from $A$.", "t": "num", "a": "sqrt(89)", "show": "\\sqrt{89}=9.43\\text{ km}"},
      {"l": "c", "q": "Find the bearing of $C$ from $A$.", "t": "num", "a": "72.0054", "show": "040^\\circ+32.0^\\circ=072^\\circ", "chk": 40 + degrees(atan(5 / 8)), "tol": 1e-3, "web": "Give the bearing in degrees."}]}]},
  {"id": "sectors", "tab": "Arcs and sectors", "title": "Arcs and sectors",
   "note": {"text": "For a sector with angle $\\theta^\\circ$: arc length $=\\dfrac{\\theta}{360}\\times2\\pi r$, and area $=\\dfrac{\\theta}{360}\\times\\pi r^2$. In IB you will mostly use radians, where these become $l=r\\theta$ and $A=\\tfrac12r^2\\theta$."},
   "examples": [{"q": "A sector has radius 10 cm and angle $72^\\circ$. Find its arc length and area.",
     "rows": [["\\text{arc}=\\tfrac{72}{360}\\times2\\pi(10)=4\\pi=12.6\\text{ cm}", "$\\tfrac{72}{360}=\\tfrac15$ of the circle"],
              ["\\text{area}=\\tfrac{72}{360}\\times\\pi(10^2)=20\\pi=62.8\\text{ cm}^2", ""]]}],
   "qs": [
    {"stem": "A sector has radius 6 cm and angle $50^\\circ$. Find", "calc": True, "hint": "The fraction of the circle is $\\tfrac{50}{360}$. The perimeter is the arc plus two radii.",
     "parts": [
      {"l": "a", "q": "the arc length", "t": "num", "a": "50/360*2pi*6", "show": "5.24\\text{ cm}"},
      {"l": "b", "q": "the area", "t": "num", "a": "50/360*pi*36", "show": "15.7\\text{ cm}^2"},
      {"l": "c", "q": "the perimeter", "t": "num", "a": "12+50/360*2pi*6", "show": "17.2\\text{ cm}",
       "wrong": [{"v": "50/360*2pi*6", "msg": "That is just the arc. The perimeter also includes the two radii.", "sf": True}]}]}]},
  {"id": "volume", "tab": "Volume and area", "title": "Volume and surface area",
   "note": {"text": "Cylinder $V=\\pi r^2h$; cone $V=\\tfrac13\\pi r^2h$, curved surface $\\pi rl$; sphere $V=\\tfrac43\\pi r^3$, $A=4\\pi r^2$; pyramid $V=\\tfrac13\\times$ base area $\\times h$ (formula booklet). "
                    "For a cone, the slant height is $l=\\sqrt{r^2+h^2}$."},
   "examples": [{"q": "A cone has $r=5$ and $h=12$. Find its volume and total surface area.",
     "rows": [["l=\\sqrt{25+144}=13", ""],
              ["V=\\tfrac13\\pi(25)(12)=100\\pi", ""],
              ["\\text{surface area}=\\pi(25)+\\pi(5)(13)=90\\pi", "base + curved surface"]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "(b) Cylinder plus half a sphere. (c) $\\tfrac43\\pi r^3=500$, so $r^3=\\dfrac{375}{\\pi}$.",
     "parts": [
      {"l": "a", "q": "Find the volume of a sphere of radius 3 cm, in terms of $\\pi$.", "t": "num", "a": "36pi", "exact": True, "show": "36\\pi\\text{ cm}^3", "web": "Type it like 12π or 12pi."},
      {"l": "a", "q": "Find its surface area, in terms of $\\pi$.", "t": "num", "a": "36pi", "exact": True, "show": "36\\pi\\text{ cm}^2"},
      {"l": "b", "q": "A solid is a cylinder of radius 4 cm and height 10 cm, with a hemisphere on top. Find its volume.", "t": "num", "a": "160pi+128pi/3", "show": "637\\text{ cm}^3"},
      {"l": "c", "q": "A sphere has volume 500 cm³. Find its radius.", "t": "num", "a": "4.92373", "show": "4.92\\text{ cm}", "chk": (375 / pi) ** (1 / 3), "tol": 1e-4}]}]},
  {"id": "exam", "tab": "IB style", "title": "IB-style questions",
   "note": {"text": "Questions 10–11 are Section A (short) and question 12 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 10, "stem": "In triangle $ABC$, $AB=9$ cm, $AC=12$ cm and angle $BAC=75^\\circ$.", "calc": True,
     "hint": "(a) Cosine rule. (b) $\\tfrac12(9)(12)\\sin75^\\circ$. (c) Sine rule with your unrounded $BC$; angle $ABC$ is opposite $AC$.",
     "parts": [
      {"l": "a", "q": "Find $BC$.", "t": "num", "a": "13.0037", "show": "13.0\\text{ cm}", "marks": 2, "chk": sqrt(81 + 144 - 216 * cos(radians(75))), "tol": 1e-3},
      {"l": "b", "q": "Find the area of the triangle.", "t": "num", "a": "52.16", "show": "52.2\\text{ cm}^2", "marks": 2, "chk": 54 * sin(radians(75)), "tol": 1e-3},
      {"l": "c", "q": "Find angle $ABC$.", "t": "num", "a": "63.0463", "show": "63.0^\\circ", "marks": 2, "chk": degrees(asin(12 * sin(radians(75)) / 13.0036566)), "tol": 1e-3, "web": DEG}]},
    {"stem": "A cone has height twice its radius and a volume of 1000 cm³.", "calc": True,
     "hint": "$h=2r$, so $V=\\tfrac13\\pi r^2(2r)=\\tfrac23\\pi r^3=1000$. Then $l=\\sqrt{r^2+(2r)^2}=r\\sqrt5$.",
     "parts": [
      {"l": "a", "q": "Find the radius.", "t": "num", "a": "7.81593", "show": "\\tfrac23\\pi r^3=1000;\\ r=7.82\\text{ cm}", "marks": 3, "chk": (1500 / pi) ** (1 / 3), "tol": 1e-4},
      {"l": "b", "q": "Find the curved surface area.", "t": "num", "a": "429.137", "show": "l=r\\sqrt5=17.5;\\ 429\\text{ cm}^2", "marks": 3, "chk": pi * sqrt(5) * (1500 / pi) ** (2 / 3), "tol": 1e-2}]},
    {"stem": "A pyramid $VABCD$ has a square base $ABCD$ of side 6 cm. The apex $V$ is 8 cm vertically above $M$, the centre of the base.", "calc": True,
     "hint": "$AM$ is half the diagonal of the base. Triangle $VMA$ has a right angle at $M$. For (e), each triangular face has height $\\sqrt{8^2+3^2}=\\sqrt{73}$.",
     "parts": [
      {"l": "a", "q": "Find the volume of the pyramid.", "t": "num", "a": "96", "show": "96\\text{ cm}^3", "marks": 2},
      {"l": "b", "q": "Find the exact length $AM$.", "t": "num", "a": "3sqrt(2)", "exact": True, "show": "3\\sqrt2\\text{ cm}", "marks": 2},
      {"l": "c", "q": "Find $VA$.", "t": "num", "a": "sqrt(82)", "show": "\\sqrt{82}=9.06\\text{ cm}", "marks": 2},
      {"l": "d", "q": "Find the angle between $VA$ and the base.", "t": "num", "a": "62.0616", "show": "\\tan\\theta=\\tfrac{8}{3\\sqrt2};\\ 62.1^\\circ", "marks": 2,
       "chk": degrees(atan(8 / (3 * sqrt(2)))), "tol": 1e-3, "web": DEG},
      {"l": "e", "q": "Find the total surface area of the pyramid.", "t": "num", "a": "36+12sqrt(73)", "show": "36+12\\sqrt{73}=139\\text{ cm}^2", "marks": 4}]}]}
 ]},
]
