r"""0580 Extended booklets 16-17 (Graphs and functions), from the department's revision PDFs."""
from math import sqrt
from common import choice, LIST, ONEFRAC, ONEFRAC_MSG, COMPSQ, COMPSQ_MSG, EXPANDED, EXP_MSG

EXPD = {"form": {"re": EXPANDED, "msg": EXP_MSG}}
ONE = {"form": {"re": ONEFRAC, "msg": ONEFRAC_MSG}}
CSQ = {"form": {"re": COMPSQ, "msg": COMPSQ_MSG}}
PTS = "Type the points like (0, 0), (2, -4)."


def which_max(p1, p2, a):
    return {"t": "choice", "opts": [p1, p2], "a": a, "show": "\\text{maximum at }" + [p1, p2][a].replace('−', '-')}


BOOKLETS = [
# ================================================================ 16
{
 "id": "16", "file": "booklets/16-differentiation.js", "pdf": "pdfs/0580-16-differentiation.pdf", "name": "Differentiation",
 "keys": ["x2", "pow", "frac", "br", "pm"],
 "graphs": {
  "q7c": {"x": [-1, 5], "y": [-4, 6], "step": 1, "fns": [{"f": "x*x*x-6*x*x+9*x", "label": "y = x³ − 6x² + 9x"}],
          "pts": [[0, 0, "(0, 0)"], [1, 4, "(1, 4)"], [3, 0, "(3, 0)"]], "keys": "the turning points and where it meets the axes"},
 },
 "sections": [
  {"id": "differentiating", "tab": "Differentiating", "title": "Differentiating",
   "note": {"text": "If $y=ax^n$, then $\\dfrac{dy}{dx}=anx^{n-1}$. The derivative of a constant is 0. Expand brackets before differentiating."},
   "examples": [{"q": "Find $\\dfrac{dy}{dx}$ when $y=(x+2)(x-5)$.",
     "rows": [["y=x^2-3x-10", "expand first"], ["\\dfrac{dy}{dx}=2x-3", "multiply by the power, then take 1 off the power"]]}],
   "qs": [
    {"stem": "Find $\\dfrac{dy}{dx}$.", "calc": False, "web": "Type it like 6x - 5.", "hint": "Bring the power down to multiply, then reduce the power by 1. A number on its own differentiates to 0. Expand (e) and (f) first.",
     "parts": [
      {"l": "a", "q": "$y=x^4$", "t": "expr", "a": "4x^3", "show": "4x^3"},
      {"l": "b", "q": "$y=3x^2-5x+2$", "t": "expr", "a": "6x-5", "show": "6x-5"},
      {"l": "c", "q": "$y=2x^3+4x^2-7$", "t": "expr", "a": "6x^2+8x", "show": "6x^2+8x"},
      {"l": "d", "q": "$y=5$", "t": "num", "a": "0", "show": "0"},
      {"l": "e", "q": "$y=x(x-3)$", "t": "expr", "a": "2x-3", "show": "2x-3"},
      {"l": "f", "q": "$y=(2x+1)^2$", "t": "expr", "a": "8x+4", "show": "8x+4", "hint": "$(2x+1)^2=4x^2+4x+1$."}]}]},
  {"id": "tangents", "tab": "Gradients and tangents", "title": "Gradients and tangents",
   "note": {"text": "The gradient of a curve at a point is the value of $\\dfrac{dy}{dx}$ there. The tangent passes through the point with this gradient: use $y-y_1=m(x-x_1)$."},
   "examples": [{"q": "Find the equation of the tangent to $y=x^3$ at $x=2$.",
     "rows": [["\\dfrac{dy}{dx}=3x^2=12", "gradient at $x=2$"], ["y=8\\text{ when }x=2", "the point is $(2, 8)$"], ["y-8=12(x-2)\\;\\Rightarrow\\;y=12x-16", ""]]}],
   "qs": [
    {"stem": "Find the gradient of the curve at the given point.", "calc": False, "hint": "Differentiate, then substitute the $x$-value.",
     "parts": [
      {"l": "a", "q": "$y=x^2-4x$, $x=3$", "t": "num", "a": "2", "show": "2"},
      {"l": "b", "q": "$y=x^3-2x$, $x=-1$", "t": "num", "a": "1", "show": "1"},
      {"l": "c", "q": "$y=4-x^2$, $(1, 3)$", "t": "num", "a": "-2", "show": "-2"}]},
    {"stem": None, "calc": False, "hint": "Set $\\dfrac{dy}{dx}$ equal to the gradient you want and solve for $x$. Then find $y$ from the curve's equation.",
     "parts": [
      {"l": "a", "q": "Find the coordinates of the point on $y=x^2-6x+1$ where the gradient is 4.", "t": "point", "a": "(5, -4)", "show": "(5,\\ -4)", "web": "Type coordinates like (2, 3)."},
      {"l": "b", "q": "Find the $x$-coordinates of the points on $y=x^3-12x$ where the gradient is 0.", "t": "list", "a": ["2", "-2"], "show": "x=\\pm2", "web": LIST}]},
    {"stem": None, "calc": False, "hint": "The gradient at $x=1$ is $2(1)+3=5$, and the point is $(1, 4)$.",
     "parts": [{"l": "", "q": "Find the equation of the tangent to $y=x^2+3x$ at the point where $x=1$.", "t": "eqn", "a": "y=5x-1", "show": "y=5x-1", "web": "Type it like y = 2x + 3."}]}]},
  {"id": "turning", "tab": "Turning points", "title": "Turning points",
   "note": {"text": "At a turning point $\\dfrac{dy}{dx}=0$. To decide its nature, check the sign of $\\dfrac{dy}{dx}$ on each side, or use $\\dfrac{d^2y}{dx^2}$: positive means a minimum, negative means a maximum."},
   "examples": [{"q": "Find the turning point of $y=x^2-6x+2$ and its nature.",
     "rows": [["\\dfrac{dy}{dx}=2x-6=0\\;\\Rightarrow\\;x=3", ""], ["y=9-18+2=-7", "the point is $(3, -7)$"], ["\\dfrac{d^2y}{dx^2}=2>0", "so it is a minimum"]]}],
   "qs": [
    {"stem": "Find the coordinates of the turning points and determine whether each is a maximum or a minimum.", "calc": False, "web": PTS,
     "hint": "Solve $\\dfrac{dy}{dx}=0$, find $y$ for each $x$, then use $\\dfrac{d^2y}{dx^2}$ (or the shape of the curve) to decide.",
     "parts": [
      {"l": "a", "q": "$y=x^2-8x+3$", "t": "point", "a": "(4, -13)", "show": "(4,\\ -13)"},
      {"l": "a", "q": "Is it a maximum or a minimum?", **choice(["Maximum", "Minimum"], 1)},
      {"l": "b", "q": "$y=x^3-3x^2$", "t": "points", "a": ["(0, 0)", "(2, -4)"], "show": "(0,\\ 0),\\ (2,\\ -4)"},
      {"l": "b", "q": "Which one is the maximum?", **which_max("(0, 0)", "(2, −4)", 0)},
      {"l": "c", "q": "$y=12x-x^3$", "t": "points", "a": ["(2, 16)", "(-2, -16)"], "show": "(2,\\ 16),\\ (-2,\\ -16)"},
      {"l": "c", "q": "Which one is the maximum?", **which_max("(2, 16)", "(−2, −16)", 0)},
      {"l": "d", "q": "$y=2x^3+3x^2-12x+1$", "t": "points", "a": ["(1, -6)", "(-2, 21)"], "show": "(1,\\ -6),\\ (-2,\\ 21)"},
      {"l": "d", "q": "Which one is the maximum?", **which_max("(1, −6)", "(−2, 21)", 1)}]},
    {"stem": "A farmer has 100 m of fencing to make three sides of a rectangular pen against a wall. The width of the pen is $x$ m.", "calc": False,
     "hint": "Two widths and one length use 100 m, so the length is $100-2x$. Then differentiate the area and set it to 0.",
     "parts": [
      {"l": "a", "q": "Show that the area is $A=100x-2x^2$.", "t": "self", "show": "The length is $100-2x$, so $A=x(100-2x)=100x-2x^2$."},
      {"l": "b", "q": "Use differentiation to find the maximum area, in m².", "t": "num", "a": "1250", "show": "100-4x=0,\\ x=25;\\ 1250\\text{ m}^2"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "$y=x^3-6x^2+9x$.", "calc": False, "hint": "$3x^2-12x+9=0$ gives $x^2-4x+3=0$, so $x=1$ or $x=3$.",
     "parts": [
      {"l": "a", "q": "Find $\\dfrac{dy}{dx}$.", "t": "expr", "a": "3x^2-12x+9", "show": "3x^2-12x+9", "marks": 2},
      {"l": "b", "q": "Find the coordinates of the turning points and determine their nature.", "t": "points", "a": ["(1, 4)", "(3, 0)"], "show": "(1,\\ 4)\\text{ max},\\ (3,\\ 0)\\text{ min}", "marks": 4, "web": PTS},
      {"l": "b", "q": "Which one is the maximum?", **which_max("(1, 4)", "(3, 0)", 0)},
      {"l": "c", "q": "Sketch the curve.", "t": "graph", "g": "q7c", "show": "\\text{through }(0,0),\\ \\max(1,4),\\ \\text{touches the }x\\text{-axis at }(3,0)", "marks": 2}]},
    {"stem": None, "calc": False, "hint": "$\\dfrac{dy}{dx}=2x+a=0$ when $x=3$. Then substitute $(3, -2)$ into the curve to find $b$.",
     "parts": [{"l": "", "q": "The curve $y=x^2+ax+b$ has a turning point at $(3, -2)$. Find $a$ and $b$.", "t": "fill", "pieces": [{"tex": "a="}, {"s": 0}, {"tex": "\\quad b="}, {"s": 1}],
                "slots": [{"a": "-6"}, {"a": "7"}], "show": "a=-6,\\ b=7", "marks": 4}]},
    {"stem": "The curve $y=x^3-2x^2$ is given.", "calc": False, "hint": "(a) Gradient $3x^2-4x=4$ at $x=2$; the point is $(2, 0)$. (b) Solve $3x^2-4x=4$.",
     "parts": [
      {"l": "a", "q": "Find the equation of the tangent at the point where $x=2$.", "t": "eqn", "a": "y=4x-8", "show": "y=4x-8", "marks": 4, "web": "Type it like y = 2x + 3."},
      {"l": "b", "q": "Find the coordinates of the other point on the curve where the gradient is the same.", "t": "point", "a": "(-2/3, -32/27)", "show": "3x^2-4x-4=0;\\ \\left(-\\tfrac23,\\ -\\tfrac{32}{27}\\right)", "marks": 3,
       "web": "Type coordinates like (-2/3, 5/9)."}]},
    {"stem": "A ball is thrown upwards. Its height after $t$ seconds is $h=30t-5t^2$ metres.", "calc": False, "hint": "The greatest height is when $\\dfrac{dh}{dt}=0$.",
     "parts": [
      {"l": "a", "q": "Find $\\dfrac{dh}{dt}$.", "t": "expr", "a": "30-10t", "vars": ["t"], "show": "30-10t", "marks": 1},
      {"l": "b", "q": "Find the greatest height of the ball, in metres.", "t": "num", "a": "45", "show": "t=3;\\ 45\\text{ m}", "marks": 3}]}]}]},
# ================================================================ 17
{
 "id": "17", "file": "booklets/17-functions.js", "pdf": "pdfs/0580-17-functions.pdf", "name": "Functions",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ge"],
 "sections": [
  {"id": "notation", "tab": "Function notation", "title": "Function notation",
   "note": {"text": "$f(4)$ means substitute $x=4$ into $f(x)$. The domain is the set of inputs; the range is the set of outputs."},
   "examples": [{"q": "$f(x)=x^2-2x$. Find $f(-3)$, and solve $f(x)=3$.",
     "rows": [["f(-3)=9+6=15", "substitute $x=-3$"], ["x^2-2x-3=0\\;\\Rightarrow\\;(x-3)(x+1)=0", ""], ["x=3\\text{ or }x=-1", ""]]}],
   "qs": [
    {"stem": "$f(x)=3x-5$, $g(x)=\\dfrac{3(x+4)}{5}$, $h(x)=2x^2+3$. Find", "calc": False, "hint": "Substitute the number for $x$. For (d), solve $3x-5=13$.",
     "parts": [
      {"l": "a", "q": "$f(4)$", "t": "num", "a": "7", "show": "7"},
      {"l": "b", "q": "$g(1)$", "t": "num", "a": "3", "show": "3"},
      {"l": "c", "q": "$h(-2)$", "t": "num", "a": "11", "show": "11"},
      {"l": "d", "q": "$x$ when $f(x)=13$", "t": "num", "a": "6", "show": "6"}]},
    {"stem": None, "calc": False, "hint": "(a) The smallest value of $x^2$ is 0 (at $x=0$), and the largest is at $x=3$. (b) Work out $g$ for each input.",
     "parts": [
      {"l": "a", "q": "$f(x)=x^2$ with domain $-2\\leqslant x\\leqslant3$. Find the range of $f$.", "t": "ineq", "a": "0<=f(x)<=9", "show": "0\\leqslant f(x)\\leqslant9", "web": "Type it like 0 <= f(x) <= 9."},
      {"l": "b", "q": "$g(x)=2x-1$ with domain $\\{0, 1, 2, 3\\}$. State the range.", "t": "list", "noX": True, "a": ["-1", "1", "3", "5"], "show": "\\{-1,\\ 1,\\ 3,\\ 5\\}", "web": "Type a set like {1, 2, 3}."}]}]},
  {"id": "inverse", "tab": "Inverse functions", "title": "Inverse functions",
   "note": {"text": "Write $y=f(x)$, make $x$ the subject, then swap $x$ and $y$ to get $f^{-1}(x)$."},
   "examples": [{"q": "Find $f^{-1}(x)$ when $f(x)=\\dfrac{x+5}{2}$.",
     "rows": [["y=\\dfrac{x+5}{2}\\;\\Rightarrow\\;2y=x+5\\;\\Rightarrow\\;x=2y-5", "make $x$ the subject"], ["f^{-1}(x)=2x-5", "swap $x$ and $y$"]]}],
   "qs": [
    {"stem": "Find $f^{-1}(x)$.", "calc": False, "web": "Type it like (x-7)/2.", "hint": "Write $y=\\dots$, rearrange to make $x$ the subject, then swap the letters.",
     "parts": [
      {"l": "a", "q": "$f(x)=2x+7$", "t": "expr", "a": "(x-7)/2", "show": "\\dfrac{x-7}2"},
      {"l": "b", "q": "$f(x)=\\dfrac{x-4}{3}$", "t": "expr", "a": "3x+4", "show": "3x+4"},
      {"l": "c", "q": "$f(x)=5-2x$", "t": "expr", "a": "(5-x)/2", "show": "\\dfrac{5-x}2"},
      {"l": "d", "q": "$f(x)=\\dfrac{3}{x+2}$", "t": "expr", "a": "3/x-2", "show": "\\dfrac3x-2"},
      {"l": "e", "q": "$f(x)=\\sqrt[3]x-1$", "t": "expr", "a": "(x+1)^3", "show": "(x+1)^3"}]}]},
  {"id": "composite", "tab": "Composite functions", "title": "Composite functions",
   "note": {"text": "$gf(x)=g\\big(f(x)\\big)$: apply $f$ first, then $g$. Usually $fg(x)\\neq gf(x)$."},
   "examples": [{"q": "$f(x)=x+4$ and $g(x)=3x^2$. Find $gf(x)$.",
     "rows": [["gf(x)=g(x+4)", "$f$ first"], ["=3(x+4)^2", "then put $x+4$ into $g$"]]}],
   "qs": [
    {"stem": "$f(x)=2x+1$ and $g(x)=x^2-3$. Find", "calc": False, "hint": "For $fg$, work out $g$ first and put the result into $f$. For $gf$, it is the other way round.",
     "parts": [
      {"l": "a", "q": "$fg(2)$", "t": "num", "a": "3", "show": "3"},
      {"l": "b", "q": "$gf(2)$", "t": "num", "a": "22", "show": "22"},
      {"l": "c", "q": "$fg(x)$", "t": "expr", "a": "2x^2-5", **EXPD, "show": "2x^2-5"},
      {"l": "d", "q": "$gf(x)$", "t": "expr", "a": "4x^2+4x-2", "show": "4x^2+4x-2"},
      {"l": "e", "q": "$ff(x)$", "t": "expr", "a": "4x+3", "show": "4x+3"}]},
    {"stem": "$f(x)=\\dfrac2{x-1}$ and $g(x)=2x+3$.", "calc": False, "hint": "$fg(x)=\\dfrac{2}{(2x+3)-1}$; $gf(x)=\\dfrac{4}{x-1}+3$.", "web": "Type it like 1/(x+1).",
     "parts": [
      {"l": "", "q": "Find $fg(x)$ as a single fraction in its simplest form.", "t": "expr", "a": "1/(x+1)", **ONE, "show": "fg(x)=\\dfrac1{x+1}"},
      {"l": "", "q": "Find $gf(x)$ as a single fraction in its simplest form.", "t": "expr", "a": "(3x+1)/(x-1)", **ONE, "show": "gf(x)=\\dfrac{3x+1}{x-1}"}]},
    {"stem": "$f(x)=x^2-4$ and $g(x)=x+2$.", "calc": False, "web": LIST, "hint": "(a) $fg(x)=(x+2)^2-4$. (b) $x^2-4=x+2$ gives $x^2-x-6=0$.",
     "parts": [
      {"l": "a", "q": "Solve $fg(x)=0$.", "t": "list", "a": ["0", "-4"], "show": "x=0,\\ -4"},
      {"l": "b", "q": "Solve $f(x)=g(x)$.", "t": "list", "a": ["3", "-2"], "show": "x=3,\\ -2"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "$f(x)=4x-3$, $g(x)=x^2+1$, $h(x)=2^x$.", "calc": False, "hint": "(b) $f(1)=1$ first. (d) $h(1)=2$, then $h(2)$. (e) $\\tfrac18=2^{-3}$.",
     "parts": [
      {"l": "a", "q": "Find $f(-2)$.", "t": "num", "a": "-11", "show": "-11", "marks": 1},
      {"l": "b", "q": "Find $gf(1)$.", "t": "num", "a": "2", "show": "2", "marks": 2},
      {"l": "c", "q": "Find $f^{-1}(x)$.", "t": "expr", "a": "(x+3)/4", "show": "\\dfrac{x+3}4", "marks": 2},
      {"l": "d", "q": "Find $hh(1)$.", "t": "num", "a": "4", "show": "4", "marks": 2},
      {"l": "e", "q": "Solve $h(x)=\\tfrac18$.", "t": "num", "a": "-3", "show": "x=-3", "marks": 1}]},
    {"stem": None, "calc": False, "hint": "$y(x-3)=2x+1$, so $xy-2x=3y+1$ and $x(y-2)=3y+1$.",
     "parts": [{"l": "", "q": "$f(x)=\\dfrac{2x+1}{x-3}$, $x\\neq3$. Find $f^{-1}(x)$.", "t": "expr", "a": "(3x+1)/(x-2)", "show": "\\dfrac{3x+1}{x-2}", "marks": 4}]},
    {"stem": "$f(x)=\\dfrac1{x+1}$ and $g(x)=3x-2$.", "calc": True, "hint": "(a) Put $3x-2$ in place of $x$ in $f$. (b) Multiply both sides by $x+1$, then use the quadratic formula.",
     "parts": [
      {"l": "a", "q": "Find $fg(x)$ in its simplest form.", "t": "expr", "a": "1/(3x-1)", "show": "\\dfrac1{3x-1}", "marks": 2},
      {"l": "b", "q": "Show that $f(x)=g(x)$ gives $3x^2+x-3=0$.", "t": "self", "show": "$1=(3x-2)(x+1)=3x^2+x-2$, so $3x^2+x-3=0$.", "marks": 1},
      {"l": "b", "q": "Solve this equation, giving your answers correct to 2 decimal places.", "t": "list", "a": ["0.85", "-1.18"], "show": "x=0.85,\\ -1.18", "marks": 3, "web": LIST,
       "chk": [(-1 + sqrt(37)) / 6, (-1 - sqrt(37)) / 6], "tol": 0.005}]},
    {"stem": "$f(x)=x^2+6x+5$.", "calc": False, "hint": "(a) Half of 6 is 3. (b) The smallest value of $(x+3)^2$ is 0. (c) With $x\\geqslant-3$, take the positive square root.",
     "parts": [
      {"l": "a", "q": "Write $f(x)$ in the form $(x+a)^2+b$.", "t": "expr", "a": "(x+3)^2-4", **CSQ, "show": "(x+3)^2-4", "marks": 2},
      {"l": "b", "q": "State the range of $f$ for all real $x$.", "t": "ineq", "a": "f(x)>=-4", "show": "f(x)\\geqslant-4", "marks": 1, "web": "Type it like f(x) >= 2."},
      {"l": "c", "q": "The domain of $f$ is now $x\\geqslant-3$. Find $f^{-1}(x)$.", "t": "expr", "a": "-3+sqrt(x+4)", "dom": [-3, 5], "show": "-3+\\sqrt{x+4}", "marks": 3}]}]}]},
]
