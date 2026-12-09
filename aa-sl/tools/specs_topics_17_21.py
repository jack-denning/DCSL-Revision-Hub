r"""AA SL topic booklets 17-21 (Calculus), from the department's revision booklets
(same questions and numbering). Same format as the other specs_topics files.

Derivatives and integrals are checked as expressions (any equivalent form; 'plusC' needs + C).
Kinematics answers are in terms of t ('vars': ['t']). Calculator instructions are for the
TI-Nspire CX: write "enter", never "type".
"""
from math import e, exp, log, sqrt, pi, sin

LIST = "Type all the answers, separated by commas."
PTS = "Type each point like (3, 4), separated by commas."
LINE = "Type equations like y = 2x + 3."
ONEFRAC = {"re": r"^[^/]*/[^/]*$", "msg": "Right derivative. Now simplify it to a single fraction."}
DERIV = ("On the TI-Nspire CX: in a Calculator page use <b>menu → Calculus → Numerical Derivative at a Point</b>, "
         "or in a Graphs page use <b>menu → Analyze Graph → dy/dx</b> and enter the x-value.")
INTEG = "On the TI-Nspire CX: <b>menu → Calculus → Numerical Integral</b>, then enter the limits, the function and dx."
INTERSECT = "On the TI-Nspire CX: graph both and use <b>menu → Analyze Graph → Intersection</b>."
STAT = [None, "Maximum", "Minimum", "Point of inflexion"]
NATURE = ["Maximum", "Minimum", "Horizontal point of inflexion"]

BOOKLETS = [
# ================================================================ Topic 17
{
 "id": "17", "file": "booklets/17-introduction-differentiation.js", "pdf": "pdfs/AA-SL-17-introduction-to-differentiation.pdf",
 "name": "Introduction to differentiation",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ge", "pm"],
 "sections": [
  {"id": "limit", "tab": "Derivative as a limit", "title": "The derivative as a limit",
   "note": {"text": "The gradient of a curve at a point is the limit of the gradients of chords as the second point gets closer. $\\dfrac{dy}{dx}$ and $f'(x)$ give the gradient, or rate of change."},
   "examples": [{"q": "$P$ is $(1,\\ 1)$ on $y=x^3$. Find the gradient of the chord from $P$ to the point with $x=1.01$, and suggest the gradient at $P$.",
     "rows": [["\\dfrac{1.01^3-1}{1.01-1}=\\dfrac{0.030301}{0.01}=3.0301", "change in $y$ over change in $x$"],
              ["\\text{gradient at }P\\approx3", "the chord gradients get closer to 3 as $h\\to0$"]]}],
   "qs": [
    {"stem": "$P$ is the point $(2,\\ 4)$ on $y=x^2$. $Q$ is the point on the curve with $x=2+h$.", "calc": True,
     "hint": "The gradient of $PQ$ is $\\dfrac{(2+h)^2-4}{h}$. Put in each value of $h$.",
     "parts": [
      {"l": "a", "q": "Find the gradient of the chord $PQ$ when $h=0.1$, $0.01$ and $0.001$.", "t": "fill",
       "pieces": [{"tex": "h=0.1:"}, {"s": 0}, {"tex": ",\\ \\ h=0.01:"}, {"s": 1}, {"tex": ",\\ \\ h=0.001:"}, {"s": 2}], "slots": [{"a": "4.1"}, {"a": "4.01"}, {"a": "4.001"}], "show": "4.1,\\ 4.01,\\ 4.001"},
      {"l": "b", "q": "Hence write down the gradient of the curve at $P$.", "t": "num", "a": "4", "show": "4"}]},
    {"stem": None, "calc": False, "hint": "$\\dfrac{dV}{dt}$ is the rate of change of $V$. What does the minus sign tell you?",
     "parts": [{"l": "", "q": "$V$ is the volume of water in a tank, in litres, after $t$ minutes. Explain what $\\dfrac{dV}{dt}=-3$ means.", "t": "self",
                "show": "The volume is decreasing at a rate of 3 litres per minute."}]}]},
  {"id": "power", "tab": "Differentiating", "title": "Differentiating axⁿ",
   "note": {"text": "From the formula booklet:", "laws": ["f(x)=ax^n\\;\\Rightarrow\\;f'(x)=anx^{n-1}"], "after": "Expand brackets and split fractions before differentiating. Write roots and fractions as powers first."},
   "examples": [{"q": "Find $f'(x)$ for $f(x)=\\dfrac{2x^3-5}{x}$.",
     "rows": [["f(x)=2x^2-5x^{-1}", "split the fraction"],
              ["f'(x)=4x+5x^{-2}=4x+\\dfrac{5}{x^2}", "bring the power down, reduce it by 1"]]}],
   "qs": [
    {"stem": "Find $f'(x)$.", "calc": False, "hint": "Write each term as $ax^n$ first: $\\dfrac{5}{x^2}=5x^{-2}$; expand (c); split (d) and (f) into separate terms.",
     "web": "Type powers with ^, e.g. −10x^−3 or −10/x^3.",
     "parts": [
      {"l": "a", "q": "$f(x)=4x^3-3x^2+7$", "t": "expr", "a": "12x^2-6x", "show": "12x^2-6x"},
      {"l": "b", "q": "$f(x)=\\dfrac{5}{x^2}$", "t": "expr", "a": "-10/x^3", "show": "-\\dfrac{10}{x^3}", "dom": [0.5, 3], "hints": [{"e": "10/x^3", "msg": "Check the sign: $5x^{-2}$ differentiates to $-10x^{-3}$."}]},
      {"l": "c", "q": "$f(x)=(2x-1)(x+3)$", "t": "expr", "a": "4x+5", "show": "4x+5", "hints": [{"e": "2", "msg": "You can't differentiate each bracket separately. Expand first: $2x^2+5x-3$."}]},
      {"l": "d", "q": "$f(x)=\\dfrac{x^3-4}{x}$", "t": "expr", "a": "2x+4/x^2", "show": "2x+\\dfrac{4}{x^2}", "dom": [0.5, 3]},
      {"l": "e", "q": "$f(x)=3x^{-4}$", "t": "expr", "a": "-12x^-5", "show": "-12x^{-5}", "dom": [0.5, 3], "hints": [{"e": "-12x^-3", "msg": "Reduce the power by 1: $-4-1=-5$."}]},
      {"l": "f", "q": "$f(x)=\\dfrac{x^2+2x}{x^3}$", "t": "expr", "a": "-1/x^2-4/x^3", "show": "-\\dfrac{1}{x^2}-\\dfrac{4}{x^3}", "dom": [0.5, 3]}]}]},
  {"id": "increasing", "tab": "Increasing", "title": "Increasing and decreasing functions",
   "note": {"text": "$f'(x)>0$: increasing. $f'(x)<0$: decreasing. $f'(x)=0$: stationary. Factorise $f'(x)$ and sketch it to see where it is positive or negative."},
   "examples": [{"q": "$f(x)=x^3-12x$. Find where $f$ is decreasing.",
     "rows": [["f'(x)=3x^2-12=3(x-2)(x+2)", ""],
              ["f'(x)<0\\text{ between the roots}", "a positive quadratic is negative between its roots"],
              ["-2<x<2", ""]]}],
   "qs": [
    {"stem": "$f(x)=x^3-3x^2-9x+1$.", "calc": False, "hint": "$f'(x)=3x^2-6x-9=3(x-3)(x+1)$. Sketch it.",
     "parts": [
      {"l": "", "q": "Find the values of $x$ for which $f$ is increasing.", "t": "ineqs", "a": ["x<-1", "x>3"], "show": "x<-1\\text{ or }x>3", "web": "Type it like x < −2 or x > 5."},
      {"l": "", "q": "Find the values of $x$ for which $f$ is decreasing.", "t": "ineq", "a": "-1<x<3", "show": "-1<x<3"}]},
    {"stem": "$f'(x)=(x+2)(x-1)$.", "calc": False, "hint": "$f'(x)$ is a positive quadratic with roots $-2$ and 1.",
     "parts": [
      {"l": "", "q": "State the interval where $f$ is decreasing.", "t": "ineq", "a": "-2<x<1", "show": "-2<x<1"},
      {"l": "", "q": "State the $x$-coordinates of the stationary points of $f$.", "t": "list", "a": ["-2", "1"], "show": "x=-2,\\ 1", "web": LIST}]}]},
  {"id": "tangents", "tab": "Tangents and normals", "title": "Tangents and normals",
   "note": {"text": "Tangent: gradient $m=f'(a)$ through $\\bigl(a,\\ f(a)\\bigr)$. Normal: gradient $-\\dfrac1m$ through the same point. Use $y-y_1=m(x-x_1)$.", "after": DERIV},
   "examples": [{"q": "Find the equations of the tangent and the normal to $y=x^3-2x$ at $x=1$.",
     "rows": [["y=1-2=-1,\\quad \\dfrac{dy}{dx}=3x^2-2=1", "the point and the gradient"],
              ["\\text{tangent: }y+1=1(x-1)\\Rightarrow y=x-2", ""],
              ["\\text{normal: }y+1=-1(x-1)\\Rightarrow y=-x", "gradient $-\\tfrac11$"]]}],
   "qs": [
    {"stem": "Find the equations of the tangent and the normal to", "calc": False, "hint": "Find $y$ and $\\dfrac{dy}{dx}$ at the point. The normal's gradient is $-\\dfrac{1}{m}$.", "web": LINE,
     "parts": [
      {"l": "a", "q": "$y=x^2-3x+2$ at $x=3$: tangent", "t": "eqn", "a": "y=3x-7", "show": "y=3x-7", "through": ["3", "2"]},
      {"l": "a", "q": "normal", "t": "eqn", "a": "y=-x/3+3", "show": "y=-\\tfrac13x+3", "through": ["3", "2"]},
      {"l": "b", "q": "$y=\\dfrac2x$ at $x=-1$: tangent", "t": "eqn", "a": "y=-2x-4", "show": "y=-2x-4", "through": ["-1", "-2"]},
      {"l": "b", "q": "normal", "t": "eqn", "a": "y=x/2-3/2", "show": "y=\\tfrac12x-\\tfrac32", "through": ["-1", "-2"]}]},
    {"stem": None, "calc": False, "hint": "Parallel to $y=10x$ means gradient 10: solve $3x^2-2=10$.",
     "parts": [{"l": "", "q": "Find the points on $y=x^3-2x$ where the tangent is parallel to $y=10x$.", "t": "points", "a": ["(2, 4)", "(-2, -4)"], "show": "(2,\\ 4),\\ (-2,\\ -4)", "web": PTS}]},
    {"stem": "$y=x^4-3x$.", "calc": True, "hint": DERIV + " Then the tangent passes through $(1.2,\\ 1.2^4-3\\times1.2)$.",
     "parts": [
      {"l": "", "q": "Use your GDC to find the gradient at $x=1.2$.", "t": "num", "a": "3.912", "show": "3.91"},
      {"l": "", "q": "Hence find the equation of the tangent there.", "t": "fill", "pieces": [{"tex": "y="}, {"s": 0}, {"tex": "x+"}, {"s": 1}],
       "slots": [{"a": "3.912", "approx": True}, {"a": "-6.2208", "approx": True}], "show": "y=3.91x-6.22", "web": "For a negative constant, type its sign, e.g. −1.5."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 9–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": "$f(x)=x^3-6x^2+5$.", "calc": False, "hint": "$f'(x)=3x(x-4)$, negative between its roots. At $x=1$: $f(1)=0$ and $f'(1)=-9$.",
     "parts": [
      {"l": "a", "q": "Find $f'(x)$.", "t": "expr", "a": "3x^2-12x", "show": "3x^2-12x", "marks": 2},
      {"l": "b", "q": "Find the values of $x$ for which $f$ is decreasing.", "t": "ineq", "a": "0<x<4", "show": "0<x<4", "marks": 2},
      {"l": "c", "q": "Find the equation of the tangent at $x=1$.", "t": "eqn", "a": "y=-9x+9", "show": "y=-9x+9", "marks": 3, "through": ["1", "0"], "web": LINE}]},
    {"stem": None, "calc": False, "hint": "At $x=2$: $y=4+k$, gradient 4, so the normal has gradient $-\\tfrac14$. Put $(6,\\ 4)$ into $y-(4+k)=-\\tfrac14(x-2)$.",
     "parts": [{"l": "", "q": "The normal to the curve $y=x^2+k$ at the point where $x=2$ passes through $(6,\\ 4)$. Find $k$.", "t": "num", "a": "1", "show": "y-(4+k)=-\\tfrac14(x-2);\\ k=1", "marks": 5}]},
    {"stem": "The curve $C$ has equation $y=x^3-3x+2$.", "calc": False,
     "hint": "For (c), set $x^3-3x+2=9x-14$; $x=2$ is a double root, so $(x-2)^2$ is a factor. For (d), solve $\\dfrac{dy}{dx}=0$.",
     "parts": [
      {"l": "a", "q": "Find $\\dfrac{dy}{dx}$.", "t": "expr", "a": "3x^2-3", "show": "3x^2-3", "marks": 1},
      {"l": "b", "q": "Find the equation of the tangent to $C$ at the point $P$ where $x=2$.", "t": "eqn", "a": "y=9x-14", "show": "y=9x-14", "marks": 3, "through": ["2", "4"], "web": LINE},
      {"l": "c", "q": "The tangent at $P$ meets $C$ again at $Q$. Show that the $x$-coordinates of $P$ and $Q$ satisfy $x^3-12x+16=0$.", "t": "self", "marks": 2,
       "show": "$x^3-3x+2=9x-14$ gives $x^3-12x+16=0$, which factorises as $(x-2)^2(x+4)=0$."},
      {"l": "c", "q": "Find the coordinates of $Q$.", "t": "point", "a": "(-4, -50)", "show": "Q(-4,\\ -50)", "marks": 3},
      {"l": "d", "q": "Find the coordinates of the points on $C$ where the tangent is horizontal.", "t": "points", "a": ["(1, 0)", "(-1, 4)"], "show": "(1,\\ 0),\\ (-1,\\ 4)", "marks": 2, "web": PTS}]}]}
 ]},
# ================================================================ Topic 18
{
 "id": "18", "file": "booklets/18-chain-product-quotient.js", "pdf": "pdfs/AA-SL-18-chain-product-and-quotient-rules.pdf",
 "name": "Chain, product and quotient rules",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "pi", "br", "ge"],
 "graphs": {
  "q6": {"x": [-2.5, 4.5], "y": [-5, 6], "step": 1, "fns": [{"f": "x*x-2*x-3", "dom": [-2.3, 4.3], "label": "y = f′(x)"}], "pts": [[-1, 0, "−1"], [3, 0, "3"]]}},
 "sections": [
  {"id": "standard", "tab": "Standard derivatives", "title": "Standard derivatives",
   "note": {"text": "From the formula booklet:", "laws": ["\\dfrac{d}{dx}\\sin x=\\cos x\\qquad \\dfrac{d}{dx}\\cos x=-\\sin x\\qquad \\dfrac{d}{dx}e^x=e^x\\qquad \\dfrac{d}{dx}\\ln x=\\dfrac1x"],
            "after": "Write roots and fractions as powers before differentiating, e.g. $\\dfrac{1}{\\sqrt x}=x^{-\\frac12}$."},
   "examples": [{"q": "Differentiate $y=6\\sqrt[3]{x}-4\\cos x$.",
     "rows": [["y=6x^{\\frac13}-4\\cos x", "write the root as a power"],
              ["\\dfrac{dy}{dx}=2x^{-\\frac23}+4\\sin x", "$-4\\times(-\\sin x)=+4\\sin x$"]]}],
   "qs": [
    {"stem": "Differentiate with respect to $x$.", "calc": False, "hint": "$4\\sqrt x=4x^{\\frac12}$. For (e), split: $\\dfrac{x^2+1}{\\sqrt x}=x^{\\frac32}+x^{-\\frac12}$.",
     "web": "Type roots and powers like 2/√x or 2x^(−1/3).",
     "parts": [
      {"l": "a", "q": "$4\\sqrt x$", "t": "expr", "a": "2/sqrt(x)", "show": "\\dfrac{2}{\\sqrt x}", "dom": [0.5, 3]},
      {"l": "b", "q": "$3x^{\\frac23}$", "t": "expr", "a": "2x^(-1/3)", "show": "2x^{-\\frac13}", "dom": [0.5, 3]},
      {"l": "c", "q": "$2\\sin x-3\\cos x$", "t": "expr", "a": "2cos(x)+3sin(x)", "show": "2\\cos x+3\\sin x", "hints": [{"e": "2cos(x)-3sin(x)", "msg": "The derivative of $\\cos x$ is $-\\sin x$, so $-3\\cos x$ gives $+3\\sin x$."}]},
      {"l": "d", "q": "$5e^x+\\ln x$", "t": "expr", "a": "5e^x+1/x", "show": "5e^x+\\dfrac1x", "dom": [0.5, 3]},
      {"l": "e", "q": "$\\dfrac{x^2+1}{\\sqrt x}$", "t": "expr", "a": "(3/2)x^(1/2)-(1/2)x^(-3/2)", "show": "\\tfrac32x^{\\frac12}-\\tfrac12x^{-\\frac32}", "dom": [0.5, 3]}]}]},
  {"id": "chain", "tab": "Chain rule", "title": "The chain rule",
   "note": {"text": "From the formula booklet:", "laws": ["\\dfrac{dy}{dx}=\\dfrac{dy}{du}\\times\\dfrac{du}{dx}"],
            "after": "Differentiate the outside, keep the inside, then multiply by the derivative of the inside."},
   "examples": [{"q": "Differentiate $y=(3x^2-1)^4$ and $y=e^{\\sin x}$.",
     "rows": [["4(3x^2-1)^3\\times6x=24x(3x^2-1)^3", "outside: power 4; inside derivative $6x$"],
              ["e^{\\sin x}\\times\\cos x", "outside: $e^u$ stays; inside derivative $\\cos x$"]]}],
   "qs": [
    {"stem": "Differentiate with respect to $x$.", "calc": False, "hint": "Name the inside $u$. Differentiate the outside as if $u$ were $x$, then multiply by $\\dfrac{du}{dx}$.",
     "parts": [
      {"l": "a", "q": "$(2x+5)^6$", "t": "expr", "a": "12(2x+5)^5", "show": "12(2x+5)^5", "dom": [-2, 0], "hints": [{"e": "6(2x+5)^5", "msg": "Multiply by the derivative of the inside, 2."}]},
      {"l": "b", "q": "$\\sqrt{x^2+1}$", "t": "expr", "a": "x/sqrt(x^2+1)", "show": "\\dfrac{x}{\\sqrt{x^2+1}}"},
      {"l": "c", "q": "$e^{3x^2}$", "t": "expr", "a": "6xe^(3x^2)", "show": "6xe^{3x^2}", "dom": [-1, 1]},
      {"l": "d", "q": "$\\ln(4x-1)$", "t": "expr", "a": "4/(4x-1)", "show": "\\dfrac{4}{4x-1}", "dom": [0.5, 3], "hints": [{"e": "1/(4x-1)", "msg": "Multiply by the derivative of the inside, 4."}]},
      {"l": "e", "q": "$\\sin\\left(5x+\\dfrac{\\pi}{3}\\right)$", "t": "expr", "a": "5cos(5x+pi/3)", "show": "5\\cos\\left(5x+\\tfrac{\\pi}{3}\\right)"},
      {"l": "f", "q": "$\\cos^3x$", "t": "expr", "a": "-3cos(x)^2sin(x)", "show": "-3\\cos^2x\\sin x", "hint": "$\\cos^3x=(\\cos x)^3$: the outside is a cube, the inside is $\\cos x$.",
       "web": "Type cos²x as cos(x)^2."}]}]},
  {"id": "product", "tab": "Product and quotient", "title": "Product and quotient rules",
   "note": {"text": "From the formula booklet:", "laws": ["y=uv\\Rightarrow\\dfrac{dy}{dx}=u\\dfrac{dv}{dx}+v\\dfrac{du}{dx}\\qquad y=\\dfrac uv\\Rightarrow\\dfrac{dy}{dx}=\\dfrac{v\\dfrac{du}{dx}-u\\dfrac{dv}{dx}}{v^2}"]},
   "examples": [{"q": "Differentiate $y=x^2\\sin x$ and $y=\\dfrac{x}{x^2+1}$.",
     "rows": [["x^2\\cos x+2x\\sin x", "$u=x^2$, $v=\\sin x$"],
              ["\\dfrac{(x^2+1)(1)-x(2x)}{(x^2+1)^2}=\\dfrac{1-x^2}{(x^2+1)^2}", "$v\\,u'-u\\,v'$ over $v^2$"]]}],
   "qs": [
    {"stem": "Differentiate with respect to $x$.", "calc": False, "hint": "Product rule: $u'v+uv'$. Each factor here needs a standard derivative or the chain rule.",
     "parts": [
      {"l": "a", "q": "$x^2e^{2x}$", "t": "expr", "a": "2xe^(2x)(1+x)", "show": "2xe^{2x}(1+x)", "dom": [-1, 1]},
      {"l": "b", "q": "$x\\sin3x$", "t": "expr", "a": "sin(3x)+3xcos(3x)", "show": "\\sin3x+3x\\cos3x"},
      {"l": "c", "q": "$x^3\\ln x$", "t": "expr", "a": "x^2(3ln(x)+1)", "show": "x^2(3\\ln x+1)", "dom": [0.5, 3]},
      {"l": "d", "q": "$e^x\\cos x$", "t": "expr", "a": "e^x(cos(x)-sin(x))", "show": "e^x(\\cos x-\\sin x)"}]},
    {"stem": "Differentiate with respect to $x$, simplifying your answers.", "calc": False,
     "hint": "Quotient rule: $\\dfrac{vu'-uv'}{v^2}$. Simplify the top. In (c), use $\\sin^2x+\\cos^2x=1$; in (d), the top factorises as $e^x(x-1)^2$.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{\\ln x}{x}$", "t": "expr", "a": "(1-ln(x))/x^2", "show": "\\dfrac{1-\\ln x}{x^2}", "dom": [0.5, 3], "form": ONEFRAC},
      {"l": "b", "q": "$\\dfrac{2x+1}{x-3}$", "t": "expr", "a": "-7/(x-3)^2", "show": "-\\dfrac{7}{(x-3)^2}", "dom": [-3, 2.5], "form": ONEFRAC},
      {"l": "c", "q": "$\\dfrac{\\sin x}{1+\\cos x}$", "t": "expr", "a": "1/(1+cos(x))", "show": "\\dfrac{1}{1+\\cos x}", "dom": [-2, 2],
       "form": {"re": r"^(?!.*sin).*$", "msg": "Right derivative. Now simplify: use $\\sin^2x+\\cos^2x=1$ on the top."}},
      {"l": "d", "q": "$\\dfrac{e^x}{x^2+1}$", "t": "expr", "a": "e^x(x-1)^2/(x^2+1)^2", "show": "\\dfrac{e^x(x-1)^2}{(x^2+1)^2}", "dom": [-1, 2], "form": ONEFRAC}]}]},
  {"id": "second", "tab": "Second derivatives", "title": "Second derivatives and graphs",
   "note": {"text": "$f''(x)>0$: concave up ($f'$ increasing). $f''(x)<0$: concave down. Where $f'$ crosses the axis, $f$ has a stationary point; where $f'$ has a turning point, $f$ has a point of inflexion.", "after": DERIV},
   "examples": [{"q": "Find $\\dfrac{d^2y}{dx^2}$ for $y=\\cos3x$.",
     "rows": [["\\dfrac{dy}{dx}=-3\\sin3x", "chain rule"],
              ["\\dfrac{d^2y}{dx^2}=-9\\cos3x", "differentiate again"]]}],
   "qs": [
    {"stem": "Find $\\dfrac{d^2y}{dx^2}$.", "calc": False, "hint": "Differentiate twice. (d) needs the product rule both times.",
     "parts": [
      {"l": "a", "q": "$y=x^4-2x^3$", "t": "expr", "a": "12x^2-12x", "show": "12x^2-12x"},
      {"l": "b", "q": "$y=\\sin2x$", "t": "expr", "a": "-4sin(2x)", "show": "-4\\sin2x"},
      {"l": "c", "q": "$y=\\ln x$", "t": "expr", "a": "-1/x^2", "show": "-\\dfrac{1}{x^2}", "dom": [0.5, 3]},
      {"l": "d", "q": "$y=xe^x$", "t": "expr", "a": "e^x(x+2)", "show": "e^x(x+2)"}]},
    {"stem": "The graph of $y=f'(x)$ is shown. It crosses the $x$-axis at $-1$ and 3 and has its minimum at $x=1$.", "graph": "q6", "calc": False,
     "hint": "$f$ is decreasing where $f'(x)<0$ (below the axis). At $x=-1$, $f'$ goes from + to −; at $x=3$, from − to +. $f$ is concave up where $f'$ is increasing.",
     "parts": [
      {"l": "a", "q": "State the interval where $f$ is decreasing.", "t": "ineq", "a": "-1<x<3", "show": "-1<x<3"},
      {"l": "b", "q": "State the $x$-coordinates of the maximum and minimum points of $f$.", "t": "fill", "pieces": [{"tex": "\\max:\\ x="}, {"s": 0}, {"tex": ",\\quad\\min:\\ x="}, {"s": 1}],
       "slots": [{"a": "-1"}, {"a": "3"}], "show": "\\max\\text{ at }x=-1,\\ \\min\\text{ at }x=3", "wrongs": [{"v": ["3", "-1"], "msg": "Swapped: at $x=-1$, $f'$ changes from positive to negative, so $f$ has a maximum there."}]},
      {"l": "c", "q": "State the interval where $f$ is concave up.", "t": "ineq", "a": "x>1", "show": "x>1"},
      {"l": "d", "q": "State the $x$-coordinate of the point of inflexion of $f$.", "t": "num", "a": "1", "show": "x=1"}]},
    {"stem": None, "calc": True, "hint": DERIV,
     "parts": [{"l": "", "q": "$f(x)=x^2e^{-x}$. Use your GDC to find $f'(1.5)$.", "t": "num", "a": "0.75*exp(-1.5)", "show": "0.167"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "$y=e^{2x}\\sin x$.", "calc": False, "hint": "Product rule with $u=e^{2x}$ (derivative $2e^{2x}$) and $v=\\sin x$.",
     "parts": [
      {"l": "a", "q": "Find $\\dfrac{dy}{dx}$.", "t": "expr", "a": "e^(2x)(2sin(x)+cos(x))", "show": "e^{2x}(2\\sin x+\\cos x)", "marks": 3, "dom": [-1, 1]},
      {"l": "b", "q": "Find the gradient of the curve at $x=0$.", "t": "num", "a": "1", "show": "1", "marks": 1}]},
    {"stem": "$f(x)=\\dfrac{3x-1}{x+2}$, $x\\neq-2$.", "calc": False, "hint": "Quotient rule. For (c), write $f'(x)=7(x+2)^{-2}$ and use the chain rule.",
     "parts": [
      {"l": "a", "q": "Show that $f'(x)=\\dfrac{7}{(x+2)^2}$.", "t": "self", "marks": 3, "show": "$f'(x)=\\dfrac{3(x+2)-(3x-1)(1)}{(x+2)^2}=\\dfrac{3x+6-3x+1}{(x+2)^2}=\\dfrac{7}{(x+2)^2}$."},
      {"l": "b", "q": "Explain why $f$ is increasing on each part of its domain.", "t": "self", "marks": 1, "show": "$(x+2)^2>0$ for all $x\\neq-2$, so $f'(x)>0$."},
      {"l": "c", "q": "Find $f''(x)$.", "t": "expr", "a": "-14/(x+2)^3", "show": "-\\dfrac{14}{(x+2)^3}", "marks": 2, "dom": [-1, 3]}]},
    {"stem": "$f(x)=xe^{-x}$.", "calc": False,
     "hint": "Product rule. The stationary point is where $1-x=0$; $f''(1)<0$ means a maximum. The inflexion is where $f''(x)=0$ (and it changes sign). The tangent at the origin has gradient $f'(0)$.",
     "parts": [
      {"l": "a", "q": "Show that $f'(x)=e^{-x}(1-x)$.", "t": "self", "marks": 2, "show": "$f'(x)=1\\cdot e^{-x}+x\\cdot(-e^{-x})=e^{-x}(1-x)$."},
      {"l": "b", "q": "Find $f''(x)$.", "t": "expr", "a": "e^(-x)(x-2)", "show": "e^{-x}(x-2)", "marks": 2},
      {"l": "c", "q": "Find the exact coordinates of the stationary point.", "t": "point", "a": "(1, e^-1)", "exact": True, "show": "\\left(1,\\ \\tfrac1e\\right)", "marks": 2, "web": "Type exact values, e.g. (2, 1/e)."},
      {"l": "c", "q": "Show that it is a maximum.", "t": "self", "marks": 1, "show": "$f''(1)=e^{-1}(1-2)=-e^{-1}<0$, so it is a maximum."},
      {"l": "d", "q": "Find the exact coordinates of the point of inflexion.", "t": "point", "a": "(2, 2e^-2)", "exact": True, "show": "\\left(2,\\ \\tfrac{2}{e^2}\\right)", "marks": 3},
      {"l": "e", "q": "Find the equation of the tangent to the curve at the origin.", "t": "eqn", "a": "y=x", "show": "y=x", "marks": 2}]}]}
 ]},
# ================================================================ Topic 19
{
 "id": "19", "file": "booklets/19-stationary-points-optimisation.js", "pdf": "pdfs/AA-SL-19-stationary-points-inflexion-and-optimisation.pdf",
 "name": "Stationary points, inflexion and optimisation",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "pi", "br", "ge"],
 "sections": [
  {"id": "maxmin", "tab": "Maxima and minima", "title": "Maximum and minimum points",
   "note": {"text": "Solve $f'(x)=0$. If $f''(x)>0$ it is a minimum; if $f''(x)<0$ it is a maximum. If $f''(x)=0$, check the sign of $f'(x)$ on each side."},
   "examples": [{"q": "Find the stationary points of $y=x^3-3x^2+4$ and determine their nature.",
     "rows": [["y'=3x^2-6x=3x(x-2)=0\\Rightarrow x=0,\\ 2", ""],
              ["y''=6x-6:\\ y''(0)=-6<0,\\ y''(2)=6>0", "test each one"],
              ["(0,\\ 4)\\text{ max},\\quad (2,\\ 0)\\text{ min}", "put $x$ back into $y$"]]}],
   "qs": [
    {"stem": "Find the coordinates of the stationary points and determine their nature.", "calc": False,
     "hint": "Solve $\\dfrac{dy}{dx}=0$, put each $x$ back into $y$, then use $\\dfrac{d^2y}{dx^2}$. In (d), $y''(0)=0$, so look at the sign of $y'$ on each side of 0.",
     "parts": [
      {"l": "a", "q": "$y=x^3-12x+5$: maximum point", "t": "point", "a": "(-2, 21)", "show": "(-2,\\ 21)"},
      {"l": "a", "q": "minimum point", "t": "point", "a": "(2, -11)", "show": "(2,\\ -11)"},
      {"l": "b", "q": "$y=2x^3-3x^2-12x$: maximum point", "t": "point", "a": "(-1, 7)", "show": "(-1,\\ 7)"},
      {"l": "b", "q": "minimum point", "t": "point", "a": "(2, -20)", "show": "(2,\\ -20)"},
      {"l": "c", "q": "$y=x+\\dfrac9x$: maximum point", "t": "point", "a": "(-3, -6)", "show": "(-3,\\ -6)"},
      {"l": "c", "q": "minimum point", "t": "point", "a": "(3, 6)", "show": "(3,\\ 6)"},
      {"l": "d", "q": "$y=x^4-4x^3$: minimum point", "t": "point", "a": "(3, -27)", "show": "(3,\\ -27)"},
      {"l": "d", "q": "The other stationary point is $(0,\\ 0)$. What is its nature?", "t": "choice", "opts": NATURE, "a": 2,
       "show": "\\text{horizontal point of inflexion: }y'<0\\text{ on both sides}"}]},
    {"stem": "Find the exact coordinates of the stationary point and determine its nature.", "calc": False,
     "hint": "(a) $e^x-2=0$, so $x=\\ln2$. (b) $\\ln x+1=0$, so $x=e^{-1}$. In both, the second derivative is positive.", "web": "Type exact values, e.g. (ln(3), 4 − ln(3)).",
     "parts": [
      {"l": "a", "q": "$y=e^x-2x$", "t": "point", "a": "(ln(2), 2-2ln(2))", "exact": True, "show": "(\\ln2,\\ 2-2\\ln2)"},
      {"l": "a", "q": "Its nature", "t": "choice", "opts": NATURE[:2], "a": 1, "show": "\\text{minimum}"},
      {"l": "b", "q": "$y=x\\ln x$", "t": "point", "a": "(e^-1, -e^-1)", "exact": True, "show": "\\left(\\tfrac1e,\\ -\\tfrac1e\\right)"},
      {"l": "b", "q": "Its nature", "t": "choice", "opts": NATURE[:2], "a": 1, "show": "\\text{minimum}"}]}]},
  {"id": "inflexion", "tab": "Inflexion", "title": "Points of inflexion",
   "note": {"text": "At a point of inflexion, the concavity changes, so $f''(x)$ changes sign. $f''(x)=0$ alone is not enough: $y=x^4$ has $f''(0)=0$ but no inflexion."},
   "examples": [{"q": "Find the point of inflexion of $y=x^3+3x^2-1$.",
     "rows": [["y''=6x+6=0\\Rightarrow x=-1", ""],
              ["y''\\text{ changes from }-\\text{ to }+\\text{ at }x=-1", "so it is an inflexion"],
              ["(-1,\\ 1)", "$y=-1+3-1$"]]}],
   "qs": [
    {"stem": "$y=x^3-6x^2+9x+1$.", "calc": False, "hint": "$y''=6x-12$. Check $y'$ at that point: a stationary point needs $y'=0$.",
     "parts": [
      {"l": "a", "q": "Find the coordinates of the point of inflexion.", "t": "point", "a": "(2, 3)", "show": "(2,\\ 3)"},
      {"l": "b", "q": "Show that it is not a stationary point.", "t": "self", "show": "$y'(2)=12-24+9=-3\\neq0$."},
      {"l": "c", "q": "State the interval where the curve is concave down.", "t": "ineq", "a": "x<2", "show": "x<2"}]},
    {"stem": None, "calc": False, "hint": "Look at the sign of $y''=12x^2$ on each side of 0.",
     "parts": [{"l": "", "q": "Explain why $y=x^4$ has no point of inflexion at the origin, even though $\\dfrac{d^2y}{dx^2}=0$ there.", "t": "self",
                "show": "$y''=12x^2\\geqslant0$ on both sides of 0, so the concavity does not change."}]}]},
  {"id": "optimisation", "tab": "Optimisation", "title": "Optimisation",
   "note": {"text": "Write the quantity in terms of one variable using the given constraint. Differentiate, set equal to zero, solve, and show that you have a maximum or minimum."},
   "examples": [{"q": "A rectangle has perimeter 24 cm. Find its maximum area.",
     "rows": [["\\text{sides }x\\text{ and }12-x:\\ A=12x-x^2", "use the constraint to remove one variable"],
              ["A'=12-2x=0\\Rightarrow x=6", ""],
              ["A''=-2<0\\text{: maximum};\\ A=36\\text{ cm}^2", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "The numbers are $x$ and $20-x$. Maximise $P=20x-x^2$.",
     "parts": [{"l": "", "q": "Two positive numbers have a sum of 20. Find the maximum value of their product.", "t": "num", "a": "100", "show": "10\\times10=100"}]},
    {"stem": "An open box is made from a 30 cm square sheet by cutting a square of side $x$ cm from each corner.", "calc": False,
     "hint": "The base is $(30-2x)$ by $(30-2x)$ and the height is $x$. $V'(x)=(30-2x)(30-6x)$; $x=15$ gives no box.",
     "parts": [
      {"l": "", "q": "Find the value of $x$ that maximises the volume.", "t": "num", "a": "5", "show": "V=x(30-2x)^2;\\ x=5"},
      {"l": "", "q": "Find the maximum volume.", "t": "num", "a": "2000", "show": "2000\\text{ cm}^3"}]},
    {"stem": None, "calc": False, "hint": "Width $2x$, height $12-x^2$: $A=2x(12-x^2)=24x-2x^3$.",
     "parts": [{"l": "", "q": "A rectangle has two vertices on the $x$-axis at $(\\pm x,\\ 0)$ and two on the curve $y=12-x^2$. Find the maximum area of the rectangle.", "t": "num", "a": "32",
                "show": "A=24x-2x^3;\\ x=2;\\ 32"}]},
    {"stem": "A closed cylinder has volume 500 cm³.", "calc": True,
     "hint": "$\\pi r^2h=500$, so $h=\\dfrac{500}{\\pi r^2}$. Put it into $S=2\\pi r^2+2\\pi rh$. Then solve $S'(r)=4\\pi r-\\dfrac{1000}{r^2}=0$, or use <b>menu → Analyze Graph → Minimum</b>.",
     "parts": [
      {"l": "a", "q": "Show that its surface area is $S=2\\pi r^2+\\dfrac{1000}{r}$.", "t": "self", "show": "$h=\\dfrac{500}{\\pi r^2}$, so $S=2\\pi r^2+2\\pi r\\times\\dfrac{500}{\\pi r^2}=2\\pi r^2+\\dfrac{1000}{r}$."},
      {"l": "b", "q": "Find the minimum surface area.", "t": "num", "a": "348.734", "show": "r=4.30\\text{ cm};\\ S=349\\text{ cm}^2", "chk": 2 * pi * (250 / pi) ** (2 / 3) + 1000 / (250 / pi) ** (1 / 3), "tol": 1e-3}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 9–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": "The curve $y=x^3+ax^2+bx$ has a stationary point at $(1,\\ -5)$.", "calc": False,
     "hint": "Two equations: the point is on the curve ($1+a+b=-5$) and $y'(1)=0$ ($3+2a+b=0$).",
     "parts": [
      {"l": "a", "q": "Find $a$ and $b$.", "t": "fill", "pieces": [{"tex": "a="}, {"s": 0}, {"tex": ",\\quad b="}, {"s": 1}], "slots": [{"a": "3"}, {"a": "-9"}], "show": "a=3,\\ b=-9", "marks": 4},
      {"l": "b", "q": "Find the coordinates of the other stationary point.", "t": "point", "a": "(-3, 27)", "show": "(-3,\\ 27)", "marks": 2},
      {"l": "b", "q": "Determine its nature.", "t": "choice", "opts": NATURE[:2], "a": 0, "show": "\\text{maximum}", "marks": 1}]},
    {"stem": None, "calc": False, "hint": "$y''=6x-6=0$ at $x=1$. Then check $y'(1)$.",
     "parts": [
      {"l": "", "q": "Find the coordinates of the point of inflexion of $y=x^3-3x^2+4$.", "t": "point", "a": "(1, 2)", "show": "(1,\\ 2)", "marks": 2},
      {"l": "", "q": "Show that it is not a stationary point.", "t": "self", "marks": 2, "show": "$y'(1)=3-6=-3\\neq0$."}]},
    {"stem": "A closed box has a square base of side $x$ cm and height $h$ cm. Its volume is 2000 cm³. The material for the top and base costs 3 cents per cm², and for the sides 2 cents per cm².", "calc": True,
     "hint": "$x^2h=2000$. Top and base: $2x^2$ cm² at 3 cents; four sides: $4xh$ cm² at 2 cents. Solve $C'(x)=12x-\\dfrac{16000}{x^2}=0$.",
     "parts": [
      {"l": "a", "q": "Write $h$ in terms of $x$.", "t": "expr", "a": "2000/x^2", "show": "h=\\dfrac{2000}{x^2}", "dom": [1, 10], "marks": 1},
      {"l": "b", "q": "Show that the cost, $C$ cents, is $C=6x^2+\\dfrac{16\\,000}{x}$.", "t": "self", "marks": 3, "show": "$C=3\\times2x^2+2\\times4xh=6x^2+8x\\times\\dfrac{2000}{x^2}=6x^2+\\dfrac{16000}{x}$."},
      {"l": "c", "q": "Find the value of $x$ that minimises the cost.", "t": "num", "a": "11.0064", "show": "x=11.0", "marks": 3, "chk": (16000 / 12) ** (1 / 3), "tol": 1e-3},
      {"l": "d", "q": "Find the minimum cost, in dollars.", "t": "num", "a": "21.8054", "show": "\\$21.81", "marks": 2, "web": "Give your answer in dollars, without the \\$ sign.",
       "wrong": [{"v": "2180.54", "msg": "That is in cents. Divide by 100.", "sf": True}]},
      {"l": "e", "q": "Use the second derivative to show this is a minimum.", "t": "self", "marks": 2, "show": "$C''(x)=12+\\dfrac{32000}{x^3}>0$ for $x>0$, so it is a minimum."}]}]}
 ]},
# ================================================================ Topic 20
{
 "id": "20", "file": "booklets/20-integration-areas.js", "pdf": "pdfs/AA-SL-20-integration-and-areas.pdf",
 "name": "Integration and areas",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "pi", "br"],
 "sections": [
  {"id": "indefinite", "tab": "Indefinite integrals", "title": "Indefinite integrals",
   "note": {"text": "From the formula booklet:",
            "laws": ["\\int x^n\\,dx=\\dfrac{x^{n+1}}{n+1}+C\\qquad \\int\\dfrac1x\\,dx=\\ln x+C\\qquad \\int e^x\\,dx=e^x+C",
                     "\\int\\sin x\\,dx=-\\cos x+C\\qquad \\int\\cos x\\,dx=\\sin x+C"],
            "after": "For $f(ax+b)$, integrate as usual and divide by $a$, e.g. $\\int e^{3x}\\,dx=\\tfrac13e^{3x}+C$. Don't forget $+C$."},
   "examples": [{"q": "Find $\\displaystyle\\int\\left(\\frac{4}{x^3}+\\sqrt x\\right)dx$ and $\\displaystyle\\int\\cos(4x+1)\\,dx$.",
     "rows": [["\\int\\left(4x^{-3}+x^{\\frac12}\\right)dx=-2x^{-2}+\\tfrac23x^{\\frac32}+C", "add 1 to the power, divide by the new power"],
              ["\\int\\cos(4x+1)\\,dx=\\tfrac14\\sin(4x+1)+C", "divide by the 4 inside"]]}],
   "qs": [
    {"stem": "Find", "calc": False, "hint": "Write each term as $ax^n$ first. Expand (d) and split (e) before integrating.",
     "web": "Include + C. Type powers like (2/3)x^(3/2).",
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\int(6x^2-4x+1)\\,dx$", "t": "expr", "a": "2x^3-2x^2+x", "plusC": True, "show": "2x^3-2x^2+x+C"},
      {"l": "b", "q": "$\\displaystyle\\int\\frac{3}{x^2}\\,dx$", "t": "expr", "a": "-3/x", "plusC": True, "show": "-\\dfrac3x+C", "dom": [0.5, 3]},
      {"l": "c", "q": "$\\displaystyle\\int\\sqrt x\\,dx$", "t": "expr", "a": "(2/3)x^(3/2)", "plusC": True, "show": "\\tfrac23x^{\\frac32}+C", "dom": [0.5, 3]},
      {"l": "d", "q": "$\\displaystyle\\int(x^2+1)^2\\,dx$", "t": "expr", "a": "x^5/5+2x^3/3+x", "plusC": True, "show": "\\tfrac{x^5}{5}+\\tfrac{2x^3}{3}+x+C"},
      {"l": "e", "q": "$\\displaystyle\\int\\frac{x^3-2x}{x}\\,dx$", "t": "expr", "a": "x^3/3-2x", "plusC": True, "show": "\\tfrac{x^3}{3}-2x+C", "dom": [0.5, 3]},
      {"l": "f", "q": "$\\displaystyle\\int(\\sin x+2\\cos x)\\,dx$", "t": "expr", "a": "-cos(x)+2sin(x)", "plusC": True, "show": "-\\cos x+2\\sin x+C"}]},
    {"stem": "Find", "calc": False, "hint": "For $f(ax+b)$, integrate as usual, then divide by $a$. $\\int\\dfrac{1}{2x+1}\\,dx=\\tfrac12\\ln(2x+1)+C$.", "web": "Include + C.",
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\int\\frac5x\\,dx$", "t": "expr", "a": "5ln(x)", "plusC": True, "show": "5\\ln x+C", "dom": [0.5, 3]},
      {"l": "b", "q": "$\\displaystyle\\int e^{3x}\\,dx$", "t": "expr", "a": "e^(3x)/3", "plusC": True, "show": "\\tfrac13e^{3x}+C", "dom": [-1, 1],
       "hints": [{"e": "3e^(3x)", "msg": "That differentiates $e^{3x}$. To integrate, divide by 3."}]},
      {"l": "c", "q": "$\\displaystyle\\int\\cos2x\\,dx$", "t": "expr", "a": "sin(2x)/2", "plusC": True, "show": "\\tfrac12\\sin2x+C"},
      {"l": "d", "q": "$\\displaystyle\\int\\frac{1}{2x+1}\\,dx$", "t": "expr", "a": "ln(2x+1)/2", "plusC": True, "show": "\\tfrac12\\ln(2x+1)+C", "dom": [0, 3]},
      {"l": "e", "q": "$\\displaystyle\\int(4x-3)^5\\,dx$", "t": "expr", "a": "(4x-3)^6/24", "plusC": True, "show": "\\dfrac{(4x-3)^6}{24}+C", "dom": [0.5, 1.2]},
      {"l": "f", "q": "$\\displaystyle\\int\\sin(3x-1)\\,dx$", "t": "expr", "a": "-cos(3x-1)/3", "plusC": True, "show": "-\\tfrac13\\cos(3x-1)+C"}]}]},
  {"id": "substitution", "tab": "Inspection", "title": "Inspection and substitution",
   "note": {"text": "Look for a function and its derivative:", "laws": ["\\int f'(x)\\bigl(f(x)\\bigr)^n\\,dx=\\dfrac{\\bigl(f(x)\\bigr)^{n+1}}{n+1}+C\\qquad \\int\\dfrac{f'(x)}{f(x)}\\,dx=\\ln|f(x)|+C"],
            "after": "Otherwise use $u=f(x)$. To find $f(x)$ from $f'(x)$, integrate, then use the given point to find $C$."},
   "examples": [{"q": "Find $\\displaystyle\\int x^2(x^3+1)^4\\,dx$.",
     "rows": [["u=x^3+1,\\quad du=3x^2\\,dx", "$x^2\\,dx$ is $\\tfrac13du$"],
              ["\\int\\tfrac13u^4\\,du=\\tfrac{1}{15}u^5+C", ""],
              ["=\\tfrac{1}{15}(x^3+1)^5+C", "put $x$ back"]]}],
   "qs": [
    {"stem": "Find", "calc": False, "hint": "Spot the inside function and its derivative. For (e), $\\dfrac{x}{\\sqrt{x^2+9}}=\\tfrac12(2x)(x^2+9)^{-\\frac12}$.", "web": "Include + C.",
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\int2x(x^2+1)^4\\,dx$", "t": "expr", "a": "(x^2+1)^5/5", "plusC": True, "show": "\\tfrac15(x^2+1)^5+C", "dom": [-1, 1]},
      {"l": "b", "q": "$\\displaystyle\\int xe^{x^2}\\,dx$", "t": "expr", "a": "e^(x^2)/2", "plusC": True, "show": "\\tfrac12e^{x^2}+C", "dom": [-1, 1]},
      {"l": "c", "q": "$\\displaystyle\\int\\cos x\\sin^3x\\,dx$", "t": "expr", "a": "sin(x)^4/4", "plusC": True, "show": "\\tfrac14\\sin^4x+C", "web": "Type sin⁴x as sin(x)^4."},
      {"l": "d", "q": "$\\displaystyle\\int\\frac{3x^2}{x^3+2}\\,dx$", "t": "expr", "a": "ln(x^3+2)", "plusC": True, "show": "\\ln(x^3+2)+C", "dom": [0, 3]},
      {"l": "e", "q": "$\\displaystyle\\int\\frac{x}{\\sqrt{x^2+9}}\\,dx$", "t": "expr", "a": "sqrt(x^2+9)", "plusC": True, "show": "\\sqrt{x^2+9}+C"}]},
    {"stem": "Find $f(x)$ in each case.", "calc": False, "hint": "Integrate, then put in the given point to find $C$.",
     "parts": [
      {"l": "a", "q": "$f'(x)=6x^2-2$ and $f(1)=5$", "t": "expr", "a": "2x^3-2x+5", "show": "2x^3-2x+5"},
      {"l": "b", "q": "$f'(x)=\\cos x$ and $f\\left(\\dfrac{\\pi}{2}\\right)=3$", "t": "expr", "a": "sin(x)+2", "show": "\\sin x+2"},
      {"l": "c", "q": "$f'(x)=e^{2x}$ and $f(0)=1$", "t": "expr", "a": "e^(2x)/2+1/2", "show": "\\tfrac12e^{2x}+\\tfrac12", "dom": [-1, 1]}]}]},
  {"id": "areas", "tab": "Definite integrals", "title": "Definite integrals and areas",
   "note": {"text": "Area between $y=f(x)$ and the $x$-axis $=\\displaystyle\\int_a^b|y|\\,dx$. Area between two curves $=\\displaystyle\\int_a^b|f(x)-g(x)|\\,dx$. Split the integral where the curve crosses the axis. On Paper 2, use your GDC.",
            "after": INTEG},
   "examples": [{"q": "Find the area enclosed by $y=x^2-2x$ and the $x$-axis.",
     "rows": [["x(x-2)=0\\Rightarrow x=0,\\ 2", "the limits"],
              ["\\int_0^2(x^2-2x)\\,dx=\\left[\\tfrac{x^3}{3}-x^2\\right]_0^2=-\\tfrac43", "negative: the region is below the axis"],
              ["\\text{area}=\\tfrac43", ""]]}],
   "qs": [
    {"stem": "Find the exact value of", "calc": False, "hint": "Integrate, then substitute the upper limit minus the lower limit.",
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\int_1^3(2x+1)\\,dx$", "t": "num", "a": "10", "show": "10"},
      {"l": "b", "q": "$\\displaystyle\\int_0^{\\pi/2}\\cos x\\,dx$", "t": "num", "a": "1", "show": "1"},
      {"l": "c", "q": "$\\displaystyle\\int_1^e\\frac1x\\,dx$", "t": "num", "a": "1", "show": "1"},
      {"l": "d", "q": "$\\displaystyle\\int_0^1e^{2x}\\,dx$", "t": "num", "a": "(e^2-1)/2", "exact": True, "show": "\\dfrac{e^2-1}{2}"},
      {"l": "e", "q": "$\\displaystyle\\int_0^{\\pi/4}\\sin2x\\,dx$", "t": "num", "a": "1/2", "show": "\\tfrac12"}]},
    {"stem": "Use your GDC to find", "calc": True, "hint": INTEG,
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\int_0^2e^{-x^2}\\,dx$", "t": "num", "a": "0.882081", "show": "0.882"},
      {"l": "b", "q": "$\\displaystyle\\int_1^4\\sqrt x\\ln x\\,dx$", "t": "num", "a": "4.28246", "show": "4.28"}]},
    {"stem": "Find the area of the region enclosed by", "calc": False,
     "hint": "Find where the curves meet (the limits). In (c), $y=x^2-4$ is below the axis for $0<x<2$: split at $x=2$ and make each part positive.",
     "parts": [
      {"l": "a", "q": "$y=4x-x^2$ and the $x$-axis", "t": "num", "a": "32/3", "show": "\\tfrac{32}{3}"},
      {"l": "b", "q": "$y=x^2$ and $y=4x$", "t": "num", "a": "32/3", "show": "\\tfrac{32}{3}"},
      {"l": "c", "q": "$y=x^2-4$, the $x$-axis and the lines $x=0$ and $x=3$", "t": "num", "a": "23/3", "show": "\\tfrac{16}{3}+\\tfrac73=\\tfrac{23}{3}",
       "wrong": [{"v": "-3", "msg": "That is the integral from 0 to 3, where the part below the axis cancels some of the part above. Split at $x=2$."}]}]},
    {"stem": None, "calc": True, "hint": INTERSECT + " Then use Numerical Integral of $\\sin x-0.5x$ from 0 to the intersection.",
     "parts": [{"l": "", "q": "Find the area of the region enclosed by $y=\\sin x$ and $y=0.5x$ for $x\\geqslant0$.", "t": "num", "a": "0.420798", "show": "\\text{meet at }x=0\\text{ and }1.90;\\ 0.421"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 9–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": None, "calc": False, "hint": "$x$ is half the derivative of $x^2-3$: the answer is $\\tfrac12\\cdot\\tfrac15(x^2-3)^5+C$.",
     "parts": [
      {"l": "a", "q": "Find $\\displaystyle\\int x(x^2-3)^4\\,dx$.", "t": "expr", "a": "(x^2-3)^5/10", "plusC": True, "show": "\\dfrac{(x^2-3)^5}{10}+C", "marks": 3, "dom": [-1, 1], "web": "Include + C."},
      {"l": "b", "q": "Hence find the exact value of $\\displaystyle\\int_0^2x(x^2-3)^4\\,dx$.", "t": "num", "a": "122/5", "show": "\\dfrac{1-(-243)}{10}=24.4", "marks": 2}]},
    {"stem": None, "calc": False, "hint": "$f(x)=\\tfrac32\\sin2x+C$. Put in $x=\\tfrac{\\pi}{4}$: $\\sin\\tfrac{\\pi}{2}=1$.",
     "parts": [{"l": "", "q": "$f'(x)=3\\cos2x$ and $f\\left(\\dfrac{\\pi}{4}\\right)=2$. Find $f(x)$.", "t": "expr", "a": "(3/2)sin(2x)+1/2", "show": "\\tfrac32\\sin2x+\\tfrac12", "marks": 4}]},
    {"stem": "The curves $y=6x-x^2$ and $y=x^2-2x$ meet at $O$ and $P$.", "calc": False,
     "hint": "$6x-x^2=x^2-2x$ gives $2x^2-8x=0$. The area is $\\int_0^4(8x-2x^2)\\,dx$. For (c), $\\int_0^k(8x-2x^2)\\,dx$ is half of that.",
     "parts": [
      {"l": "a", "q": "Find the coordinates of $P$.", "t": "point", "a": "(4, 8)", "show": "(4,\\ 8)", "marks": 2},
      {"l": "b", "q": "Find the area of the region enclosed by the two curves.", "t": "num", "a": "64/3", "show": "\\int_0^4(8x-2x^2)\\,dx=\\tfrac{64}{3}", "marks": 4},
      {"l": "c", "q": "The line $x=k$ divides this region into two parts of equal area. Find $k$.", "t": "num", "a": "2", "show": "4k^2-\\tfrac23k^3=\\tfrac{32}{3};\\ k=2", "marks": 3},
      {"l": "d", "q": "Find the area of the region enclosed by $y=6x-x^2$ and the $x$-axis.", "t": "num", "a": "36", "show": "36", "marks": 2}]}]}
 ]},
# ================================================================ Topic 21
{
 "id": "21", "file": "booklets/21-kinematics.js", "pdf": "pdfs/AA-SL-21-kinematics.pdf",
 "name": "Kinematics",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "pi", "br", "ge"],
 "sections": [
  {"id": "differentiating", "tab": "Differentiating", "title": "Differentiating",
   "note": {"text": "From the formula booklet:", "laws": ["v=\\dfrac{ds}{dt}\\qquad a=\\dfrac{dv}{dt}=\\dfrac{d^2s}{dt^2}"], "after": "The particle is at rest when $v=0$."},
   "examples": [{"q": "A particle has displacement $s=2t^3-9t^2+12t$ m. Find when it is at rest.",
     "rows": [["v=6t^2-18t+12=6(t-1)(t-2)", "differentiate"],
              ["v=0\\Rightarrow t=1\\text{ s and }t=2\\text{ s}", ""]]}],
   "qs": [
    {"stem": "A particle has displacement $s=t^3-6t^2+9t$ metres after $t$ seconds. Find", "calc": False,
     "hint": "Differentiate $s$ to get $v$, and $v$ to get $a$. 'At rest' means $v=0$. For (d), find $t$ where $a=0$ first.",
     "web": "Type answers in terms of t, e.g. 3t^2 − 4t.",
     "parts": [
      {"l": "a", "q": "$v$ in terms of $t$", "t": "expr", "a": "3t^2-12t+9", "vars": ["t"], "show": "v=3t^2-12t+9"},
      {"l": "a", "q": "$a$ in terms of $t$", "t": "expr", "a": "6t-12", "vars": ["t"], "show": "a=6t-12"},
      {"l": "b", "q": "the times when the particle is at rest", "t": "list", "a": ["1", "3"], "show": "t=1,\\ 3", "web": LIST},
      {"l": "c", "q": "the acceleration when $t=4$", "t": "num", "a": "12", "show": "12\\text{ m s}^{-2}"},
      {"l": "d", "q": "the velocity when the acceleration is zero", "t": "num", "a": "-3", "show": "t=2:\\ v=-3\\text{ m s}^{-1}"}]},
    {"stem": "A particle has velocity $v=4\\cos2t$ m s$^{-1}$, and $s=1$ when $t=0$.", "calc": False,
     "hint": "$a=\\dfrac{dv}{dt}$ (chain rule). $s=\\int v\\,dt=2\\sin2t+C$; use $s(0)=1$. At rest: $\\cos2t=0$.",
     "parts": [
      {"l": "a", "q": "Find $a$.", "t": "expr", "a": "-8sin(2t)", "vars": ["t"], "show": "-8\\sin2t"},
      {"l": "b", "q": "Find $s$ in terms of $t$.", "t": "expr", "a": "2sin(2t)+1", "vars": ["t"], "show": "2\\sin2t+1"},
      {"l": "c", "q": "Find the first time it is at rest.", "t": "num", "a": "pi/4", "exact": True, "show": "t=\\tfrac{\\pi}{4}"}]}]},
  {"id": "integrating", "tab": "Integrating", "title": "Integrating",
   "note": {"text": "$v=\\displaystyle\\int a\\,dt$ and $s=\\displaystyle\\int v\\,dt$. Use the initial conditions to find each constant: starting from $O$ means $s=0$ when $t=0$."},
   "examples": [{"q": "A particle starts from rest at $O$ with $a=12t$ m s$^{-2}$. Find $v$ and $s$.",
     "rows": [["v=6t^2+C,\\ v(0)=0\\Rightarrow v=6t^2", "'from rest' means $v=0$ at $t=0$"],
              ["s=2t^3+D,\\ s(0)=0\\Rightarrow s=2t^3", "'from $O$' means $s=0$ at $t=0$"]]}],
   "qs": [
    {"stem": "A particle starts from $O$ with velocity 3 m s$^{-1}$. Its acceleration is $a=6t-4$ m s$^{-2}$.", "calc": False,
     "hint": "$v=3t^2-4t+C$ with $v(0)=3$. Then $s=\\int v\\,dt$ with $s(0)=0$.",
     "parts": [
      {"l": "", "q": "Find $v$ in terms of $t$.", "t": "expr", "a": "3t^2-4t+3", "vars": ["t"], "show": "v=3t^2-4t+3"},
      {"l": "", "q": "Find $s$ in terms of $t$.", "t": "expr", "a": "t^3-2t^2+3t", "vars": ["t"], "show": "s=t^3-2t^2+3t"},
      {"l": "", "q": "Find $s$ when $t=2$.", "t": "num", "a": "6", "show": "6\\text{ m}"}]}]},
  {"id": "distance", "tab": "Displacement and distance", "title": "Displacement and distance",
   "note": {"text": "From the formula booklet:", "laws": ["\\text{displacement}=\\int_{t_1}^{t_2}v\\,dt\\qquad \\text{total distance}=\\int_{t_1}^{t_2}|v|\\,dt"],
            "after": "The particle changes direction where $v$ changes sign. It speeds up when $v$ and $a$ have the same sign. " + INTEG},
   "examples": [{"q": "$v=t-2$ m s$^{-1}$ for $0\\leqslant t\\leqslant3$. Find the displacement and the total distance.",
     "rows": [["\\int_0^3(t-2)\\,dt=\\left[\\tfrac{t^2}{2}-2t\\right]_0^3=-1.5\\text{ m}", "displacement"],
              ["\\int_0^2|t-2|\\,dt+\\int_2^3|t-2|\\,dt=2+0.5=2.5\\text{ m}", "split where $v=0$"]]}],
   "qs": [
    {"stem": "A particle starts from $O$ with velocity $v=t^2-4t+3$ m s$^{-1}$ for $0\\leqslant t\\leqslant4$.", "calc": False,
     "hint": "$v=(t-1)(t-3)$. For the distance, integrate over $[0,1]$, $[1,3]$ and $[3,4]$ separately and add the sizes.",
     "parts": [
      {"l": "a", "q": "Find when the particle changes direction.", "t": "list", "a": ["1", "3"], "show": "t=1\\text{ and }t=3", "web": LIST},
      {"l": "b", "q": "Find its displacement after 4 seconds.", "t": "num", "a": "4/3", "show": "\\tfrac43\\text{ m}"},
      {"l": "c", "q": "Find the total distance travelled in 4 seconds.", "t": "num", "a": "4", "show": "4\\text{ m}",
       "wrong": [{"v": "4/3", "msg": "That is the displacement. For distance, add the sizes of the three parts."}]}]},
    {"stem": "A particle has velocity $v=3\\sin t-1$ m s$^{-1}$ for $0\\leqslant t\\leqslant2\\pi$.", "calc": True,
     "hint": "Graph $v$ in a Graphs page (radian mode) and find the zeros. Displacement: Numerical Integral of $v$; distance: Numerical Integral of $|v|$ (abs from the templates key).",
     "parts": [
      {"l": "a", "q": "Find the times when the particle changes direction.", "t": "list", "a": ["0.339837", "2.80176"], "show": "t=0.340,\\ 2.80", "web": LIST},
      {"l": "b", "q": "Find the displacement over the whole interval.", "t": "num", "a": "-2pi", "show": "-2\\pi=-6.28\\text{ m}"},
      {"l": "c", "q": "Find the total distance travelled.", "t": "num", "a": "12.6731", "show": "12.7\\text{ m}"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 6–7 are Section A (short) and question 8 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 6, "stem": "A particle moves with velocity $v=3t^2-18t+24$ m s$^{-1}$, starting from $O$.", "calc": False,
     "hint": "$v=3(t-2)(t-4)$. $s=t^3-9t^2+24t$. For the distance, find $s(2)$, $s(4)$, $s(5)$ and add the sizes of the changes.",
     "parts": [
      {"l": "a", "q": "Find the times when the particle is at rest.", "t": "list", "a": ["2", "4"], "show": "t=2,\\ 4", "marks": 2, "web": LIST},
      {"l": "b", "q": "Find its displacement from $O$ when $t=2$.", "t": "num", "a": "20", "show": "s=t^3-9t^2+24t;\\ 20\\text{ m}", "marks": 2},
      {"l": "c", "q": "Find the total distance travelled in the first 5 seconds.", "t": "num", "a": "28", "show": "s(4)=16,\\ s(5)=20;\\ 20+4+4=28\\text{ m}", "marks": 3,
       "wrong": [{"v": "20", "msg": "That is the displacement at $t=5$. The particle turns round at $t=2$ and $t=4$, so add the sizes of each part."}]}]},
    {"stem": "A particle moves with velocity $v=e^{0.5t}-4$ m s$^{-1}$ for $0\\leqslant t\\leqslant4$.", "calc": True, "hint": "At rest: $e^{0.5t}=4$. " + INTEG + " Use $|v|$ for the distance.",
     "parts": [
      {"l": "a", "q": "Find the time when the particle is at rest.", "t": "num", "a": "2ln(4)", "show": "2\\ln4=2.77\\text{ s}", "marks": 2},
      {"l": "b", "q": "Find the total distance travelled.", "t": "num", "a": "6.95882", "show": "6.96\\text{ m}", "marks": 3},
      {"l": "c", "q": "Find the acceleration when $t=4$.", "t": "num", "a": "0.5e^2", "show": "0.5e^2=3.69\\text{ m s}^{-2}", "marks": 1}]},
    {"stem": "A particle starts from $O$ and moves with velocity $v=12t-3t^2$ m s$^{-1}$ for $0\\leqslant t\\leqslant5$.", "calc": False,
     "hint": "Max velocity where $a=12-6t=0$. $s=6t^2-t^3$. It turns at $t=4$: distance $=s(4)+|s(5)-s(4)|$. Speeding up where $v$ and $a$ have the same sign.",
     "parts": [
      {"l": "a", "q": "Find the maximum velocity.", "t": "num", "a": "12", "show": "a=12-6t=0\\text{ at }t=2;\\ 12\\text{ m s}^{-1}", "marks": 3},
      {"l": "b", "q": "Find the other time when the particle is at rest.", "t": "num", "a": "4", "show": "t=4", "marks": 1},
      {"l": "c", "q": "Find the displacement of the particle when $t=5$.", "t": "num", "a": "25", "show": "s=6t^2-t^3;\\ 25\\text{ m}", "marks": 3},
      {"l": "d", "q": "Find the total distance travelled.", "t": "num", "a": "39", "show": "s(4)=32;\\ 32+7=39\\text{ m}", "marks": 3},
      {"l": "e", "q": "Find the intervals of time when the particle is speeding up.", "t": "ineqs", "a": ["0<t<2", "4<t<=5"], "show": "0<t<2\\text{ and }4<t\\leqslant5", "marks": 2,
       "web": "Type it like 0 < t < 1 or 3 < t <= 6."}]}]}
 ]},
]
