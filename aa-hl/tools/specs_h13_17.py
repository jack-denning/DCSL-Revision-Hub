r"""AA HL booklets H13-H17, from the department's AA HL revision booklets (same questions and numbering).

Online, each PDF section is a tab with its rules box, a worked example and the questions; the
exam-style questions form the last tab, "Exam style". Calculator instructions are for the TI-Nspire CX (non-CAS).
"""
from math import sqrt, pi, log, exp, e, sin, cos, tan, atan, factorial

EXP = r"^(?:[^(]|\^\()*$"
EXPMSG = "Right terms. Now expand and simplify each one."
PF = {"re": r"^(?!.*\)\().*/.*/", "msg": "Right expression. Now split it into partial fractions."}
LIST = "Type all the answers, separated by commas."
INTC = "Finish with + c."
GENERAL = "Give the general solution, with one arbitrary constant, e.g. y = x ln|x| + Cx. Any equivalent form is accepted."
NINT = "On the TI-Nspire CX: <b>menu → Calculus → Numerical Integral</b>."
NSOLVE = "On the TI-Nspire CX: <b>menu → Algebra → Numerical Solve</b>."


def simp(f, a, b, n=20000):
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n)))


def euler(f, x, y, h, n):
    for _ in range(n):
        y, x = y + h * f(x, y), x + h
    return y


H15Q5 = [simp(lambda x: x * exp(-x), 0, 2), pi * simp(lambda x: x * x * exp(-2 * x), 0, 2)]
H16Q1 = euler(lambda x, y: x + y, 0, 1, 0.1, 3)
H16EX = 2 * exp(0.3) - 0.3 - 1
K8 = log(7 / 4) / 10
H16Q8e = euler(lambda t, T: -0.056 * (T - 20), 0, 90, 5, 2)
H17Q4 = sum((-1) ** n * 0.5 ** (2 * n + 1) / (factorial(n) * (2 * n + 1)) for n in range(4))
H17Q4b = simp(lambda x: exp(-x * x), 0, 0.5)
H17Q10d = 0.2 + 0.02 - 0.2 ** 4 / 12
H17Q10x = simp(lambda x: exp(x) * cos(x), 0, 0.2)


def eh(h):
    v = (1 + h) ** (1 / h)
    return [v, e - v]


def est_err(h):
    v, er = eh(h)
    return {"t": "fill", "pieces": [{"tex": "\\text{estimate}="}, {"s": 0}, {"tex": ",\\ \\ \\text{error}="}, {"s": 1}],
            "slots": [{"a": repr(v), "approx": True}, {"a": repr(er), "approx": True}], "show": f"{v:.6g};\\ {er:.3g}"}


BOOKLETS = [
# ================================================================ H13
{
 "id": "H13", "file": "booklets/H13-limits-implicit-related-rates.js", "pdf": "pdfs/AA-HL-H13-limits-implicit-differentiation-and-related-rates.pdf",
 "name": "Limits, implicit differentiation and related rates",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "pi", "br", "pm"],
 "sections": [
  {"id": "principles", "tab": "First principles", "title": "First principles, continuity and differentiability",
   "note": {"text": "From the formula booklet: $f'(x)=\\displaystyle\\lim_{h\\to0}\\dfrac{f(x+h)-f(x)}{h}$. A piecewise function is differentiable at a join if the pieces meet (continuity) and their gradients agree there."},
   "examples": [{"q": "Differentiate $f(x)=x^2$ from first principles.",
     "rows": [["\\dfrac{(x+h)^2-x^2}{h}=\\dfrac{2xh+h^2}{h}", "expand and cancel the $x^2$"],
              ["=2x+h", "divide by $h$ before letting $h\\to0$"],
              ["f'(x)=\\lim_{h\\to0}(2x+h)=2x", ""]]}],
   "qs": [
    {"stem": "Differentiate from first principles", "calc": False,
     "hint": "Write down $\\dfrac{f(x+h)-f(x)}{h}$, simplify the top, cancel the $h$, then let $h\\to0$. For (b), combine $\\dfrac{1}{x+h}-\\dfrac1x$ into one fraction first.",
     "parts": [
      {"l": "a", "q": "$f(x)=x^3$", "t": "self", "show": "$\\dfrac{(x+h)^3-x^3}{h}=\\dfrac{3x^2h+3xh^2+h^3}{h}=3x^2+3xh+h^2\\to3x^2$ as $h\\to0$."},
      {"l": "b", "q": "$f(x)=\\dfrac1x$", "t": "self", "show": "$\\dfrac{\\frac{1}{x+h}-\\frac1x}{h}=\\dfrac{-h}{hx(x+h)}=\\dfrac{-1}{x(x+h)}\\to-\\dfrac{1}{x^2}$ as $h\\to0$."}]},
    {"stem": "$f(x)=\\begin{cases}x^2, & x\\leqslant1\\\\ ax+b, & x>1\\end{cases}$", "calc": False,
     "hint": "Continuous: the pieces meet at $x=1$, so $a+b=1$. Differentiable: the gradients agree at $x=1$, so $a=2\\times1$.",
     "parts": [{"l": "", "q": "Find $a$ and $b$ so that $f$ is continuous and differentiable at $x=1$.", "t": "fill", "pieces": [{"tex": "a="}, {"s": 0}, {"tex": ",\\ \\ b="}, {"s": 1}],
                "slots": [{"a": "2"}, {"a": "-1"}], "show": "a=2,\\ b=-1"}]},
    {"stem": "$f(x)=xe^x$.", "calc": False, "hint": "Use the product rule, then spot the pattern: each derivative adds 1 to the number in the bracket.",
     "parts": [
      {"l": "", "q": "Find $f'(x)$.", "t": "expr", "a": "(x+1)e^x", "show": "(x+1)e^x"},
      {"l": "", "q": "Find $f''(x)$.", "t": "expr", "a": "(x+2)e^x", "show": "(x+2)e^x"},
      {"l": "", "q": "Find $f'''(x)$.", "t": "expr", "a": "(x+3)e^x", "show": "(x+3)e^x"},
      {"l": "", "q": "Suggest an expression for $f^{(n)}(x)$.", "t": "expr", "a": "(x+n)e^x", "vars": ["x", "n"], "dom": [0, 4], "show": "(x+n)e^x"}]}]},
  {"id": "limits", "tab": "Limits", "title": "Limits and l’Hôpital’s rule",
   "note": {"text": "If $\\displaystyle\\lim_{x\\to a}\\dfrac{f(x)}{g(x)}$ has the form $\\tfrac00$ or $\\tfrac\\infty\\infty$, then it equals $\\displaystyle\\lim_{x\\to a}\\dfrac{f'(x)}{g'(x)}$. The rule may need to be used more than once."},
   "examples": [{"q": "Find $\\displaystyle\\lim_{x\\to0}\\dfrac{e^{2x}-1}{\\sin x}$.",
     "rows": [["\\text{form }\\tfrac00", "check before using the rule"],
              ["\\lim_{x\\to0}\\dfrac{2e^{2x}}{\\cos x}", "differentiate the top and the bottom separately"],
              ["=\\dfrac{2}{1}=2", ""]]}],
   "qs": [
    {"stem": "Find", "calc": False,
     "hint": "Check the form is $\\tfrac00$ or $\\tfrac\\infty\\infty$, then differentiate the top and bottom separately. (b) and (c) need the rule twice. (f) Write $x\\ln x=\\dfrac{\\ln x}{1/x}$.",
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\lim_{x\\to0}\\dfrac{\\sin3x}{x}$", "t": "num", "a": "3", "show": "3", "chk": sin(3e-6) / 1e-6, "tol": 1e-6},
      {"l": "b", "q": "$\\displaystyle\\lim_{x\\to0}\\dfrac{1-\\cos x}{x^2}$", "t": "num", "a": "1/2", "show": "\\tfrac12", "chk": (1 - cos(1e-3)) / 1e-6, "tol": 1e-6},
      {"l": "c", "q": "$\\displaystyle\\lim_{x\\to0}\\dfrac{e^x-1-x}{x^2}$", "t": "num", "a": "1/2", "show": "\\tfrac12", "chk": (exp(1e-4) - 1 - 1e-4) / 1e-8, "tol": 1e-4},
      {"l": "d", "q": "$\\displaystyle\\lim_{x\\to\\infty}\\dfrac{x^2}{e^x}$", "t": "num", "a": "0", "show": "0"},
      {"l": "e", "q": "$\\displaystyle\\lim_{x\\to2}\\dfrac{x^3-8}{x^2-4}$", "t": "num", "a": "3", "show": "3", "chk": (2.000001 ** 3 - 8) / (2.000001 ** 2 - 4), "tol": 1e-5},
      {"l": "f", "q": "$\\displaystyle\\lim_{x\\to0^+}x\\ln x$", "t": "num", "a": "0", "show": "0"}]}]},
  {"id": "implicit", "tab": "Implicit", "title": "Implicit differentiation",
   "note": {"text": "Differentiate each term with respect to $x$: $\\dfrac{d}{dx}\\left(y^n\\right)=ny^{n-1}\\dfrac{dy}{dx}$, and use the product rule for terms such as $xy$."},
   "examples": [{"q": "Find $\\dfrac{dy}{dx}$ at $(1,\\ 2)$ for the curve $x^2y+y^2=6$.",
     "rows": [["2xy+x^2\\dfrac{dy}{dx}+2y\\dfrac{dy}{dx}=0", "product rule on $x^2y$; chain rule on $y^2$"],
              ["4+\\dfrac{dy}{dx}+4\\dfrac{dy}{dx}=0", "substitute $x=1$, $y=2$"],
              ["\\dfrac{dy}{dx}=-\\tfrac45", ""]]}],
   "qs": [
    {"stem": "Find $\\dfrac{dy}{dx}$ at the given point.", "calc": False,
     "hint": "Differentiate every term with respect to $x$ (with $\\dfrac{dy}{dx}$ after each $y$ term), substitute the point, then solve for $\\dfrac{dy}{dx}$.",
     "parts": [
      {"l": "a", "q": "$x^2+y^2=25$; $\\ (3,\\ 4)$", "t": "num", "a": "-3/4", "show": "-\\tfrac34"},
      {"l": "b", "q": "$x^3+y^3=9xy$; $\\ (2,\\ 4)$", "t": "num", "a": "4/5", "show": "\\tfrac45", "chk": (9 * 4 - 3 * 4) / (3 * 16 - 9 * 2)},
      {"l": "c", "q": "$e^y+xy=e$; $\\ (0,\\ 1)$", "t": "num", "a": "-1/e", "exact": True, "show": "-\\tfrac1e"}]},
    {"stem": None, "calc": False, "hint": "Use your gradient from 5(b) and the point $(2,\\ 4)$: $y-4=\\tfrac45(x-2)$.",
     "parts": [{"l": "", "q": "Find the equation of the tangent to $x^3+y^3=9xy$ at $(2,\\ 4)$.", "t": "eqn", "a": "y=4/5x+12/5", "show": "y=\\tfrac45x+\\tfrac{12}{5}", "through": [2, 4]}]}]},
  {"id": "rates", "tab": "Related rates", "title": "Related rates and optimisation",
   "note": {"text": "Use the chain rule, e.g. $\\dfrac{dV}{dt}=\\dfrac{dV}{dr}\\times\\dfrac{dr}{dt}$. Write an equation linking the variables before you differentiate, and substitute values only after differentiating."},
   "examples": [{"q": "The radius of a circle increases at $0.2$ cm s$^{-1}$. Find the rate of increase of its area when $r=5$ cm.",
     "rows": [["A=\\pi r^2,\\ \\ \\dfrac{dA}{dr}=2\\pi r", "the equation linking the variables"],
              ["\\dfrac{dA}{dt}=2\\pi r\\times\\dfrac{dr}{dt}=2\\pi(5)(0.2)", "chain rule, then substitute"],
              ["=2\\pi\\approx6.28\\text{ cm}^2\\text{ s}^{-1}", ""]]}],
   "qs": [
    {"stem": "A 5 m ladder leans against a vertical wall. The foot slides away from the wall at 0.5 m s$^{-1}$. Let $x$ m be the distance of the foot from the wall and $y$ m the height of the top.",
     "calc": False, "hint": "$x^2+y^2=25$, so $2x\\dfrac{dx}{dt}+2y\\dfrac{dy}{dt}=0$. When $x=3$, $y=4$.",
     "parts": [{"l": "", "q": "Find $\\dfrac{dy}{dt}$ when the foot is 3 m from the wall.", "t": "num", "a": "-0.375", "show": "-0.375\\text{ m s}^{-1}\\text{ (moving down)}", "chk": -3 / 4 * 0.5,
                "wrong": [{"v": "0.375", "msg": "Right size, but the top is moving <b>down</b>, so $\\dfrac{dy}{dt}$ is negative."}]}]},
    {"stem": None, "calc": True,
     "hint": "(a) $V=\\tfrac43\\pi r^3$, so $\\dfrac{dV}{dr}=4\\pi r^2$. (b) $\\tan\\theta=\\dfrac{h}{50}$, so $\\sec^2\\theta\\dfrac{d\\theta}{dt}=\\dfrac{1}{50}\\dfrac{dh}{dt}$; when $h=40$, $\\sec^2\\theta=1+0.8^2$.",
     "parts": [
      {"l": "a", "q": "The volume of a spherical balloon increases at 100 cm$^3$ s$^{-1}$. Find the rate of increase of the radius when $r=5$ cm.", "t": "num", "a": "1/pi", "show": "\\tfrac1\\pi\\approx0.318\\text{ cm s}^{-1}",
       "chk": 100 / (4 * pi * 25)},
      {"l": "b", "q": "A balloon rises vertically at 3 m s$^{-1}$ from a point 50 m from an observer. Find the rate of change of the angle of elevation when the balloon is 40 m high.", "t": "num",
       "a": repr(3 / (50 * 1.64)), "show": "0.0366\\text{ rad s}^{-1}", "web": "Give your answer in radians per second, to 3 s.f."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 9–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": "A curve has equation $x^2+xy+y^2=7$.", "calc": False,
     "hint": "(a) $2x+y+x\\dfrac{dy}{dx}+2y\\dfrac{dy}{dx}=0$. (b) Horizontal tangent: $2x+y=0$, so $y=-2x$. Substitute into the curve.",
     "parts": [
      {"l": "a", "q": "Find $\\dfrac{dy}{dx}$ in terms of $x$ and $y$.", "t": "expr", "a": "-(2x+y)/(x+2y)", "vars": ["x", "y"], "dom": [0.3, 2], "show": "-\\dfrac{2x+y}{x+2y}", "marks": 3},
      {"l": "b", "q": "Find the exact coordinates of the points where the tangent is horizontal.", "t": "points", "a": ["(sqrt(7/3),-2sqrt(7/3))", "(-sqrt(7/3),2sqrt(7/3))"], "exact": True, "marks": 4,
       "show": "\\left(\\sqrt{\\tfrac73},\\ -2\\sqrt{\\tfrac73}\\right),\\ \\left(-\\sqrt{\\tfrac73},\\ 2\\sqrt{\\tfrac73}\\right)", "web": "Type both points, e.g. (√(7/3), -2√(7/3)), …"}]},
    {"stem": "Find", "calc": False, "hint": "Both have the form $\\tfrac00$. Use l'Hôpital's rule twice for (a) and three times for (b) (or write $\\sec^2x-1=\\tan^2x$).",
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\lim_{x\\to0}\\dfrac{x\\sin x}{1-\\cos x}$", "t": "num", "a": "2", "show": "2", "marks": 4, "chk": 1e-3 * sin(1e-3) / (1 - cos(1e-3)), "tol": 1e-5},
      {"l": "b", "q": "$\\displaystyle\\lim_{x\\to0}\\dfrac{\\tan x-x}{x^3}$", "t": "num", "a": "1/3", "show": "\\tfrac13", "marks": 4, "chk": (tan(1e-3) - 1e-3) / 1e-9, "tol": 1e-5}]},
    {"stem": "A conical tank, vertex down, has radius 3 m and height 6 m. Water is pumped in at 2 m$^3$ per minute. When the depth is $h$ m the surface has radius $r$ m.", "calc": True,
     "hint": "(a) Similar triangles: $r=\\tfrac h2$. (b) $\\dfrac{dV}{dh}=\\dfrac{\\pi h^2}{4}$, so $\\dfrac{dh}{dt}=\\dfrac{2}{\\pi h^2/4}$. (c) $A=\\pi r^2=\\dfrac{\\pi h^2}{4}$, so $\\dfrac{dA}{dt}=\\dfrac{\\pi h}{2}\\dfrac{dh}{dt}$. "
             "(d) The cylinder's height is $6-2x$; differentiate $V=\\pi\\left(6x^2-2x^3\\right)$.",
     "parts": [
      {"l": "a", "q": "Show that the volume of water is $V=\\dfrac{\\pi h^3}{12}$.", "t": "self", "marks": 2, "show": "By similar triangles $\\dfrac rh=\\dfrac36$, so $r=\\dfrac h2$ and $V=\\tfrac13\\pi\\left(\\dfrac h2\\right)^2h=\\dfrac{\\pi h^3}{12}$."},
      {"l": "b", "q": "Find the rate of increase of the depth when $h=4$.", "t": "num", "a": "1/(2pi)", "show": "\\dfrac{1}{2\\pi}\\approx0.159\\text{ m min}^{-1}", "marks": 3, "chk": 2 / (pi * 16 / 4)},
      {"l": "c", "q": "Find the rate of increase of the area of the water surface when $h=4$.", "t": "num", "a": "1", "show": "A=\\dfrac{\\pi h^2}{4};\\ 1\\text{ m}^2\\text{ min}^{-1}", "marks": 3, "chk": pi * 4 / 2 * (1 / (2 * pi))},
      {"l": "d", "q": "A cylinder of radius $x$ fits inside the cone, with its axis along the axis of the cone and its upper face level with the top of the cone. Show that its volume is $\\pi x^2(6-2x)$.", "t": "self", "marks": 2,
       "show": "At radius $x$ the cone's surface is at height $2x$ (similar triangles), so the cylinder's height is $6-2x$ and $V=\\pi x^2(6-2x)$."},
      {"l": "d", "q": "Find the maximum volume.", "t": "num", "a": "8pi", "show": "x=2,\\ V_{\\max}=8\\pi\\approx25.1\\text{ m}^3", "marks": 3, "chk": pi * 4 * 2}]}]}
 ]},
# ================================================================ H14
{
 "id": "H14", "file": "booklets/H14-further-calculus.js", "pdf": "pdfs/AA-HL-H14-further-differentiation-and-integration.pdf",
 "name": "Further differentiation and integration",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "sin", "cos", "tan", "arcsin", "arctan", "abs", "c"],
 "sections": [
  {"id": "standard", "tab": "Standard results", "title": "Derivatives and standard integrals",
   "note": {"text": "All of these derivatives, and the integrals $\\displaystyle\\int\\dfrac{1}{a^2+x^2}\\,dx=\\dfrac1a\\arctan\\dfrac xa+C$ and $\\displaystyle\\int\\dfrac{1}{\\sqrt{a^2-x^2}}\\,dx=\\arcsin\\dfrac xa+C$, are in the formula booklet."},
   "examples": [{"q": "Differentiate $y=\\arctan(x^2)$.",
     "rows": [["\\dfrac{d}{du}\\arctan u=\\dfrac{1}{1+u^2}", "from the formula booklet"],
              ["\\dfrac{dy}{dx}=\\dfrac{1}{1+x^4}\\times2x=\\dfrac{2x}{1+x^4}", "chain rule with $u=x^2$"]]},
    {"q": "Find $\\displaystyle\\int\\dfrac{1}{\\sqrt{9-x^2}}\\,dx$.",
     "rows": [["a=3:\\ \\arcsin\\dfrac x3+C", "match it to the formula booklet result"]]}],
   "qs": [
    {"stem": "Differentiate", "calc": False, "hint": "Use the formula booklet derivatives with the chain or product rule. $\\dfrac{d}{dx}a^x=a^x\\ln a$ and $\\dfrac{d}{dx}\\log_ax=\\dfrac{1}{x\\ln a}$.",
     "web": "Type inverse trig functions like arcsin(2x), and sec²x as sec(x)^2.",
     "parts": [
      {"l": "a", "q": "$\\tan3x$", "t": "expr", "a": "3sec(3x)^2", "dom": [-0.4, 0.4], "show": "3\\sec^23x"},
      {"l": "b", "q": "$x^2\\cot x$", "t": "expr", "a": "2x*cot(x)-x^2*cosec(x)^2", "dom": [0.3, 1.3], "show": "2x\\cot x-x^2\\operatorname{cosec}^2x"},
      {"l": "c", "q": "$\\sec^2x$", "t": "expr", "a": "2sec(x)^2*tan(x)", "dom": [-1, 1], "show": "2\\sec^2x\\tan x"},
      {"l": "d", "q": "$5^x$", "t": "expr", "a": "5^x*ln(5)", "show": "5^x\\ln5"},
      {"l": "e", "q": "$\\log_2\\left(x^2+1\\right)$", "t": "expr", "a": "2x/((x^2+1)ln(2))", "show": "\\dfrac{2x}{\\left(x^2+1\\right)\\ln2}"},
      {"l": "f", "q": "$\\arcsin2x$", "t": "expr", "a": "2/sqrt(1-4x^2)", "dom": [-0.45, 0.45], "show": "\\dfrac{2}{\\sqrt{1-4x^2}}"},
      {"l": "g", "q": "$\\arctan\\dfrac x3$", "t": "expr", "a": "3/(9+x^2)", "show": "\\dfrac{3}{9+x^2}"},
      {"l": "h", "q": "$x\\arccos x$", "t": "expr", "a": "arccos(x)-x/sqrt(1-x^2)", "dom": [-0.9, 0.9], "show": "\\arccos x-\\dfrac{x}{\\sqrt{1-x^2}}"}]},
    {"stem": "Integrate", "calc": False, "hint": "Match each to a standard result. For (f), write $\\dfrac{1}{1+4x^2}=\\dfrac14\\cdot\\dfrac{1}{\\frac14+x^2}$, or use the substitution $u=2x$.", "web": INTC,
     "parts": [
      {"l": "a", "q": "$\\dfrac{1}{x^2+9}$", "t": "expr", "a": "(1/3)arctan(x/3)", "plusC": True, "show": "\\tfrac13\\arctan\\dfrac x3+C"},
      {"l": "b", "q": "$\\dfrac{1}{\\sqrt{4-x^2}}$", "t": "expr", "a": "arcsin(x/2)", "plusC": True, "dom": [-1.5, 1.5], "show": "\\arcsin\\dfrac x2+C"},
      {"l": "c", "q": "$\\sec^22x$", "t": "expr", "a": "(1/2)tan(2x)", "plusC": True, "dom": [-0.6, 0.6], "show": "\\tfrac12\\tan2x+C"},
      {"l": "d", "q": "$3^x$", "t": "expr", "a": "3^x/ln(3)", "plusC": True, "show": "\\dfrac{3^x}{\\ln3}+C"},
      {"l": "e", "q": "$\\sec x\\tan x$", "t": "expr", "a": "sec(x)", "plusC": True, "dom": [-1, 1], "show": "\\sec x+C"},
      {"l": "f", "q": "$\\dfrac{1}{1+4x^2}$", "t": "expr", "a": "(1/2)arctan(2x)", "plusC": True, "show": "\\tfrac12\\arctan2x+C"}]}]},
  {"id": "partial", "tab": "Partial fractions", "title": "Partial fractions",
   "note": {"text": "Split into partial fractions first, then integrate each term to a logarithm: $\\displaystyle\\int\\dfrac{k}{ax+b}\\,dx=\\dfrac ka\\ln|ax+b|+C$."},
   "examples": [{"q": "Find $\\displaystyle\\int\\dfrac{2}{x^2-1}\\,dx$.",
     "rows": [["\\dfrac{2}{(x-1)(x+1)}=\\dfrac{1}{x-1}-\\dfrac{1}{x+1}", "partial fractions"],
              ["\\ln|x-1|-\\ln|x+1|+C=\\ln\\left|\\dfrac{x-1}{x+1}\\right|+C", "integrate each term"]]}],
   "qs": [
    {"stem": "Find", "calc": False,
     "hint": "Split into partial fractions, then integrate each to a logarithm. For (c), divide first: $\\dfrac{x^2}{x^2-1}=1+\\dfrac{1}{x^2-1}$.", "web": "Type ln with modulus signs, e.g. ln|x-2|, and finish with + c.",
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\int\\dfrac{5x+1}{(x-1)(x+2)}\\,dx$", "t": "expr", "a": "2ln(abs(x-1))+3ln(abs(x+2))", "plusC": True, "dom": [1.5, 4], "show": "2\\ln|x-1|+3\\ln|x+2|+C"},
      {"l": "b", "q": "$\\displaystyle\\int\\dfrac{1}{x^2-4}\\,dx$", "t": "expr", "a": "(1/4)ln(abs((x-2)/(x+2)))", "plusC": True, "dom": [2.5, 5], "show": "\\tfrac14\\ln\\left|\\dfrac{x-2}{x+2}\\right|+C"},
      {"l": "c", "q": "$\\displaystyle\\int\\dfrac{x^2}{x^2-1}\\,dx$", "t": "expr", "a": "x+(1/2)ln(abs((x-1)/(x+1)))", "plusC": True, "dom": [1.5, 4], "show": "x+\\tfrac12\\ln\\left|\\dfrac{x-1}{x+1}\\right|+C"}]}]},
  {"id": "substitution", "tab": "Substitution", "title": "Integration by substitution",
   "note": {"text": "Choose $u$, find $du$ in terms of $dx$, and change everything (including limits) into $u$."},
   "examples": [{"q": "Find $\\displaystyle\\int_0^1x\\left(x^2+1\\right)^3\\,dx$ using $u=x^2+1$.",
     "rows": [["du=2x\\,dx;\\ \\ x=0\\Rightarrow u=1,\\ x=1\\Rightarrow u=2", "change $dx$ and the limits"],
              ["\\int_1^2\\tfrac12u^3\\,du=\\left[\\tfrac{u^4}{8}\\right]_1^2", ""],
              ["=2-\\tfrac18=\\tfrac{15}{8}", ""]]}],
   "qs": [
    {"stem": "Find", "calc": False,
     "hint": "(a) $x=u-1$, so the integrand becomes $(u-1)u^{\\frac12}$. (b) $du=2x\\,dx$ and the limits become 0 and 1. (c) Let $u=e^x$. (d) Let $u=\\sin x$.", "web": INTC,
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\int x\\sqrt{x+1}\\,dx$, using $u=x+1$", "t": "expr", "a": "(2/5)(x+1)^(5/2)-(2/3)(x+1)^(3/2)", "plusC": True, "dom": [0, 3], "show": "\\tfrac25(x+1)^{5/2}-\\tfrac23(x+1)^{3/2}+C"},
      {"l": "b", "q": "$\\displaystyle\\int_0^1\\dfrac{x}{1+x^4}\\,dx$, using $u=x^2$", "t": "num", "a": "pi/8", "exact": True, "show": "\\tfrac\\pi8", "chk": simp(lambda x: x / (1 + x ** 4), 0, 1)},
      {"l": "c", "q": "$\\displaystyle\\int\\dfrac{e^x}{1+e^{2x}}\\,dx$", "t": "expr", "a": "arctan(e^x)", "plusC": True, "show": "\\arctan e^x+C"},
      {"l": "d", "q": "$\\displaystyle\\int\\sin^3x\\cos x\\,dx$", "t": "expr", "a": "(1/4)sin(x)^4", "plusC": True, "show": "\\tfrac14\\sin^4x+C"}]}]},
  {"id": "parts", "tab": "By parts", "title": "Integration by parts",
   "note": {"text": "From the formula booklet: $\\displaystyle\\int u\\dfrac{dv}{dx}\\,dx=uv-\\int v\\dfrac{du}{dx}\\,dx$. Choose $u$ to become simpler when differentiated; for $\\ln x$ or $\\arctan x$, write it as $1\\times\\ln x$."},
   "examples": [{"q": "Find $\\displaystyle\\int x\\cos x\\,dx$.",
     "rows": [["u=x,\\ \\ \\dfrac{dv}{dx}=\\cos x\\;\\Rightarrow\\;v=\\sin x", "$x$ becomes simpler when differentiated"],
              ["x\\sin x-\\int\\sin x\\,dx", "the formula"],
              ["=x\\sin x+\\cos x+C", ""]]}],
   "qs": [
    {"stem": "Find", "calc": False, "hint": "(b) needs parts twice. For (c) and (d), let $u=\\ln x$ or $u=\\arctan x$ and $\\dfrac{dv}{dx}=1$.", "web": INTC,
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\int xe^{2x}\\,dx$", "t": "expr", "a": "(x/2-1/4)e^(2x)", "plusC": True, "show": "\\left(\\tfrac x2-\\tfrac14\\right)e^{2x}+C"},
      {"l": "b", "q": "$\\displaystyle\\int x^2\\sin x\\,dx$", "t": "expr", "a": "-x^2cos(x)+2x*sin(x)+2cos(x)", "plusC": True, "show": "-x^2\\cos x+2x\\sin x+2\\cos x+C"},
      {"l": "c", "q": "$\\displaystyle\\int\\ln x\\,dx$", "t": "expr", "a": "x*ln(x)-x", "plusC": True, "dom": [0.5, 3], "show": "x\\ln x-x+C"},
      {"l": "d", "q": "$\\displaystyle\\int\\arctan x\\,dx$", "t": "expr", "a": "x*arctan(x)-(1/2)ln(1+x^2)", "plusC": True, "show": "x\\arctan x-\\tfrac12\\ln\\left(1+x^2\\right)+C"}]},
    {"stem": None, "calc": False, "hint": "Integrate by parts twice. The original integral appears again on the right: call it $I$ and solve for $I$.",
     "parts": [{"l": "", "q": "Use integration by parts twice to find $\\displaystyle\\int e^x\\sin x\\,dx$.", "t": "expr", "a": "(1/2)e^x(sin(x)-cos(x))", "plusC": True, "show": "\\tfrac12e^x(\\sin x-\\cos x)+C", "web": INTC}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 7–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 7, "stem": None, "calc": False, "hint": "By parts with $u=x$: $\\left[x\\sin x\\right]_0^{\\pi/2}-\\int_0^{\\pi/2}\\sin x\\,dx$.",
     "parts": [{"l": "", "q": "Find the exact value of $\\displaystyle\\int_0^{\\pi/2}x\\cos x\\,dx$.", "t": "num", "a": "pi/2-1", "exact": True, "show": "\\tfrac\\pi2-1", "marks": 4, "chk": simp(lambda x: x * cos(x), 0, pi / 2)}]},
    {"stem": None, "calc": False, "hint": "$x=u-1$ and the limits become 1 and 4: $\\int_1^4\\left(u^{1/2}-u^{-1/2}\\right)du$.",
     "parts": [{"l": "", "q": "Use the substitution $u=x+1$ to find the exact value of $\\displaystyle\\int_0^3\\dfrac{x}{\\sqrt{x+1}}\\,dx$.", "t": "num", "a": "8/3", "show": "\\tfrac83", "marks": 5, "chk": simp(lambda x: x / sqrt(x + 1), 0, 3)}]},
    {"stem": None, "calc": False, "hint": "(a) $3x+1\\equiv A(x+1)+B(x-1)$. (b) Integrate to $2\\ln(x-1)+\\ln(x+1)$ and use the laws of logarithms.",
     "parts": [
      {"l": "a", "q": "Express $\\dfrac{3x+1}{x^2-1}$ in partial fractions.", "t": "expr", "a": "2/(x-1)+1/(x+1)", "form": PF, "dom": [1.5, 4], "show": "\\dfrac{2}{x-1}+\\dfrac{1}{x+1}", "marks": 2},
      {"l": "b", "q": "Hence show that $\\displaystyle\\int_2^3\\dfrac{3x+1}{x^2-1}\\,dx=\\ln\\dfrac{16}{3}$.", "t": "self", "marks": 4,
       "show": "$\\left[2\\ln(x-1)+\\ln(x+1)\\right]_2^3=(2\\ln2+\\ln4)-(0+\\ln3)=\\ln\\dfrac{4\\times4}{3}=\\ln\\dfrac{16}{3}$."}]},
    {"stem": "$I_n=\\displaystyle\\int_0^1x^ne^x\\,dx$ for $n\\geqslant0$.", "calc": True,
     "hint": "(b) By parts with $u=x^n$, $\\dfrac{dv}{dx}=e^x$. (c) Use (b) with $n=1,\\ 2,\\ 3$ in turn. (d) " + NINT + " (e) On $(0,\\ 1]$, $x^ne^x\\leqslant ex^n$.",
     "parts": [
      {"l": "a", "q": "Find the exact value of $I_0$.", "t": "num", "a": "e-1", "exact": True, "show": "e-1", "marks": 1},
      {"l": "b", "q": "Show that $I_n=e-nI_{n-1}$ for $n\\geqslant1$.", "t": "self", "marks": 3, "show": "With $u=x^n$, $v=e^x$: $I_n=\\left[x^ne^x\\right]_0^1-n\\int_0^1x^{n-1}e^x\\,dx=e-nI_{n-1}$."},
      {"l": "c", "q": "Hence find the exact values of $I_1$, $I_2$ and $I_3$.", "t": "fill", "pieces": [{"tex": "I_1="}, {"s": 0}, {"tex": ",\\ \\ I_2="}, {"s": 1}, {"tex": ",\\ \\ I_3="}, {"s": 2}],
       "slots": [{"a": "1"}, {"a": "e-2"}, {"a": "6-2e"}], "show": "1,\\ e-2,\\ 6-2e", "marks": 3,
       "chk": [simp(lambda x: x * exp(x), 0, 1), simp(lambda x: x * x * exp(x), 0, 1), simp(lambda x: x ** 3 * exp(x), 0, 1)], "tol": 1e-8},
      {"l": "d", "q": "Check your value of $I_3$ using technology.", "t": "num", "a": "6-2e", "show": "0.563", "marks": 1},
      {"l": "e", "q": "Show that $0<I_n<\\dfrac{e}{n+1}$.", "t": "self", "marks": 1, "show": "$0<x^ne^x\\leqslant ex^n$ on $(0,\\ 1]$, so $0<I_n<\\int_0^1ex^n\\,dx=\\dfrac{e}{n+1}$."},
      {"l": "e", "q": "Hence state $\\displaystyle\\lim_{n\\to\\infty}I_n$ and $\\displaystyle\\lim_{n\\to\\infty}nI_{n-1}$.", "t": "fill", "marks": 2,
       "pieces": [{"tex": "\\lim I_n="}, {"s": 0}, {"tex": ",\\ \\ \\lim nI_{n-1}="}, {"s": 1}], "slots": [{"a": "0"}, {"a": "e"}], "show": "0;\\ e\\ \\ (nI_{n-1}=e-I_n)"}]}]}
 ]},
# ================================================================ H15
{
 "id": "H15", "file": "booklets/H15-areas-volumes.js", "pdf": "pdfs/AA-HL-H15-areas-and-volumes-of-revolution.pdf",
 "name": "Areas and volumes of revolution",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "pi", "br", "pm"],
 "sections": [
  {"id": "yaxis", "tab": "Areas with y", "title": "Areas with respect to y",
   "note": {"text": "Area between a curve and the $y$-axis: $A=\\displaystyle\\int_c^d|x|\\,dy$. Rearrange to make $x$ the subject, and use $y$-limits."},
   "examples": [{"q": "Find the area between $y=x^3$, the $y$-axis, $y=1$ and $y=8$.",
     "rows": [["x=y^{\\frac13}", "make $x$ the subject"],
              ["\\int_1^8y^{\\frac13}\\,dy=\\left[\\tfrac34y^{\\frac43}\\right]_1^8", ""],
              ["=\\tfrac34(16-1)=\\tfrac{45}{4}", ""]]}],
   "qs": [
    {"stem": "Find the exact area of the region enclosed by", "calc": False,
     "hint": "(a) $x=e^y$. (b) The region runs from $y=-2$ to $y=2$, between $x=y^2$ and $x=4$: integrate $4-y^2$. (c) $x=y^2$, from $y=0$ to $y=3$.",
     "parts": [
      {"l": "a", "q": "$y=\\ln x$, the $y$-axis, $y=0$ and $y=2$", "t": "num", "a": "e^2-1", "exact": True, "show": "\\int_0^2e^y\\,dy=e^2-1"},
      {"l": "b", "q": "$x=y^2$ and the line $x=4$, integrating with respect to $y$", "t": "num", "a": "32/3", "show": "\\int_{-2}^2\\left(4-y^2\\right)dy=\\tfrac{32}{3}", "chk": simp(lambda y: 4 - y * y, -2, 2)},
      {"l": "c", "q": "$y=\\sqrt x$, the $y$-axis and $y=3$", "t": "num", "a": "9", "show": "\\int_0^3y^2\\,dy=9"}]}]},
  {"id": "xvolumes", "tab": "Volumes about x", "title": "Volumes about the x-axis",
   "note": {"text": "From the formula booklet: $V=\\displaystyle\\int_a^b\\pi y^2\\,dx$. For the region between two curves, subtract: $V=\\pi\\displaystyle\\int_a^b\\left(y_1^2-y_2^2\\right)dx$."},
   "examples": [{"q": "Find the volume formed when the region under $y=\\sqrt{\\sin x}$ for $0\\leqslant x\\leqslant\\pi$ is rotated $2\\pi$ about the $x$-axis.",
     "rows": [["V=\\pi\\int_0^\\pi\\sin x\\,dx", "$y^2=\\sin x$"],
              ["=\\pi\\left[-\\cos x\\right]_0^\\pi=2\\pi", ""]]}],
   "qs": [
    {"stem": "Find the exact volume formed when each region is rotated $2\\pi$ about the $x$-axis.", "calc": False,
     "hint": "Square $y$ first, then integrate and multiply by $\\pi$. For (c), $\\int\\sec^2x\\,dx=\\tan x$.",
     "parts": [
      {"l": "a", "q": "$y=\\sqrt x$, $0\\leqslant x\\leqslant4$", "t": "num", "a": "8pi", "exact": True, "show": "8\\pi", "chk": pi * simp(lambda x: x, 0, 4)},
      {"l": "b", "q": "$y=x^2$, $0\\leqslant x\\leqslant2$", "t": "num", "a": "32pi/5", "exact": True, "show": "\\tfrac{32\\pi}{5}", "chk": pi * simp(lambda x: x ** 4, 0, 2)},
      {"l": "c", "q": "$y=\\sec x$, $0\\leqslant x\\leqslant\\tfrac\\pi4$", "t": "num", "a": "pi", "exact": True, "show": "\\pi", "chk": pi * simp(lambda x: 1 / cos(x) ** 2, 0, pi / 4)},
      {"l": "d", "q": "$y=e^{-x}$, $0\\leqslant x\\leqslant1$", "t": "num", "a": "(pi/2)(1-e^(-2))", "exact": True, "show": "\\tfrac\\pi2\\left(1-e^{-2}\\right)", "chk": pi * simp(lambda x: exp(-2 * x), 0, 1)}]},
    {"stem": None, "calc": False, "hint": "The curves meet at $x=0$ and $x=1$, and $y=x$ is the outer curve: $V=\\pi\\int_0^1\\left(x^2-x^4\\right)dx$.",
     "parts": [{"l": "", "q": "The region enclosed by $y=x$ and $y=x^2$ is rotated $2\\pi$ about the $x$-axis. Find the exact volume.", "t": "num", "a": "2pi/15", "exact": True, "show": "\\tfrac{2\\pi}{15}",
                "chk": pi * simp(lambda x: x * x - x ** 4, 0, 1)}]}]},
  {"id": "yvolumes", "tab": "Volumes about y", "title": "Volumes about the y-axis",
   "note": {"text": "From the formula booklet: $V=\\displaystyle\\int_c^d\\pi x^2\\,dy$. Write $x^2$ in terms of $y$."},
   "examples": [{"q": "The region between $y=x^3$, the $y$-axis and $y=8$ is rotated $2\\pi$ about the $y$-axis. Find the volume.",
     "rows": [["x^2=y^{\\frac23}", "make $x^2$ the subject"],
              ["\\pi\\int_0^8y^{\\frac23}\\,dy=\\pi\\left[\\tfrac35y^{\\frac53}\\right]_0^8=\\tfrac{96\\pi}{5}", ""]]}],
   "qs": [
    {"stem": "Find the exact volume formed when each region is rotated $2\\pi$ about the $y$-axis.", "calc": False,
     "hint": "(a) $x^2=y$. (b) $x=e^y$, so $x^2=e^{2y}$. (c) $x=\\tfrac1y$, so $x^2=y^{-2}$.",
     "parts": [
      {"l": "a", "q": "$y=x^2$, the $y$-axis and $y=4$", "t": "num", "a": "8pi", "exact": True, "show": "\\pi\\int_0^4y\\,dy=8\\pi"},
      {"l": "b", "q": "$y=\\ln x$, the $y$-axis, $y=0$ and $y=1$", "t": "num", "a": "(pi/2)(e^2-1)", "exact": True, "show": "\\tfrac\\pi2\\left(e^2-1\\right)", "chk": pi * simp(lambda y: exp(2 * y), 0, 1)},
      {"l": "c", "q": "$y=\\dfrac1x$, the $y$-axis, $y=1$ and $y=4$", "t": "num", "a": "3pi/4", "exact": True, "show": "\\tfrac{3\\pi}{4}", "chk": pi * simp(lambda y: y ** -2, 1, 4)}]},
    {"stem": "The region enclosed by $y=xe^{-x}$, the $x$-axis and $x=2$ is $R$.", "calc": True, "hint": NINT + " For the volume, integrate $\\pi\\left(xe^{-x}\\right)^2$ from 0 to 2.",
     "parts": [
      {"l": "", "q": "Find the area of $R$.", "t": "num", "a": repr(H15Q5[0]), "show": "0.594"},
      {"l": "", "q": "Find the volume formed when $R$ is rotated $2\\pi$ about the $x$-axis.", "t": "num", "a": repr(H15Q5[1]), "show": "0.598"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 6–7 are Section A (short) and question 8 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 6, "stem": "The region $R$ is enclosed by $y=4-x^2$ and $y=x+2$.", "calc": False,
     "hint": "(a) $4-x^2=x+2$ gives $x^2+x-2=0$. (b) Integrate (top − bottom) $=2-x-x^2$ between the two answers.",
     "parts": [
      {"l": "a", "q": "Find the $x$-coordinates of the points of intersection.", "t": "list", "a": ["-2", "1"], "show": "-2,\\ 1", "marks": 2, "web": LIST},
      {"l": "b", "q": "Find the area of $R$.", "t": "num", "a": "9/2", "show": "\\int_{-2}^1\\left(2-x-x^2\\right)dx=\\tfrac92", "marks": 3, "chk": simp(lambda x: 2 - x - x * x, -2, 1)}]},
    {"stem": None, "calc": False, "hint": "Rotate the quarter-circle from $x=0$ to $x=r$ and double it: $V=2\\pi\\int_0^r\\left(r^2-x^2\\right)dx$.",
     "parts": [{"l": "", "q": "By rotating part of the curve $y=\\sqrt{r^2-x^2}$ about the $x$-axis, show that the volume of a sphere of radius $r$ is $\\tfrac43\\pi r^3$.", "t": "self", "marks": 4,
                "show": "$V=2\\pi\\int_0^r\\left(r^2-x^2\\right)dx=2\\pi\\left[r^2x-\\tfrac{x^3}{3}\\right]_0^r=2\\pi\\left(r^3-\\tfrac{r^3}{3}\\right)=\\tfrac43\\pi r^3$."}]},
    {"stem": "A bowl is made by rotating the curve $y=\\tfrac14x^2$, $0\\leqslant y\\leqslant9$, through $2\\pi$ about the $y$-axis. Lengths are in cm.", "calc": True,
     "hint": "(a) $x^2=4y$, so $V=\\pi\\int_0^h4y\\,dy$. (c) $\\dfrac{dV}{dh}=4\\pi h$ and $\\dfrac{dh}{dt}=\\dfrac{dV/dt}{dV/dh}$. (d) Capacity ÷ 5. (e) Solve $2\\pi h^2=81\\pi$.",
     "parts": [
      {"l": "a", "q": "Show that the volume of water in the bowl when the depth is $h$ cm is $2\\pi h^2$.", "t": "self", "marks": 3, "show": "$x^2=4y$, so $V=\\pi\\int_0^h4y\\,dy=\\pi\\left[2y^2\\right]_0^h=2\\pi h^2$."},
      {"l": "b", "q": "Find the capacity of the bowl.", "t": "num", "a": "162pi", "show": "162\\pi\\approx509\\text{ cm}^3", "marks": 1, "chk": 2 * pi * 81},
      {"l": "c", "q": "Water is poured in at 5 cm$^3$ s$^{-1}$. Find the rate at which the depth is increasing when $h=4$.", "t": "num", "a": "5/(16pi)", "show": "\\tfrac{5}{16\\pi}\\approx0.0995\\text{ cm s}^{-1}", "marks": 3},
      {"l": "d", "q": "Find the time taken to fill the bowl.", "t": "num", "a": "162pi/5", "show": "102\\text{ s}", "marks": 2},
      {"l": "e", "q": "Find the depth when the bowl is half full.", "t": "num", "a": "9/sqrt(2)", "show": "2\\pi h^2=81\\pi;\\ h=\\tfrac{9}{\\sqrt2}\\approx6.36\\text{ cm}", "marks": 2, "chk": sqrt(81 / 2)}]}]}
 ]},
# ================================================================ H16
{
 "id": "H16", "file": "booklets/H16-differential-equations.js", "pdf": "pdfs/AA-HL-H16-differential-equations.pdf",
 "name": "Differential equations",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "sin", "cos", "tan", "arctan", "abs", "C"],
 "graphs": {
  "q9g": {"x": [-3, 4], "y": [-4, 5], "step": 1, "snap": [0.5, 0.5], "free": True,
          "fns": [{"f": "1/(1+Math.exp(-x))", "label": "through (0, ½)"},
                  {"f": "1/(1-0.5*Math.exp(-x))", "dom": [-0.66, 4], "label": "through (0, 2)", "c": 2},
                  {"f": "1/(1-2*Math.exp(-x))", "dom": [-3, 0.67], "label": "through (0, −1)", "color": "#0b7568"},
                  {"f": "0*x", "dash": True, "label": "y = 0"}, {"f": "1+0*x", "dash": True, "label": "y = 1"}],
          "lines": [{"x": -log(2)}, {"x": log(2)}],
          "pts": [[0, 0.5, "(0, ½)"], [0, 2, "(0, 2)"], [0, -1, "(0, −1)"]], "keys": "the three starting points (0, −1), (0, ½) and (0, 2), and at least one more point on each curve"}},
 "sections": [
  {"id": "euler", "tab": "Euler’s method", "title": "Euler’s method",
   "note": {"text": "From the formula booklet: $y_{n+1}=y_n+h\\times f(x_n,y_n)$, $\\ x_{n+1}=x_n+h$. A smaller step $h$ usually gives a better approximation."},
   "examples": [{"q": "$\\dfrac{dy}{dx}=xy$ and $y=2$ when $x=1$. Use Euler’s method with $h=0.1$ to estimate $y$ when $x=1.2$.",
     "rows": [["y_1=2+0.1(1\\times2)=2.2", "$x_0=1$, $y_0=2$"],
              ["y_2=2.2+0.1(1.1\\times2.2)=2.442", "$x_1=1.1$, $y_1=2.2$"],
              ["y(1.2)\\approx2.44", ""]]}],
   "qs": [
    {"stem": "$\\dfrac{dy}{dx}=x+y$ and $y=1$ when $x=0$.", "calc": True,
     "hint": "$y_1=1+0.1(0+1)=1.1$, then $y_2=1.1+0.1(0.1+1.1)$, and so on. Percentage error $=\\dfrac{|\\text{exact}-\\text{estimate}|}{\\text{exact}}\\times100$.",
     "parts": [
      {"l": "a", "q": "Use Euler’s method with $h=0.1$ to estimate $y$ when $x=0.3$.", "t": "num", "a": repr(H16Q1), "show": "1.1,\\ 1.22,\\ 1.362"},
      {"l": "b", "q": "The exact solution is $y=2e^x-x-1$. Find the percentage error in your estimate.", "t": "num", "a": repr((H16EX - H16Q1) / H16EX * 100), "show": "\\text{exact }1.39972;\\ 2.69\\%", "web": "Give the percentage, without the % sign."}]}]},
  {"id": "separable", "tab": "Separating variables", "title": "Separating variables",
   "note": {"text": "Write $\\dfrac{dy}{dx}=f(x)g(y)$ as $\\displaystyle\\int\\dfrac{1}{g(y)}\\,dy=\\int f(x)\\,dx$. Include the constant straight away, then use the initial condition."},
   "examples": [{"q": "Solve $\\dfrac{dy}{dx}=\\dfrac{2x}{y}$, given $y=3$ when $x=0$.",
     "rows": [["\\int y\\,dy=\\int2x\\,dx\\;\\Rightarrow\\;\\tfrac{y^2}{2}=x^2+C", "separate, integrate, add $C$ at once"],
              ["x=0,\\ y=3:\\ C=\\tfrac92", "use the initial condition"],
              ["y=\\sqrt{2x^2+9}", "the positive root, because $y=3>0$"]]}],
   "qs": [
    {"stem": "Solve, giving $y$ in terms of $x$ where possible.", "calc": False,
     "hint": "Separate the variables, integrate both sides with $+C$, use the condition, then make $y$ the subject. (c) $\\int\\dfrac{1}{1+y^2}\\,dy=\\arctan y$.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{dy}{dx}=xy$, $\\ y(0)=2$", "t": "expr", "a": "2e^(x^2/2)", "show": "y=2e^{x^2/2}"},
      {"l": "b", "q": "$\\dfrac{dy}{dx}=y^2\\cos x$, $\\ y(0)=1$", "t": "expr", "a": "1/(1-sin(x))", "dom": [-1, 1], "show": "-\\tfrac1y=\\sin x-1;\\ y=\\dfrac{1}{1-\\sin x}"},
      {"l": "c", "q": "$\\dfrac{dy}{dx}=\\dfrac{1+y^2}{x}$, $\\ x>0$", "t": "ode", "f": "(1+y^2)/x", "a": "y=tan(ln(x)+C)", "dom": [0.6, 2], "ydom": [-0.8, 0.8], "show": "\\arctan y=\\ln x+C;\\ y=\\tan(\\ln x+C)", "web": GENERAL},
      {"l": "d", "q": "$e^x\\dfrac{dy}{dx}=\\dfrac xy$, $\\ y(0)=2$", "t": "expr", "a": "sqrt(6-2(x+1)e^(-x))", "dom": [0, 3], "show": "\\tfrac{y^2}{2}=-(x+1)e^{-x}+3;\\ y=\\sqrt{6-2(x+1)e^{-x}}"}]},
    {"stem": "A population satisfies $\\dfrac{dP}{dt}=0.2P\\left(1-\\dfrac{P}{500}\\right)$ with $P(0)=50$.", "calc": True,
     "hint": "(a) $\\dfrac{500}{P(500-P)}=\\dfrac1P+\\dfrac{1}{500-P}$. (b) Solve $\\dfrac{500}{1+9e^{-0.2t}}=250$, so $9e^{-0.2t}=1$. As $t\\to\\infty$, $e^{-0.2t}\\to0$.",
     "parts": [
      {"l": "a", "q": "Use partial fractions to show that $P=\\dfrac{500}{1+9e^{-0.2t}}$.", "t": "self",
       "show": "$\\int\\left(\\dfrac1P+\\dfrac{1}{500-P}\\right)dP=\\int0.2\\,dt$ gives $\\ln\\dfrac{P}{500-P}=0.2t+C$. $P(0)=50$ gives $C=\\ln\\tfrac19$, so $\\dfrac{P}{500-P}=\\tfrac19e^{0.2t}$; rearranging, $P=\\dfrac{500}{1+9e^{-0.2t}}$."},
      {"l": "b", "q": "Find the time at which $P=250$.", "t": "num", "a": "5ln(9)", "show": "5\\ln9\\approx11.0", "chk": log(9) / 0.2},
      {"l": "b", "q": "State the limiting population.", "t": "num", "a": "500", "show": "500"}]}]},
  {"id": "homogeneous", "tab": "Homogeneous", "title": "Homogeneous equations",
   "note": {"text": "If $\\dfrac{dy}{dx}=f\\left(\\dfrac yx\\right)$, substitute $y=vx$, so $\\dfrac{dy}{dx}=v+x\\dfrac{dv}{dx}$, then separate the variables."},
   "examples": [{"q": "Find the general solution of $\\dfrac{dy}{dx}=\\dfrac{y}{x}+\\dfrac{x}{y}$.",
     "rows": [["v+x\\dfrac{dv}{dx}=v+\\dfrac1v", "substitute $y=vx$"],
              ["\\int v\\,dv=\\int\\dfrac1x\\,dx\\;\\Rightarrow\\;\\tfrac{v^2}{2}=\\ln|x|+C", "separate"],
              ["y^2=2x^2\\ln|x|+Cx^2", "put $v=\\tfrac yx$ back, and absorb the 2 into $C$"]]}],
   "qs": [
    {"stem": "Find the general solution of", "calc": False,
     "hint": "Substitute $y=vx$ and $\\dfrac{dy}{dx}=v+x\\dfrac{dv}{dx}$. In (a) you get $x\\dfrac{dv}{dx}=1$; in (b), $vx\\dfrac{dv}{dx}=1$.", "web": GENERAL,
     "parts": [
      {"l": "a", "q": "$\\dfrac{dy}{dx}=\\dfrac{x+y}{x}$", "t": "ode", "f": "(x+y)/x", "a": "y=x*ln(abs(x))+C*x", "show": "x\\dfrac{dv}{dx}=1;\\ y=x\\ln|x|+Cx"},
      {"l": "b", "q": "$\\dfrac{dy}{dx}=\\dfrac{x^2+y^2}{xy}$", "t": "ode", "f": "(x^2+y^2)/(x*y)", "a": "y^2=2x^2*ln(abs(x))+C*x^2", "show": "vx\\dfrac{dv}{dx}=1;\\ y^2=2x^2\\ln|x|+Cx^2"}]}]},
  {"id": "integrating", "tab": "Integrating factors", "title": "Integrating factors",
   "note": {"text": "For $\\dfrac{dy}{dx}+P(x)y=Q(x)$, multiply by $I(x)=e^{\\int P(x)\\,dx}$ to get $\\dfrac{d}{dx}(Iy)=IQ$."},
   "examples": [{"q": "Solve $\\dfrac{dy}{dx}+\\dfrac{y}{x}=x$, given $y=1$ when $x=1$.",
     "rows": [["I=e^{\\int\\frac1x\\,dx}=x", "the integrating factor"],
              ["\\dfrac{d}{dx}(xy)=x^2\\;\\Rightarrow\\;xy=\\tfrac{x^3}{3}+C", "integrate $IQ$"],
              ["C=\\tfrac23:\\ y=\\tfrac{x^2}{3}+\\tfrac{2}{3x}", "use $y(1)=1$"]]}],
   "qs": [
    {"stem": "Solve", "calc": False,
     "hint": "(a) $I=e^{2x}$. (b) Divide by $x$ first: $P=\\tfrac2x$, so $I=x^2$. (c) $I=e^{\\int\\tan x\\,dx}=\\sec x$, and $\\sec^2x$ integrates to $\\tan x$.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{dy}{dx}+2y=e^{-x}$", "t": "ode", "f": "exp(-x)-2*y", "a": "y=e^(-x)+C*e^(-2x)", "show": "y=e^{-x}+Ce^{-2x}", "web": GENERAL},
      {"l": "b", "q": "$x\\dfrac{dy}{dx}+2y=x^2$, $\\ y(1)=1$", "t": "expr", "a": "x^2/4+3/(4x^2)", "dom": [0.5, 3], "show": "I=x^2;\\ y=\\dfrac{x^2}{4}+\\dfrac{3}{4x^2}"},
      {"l": "c", "q": "$\\dfrac{dy}{dx}+y\\tan x=\\sec x$, $\\ y(0)=2$, for $-\\tfrac\\pi2<x<\\tfrac\\pi2$", "t": "expr", "a": "sin(x)+2cos(x)", "dom": [-1.2, 1.2], "show": "I=\\sec x;\\ y=\\sin x+2\\cos x"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 6–7 are Section A (short), question 8 is Section B (longer) and question 9 is in the style of Paper 3. Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 6, "stem": None, "calc": False, "hint": "Separate: $\\int\\dfrac1y\\,dy=\\int\\dfrac{x}{x^2+1}\\,dx$, so $\\ln y=\\tfrac12\\ln\\left(x^2+1\\right)+C$.",
     "parts": [{"l": "", "q": "Solve $\\left(x^2+1\\right)\\dfrac{dy}{dx}=xy$, given that $y=2$ when $x=0$.", "t": "expr", "a": "2sqrt(x^2+1)", "show": "y=2\\sqrt{x^2+1}", "marks": 5}]},
    {"stem": None, "calc": False, "hint": "The left-hand side is $\\dfrac{d}{dx}(xy)$, so $xy=\\int x\\sin x\\,dx=\\sin x-x\\cos x+C$. Then use $y(\\pi)=1$.",
     "parts": [{"l": "", "q": "Solve $x\\dfrac{dy}{dx}+y=x\\sin x$, given that $y=1$ when $x=\\pi$.", "t": "expr", "a": "sin(x)/x-cos(x)", "dom": [1, 4], "show": "y=\\dfrac{\\sin x}{x}-\\cos x", "marks": 6}]},
    {"stem": "A cup of tea cools according to $\\dfrac{dT}{dt}=-k(T-20)$, where $T$ °C is the temperature after $t$ minutes. Initially $T=90$, and $T=60$ when $t=10$.", "calc": True,
     "hint": "(a) Separate: $\\ln|T-20|=-kt+C$. (b) $60=20+70e^{-10k}$. (d) Solve $20+70e^{-kt}=25$. (e) $T_{n+1}=T_n+5\\times\\left(-0.056(T_n-20)\\right)$.",
     "parts": [
      {"l": "a", "q": "Solve the equation to show that $T=20+70e^{-kt}$.", "t": "self", "marks": 4, "show": "$\\int\\dfrac{dT}{T-20}=-\\int k\\,dt$ gives $\\ln|T-20|=-kt+C$, so $T-20=Ae^{-kt}$. $T(0)=90$ gives $A=70$."},
      {"l": "b", "q": "Find the exact value of $k$.", "t": "num", "a": "ln(7/4)/10", "exact": True, "show": "k=\\tfrac{1}{10}\\ln\\tfrac74\\approx0.0560", "marks": 2, "chk": K8},
      {"l": "c", "q": "Find the temperature after 30 minutes.", "t": "num", "a": repr(20 + 70 * exp(-30 * K8)), "show": "33.1\\text{ °C}", "marks": 2},
      {"l": "d", "q": "Find the time taken for the tea to cool to 25 °C.", "t": "num", "a": repr(log(14) / K8), "show": "47.2\\text{ min}", "marks": 2},
      {"l": "e", "q": "Use Euler’s method with $k=0.056$ and $h=5$ to estimate $T$ when $t=10$.", "t": "num", "a": repr(H16Q8e), "show": "70.4,\\ \\text{then }56.3", "marks": 2},
      {"l": "e", "q": "Explain why the estimate is too low.", "t": "self", "marks": 1, "show": "The gradient is steepest at the start of each step and its size decreases during the step, so Euler's method overestimates the drop in temperature."}]},
    {"stem": "This question explores the family of solutions of $\\dfrac{dy}{dx}=y(1-y)$.", "calc": False,
     "hint": "(b) $\\dfrac{1}{y(1-y)}=\\dfrac1y+\\dfrac{1}{1-y}$, giving $\\dfrac{y}{1-y}=Be^x$. (c)–(e) Find $A$ from $y(0)$: $A=\\dfrac{1}{y(0)}-1$. (f) Differentiate $y'=y-y^2$ with respect to $x$.",
     "parts": [
      {"l": "a", "q": "Write down the two constant solutions.", "t": "list", "a": ["0", "1"], "letter": "y", "show": "y=0,\\ y=1", "marks": 1, "web": "Type them like y = 0, 1."},
      {"l": "b", "q": "Use partial fractions to show that the general solution can be written $y=\\dfrac{1}{1+Ae^{-x}}$.", "t": "self", "marks": 5,
       "show": "$\\int\\left(\\dfrac1y+\\dfrac{1}{1-y}\\right)dy=\\int dx$ gives $\\ln\\left|\\dfrac{y}{1-y}\\right|=x+C$, so $\\dfrac{y}{1-y}=Be^x$. Then $y=\\dfrac{Be^x}{1+Be^x}=\\dfrac{1}{1+Ae^{-x}}$ with $A=\\tfrac1B$."},
      {"l": "c", "q": "Find the solution with $y(0)=\\tfrac12$.", "t": "expr", "a": "1/(1+e^(-x))", "show": "y=\\dfrac{1}{1+e^{-x}}", "marks": 1},
      {"l": "c", "q": "Describe its graph for $x\\in\\mathbb{R}$.", "t": "self", "marks": 2, "show": "It increases from 0 (as $x\\to-\\infty$) to 1 (as $x\\to\\infty$), and is symmetrical about $\\left(0,\\ \\tfrac12\\right)$."},
      {"l": "d", "q": "Find the solution with $y(0)=2$.", "t": "expr", "a": "1/(1-(1/2)e^(-x))", "dom": [0, 3], "show": "y=\\dfrac{1}{1-\\frac12e^{-x}}", "marks": 2},
      {"l": "d", "q": "Show that the graph has a vertical asymptote at $x=-\\ln2$, and describe what happens as $x\\to\\infty$.", "t": "self", "marks": 2,
       "show": "The denominator is 0 when $e^{-x}=2$, i.e. $x=-\\ln2$. As $x\\to\\infty$, $e^{-x}\\to0$, so $y\\to1$ from above."},
      {"l": "e", "q": "Find the solution with $y(0)=-1$.", "t": "expr", "a": "1/(1-2e^(-x))", "dom": [-2, 0.5], "show": "y=\\dfrac{1}{1-2e^{-x}}", "marks": 2},
      {"l": "e", "q": "Show that this solution is not defined at $x=\\ln2$.", "t": "self", "marks": 1, "show": "The denominator is 0 when $e^{-x}=\\tfrac12$, i.e. $x=\\ln2$."},
      {"l": "f", "q": "Show that $\\dfrac{d^2y}{dx^2}=y(1-y)(1-2y)$, and hence explain why every solution with $0<y<1$ has a point of inflection where $y=\\tfrac12$.", "t": "self", "marks": 3,
       "show": "$y''=\\dfrac{d}{dx}\\left(y-y^2\\right)=(1-2y)y'=y(1-y)(1-2y)$. For $0<y<1$, $y(1-y)>0$, so $y''$ changes sign when $1-2y$ does, at $y=\\tfrac12$: a point of inflection."},
      {"l": "g", "q": "Sketch the solutions through $(0,\\ -1)$, $\\left(0,\\ \\tfrac12\\right)$ and $(0,\\ 2)$ on one diagram, together with the constant solutions", "t": "graph", "g": "q9g", "marks": 3,
       "show": "\\text{three curves between and beyond the lines }y=0\\text{ and }y=1"}]}]}
 ]},
# ================================================================ H17
{
 "id": "H17", "file": "booklets/H17-maclaurin-series.js", "pdf": "pdfs/AA-HL-H17-maclaurin-series.pdf",
 "name": "Maclaurin series",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "ln", "br", "le", "pm"],
 "sections": [
  {"id": "finding", "tab": "Finding series", "title": "Finding Maclaurin series",
   "note": {"text": "From the formula booklet: $f(x)=f(0)+xf'(0)$ $+\\,\\dfrac{x^2}{2!}f''(0)+\\dfrac{x^3}{3!}f'''(0)+\\cdots$. The standard series for $e^x$, $\\sin x$, $\\cos x$, $\\ln(1+x)$ and $(1+x)^p$ are also in the booklet."},
   "examples": [{"q": "Find the Maclaurin series for $f(x)=\\ln(1+\\sin x)$ up to the term in $x^2$.",
     "rows": [["f(0)=0,\\ \\ f'(x)=\\dfrac{\\cos x}{1+\\sin x}\\Rightarrow f'(0)=1", ""],
              ["f''(x)=\\dfrac{-1}{1+\\sin x}\\Rightarrow f''(0)=-1", "simplify with $\\sin^2x+\\cos^2x=1$"],
              ["f(x)\\approx x-\\tfrac{x^2}{2}", ""]]}],
   "qs": [
    {"stem": "By repeated differentiation, find the Maclaurin series up to and including the term in $x^3$ for", "calc": False,
     "hint": "Find $f(0)$, $f'(0)$, $f''(0)$ and $f'''(0)$, then use the formula. For (a), $\\dfrac{d}{dx}\\tan x=\\sec^2x$.",
     "parts": [
      {"l": "a", "q": "$\\tan x$", "t": "expr", "a": "x+x^3/3", "show": "x+\\tfrac{x^3}{3}", "form": {"re": EXP, "msg": EXPMSG}},
      {"l": "b", "q": "$\\sqrt{1+x}$", "t": "expr", "a": "1+x/2-x^2/8+x^3/16", "show": "1+\\tfrac x2-\\tfrac{x^2}{8}+\\tfrac{x^3}{16}", "form": {"re": EXP, "msg": EXPMSG}},
      {"l": "c", "q": "$e^{\\sin x}$", "t": "expr", "a": "1+x+x^2/2", "show": "1+x+\\tfrac{x^2}{2}\\ (\\text{the }x^3\\text{ term is }0)", "form": {"re": EXP, "msg": EXPMSG}}]}]},
  {"id": "standard", "tab": "Standard series", "title": "Using the standard series",
   "note": {"text": "Substitute into a known series (and state the new range of validity), multiply series together, or integrate and differentiate them term by term."},
   "examples": [{"q": "Find the series for $e^{2x}$ up to the term in $x^3$.",
     "rows": [["e^u=1+u+\\tfrac{u^2}{2!}+\\tfrac{u^3}{3!}+\\cdots", "the standard series"],
              ["u=2x:\\ 1+2x+2x^2+\\tfrac43x^3", "substitute and simplify"]]}],
   "qs": [
    {"stem": "Find the first four non-zero terms of the series for", "calc": False,
     "hint": "Substitute into the standard series: (a) $u=-x^2$ in $e^u$; (b) $u=2x$ in $\\ln(1+u)$, valid for $-1<u\\leqslant1$; (c) $u=2x$ in $\\cos u$; (d) $(1-3x)^{-1}$ with the binomial series.",
     "parts": [
      {"l": "a", "q": "$e^{-x^2}$", "t": "expr", "a": "1-x^2+x^4/2-x^6/6", "show": "1-x^2+\\tfrac{x^4}{2}-\\tfrac{x^6}{6}", "form": {"re": EXP, "msg": EXPMSG}},
      {"l": "b", "q": "$\\ln(1+2x)$", "t": "expr", "a": "2x-2x^2+8x^3/3-4x^4", "show": "2x-2x^2+\\tfrac83x^3-4x^4", "form": {"re": EXP, "msg": EXPMSG}},
      {"l": "b", "q": "State the values of $x$ for which the series for $\\ln(1+2x)$ is valid.", "t": "ineq", "a": "-1/2<x<=1/2", "show": "-\\tfrac12<x\\leqslant\\tfrac12"},
      {"l": "c", "q": "$\\cos2x$", "t": "expr", "a": "1-2x^2+2x^4/3-4x^6/45", "show": "1-2x^2+\\tfrac23x^4-\\tfrac{4}{45}x^6", "form": {"re": EXP, "msg": EXPMSG}},
      {"l": "d", "q": "$\\dfrac{1}{1-3x}$", "t": "expr", "a": "1+3x+9x^2+27x^3", "show": "1+3x+9x^2+27x^3", "form": {"re": EXP, "msg": EXPMSG}}]},
    {"stem": "Find the series up to and including the term in $x^3$ for", "calc": False, "hint": "Multiply the two standard series, keeping only the terms up to $x^3$.",
     "parts": [
      {"l": "a", "q": "$e^x\\cos x$", "t": "expr", "a": "1+x-x^3/3", "show": "1+x-\\tfrac{x^3}{3}", "form": {"re": EXP, "msg": EXPMSG}},
      {"l": "b", "q": "$e^x\\ln(1+x)$", "t": "expr", "a": "x+x^2/2+x^3/3", "show": "x+\\tfrac{x^2}{2}+\\tfrac{x^3}{3}", "form": {"re": EXP, "msg": EXPMSG}}]},
    {"stem": None, "calc": True, "hint": "Integrate $1-x^2+\\tfrac{x^4}{2}-\\tfrac{x^6}{6}$ term by term from 0 to 0.5. " + NINT,
     "parts": [
      {"l": "a", "q": "Use the series for $e^{-x^2}$ to estimate $\\displaystyle\\int_0^{0.5}e^{-x^2}\\,dx$, using four terms.", "t": "num", "a": "0.461272", "chk": H17Q4, "tol": 5e-7, "show": "0.5-\\tfrac{0.5^3}{3}+\\tfrac{0.5^5}{10}-\\tfrac{0.5^7}{42}=0.461272",
       "web": "Give your answer to 6 decimal places.", "form": {"re": r"^0\.461272$", "msg": "Right value. Give it to 6 decimal places."}},
      {"l": "b", "q": "Find the value given by technology.", "t": "num", "a": repr(H17Q4b), "show": "0.461281\\text{: very close}", "web": "Give your answer to 6 decimal places."}]},
    {"stem": None, "calc": False, "hint": "(a) $\\dfrac{1}{1+x^2}=1-x^2+x^4-\\cdots$; integrate each term, and the constant is 0 because $\\arctan0=0$. (b) Differentiate $x-\\tfrac{x^3}{3!}+\\tfrac{x^5}{5!}-\\cdots$ term by term.",
     "parts": [
      {"l": "a", "q": "Integrate the series for $\\dfrac{1}{1+x^2}$ to find the series for $\\arctan x$ up to the term in $x^5$.", "t": "expr", "a": "x-x^3/3+x^5/5", "show": "x-\\tfrac{x^3}{3}+\\tfrac{x^5}{5}", "form": {"re": EXP, "msg": EXPMSG}},
      {"l": "b", "q": "Differentiate the series for $\\sin x$ to obtain the series for $\\cos x$.", "t": "self", "show": "$\\dfrac{d}{dx}\\left(x-\\tfrac{x^3}{3!}+\\tfrac{x^5}{5!}-\\cdots\\right)=1-\\tfrac{x^2}{2!}+\\tfrac{x^4}{4!}-\\cdots$, the series for $\\cos x$."}]}]},
  {"id": "limits", "tab": "Limits and DEs", "title": "Limits and differential equations",
   "note": {"text": "For a limit, replace each function by its series and cancel the lowest power of $x$. For a differential equation, differentiate it repeatedly to find $y'(0)$, $y''(0)$, $y'''(0)$, …"},
   "examples": [{"q": "Use series to find $\\displaystyle\\lim_{x\\to0}\\dfrac{\\ln(1+x)-x}{x^2}$.",
     "rows": [["\\ln(1+x)-x=-\\tfrac{x^2}{2}+\\tfrac{x^3}{3}-\\cdots", "the standard series"],
              ["\\dfrac{-\\frac{x^2}{2}+\\frac{x^3}{3}-\\cdots}{x^2}=-\\tfrac12+\\tfrac x3-\\cdots\\to-\\tfrac12", "cancel $x^2$, then let $x\\to0$"]]}],
   "qs": [
    {"stem": "Use series to find", "calc": False, "hint": "Replace $e^x$, $\\sin x$ and $\\cos x$ by their series, cancel the lowest power of $x$, then let $x\\to0$.",
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\lim_{x\\to0}\\dfrac{e^x-1-x}{x^2}$", "t": "num", "a": "1/2", "show": "\\tfrac12"},
      {"l": "b", "q": "$\\displaystyle\\lim_{x\\to0}\\dfrac{\\sin x-x}{x^3}$", "t": "num", "a": "-1/6", "show": "-\\tfrac16", "chk": (sin(1e-3) - 1e-3) / 1e-9, "tol": 1e-5},
      {"l": "c", "q": "$\\displaystyle\\lim_{x\\to0}\\dfrac{1-\\cos x}{x\\sin x}$", "t": "num", "a": "1/2", "show": "\\tfrac12", "chk": (1 - cos(1e-3)) / (1e-3 * sin(1e-3)), "tol": 1e-5}]},
    {"stem": "$\\dfrac{dy}{dx}=x+y^2$ and $y=1$ when $x=0$.", "calc": False,
     "hint": "$y'(0)=0+1^2=1$. Differentiate: $y''=1+2yy'$, so $y''(0)=3$. Again: $y'''=2(y')^2+2yy''$, so $y'''(0)=8$.",
     "parts": [{"l": "", "q": "Find the Maclaurin series for $y$ up to the term in $x^3$.", "t": "expr", "a": "1+x+3x^2/2+4x^3/3", "show": "y=1+x+\\tfrac32x^2+\\tfrac43x^3", "form": {"re": EXP, "msg": EXPMSG}}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–9 are Section A (short), question 10 is Section B (longer) and question 11 is in the style of Paper 3. Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": None, "calc": True, "hint": "(a) $\\ln\\left(\\dfrac{1+x}{1-x}\\right)=\\ln(1+x)-\\ln(1-x)$: write out both series and the even powers cancel. (b) $\\dfrac{1+\\frac13}{1-\\frac13}=2$.",
     "parts": [
      {"l": "a", "q": "Show that $\\ln\\left(\\dfrac{1+x}{1-x}\\right)=2\\left(x+\\dfrac{x^3}{3}+\\dfrac{x^5}{5}+\\cdots\\right)$.", "t": "self", "marks": 3,
       "show": "$\\ln(1+x)=x-\\tfrac{x^2}{2}+\\tfrac{x^3}{3}-\\cdots$ and $\\ln(1-x)=-x-\\tfrac{x^2}{2}-\\tfrac{x^3}{3}-\\cdots$. Subtracting, the even powers cancel and the odd powers double."},
      {"l": "b", "q": "Use $x=\\tfrac13$ and three terms to estimate $\\ln2$, giving your answer to 6 d.p.", "t": "num", "a": "0.693004", "show": "0.693004", "marks": 2,
       "chk": 2 * (1 / 3 + (1 / 3) ** 3 / 3 + (1 / 3) ** 5 / 5), "tol": 5e-7, "form": {"re": r"^0\.693004$", "msg": "Right value. Give it to 6 decimal places."}}]},
    {"stem": None, "calc": False, "hint": "$e^{x^2}=1+x^2+\\cdots$ and $\\cos x=1-\\tfrac{x^2}{2}+\\cdots$, so the top is $\\tfrac32x^2+\\cdots$.",
     "parts": [{"l": "", "q": "Use Maclaurin series to find $\\displaystyle\\lim_{x\\to0}\\dfrac{e^{x^2}-\\cos x}{x^2}$.", "t": "num", "a": "3/2", "show": "\\tfrac32", "marks": 4, "chk": (exp(1e-6) - cos(1e-3)) / 1e-6, "tol": 1e-5}]},
    {"stem": "$f(x)=e^x\\cos x$.", "calc": True,
     "hint": "(b) $f'=e^x(\\cos x-\\sin x)$ and $f''=-2e^x\\sin x$. (c) Differentiate (b): $f'''=2f''-2f'$. (d) Integrate $1+x-\\tfrac{x^3}{3}$ from 0 to 0.2. (e) Compare with the value from technology.",
     "parts": [
      {"l": "a", "q": "Multiply two standard series to show that $f(x)=1+x-\\dfrac{x^3}{3}+\\cdots$", "t": "self", "marks": 3, "show": "$\\left(1+x+\\tfrac{x^2}{2}+\\tfrac{x^3}{6}\\right)\\left(1-\\tfrac{x^2}{2}\\right)=1+x+\\left(\\tfrac12-\\tfrac12\\right)x^2+\\left(\\tfrac16-\\tfrac12\\right)x^3+\\cdots=1+x-\\tfrac{x^3}{3}+\\cdots$"},
      {"l": "b", "q": "Show that $f''(x)=2f'(x)-2f(x)$.", "t": "self", "marks": 3, "show": "$f'=e^x(\\cos x-\\sin x)$ and $f''=-2e^x\\sin x$. Then $2f'-2f=2e^x(\\cos x-\\sin x)-2e^x\\cos x=-2e^x\\sin x=f''$."},
      {"l": "c", "q": "Use part (b) to find $f'''(0)$.", "t": "num", "a": "-2", "show": "f'''(0)=2f''(0)-2f'(0)=-2", "marks": 2},
      {"l": "c", "q": "Verify the coefficient of $x^3$ in part (a).", "t": "self", "marks": 1, "show": "$\\dfrac{f'''(0)}{3!}=\\dfrac{-2}{6}=-\\tfrac13$, as in (a)."},
      {"l": "d", "q": "Use part (a) to estimate $\\displaystyle\\int_0^{0.2}e^x\\cos x\\,dx$.", "t": "num", "a": repr(H17Q10d), "show": "0.2+0.02-\\tfrac{0.2^4}{12}=0.219867", "marks": 2, "web": "Give your answer to 6 decimal places."},
      {"l": "e", "q": "Find the percentage error in your estimate.", "t": "num", "a": repr((H17Q10d - H17Q10x) / H17Q10x * 100), "show": "\\text{exact }0.219856;\\ 0.0050\\%", "marks": 2, "within": 0.00006, "web": "Give the percentage, without the % sign."}]},
    {"stem": "This question links Euler’s method to the number $e$. The equation $\\dfrac{dy}{dx}=y$ with $y(0)=1$ has solution $y=e^x$.", "calc": True,
     "hint": "(b) Work out $(1+h)^{1/h}$ and subtract it from $e$. (c) Divide the series for $\\ln(1+h)$ by $h$. (e) $e-e\\left(1-\\tfrac h2\\right)=\\tfrac{eh}{2}$. (f) Solve $\\tfrac{eh}{2}<0.001$.",
     "parts": [
      {"l": "a", "q": "Show that Euler’s method with step $h$ gives $y_{n+1}=(1+h)y_n$, and hence that the estimate of $y(1)$ using $n=\\tfrac1h$ steps is $(1+h)^{1/h}$.", "t": "self", "marks": 3,
       "show": "$y_{n+1}=y_n+h\\times y_n=(1+h)y_n$, so after $n$ steps $y_n=(1+h)^n$. Reaching $x=1$ takes $n=\\tfrac1h$ steps, so $y(1)\\approx(1+h)^{1/h}$."},
      {"l": "b", "q": "Find the estimate and the error $e-(1+h)^{1/h}$ for $h=0.5$.", **est_err(0.5), "marks": 1},
      {"l": "b", "q": "… for $h=0.1$.", **est_err(0.1), "marks": 1},
      {"l": "b", "q": "… for $h=0.01$.", **est_err(0.01), "marks": 1},
      {"l": "c", "q": "Use the series for $\\ln(1+h)$ to show that $\\ln\\left((1+h)^{1/h}\\right)=1-\\dfrac h2+\\dfrac{h^2}{3}-\\cdots$", "t": "self", "marks": 2,
       "show": "$\\ln\\left((1+h)^{1/h}\\right)=\\tfrac1h\\ln(1+h)=\\tfrac1h\\left(h-\\tfrac{h^2}{2}+\\tfrac{h^3}{3}-\\cdots\\right)=1-\\tfrac h2+\\tfrac{h^2}{3}-\\cdots$"},
      {"l": "d", "q": "Hence show that, for small $h$, $(1+h)^{1/h}\\approx e\\left(1-\\dfrac h2\\right)$.", "t": "self", "marks": 3, "show": "$(1+h)^{1/h}=e^{1-h/2+\\cdots}=e\\cdot e^{-h/2+\\cdots}\\approx e\\left(1-\\tfrac h2\\right)$, using $e^u\\approx1+u$ for small $u$."},
      {"l": "e", "q": "Deduce that the error is approximately $\\dfrac{eh}{2}$, and compare this with your results in part (b).", "t": "self", "marks": 3,
       "show": "Error $\\approx e-e\\left(1-\\tfrac h2\\right)=\\tfrac{eh}{2}$: 0.680, 0.136 and 0.0136 for the three values of $h$, compared with 0.468, 0.125 and 0.0135. The approximation is good for small $h$."},
      {"l": "f", "q": "Estimate the step size needed for the error to be less than 0.001.", "t": "num", "a": "0.002/e", "show": "h<\\tfrac{0.002}{e}\\approx0.000736", "marks": 2, "chk": 0.002 / e}]}]}
 ]},
]
