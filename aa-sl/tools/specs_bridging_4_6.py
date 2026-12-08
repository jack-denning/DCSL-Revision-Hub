r"""IB bridging booklets B4-B6, from the department's bridging PDFs. Same format as specs_bridging.py.

All sections are kept, including those marked HL in the PDFs. The worked examples and "Watch out"
notes come from the PDFs. Calculator instructions are for the TI-Nspire CX: write "enter", never "type".
Formulas with other letters (T, l, g, u_1, ...) list them in 'vars'; the answer checker reads those letters for that part.
"""
from math import sqrt, pi, log

LIST = "Type all the answers, separated by commas."
SET = "Type the elements separated by commas, e.g. 1, 5, 7."
PTS = "Type each point like (3, 4), separated by commas."
INTERVAL = "Type intervals like ]−∞, 5[ or [−3, 4[. For ∞, type inf."
VERTEX = {"re": r"^-?[0-9./]*\*?\(x[+-][0-9./]+\)\^\(?2\)?([+-][0-9./]+)?$", "msg": "Right expression. Now write it in the form a(x − h)² + k."}
POS = [0.5, 3]   # letters in formulas are positive


def xy(xv, yv):
    """Fill-in boxes x = □, y = □."""
    return {"t": "fill", "pieces": [{"tex": "x="}, {"s": 0}, {"tex": ",\\quad y="}, {"s": 1}], "slots": [{"a": xv}, {"a": yv}], "show": f"x={xv},\\ y={yv}"}


def sub(letter, ans, show, vars_, **kw):
    """Make `letter` the subject: an expression in vars_."""
    return {"t": "expr", "a": ans, "vars": vars_, "dom": kw.pop("dom", POS), "show": f"{letter}={show}", **kw}


BOOKLETS = [
# ================================================================ B4
{
 "id": "B4", "file": "booklets/B4-rearranging-substitution.js", "pdf": "pdfs/IB-Bridging-B4-rearranging-and-substitution.pdf", "name": "Rearranging and substitution",
 "keys": ["x2", "pow", "sqrt", "frac", "pi", "br"],
 "sections": [
  {"id": "substitution", "tab": "Substitution", "title": "Substitution",
   "note": {"text": "Replace each letter with its value in brackets, then follow the order of operations. On a calculator, put negative numbers in brackets.",
            "after": "<b>Watch out:</b> $(-2)^2=4$, but $-2^2=-4$."},
   "examples": [{"q": "$a=-2$, $b=3$. Evaluate $3a^2-ab$.",
     "rows": [["3(-2)^2-(-2)(3)", "brackets round each value"],
              ["=12+6=18", ""]]}],
   "qs": [
    {"stem": "$a=-2$, $b=3$ and $c=\\tfrac12$. Evaluate", "calc": False,
     "hint": "Put each value in brackets. $a^2=(-2)^2$, but $-a^2=-(-2)^2$: the square is done before the minus sign.",
     "parts": [
      {"l": "a", "q": "$a^2$", "t": "num", "a": "4", "show": "4"},
      {"l": "b", "q": "$-a^2$", "t": "num", "a": "-4", "show": "-4", "wrong": [{"v": "4", "msg": "$-a^2=-(-2)^2=-4$: square first, then apply the minus sign."}]},
      {"l": "c", "q": "$3a-2b$", "t": "num", "a": "-12", "show": "-12"},
      {"l": "d", "q": "$a^2b$", "t": "num", "a": "12", "show": "12"},
      {"l": "e", "q": "$(a-b)^2$", "t": "num", "a": "25", "show": "25"},
      {"l": "f", "q": "$\\dfrac{ab}{c}$", "t": "num", "a": "-12", "show": "-12", "chk": -2 * 3 / 0.5},
      {"l": "g", "q": "$a^3+b^3$", "t": "num", "a": "19", "show": "19", "chk": (-2) ** 3 + 3 ** 3},
      {"l": "h", "q": "$\\sqrt{b^2-4ac}$", "t": "num", "a": "sqrt(13)", "exact": True, "show": "\\sqrt{13}", "chk": sqrt(9 + 4), "web": "Type a root like √13 or sqrt(13)."}]},
    {"stem": "$s=ut+\\tfrac12at^2$. Find $s$ when", "calc": False, "hint": "Substitute with brackets: $s=(4)(3)+\\tfrac12(-2)(3)^2$.",
     "parts": [
      {"l": "a", "q": "$u=4$, $a=-2$, $t=3$", "t": "num", "a": "3", "show": "3", "chk": 4 * 3 + 0.5 * -2 * 9},
      {"l": "b", "q": "$u=-5$, $a=10$, $t=\\tfrac12$", "t": "num", "a": "-1.25", "show": "-1.25", "chk": -5 * 0.5 + 0.5 * 10 * 0.25}]},
    {"stem": "$f(x)=2x^3-5x+1$. Find", "calc": True, "hint": "Put the value in brackets wherever there is an $x$. On the TI-Nspire CX you can define f(x) with <b>menu → Actions → Define</b>, then enter f(0.3).",
     "parts": [
      {"l": "a", "q": "$f(2)$", "t": "num", "a": "7", "show": "7"},
      {"l": "b", "q": "$f(-1)$", "t": "num", "a": "4", "show": "4"},
      {"l": "c", "q": "$f\\left(\\tfrac12\\right)$", "t": "num", "a": "-1.25", "show": "-1.25", "chk": 2 / 8 - 2.5 + 1},
      {"l": "d", "q": "$f(0.3)$", "t": "num", "a": "-0.446", "show": "-0.446", "chk": 2 * 0.027 - 1.5 + 1}]}]},
  {"id": "rearranging", "tab": "Rearranging", "title": "Rearranging formulae",
   "note": {"text": "Undo the operations in reverse order, doing the same to both sides. To undo a square, take the square root; to undo a square root, square both sides."},
   "examples": [{"q": "Make $v$ the subject of $E=\\tfrac12mv^2$.",
     "rows": [["2E=mv^2", "multiply by 2"],
              ["\\dfrac{2E}{m}=v^2", "divide by $m$"],
              ["v=\\sqrt{\\dfrac{2E}{m}}", "square root"]]}],
   "qs": [
    {"stem": "Make the letter in brackets the subject.", "calc": False,
     "hint": "Undo what has been done to the new subject, last operation first. Type your answer without the subject, e.g. (v − u)/t, or with it, e.g. a = (v − u)/t.",
     "web": "Use the letters in the formula, e.g. sqrt(A/π) or gT²/(4π²).",
     "parts": [
      {"l": "a", "q": "$v=u+at\\quad[a]$", **sub("a", "(v-u)/t", "\\dfrac{v-u}{t}", ["v", "u", "t"])},
      {"l": "b", "q": "$y=mx+c\\quad[x]$", **sub("x", "(y-c)/m", "\\dfrac{y-c}{m}", ["y", "c", "m"])},
      {"l": "c", "q": "$A=\\pi r^2\\quad[r]$", **sub("r", "sqrt(A/pi)", "\\sqrt{\\dfrac{A}{\\pi}}", ["A"])},
      {"l": "d", "q": "$P=2(l+w)\\quad[w]$", **sub("w", "P/2-l", "\\dfrac P2-l", ["P", "l"])},
      {"l": "e", "q": "$E=\\tfrac12mv^2\\quad[v]$", **sub("v", "sqrt(2E/m)", "\\sqrt{\\dfrac{2E}{m}}", ["E", "m"]), "web": "Type $E$ as a capital E (a small e means the number e)."},
      {"l": "f", "q": "$V=\\tfrac13\\pi r^2h\\quad[h]$", **sub("h", "3V/(pi*r^2)", "\\dfrac{3V}{\\pi r^2}", ["V", "r"])},
      {"l": "g", "q": "$y=\\dfrac{3x-2}{5}\\quad[x]$", **sub("x", "(5y+2)/3", "\\dfrac{5y+2}{3}", ["y"])},
      {"l": "h", "q": "$T=2\\pi\\sqrt{\\dfrac lg}\\quad[l]$", **sub("l", "g*T^2/(4*pi^2)", "\\dfrac{gT^2}{4\\pi^2}", ["g", "T"]),
       "hint": "Divide by $2\\pi$, then square both sides: $\\dfrac{T^2}{4\\pi^2}=\\dfrac lg$."},
      {"l": "i", "q": "$y=\\sqrt{x+4}\\quad[x]$", **sub("x", "y^2-4", "y^2-4", ["y"])}]}]},
  {"id": "twice", "tab": "Subject twice", "title": "When the subject appears twice",
   "note": {"text": "Clear any fractions, collect all the terms containing the new subject on one side, factorise, then divide. This is exactly the method you will use to find inverse functions in IB."},
   "examples": [{"q": "Make $x$ the subject of $y=\\dfrac{x+3}{x-2}$.",
     "rows": [["y(x-2)=x+3", "clear the fraction"],
              ["xy-2y=x+3", ""],
              ["xy-x=2y+3", "collect the $x$ terms"],
              ["x(y-1)=2y+3", "factorise"],
              ["x=\\dfrac{2y+3}{y-1}", ""]]}],
   "qs": [
    {"stem": "Make $x$ the subject.", "calc": False, "hint": "Clear fractions, get every $x$ term on one side, take $x$ out as a factor, then divide by the bracket.",
     "parts": [
      {"l": "a", "q": "$ax+b=cx+d$", **sub("x", "(d-b)/(a-c)", "\\dfrac{d-b}{a-c}", ["a", "b", "c", "d"])},
      {"l": "b", "q": "$y=\\dfrac{3x}{x+1}$", **sub("x", "y/(3-y)", "\\dfrac{y}{3-y}", ["y"])},
      {"l": "c", "q": "$y=\\dfrac{2x+1}{x-3}$", **sub("x", "(3y+1)/(y-2)", "\\dfrac{3y+1}{y-2}", ["y"])},
      {"l": "d", "q": "$p(x-q)=r(x+q)$", **sub("x", "q(p+r)/(p-r)", "\\dfrac{q(p+r)}{p-r}", ["p", "q", "r"])},
      {"l": "e", "q": "$y=\\dfrac{1-x}{1+x}$", **sub("x", "(1-y)/(1+y)", "\\dfrac{1-y}{1+y}", ["y"])},
      {"l": "f", "q": "$\\dfrac1x+\\dfrac1a=\\dfrac1b$", **sub("x", "a*b/(a-b)", "\\dfrac{ab}{a-b}", ["a", "b"]), "hint": "Multiply every term by $xab$: $ab+xb=xa$."}]}]},
  {"id": "formulae", "tab": "IB formulae", "title": "Using IB formulae",
   "note": {"text": "Many IB questions give a formula from the formula booklet and ask you to substitute into it, or to rearrange it first. Write the formula down, substitute, then solve."},
   "examples": [{"q": "An arithmetic sequence has $u_1=5$ and $d=3$. Use $u_n=u_1+(n-1)d$ to find $n$ when $u_n=62$.",
     "rows": [["62=5+(n-1)\\times3", "substitute"],
              ["57=3(n-1)\\;\\Rightarrow\\;n-1=19", ""],
              ["n=20", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Treat $u_n$, $u_1$, $S_n$ and $S_\\infty$ as single letters. Undo the operations one at a time.",
     "web": "Type $u_1$ as u_1, $u_n$ as u_n and $S_n$ as S_n.",
     "parts": [
      {"l": "a", "q": "Make $n$ the subject of $u_n=u_1+(n-1)d$.", **sub("n", "(u_n-u_1)/d+1", "\\dfrac{u_n-u_1}{d}+1", ["u_n", "u_1", "d"])},
      {"l": "b", "q": "Make $r$ the subject of $S_\\infty=\\dfrac{u_1}{1-r}$.", **sub("r", "1-u_1/S", "1-\\dfrac{u_1}{S_\\infty}", ["u_1", "S"]), "web": "Type $S_\\infty$ as S."},
      {"l": "c", "q": "Make $u_1$ the subject of $S_n=\\dfrac n2\\bigl(2u_1+(n-1)d\\bigr)$.", **sub("u_1", "S_n/n-(n-1)d/2", "\\dfrac{S_n}{n}-\\dfrac{(n-1)d}{2}", ["S_n", "n", "d"])},
      {"l": "d", "q": "Make $\\theta$ the subject of $l=r\\theta$.", **sub("\\theta", "l/r", "\\dfrac lr", ["l", "r"])},
      {"l": "d", "q": "Find $\\theta$ when $l=7.5$ and $r=3$.", "t": "num", "a": "2.5", "show": "2.5"}]},
    {"stem": "$A=P\\left(1+\\dfrac{r}{100}\\right)^n$.", "calc": True, "hint": "For (a), enter 2000(1+3.5/100)^10 in one go. For (b), divide both sides by the bracket.",
     "parts": [
      {"l": "a", "q": "Find $A$ when $P=2000$, $r=3.5$ and $n=10$.", "t": "num", "a": "2821.20", "show": "2821.20", "chk": 2000 * 1.035 ** 10, "tol": 0.005, "web": "Give your answer to 2 decimal places."},
      {"l": "b", "q": "Make $P$ the subject.", **sub("P", "A/(1+r/100)^n", "\\dfrac{A}{\\left(1+\\frac{r}{100}\\right)^n}", ["A", "r", "n"])}]}]},
  {"id": "exam", "tab": "IB style", "title": "IB-style questions",
   "note": {"text": "Questions 8–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "$f(x)=\\dfrac{3x-1}{x+2}$, $x\\neq-2$.", "calc": False,
     "hint": "For (a), multiply both sides by $x+2$. For (b), clear the fraction, collect the $x$ terms, then factorise.",
     "parts": [
      {"l": "a", "q": "Find $x$ such that $f(x)=2$.", "t": "num", "a": "5", "show": "3x-1=2x+4;\\ x=5", "marks": 2},
      {"l": "b", "q": "Make $x$ the subject of $y=\\dfrac{3x-1}{x+2}$.", **sub("x", "(2y+1)/(3-y)", "\\dfrac{2y+1}{3-y}", ["y"], dom=[-3, 2.5]), "marks": 3}]},
    {"stem": "The period $T$ seconds of a pendulum of length $l$ metres is given by $T=2\\pi\\sqrt{\\dfrac{l}{9.8}}$.", "calc": True,
     "hint": "For (b), divide by $2\\pi$, then square both sides. For (c), use your formula from (b) with $T=2$.",
     "parts": [
      {"l": "a", "q": "Find $T$ when $l=0.75$.", "t": "num", "a": "2pi*sqrt(0.75/9.8)", "show": "1.74\\text{ s}", "marks": 2, "chk": 1.73819, "tol": 1e-4},
      {"l": "b", "q": "Make $l$ the subject of the formula.", **sub("l", "9.8T^2/(4pi^2)", "\\dfrac{9.8T^2}{4\\pi^2}", ["T"]), "marks": 2},
      {"l": "c", "q": "Find the length of a pendulum with a period of 2 seconds.", "t": "num", "a": "9.8/pi^2", "show": "0.993\\text{ m}", "marks": 1, "chk": 0.99295, "tol": 1e-4}]},
    {"stem": "An investment of $P$ dollars earns compound interest at $r$% per year. After $n$ years its value is $A=P\\left(1+\\dfrac{r}{100}\\right)^n$.", "calc": True,
     "hint": "For (b): divide by $P$, take the $n$th root, subtract 1, multiply by 100. For (d), solve $1.035^n=2$: on the TI-Nspire CX use <b>menu → Algebra → Numerical Solve</b>, or the Finance Solver, then round up to whole years.",
     "parts": [
      {"l": "a", "q": "Find the value after 10 years when $P=2000$ and $r=3.5$.", "t": "num", "a": "2821.20", "show": "\\$2821.20", "marks": 2, "chk": 2000 * 1.035 ** 10, "tol": 0.005, "web": "Give your answer to the nearest cent, without the \\$ sign."},
      {"l": "b", "q": "Make $r$ the subject of the formula.", **sub("r", "100((A/P)^(1/n)-1)", "100\\left(\\sqrt[n]{\\dfrac AP}-1\\right)", ["A", "P", "n"], dom=[1, 3]), "marks": 3,
       "web": "Type an $n$th root as a power, e.g. (A/P)^(1/n)."},
      {"l": "c", "q": "\\$5000 grows to \\$6500 in 8 years. Find $r$.", "t": "num", "a": "100(1.3^(1/8)-1)", "show": "3.33", "marks": 2, "chk": 3.33392, "tol": 1e-4},
      {"l": "d", "q": "Use technology to find the number of whole years it takes for an investment to double at 3.5% per year.", "t": "num", "a": "21", "show": "21\\text{ years}", "marks": 2,
       "chk": next(n for n in range(1, 100) if 1.035 ** n >= 2), "wrong": [{"v": "20", "msg": "After 20 years it has not quite doubled ($1.035^{20}=1.99$)."}]}]}]}
 ]},
# ================================================================ B5
{
 "id": "B5", "file": "booklets/B5-linear-equations-inequalities-sets.js", "pdf": "pdfs/IB-Bridging-B5-linear-equations-inequalities-and-sets.pdf",
 "name": "Linear equations, inequalities and sets",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ge", "ne", "pm"],
 "sections": [
  {"id": "linear", "tab": "Linear", "title": "Linear equations",
   "note": {"text": "Expand any brackets, multiply through by the common denominator to clear fractions, then collect the $x$ terms on one side."},
   "examples": [{"q": "Solve $\\dfrac{x+1}{3}-\\dfrac{x-2}{4}=2$.",
     "rows": [["4(x+1)-3(x-2)=24", "multiply by 12"],
              ["4x+4-3x+6=24", "careful: $-3\\times-2=+6$"],
              ["x=14", ""]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "hint": "Expand brackets first. With fractions, multiply every term by the common denominator (for (e), cross-multiply).",
     "parts": [
      {"l": "a", "q": "$5x-7=18$", "t": "num", "a": "5", "show": "x=5"},
      {"l": "b", "q": "$3(x-2)=2x+5$", "t": "num", "a": "11", "show": "x=11"},
      {"l": "c", "q": "$5-2(3-x)=4x$", "t": "num", "a": "-1/2", "show": "x=-\\tfrac12", "chk": -0.5, "hint": "$-2(3-x)=-6+2x$, so $-1+2x=4x$."},
      {"l": "d", "q": "$\\dfrac{x+1}{3}-\\dfrac{x-2}{4}=2$", "t": "num", "a": "14", "show": "x=14"},
      {"l": "e", "q": "$\\dfrac{2x-1}{x+3}=\\dfrac34$", "t": "num", "a": "13/5", "show": "x=\\tfrac{13}{5}", "chk": 2.6},
      {"l": "f", "q": "$\\dfrac x2+\\dfrac x3=\\dfrac x4+7$", "t": "num", "a": "12", "show": "x=12", "hint": "Multiply by 12: $6x+4x=3x+84$."}]}]},
  {"id": "simultaneous", "tab": "Simultaneous", "title": "Simultaneous linear equations",
   "note": {"text": "Elimination: multiply one or both equations so that one variable has the same coefficient, then add or subtract. Substitution: rearrange one equation for one variable and substitute it into the other. "
                    "In Paper 2, you can solve simultaneous equations on your GDC (on the TI-Nspire CX: <b>menu → Algebra → Solve System of Linear Equations</b>)."},
   "examples": [{"q": "Solve $3x+2y=7$ and $5x-3y=37$.",
     "rows": [["9x+6y=21,\\quad 10x-6y=74", "$\\times3$ and $\\times2$"],
              ["19x=95\\;\\Rightarrow\\;x=5", "add"],
              ["y=-4", "substitute back"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "hint": "Eliminate one variable. In (c), substitute $y=3x-1$ into the other equation.",
     "parts": [
      {"l": "a", "q": "", "eqs": ["2x+3y=12", "x-y=1"], **xy("3", "2")},
      {"l": "b", "q": "", "eqs": ["3x+2y=7", "5x-3y=37"], **xy("5", "-4")},
      {"l": "c", "q": "", "eqs": ["y=3x-1", "4x-y=3"], **xy("2", "5")}]},
    {"stem": None, "calc": False, "hint": "Let an adult ticket cost $a$ and a child ticket $c$: $3a+2c=46$ and $2a+5c=49$.",
     "parts": [{"l": "", "q": "Three adult tickets and two child tickets cost \\$46. Two adult tickets and five child tickets cost \\$49. Find the cost of each type of ticket.", "t": "fill",
                "pieces": [{"tex": "\\text{adult }\\$"}, {"s": 0}, {"tex": ",\\quad\\text{child }\\$"}, {"s": 1}], "slots": [{"a": "12"}, {"a": "5"}], "show": "\\text{adult }\\$12,\\ \\text{child }\\$5"}]}]},
  {"id": "linquad", "tab": "Line and curve", "title": "One linear and one quadratic equation",
   "note": {"text": "Rearrange the linear equation for one variable, substitute into the quadratic, and solve. Find the matching value of the other variable for each solution. These are the points where a line meets a curve."},
   "examples": [{"q": "Solve $y=x+1$ and $y=x^2-5$.",
     "rows": [["x^2-5=x+1\\;\\Rightarrow\\;x^2-x-6=0", "substitute"],
              ["(x-3)(x+2)=0", ""],
              ["x=3,\\ y=4\\quad\\text{or}\\quad x=-2,\\ y=-1", "use the linear equation for each $y$"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "hint": "Substitute the linear equation into the quadratic, solve, then find each $y$ from the linear equation. In (c), $y=1-x$.",
     "web": "Give each solution as a point (x, y), e.g. (3, 4), (−2, −1).",
     "parts": [
      {"l": "a", "q": "", "eqs": ["y=x+1", "y=x^2-5"], "t": "points", "a": ["(3, 4)", "(-2, -1)"], "show": "(3,\\ 4),\\ (-2,\\ -1)"},
      {"l": "b", "q": "", "eqs": ["y=2x", "y=x^2-3"], "t": "points", "a": ["(3, 6)", "(-1, -2)"], "show": "(3,\\ 6),\\ (-1,\\ -2)"},
      {"l": "c", "q": "", "eqs": ["x+y=1", "x^2+y^2=25"], "t": "points", "a": ["(4, -3)", "(-3, 4)"], "show": "(4,\\ -3),\\ (-3,\\ 4)", "hint": "$x^2+(1-x)^2=25$ gives $2x^2-2x-24=0$, so $x^2-x-12=0$."}]}]},
  {"id": "inequalities", "tab": "Inequalities", "title": "Linear inequalities and interval notation",
   "note": {"text": "Solve like an equation, but <b>reverse the inequality sign when you multiply or divide by a negative number</b>. "
                    "Interval notation: $[a,\\ b]$ means $a\\leqslant x\\leqslant b$; $]a,\\ b[$ means $a<x<b$ (you may also see $(a,\\ b)$); $[a,\\ b[$ means $a\\leqslant x<b$."},
   "examples": [{"q": "Solve $2-3x\\geqslant8$.",
     "rows": [["-3x\\geqslant6", "subtract 2"],
              ["x\\leqslant-2", "dividing by $-3$ reverses the sign"],
              ["x\\in{]}{-\\infty},\\ -2]", "in interval notation"]]}],
   "qs": [
    {"stem": "Solve, and write each answer in interval notation.", "calc": False,
     "hint": "Solve as an equation, reversing the sign if you divide by a negative. A square bracket facing the number includes it; $\\infty$ always has an open bracket.",
     "web": INTERVAL,
     "parts": [
      {"l": "a", "q": "$3x-5<10$", "t": "ineq", "a": "]-inf, 5[", "interval": True, "ph": "e.g. ]−2, 3]", "show": "x<5;\\ {]}{-\\infty},\\ 5{[}"},
      {"l": "b", "q": "$2-3x\\geqslant8$", "t": "ineq", "a": "]-inf, -2]", "interval": True, "ph": "e.g. ]−2, 3]", "show": "x\\leqslant-2;\\ {]}{-\\infty},\\ -2]",
       "hint": "$-3x\\geqslant6$. Dividing by $-3$ reverses the sign."},
      {"l": "c", "q": "$4(x+1)>x-5$", "t": "ineq", "a": "]-3, inf[", "interval": True, "ph": "e.g. ]−2, 3]", "show": "x>-3;\\ {]}{-3},\\ \\infty{[}"},
      {"l": "d", "q": "$-4\\leqslant2x+2<10$", "t": "ineq", "a": "[-3, 4[", "interval": True, "ph": "e.g. ]−2, 3]", "show": "-3\\leqslant x<4;\\ [-3,\\ 4{[}", "hint": "Do the same to all three parts: subtract 2, then divide by 2."}]},
    {"stem": None, "calc": False, "hint": "$[$ includes the end and $[$ at the right-hand end leaves it out. For (b), multiply both sides by 2.",
     "parts": [
      {"l": "a", "q": "Write $[-1,\\ 4[$ as an inequality.", "t": "ineq", "a": "-1<=x<4", "show": "-1\\leqslant x<4", "web": "Type it like −2 <= x < 3."},
      {"l": "a", "q": "List the integers in this interval.", "t": "list", "noX": True, "a": ["-1", "0", "1", "2", "3"], "show": "-1,\\ 0,\\ 1,\\ 2,\\ 3", "web": LIST},
      {"l": "b", "q": "Find the smallest integer $n$ that satisfies $\\dfrac{n-3}{2}<n-5$.", "t": "num", "a": "8", "show": "n-3<2n-10;\\ n>7;\\ n=8",
       "wrong": [{"v": "7", "msg": "$n>7$, so $n=7$ itself does not work."}]}]}]},
  {"id": "sets", "tab": "Sets", "title": "Sets and Venn diagrams",
   "note": {"text": "$\\in$: is an element of. $A\\cap B$: in $A$ and $B$. $A\\cup B$: in $A$ or $B$ (or both). $A'$: not in $A$. $U$: the universal set. $n(A)$: the number of elements. $\\varnothing$: the empty set. "
                    "In a Venn diagram, fill in the intersection first."},
   "examples": [{"q": "30 students: 18 study French, 15 study Spanish and 7 study both. Find the number in each region of the Venn diagram.",
     "rows": [["\\text{French only}=18-7=11", "fill in the intersection (7) first"],
              ["\\text{Spanish only}=15-7=8", ""],
              ["\\text{neither}=30-11-7-8=4", ""]]}],
   "qs": [
    {"stem": "$U=\\{1,\\ 2,\\ 3,\\ \\dots,\\ 12\\}$, $A=\\{\\text{multiples of }3\\}$ and $B=\\{\\text{even numbers}\\}$. List", "calc": False,
     "hint": "$A=\\{3,\\ 6,\\ 9,\\ 12\\}$ and $B=\\{2,\\ 4,\\ 6,\\ 8,\\ 10,\\ 12\\}$. $'$ means everything in $U$ that is not in the set.", "web": SET,
     "parts": [
      {"l": "a", "q": "$A\\cap B$", "t": "list", "noX": True, "a": ["6", "12"], "show": "\\{6,\\ 12\\}"},
      {"l": "b", "q": "$A\\cup B$", "t": "list", "noX": True, "a": ["2", "3", "4", "6", "8", "9", "10", "12"], "show": "\\{2,\\ 3,\\ 4,\\ 6,\\ 8,\\ 9,\\ 10,\\ 12\\}"},
      {"l": "c", "q": "$A'$", "t": "list", "noX": True, "a": ["1", "2", "4", "5", "7", "8", "10", "11"], "show": "\\{1,\\ 2,\\ 4,\\ 5,\\ 7,\\ 8,\\ 10,\\ 11\\}"},
      {"l": "d", "q": "$A\\cap B'$", "t": "list", "noX": True, "a": ["3", "9"], "show": "\\{3,\\ 9\\}"},
      {"l": "e", "q": "$(A\\cup B)'$", "t": "list", "noX": True, "a": ["1", "5", "7", "11"], "show": "\\{1,\\ 5,\\ 7,\\ 11\\}"}]},
    {"stem": "In a group of 40 people, 22 like tea, 25 like coffee and 3 like neither.", "calc": False,
     "hint": "37 people like tea or coffee or both. $22+25=47$ counts the people who like both twice.",
     "parts": [
      {"l": "a", "q": "Draw a Venn diagram and find how many like both.", "t": "num", "a": "10", "show": "22+25-37=10"},
      {"l": "b", "q": "Find $n(T\\cap C')$.", "t": "num", "a": "12", "show": "12"},
      {"l": "b", "q": "Describe it in words.", "t": "choice", "opts": ["Like tea but not coffee", "Like coffee but not tea", "Like both", "Like neither"], "a": 0, "show": "\\text{like tea but not coffee}"}]}]},
  {"id": "exam", "tab": "IB style", "title": "IB-style questions",
   "note": {"text": "Questions 9–11 are Section A (short) and question 12 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": None, "calc": False, "hint": "$2x-6>5x+6$, so $-12>3x$.",
     "parts": [{"l": "", "q": "Solve $2(x-3)>5x+6$, giving your answer in interval notation.", "t": "ineq", "a": "]-inf, -4[", "interval": True, "ph": "e.g. ]−2, 3]", "show": "x<-4;\\ {]}{-\\infty},\\ -4{[}", "marks": 3, "web": INTERVAL}]},
    {"stem": "The line $y=2x-1$ meets the curve $y=x^2-2x+2$ at $A$ and $B$.", "calc": False,
     "hint": "$x^2-2x+2=2x-1$ gives $x^2-4x+3=0$. Distance: $\\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$.",
     "parts": [
      {"l": "a", "q": "Find the coordinates of $A$ and $B$.", "t": "points", "a": ["(1, 1)", "(3, 5)"], "show": "(1,\\ 1),\\ (3,\\ 5)", "marks": 4, "web": PTS},
      {"l": "b", "q": "Find the exact distance $AB$.", "t": "num", "a": "2sqrt(5)", "exact": True, "show": "\\sqrt{20}=2\\sqrt5", "marks": 2}]},
    {"stem": "$U=\\{x\\in\\mathbb{Z}:1\\leqslant x\\leqslant15\\}$, $P$ is the set of prime numbers in $U$ and $M$ is the set of multiples of 3 in $U$.", "calc": False,
     "hint": "1 is not prime. $P\\cup M$ has every element that is in $P$ or $M$; count 3 only once.", "web": SET,
     "parts": [
      {"l": "a", "q": "List the elements of $P$.", "t": "list", "noX": True, "a": ["2", "3", "5", "7", "11", "13"], "show": "\\{2,\\ 3,\\ 5,\\ 7,\\ 11,\\ 13\\}", "marks": 1,
       "wrong": [{"v": "1", "msg": "1 is not a prime number."}]},
      {"l": "a", "q": "List the elements of $M$.", "t": "list", "noX": True, "a": ["3", "6", "9", "12", "15"], "show": "\\{3,\\ 6,\\ 9,\\ 12,\\ 15\\}", "marks": 1},
      {"l": "b", "q": "Write down $P\\cap M$.", "t": "list", "noX": True, "a": ["3"], "show": "\\{3\\}", "marks": 1},
      {"l": "c", "q": "Find $n(P\\cup M)$ and $n\\bigl((P\\cup M)'\\bigr)$.", "t": "fill", "marks": 2,
       "pieces": [{"tex": "n(P\\cup M)="}, {"s": 0}, {"tex": ",\\quad n\\bigl((P\\cup M)'\\bigr)="}, {"s": 1}], "slots": [{"a": "10"}, {"a": "5"}], "show": "10;\\ 5"}]},
    {"stem": "A café sells small coffees for \\$$s$ and large coffees for \\$$l$. Three small and two large coffees cost \\$19.50. Two small and five large coffees cost \\$29.50.", "calc": False,
     "hint": "$3s+2l=19.5$ and $2s+5l=29.5$. For (b), $4s+nl\\leqslant50$; $n$ must be a whole number. For (c), $sx+l(x+3)<60$.",
     "parts": [
      {"l": "a", "q": "Write down two equations and solve them to find $s$ and $l$.", "t": "fill", "marks": 4,
       "pieces": [{"tex": "s="}, {"s": 0}, {"tex": ",\\quad l="}, {"s": 1}], "slots": [{"a": "3.5"}, {"a": "4.5"}], "show": "3s+2l=19.5,\\ 2s+5l=29.5;\\ s=3.5,\\ l=4.5"},
      {"l": "b", "q": "A teacher has \\$50 and buys 4 small coffees and $n$ large coffees. Write down an inequality in $n$, and find the largest possible value of $n$.", "t": "num", "a": "8",
       "show": "14+4.5n\\leqslant50;\\ n=8", "marks": 3, "web": "Type the largest value of $n$."},
      {"l": "c", "q": "A customer buys $x$ small coffees and $(x+3)$ large coffees and spends less than \\$60. Find the possible values of $x$.", "t": "list", "noX": True,
       "a": ["0", "1", "2", "3", "4", "5"], "show": "8x+13.5<60;\\ x<5.81;\\ x=0,1,2,3,4,5", "marks": 3, "web": LIST}]}]}
 ]},
# ================================================================ B6
{
 "id": "B6", "file": "booklets/B6-quadratics.js", "pdf": "pdfs/IB-Bridging-B6-quadratics.pdf", "name": "Quadratics",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ge", "ne", "pm"],
 "sections": [
  {"id": "factorising", "tab": "Factorising", "title": "Solving by factorising",
   "note": {"text": "Rearrange to $\\dots=0$, factorise, then set each factor equal to 0. If $AB=0$, then $A=0$ or $B=0$.",
            "after": "<b>Watch out:</b> do not divide both sides by $x$, because you lose the solution $x=0$. For $x^2=7x$: $x(x-7)=0$, so $x=0$ or $x=7$."},
   "examples": [{"q": "Solve $2x^2+5x=3$.",
     "rows": [["2x^2+5x-3=0", "rearrange to $\\dots=0$"],
              ["(2x-1)(x+3)=0", "factorise"],
              ["x=\\tfrac12\\ \\text{ or }\\ x=-3", ""]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "hint": "Rearrange to $\\dots=0$ first. For (i), let $u=x^2$: $u^2-5u+4=0$.", "web": LIST,
     "parts": [
      {"l": "a", "q": "$x^2-5x+6=0$", "t": "list", "a": ["2", "3"], "show": "2,\\ 3"},
      {"l": "b", "q": "$x^2=7x$", "t": "list", "a": ["0", "7"], "show": "0,\\ 7", "hint": "Don't divide by $x$: $x^2-7x=0$, so $x(x-7)=0$."},
      {"l": "c", "q": "$x^2-16=0$", "t": "list", "a": ["4", "-4"], "show": "\\pm4"},
      {"l": "d", "q": "$2x^2+5x-3=0$", "t": "list", "a": ["1/2", "-3"], "show": "\\tfrac12,\\ -3"},
      {"l": "e", "q": "$4x^2-9=0$", "t": "list", "a": ["3/2", "-3/2"], "show": "\\pm\\tfrac32"},
      {"l": "f", "q": "$x(x+2)=15$", "t": "list", "a": ["3", "-5"], "show": "3,\\ -5"},
      {"l": "g", "q": "$3x^2-10x=8$", "t": "list", "a": ["4", "-2/3"], "show": "4,\\ -\\tfrac23"},
      {"l": "h", "q": "$(x-1)^2=9$", "t": "list", "a": ["4", "-2"], "show": "4,\\ -2", "hint": "Square root both sides: $x-1=\\pm3$."},
      {"l": "i", "q": "$x^4-5x^2+4=0$", "t": "list", "a": ["1", "-1", "2", "-2"], "show": "\\pm1,\\ \\pm2"}]}]},
  {"id": "formula", "tab": "Formula", "title": "The quadratic formula",
   "note": {"text": "For $ax^2+bx+c=0$ (formula booklet):", "laws": ["x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}"],
            "after": "Use it when the quadratic does not factorise. Give exact answers in Paper 1 and answers to 3 s.f. in Paper 2."},
   "examples": [{"q": "Solve $x^2-4x-1=0$.",
     "rows": [["a=1,\\ b=-4,\\ c=-1", ""],
              ["x=\\dfrac{4\\pm\\sqrt{16+4}}{2}=\\dfrac{4\\pm2\\sqrt5}{2}", "$\\sqrt{20}=2\\sqrt5$"],
              ["=2\\pm\\sqrt5", ""]]}],
   "qs": [
    {"stem": "Solve, giving exact answers.", "calc": False, "hint": "Write down $a$, $b$ and $c$ (with their signs), then use the formula. Simplify any surds.",
     "web": "Type both answers, e.g. 1 + √2, 1 − √2, or (3 ± √7)/2.",
     "parts": [
      {"l": "a", "q": "$x^2+6x+4=0$", "t": "list", "a": ["-3+sqrt(5)", "-3-sqrt(5)"], "exact": True, "show": "-3\\pm\\sqrt5"},
      {"l": "b", "q": "$2x^2-3x-4=0$", "t": "list", "a": ["(3+sqrt(41))/4", "(3-sqrt(41))/4"], "exact": True, "show": "\\dfrac{3\\pm\\sqrt{41}}{4}"},
      {"l": "c", "q": "$3x^2+x-1=0$", "t": "list", "a": ["(-1+sqrt(13))/6", "(-1-sqrt(13))/6"], "exact": True, "show": "\\dfrac{-1\\pm\\sqrt{13}}{6}"}]},
    {"stem": None, "calc": True,
     "hint": "Use the formula with $a=1.7$, $b=-2.3$, $c=-4.1$. On the TI-Nspire CX you can also use <b>menu → Algebra → Polynomial Tools → Find Roots of Polynomial</b>.",
     "parts": [{"l": "", "q": "Solve $1.7x^2-2.3x-4.1=0$.", "t": "list", "a": ["(2.3+sqrt(2.3^2+4*1.7*4.1))/3.4", "(2.3-sqrt(2.3^2+4*1.7*4.1))/3.4"], "show": "2.37,\\ -1.02",
                "web": "Give your answers to 3 s.f.", "chk": [2.37039, -1.01745], "tol": 1e-4}]}]},
  {"id": "completing", "tab": "Completing the square", "title": "Completing the square",
   "note": {"text": "$x^2+bx+c=\\left(x+\\tfrac b2\\right)^2-\\left(\\tfrac b2\\right)^2+c$. For $ax^2+bx+c$, take out the factor $a$ from the $x$ terms first. "
                    "$y=a(x-h)^2+k$ has its vertex at $(h,\\ k)$. This is a minimum if $a>0$ and a maximum if $a<0$."},
   "examples": [{"q": "Write $2x^2-12x+7$ in the form $a(x-h)^2+k$, and find the vertex of $y=2x^2-12x+7$.",
     "rows": [["2\\left(x^2-6x\\right)+7", "take out 2 from the $x$ terms"],
              ["=2\\bigl((x-3)^2-9\\bigr)+7", "complete the square inside"],
              ["=2(x-3)^2-11", "the vertex is $(3,\\ -11)$, a minimum"]]}],
   "qs": [
    {"stem": "Write in the form $a(x-h)^2+k$, and state the coordinates of the vertex of the graph.", "calc": False,
     "hint": "Halve the coefficient of $x$ to get $h$. For (c) and (d), take out the coefficient of $x^2$ first. The vertex of $a(x-h)^2+k$ is $(h,\\ k)$.",
     "web": "Type it like 2(x − 3)² + 1.",
     "parts": [
      {"l": "a", "q": "$x^2+6x+11$", "t": "expr", "a": "(x+3)^2+2", "show": "(x+3)^2+2", "form": VERTEX},
      {"l": "a", "q": "Vertex", "t": "point", "a": "(-3, 2)", "show": "(-3,\\ 2)"},
      {"l": "b", "q": "$x^2-5x+1$", "t": "expr", "a": "(x-5/2)^2-21/4", "show": "\\left(x-\\tfrac52\\right)^2-\\tfrac{21}{4}", "form": VERTEX},
      {"l": "b", "q": "Vertex", "t": "point", "a": "(5/2, -21/4)", "show": "\\left(\\tfrac52,\\ -\\tfrac{21}{4}\\right)"},
      {"l": "c", "q": "$2x^2-12x+7$", "t": "expr", "a": "2(x-3)^2-11", "show": "2(x-3)^2-11", "form": VERTEX},
      {"l": "c", "q": "Vertex", "t": "point", "a": "(3, -11)", "show": "(3,\\ -11)"},
      {"l": "d", "q": "$-x^2+4x+1$", "t": "expr", "a": "-(x-2)^2+5", "show": "-(x-2)^2+5", "form": VERTEX},
      {"l": "d", "q": "Vertex", "t": "point", "a": "(2, 5)", "show": "(2,\\ 5)"}]},
    {"stem": None, "calc": False, "hint": "$x^2+8x=(x+4)^2-16$, so $(x+4)^2=13$. Square root both sides.",
     "parts": [{"l": "", "q": "Solve $x^2+8x+3=0$ by completing the square.", "t": "list", "a": ["-4+sqrt(13)", "-4-sqrt(13)"], "exact": True, "show": "(x+4)^2=13;\\ x=-4\\pm\\sqrt{13}", "web": LIST}]}]},
  {"id": "discriminant", "tab": "Discriminant", "title": "The discriminant",
   "note": {"text": "$\\Delta=b^2-4ac$ (formula booklet). $\\Delta>0$: two distinct real roots. $\\Delta=0$: one repeated root (the graph touches the $x$-axis). $\\Delta<0$: no real roots."},
   "examples": [{"q": "Find $k$ such that $x^2+kx+9=0$ has equal roots.",
     "rows": [["\\Delta=k^2-36=0", ""],
              ["k=\\pm6", ""]]}],
   "qs": [
    {"stem": "Find the number of real roots of", "calc": False, "hint": "Work out $b^2-4ac$: positive gives 2 roots, zero gives 1, negative gives 0.",
     "parts": [
      {"l": "a", "q": "$x^2+3x+5=0$", "t": "num", "a": "0", "show": "\\Delta=-11;\\ 0"},
      {"l": "b", "q": "$4x^2-12x+9=0$", "t": "num", "a": "1", "show": "\\Delta=0;\\ 1"},
      {"l": "c", "q": "$2x^2-x-3=0$", "t": "num", "a": "2", "show": "\\Delta=25;\\ 2"}]},
    {"stem": None, "calc": False, "hint": "Write down $\\Delta$ in terms of the letter, then use $=0$, $>0$ or $<0$. For (c), show that $\\Delta$ is always negative.",
     "parts": [
      {"l": "a", "q": "Find $k$ such that $x^2+kx+9=0$ has equal roots.", "t": "list", "a": ["6", "-6"], "show": "k=\\pm6", "web": LIST},
      {"l": "b", "q": "Find $p$ such that $2x^2-4x+p=0$ has two distinct real roots.", "t": "ineq", "a": "p<2", "show": "16-8p>0;\\ p<2"},
      {"l": "c", "q": "Show that $x^2+2x+k^2+2=0$ has no real roots for any value of $k$.", "t": "self",
       "show": "$\\Delta=4-4(k^2+2)=-4k^2-4$. Since $k^2\\geqslant0$, $\\Delta\\leqslant-4<0$, so there are no real roots."}]}]},
  {"id": "inequalities", "tab": "Inequalities", "title": "Quadratic inequalities",
   "note": {"text": "This section is marked HL in the bridging booklet, but it is useful for SL too. Find the roots, sketch the parabola, and read off where the graph is above the $x$-axis ($>0$) or below it ($<0$). "
                    "If $a>0$, the graph is below the axis between the roots."},
   "examples": [{"q": "Solve $x^2-x-6<0$.",
     "rows": [["(x-3)(x+2)=0\\;\\Rightarrow\\;x=-2,\\ 3", "the roots"],
              ["-2<x<3", "the parabola opens upwards, so it is below the axis between the roots"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "hint": "Rearrange to $\\dots>0$ or $\\dots<0$, find the roots and sketch. Between the roots, or the two outside parts?",
     "web": "Type it like −1 < x < 4, or x < −1 or x > 4.",
     "parts": [
      {"l": "a", "q": "$x^2-x-6<0$", "t": "ineq", "a": "-2<x<3", "show": "-2<x<3"},
      {"l": "b", "q": "$x^2\\geqslant4x$", "t": "ineqs", "a": ["x<=0", "x>=4"], "show": "x\\leqslant0\\ \\text{ or }\\ x\\geqslant4", "hint": "$x^2-4x\\geqslant0$, so $x(x-4)\\geqslant0$. Don't divide by $x$."},
      {"l": "c", "q": "$2x^2+x-3>0$", "t": "ineqs", "a": ["x<-3/2", "x>1"], "show": "x<-\\tfrac32\\ \\text{ or }\\ x>1"},
      {"l": "d", "q": "$9-x^2\\geqslant0$", "t": "ineq", "a": "-3<=x<=3", "show": "-3\\leqslant x\\leqslant3"},
      {"l": "e", "q": "$x^2+4x+1<0$", "t": "ineq", "a": "-2-sqrt(3)<x<-2+sqrt(3)", "show": "-2-\\sqrt3<x<-2+\\sqrt3", "hint": "The roots are $-2\\pm\\sqrt3$ (use the formula)."},
      {"l": "f", "q": "$(x-2)^2>1$", "t": "ineqs", "a": ["x<1", "x>3"], "show": "x<1\\ \\text{ or }\\ x>3"}]}]},
  {"id": "exam", "tab": "IB style", "title": "IB-style questions",
   "note": {"text": "Questions 9–11 are Section A (short) and question 12 is Section B (longer). Marks are shown in brackets. Question 10 and part 12(d) are marked HL in the bridging booklet."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": "$f(x)=2x^2-8x+5$.", "calc": False, "hint": "$2(x^2-4x)+5=2\\bigl((x-2)^2-4\\bigr)+5$. The range starts at the $y$-coordinate of the vertex.",
     "parts": [
      {"l": "a", "q": "Write $f(x)$ in the form $a(x-h)^2+k$.", "t": "expr", "a": "2(x-2)^2-3", "show": "2(x-2)^2-3", "form": VERTEX, "marks": 3},
      {"l": "b", "q": "Write down the coordinates of the vertex of the graph of $f$.", "t": "point", "a": "(2, -3)", "show": "(2,\\ -3)", "marks": 1},
      {"l": "c", "q": "Write down the range of $f$.", "t": "ineq", "a": "y>=-3", "show": "f(x)\\geqslant-3", "marks": 1, "web": "Type it like f(x) >= 1."}]},
    {"stem": "This question is marked HL in the bridging booklet.", "calc": False, "hint": "$\\Delta=k^2-4(k+3)>0$. Factorise $k^2-4k-12$ and sketch.",
     "parts": [{"l": "", "q": "The equation $x^2+kx+(k+3)=0$ has two distinct real roots. Find the possible values of $k$.", "t": "ineqs", "a": ["k<-2", "k>6"],
                "show": "(k-6)(k+2)>0;\\ k<-2\\text{ or }k>6", "marks": 5, "web": "Type it like k < −1 or k > 4."}]},
    {"stem": "A ball is thrown upwards. Its height after $t$ seconds is $h=1.5+12t-4.9t^2$ metres.", "calc": True,
     "hint": "The maximum is at $t=-\\dfrac{b}{2a}=\\dfrac{12}{9.8}$, or use <b>menu → Analyze Graph → Maximum</b>. The ball hits the ground when $h=0$: use the positive root.",
     "parts": [
      {"l": "a", "q": "Find the maximum height of the ball.", "t": "num", "a": "1.5+144/19.6", "show": "8.85\\text{ m}", "marks": 2, "chk": 8.84694, "tol": 1e-4},
      {"l": "b", "q": "Find the time when the ball hits the ground.", "t": "num", "a": "(12+sqrt(173.4))/9.8", "show": "2.57\\text{ s}", "marks": 2, "chk": 2.56818, "tol": 1e-4}]},
    {"stem": "A rectangular garden has perimeter 40 m. One side is $x$ m long.", "calc": False,
     "hint": "Two sides add up to 20 m. For (c), $x(20-x)=-(x^2-20x)=-\\bigl((x-10)^2-100\\bigr)$.",
     "parts": [
      {"l": "a", "q": "Show that the area of the garden is $A=x(20-x)$.", "t": "self", "marks": 2, "show": "Two adjacent sides add up to half the perimeter, 20 m, so the other side is $20-x$ and $A=x(20-x)$."},
      {"l": "b", "q": "Find the dimensions of the garden when its area is 75 m².", "t": "list", "a": ["5", "15"], "show": "x^2-20x+75=0;\\ 5\\text{ m by }15\\text{ m}", "marks": 3,
       "web": "Type the two side lengths, e.g. 4, 16."},
      {"l": "c", "q": "By completing the square, find the maximum possible area, and the value of $x$ that gives it.", "t": "fill", "marks": 3,
       "pieces": [{"tex": "\\text{maximum area}="}, {"s": 0}, {"tex": "\\text{ m}^2\\text{ when }x="}, {"s": 1}], "slots": [{"a": "100"}, {"a": "10"}],
       "show": "100-(x-10)^2;\\ 100\\text{ m}^2\\text{ when }x=10"},
      {"l": "d", "q": "(Marked HL.) The area must be at least 64 m². Find the possible values of $x$.", "t": "ineq", "a": "4<=x<=16", "show": "x^2-20x+64\\leqslant0;\\ 4\\leqslant x\\leqslant16", "marks": 3}]}]}
 ]},
]
