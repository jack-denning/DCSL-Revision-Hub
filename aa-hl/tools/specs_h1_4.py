r"""AA HL booklets H1-H4, from the department's AA HL revision booklets (same questions and numbering).

Online, each PDF section is a tab with its rules box, a worked example and the questions; the
exam-style questions (Section A, Section B and any Paper 3 style question) form the last tab, "Exam style".
Calculator instructions are for the TI-Nspire CX (non-CAS).
"""
from math import comb, factorial, sqrt, pi, log, e, exp
import cmath

EXP = r"^(?:[^(]|\^\()*$"                 # fully expanded: no brackets except in powers
EXPMSG = "Right terms. Now expand and simplify each one."
PF = {"re": r"^(?!.*\)\().*/.*/", "msg": "Right expression. Now split it into partial fractions."}
LIST = "Type all the answers, separated by commas."
CART = "Type complex numbers like 3 - 2i."
NCR = "On the TI-Nspire CX: <b>menu → Probability → Combinations</b> gives nCr, and <b>Permutations</b> gives nPr."
SOLVE3 = ("On the TI-Nspire CX: in a Calculator page use <b>menu → Algebra → Solve System of Equations → Solve System of Linear Equations</b>, "
          "choose 3 equations in x, y, z, and enter each equation.")


def xyz(x, y, z):
    """A fill-in x = _, y = _, z = _ answer."""
    return {"t": "fill", "pieces": [{"tex": "x="}, {"s": 0}, {"tex": ",\\ \\ y="}, {"s": 1}, {"tex": ",\\ \\ z="}, {"s": 2}],
            "slots": [{"a": str(x)}, {"a": str(y)}, {"a": str(z)}], "show": f"x={x},\\ y={y},\\ z={z}"}


def binom_series(n, c, k):
    """Coefficients of (1 + c x)^n up to x^k."""
    out, coef = [], 1.0
    for r in range(k + 1):
        out.append(coef * c ** r)
        coef *= (n - r) / (r + 1)
    return out


BOOKLETS = [
# ================================================================ H1
{
 "id": "H1", "file": "booklets/H01-counting-binomial-partial-fractions.js", "pdf": "pdfs/AA-HL-H01-counting-extended-binomial-and-partial-fractions.pdf",
 "name": "Counting, extended binomial theorem and partial fractions",
 "keys": ["x2", "pow", "sqrt", "frac", "fact", "br", "abs", "ln", "c", "pm"],
 "sections": [
  {"id": "counting", "tab": "Counting", "title": "Counting principles",
   "note": {"text": "${}^nP_r=\\dfrac{n!}{(n-r)!}$ (order matters); ${}^nC_r=\\dfrac{n!}{r!(n-r)!}$ (order does not matter). "
                    "Multiply for successive choices; add for separate cases. For “not together”, use total − together. " + NCR},
   "examples": [{"q": "A team of 3 is chosen from 5 boys and 4 girls. How many teams include at least one girl?",
     "rows": [["{}^9C_3=84", "all the teams"],
              ["{}^5C_3=10", "teams with no girls (all boys)"],
              ["84-10=74", "at least one girl = total − none"]]},
    {"q": "In how many ways can the letters of PARIS be arranged so that A and I are next to each other?",
     "rows": [["4!\\times2!=48", "treat AI as one block (4 items), and the block can be AI or IA"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "$7!=5040$. ${}^8P_3=8\\times7\\times6$. For (b), ${}^nC_2=\\dfrac{n(n-1)}{2}$.",
     "parts": [
      {"l": "a", "q": "Evaluate $\\dfrac{7!}{4!\\,3!}$.", "t": "num", "a": "35", "show": "35", "chk": factorial(7) / (factorial(4) * factorial(3))},
      {"l": "a", "q": "Evaluate ${}^8P_3$.", "t": "num", "a": "336", "show": "336", "chk": factorial(8) / factorial(5)},
      {"l": "b", "q": "Solve ${}^nC_2=28$.", "t": "num", "a": "8", "show": "n=8", "chk": next(n for n in range(2, 50) if comb(n, 2) == 28),
       "hint": "$\\dfrac{n(n-1)}{2}=28$, so $n^2-n-56=0$. Only the positive root makes sense."}]},
    {"stem": "The letters of the word MATHS are arranged in a line. Find the number of arrangements", "calc": False,
     "hint": "There are 5 different letters. For (c), work out the arrangements with M and S together (treat MS as one block) and subtract.",
     "parts": [
      {"l": "a", "q": "in total", "t": "num", "a": "120", "show": "5!=120", "chk": factorial(5)},
      {"l": "b", "q": "that begin with A", "t": "num", "a": "24", "show": "4!=24", "chk": factorial(4)},
      {"l": "c", "q": "with M and S not together", "t": "num", "a": "72", "show": "120-48=72", "chk": factorial(5) - factorial(4) * 2,
       "wrong": [{"v": "48", "msg": "48 is the number with M and S <b>together</b>. Subtract it from the total."}]}]},
    {"stem": "A committee of 4 is chosen from 6 boys and 5 girls. Find the number of committees", "calc": False,
     "hint": "Order does not matter, so use ${}^nC_r$. For (b), choose 2 girls and 2 boys and multiply. For (c), use total − (no girls).",
     "parts": [
      {"l": "a", "q": "in total", "t": "num", "a": "330", "show": "{}^{11}C_4=330", "chk": comb(11, 4)},
      {"l": "b", "q": "with exactly 2 girls", "t": "num", "a": "150", "show": "{}^5C_2\\times{}^6C_2=150", "chk": comb(5, 2) * comb(6, 2)},
      {"l": "c", "q": "with at least 1 girl", "t": "num", "a": "315", "show": "330-15=315", "chk": comb(11, 4) - comb(6, 4)}]},
    {"stem": "4 boys and 3 girls stand in a line. Find the number of arrangements in which", "calc": False,
     "hint": "(a) Treat the 3 girls as one block: 5 items, and the girls can be arranged within the block. "
             "(b) Arrange the boys first, then put the girls in the 5 gaps between and around them.",
     "parts": [
      {"l": "a", "q": "the girls stand together", "t": "num", "a": "720", "show": "5!\\times3!=720", "chk": factorial(5) * factorial(3)},
      {"l": "b", "q": "no two girls stand next to each other", "t": "num", "a": "1440", "show": "4!\\times{}^5P_3=1440", "chk": factorial(4) * 5 * 4 * 3}]},
    {"stem": "Four-digit numbers are formed from the digits 1 to 7 without repetition.", "calc": False,
     "hint": "The first digit must be 5, 6 or 7. Then fill the other three places from the 6 digits left.",
     "parts": [{"l": "", "q": "How many are greater than 5000?", "t": "num", "a": "360", "show": "3\\times6\\times5\\times4=360",
                "chk": sum(1 for a in range(1, 8) for b in range(1, 8) for c in range(1, 8) for d in range(1, 8) if len({a, b, c, d}) == 4 and a >= 5)}]}]},
  {"id": "binomial", "tab": "Extended binomial", "title": "The extended binomial theorem",
   "note": {"text": "From the formula booklet, for $n\\in\\mathbb{Q}$:",
            "laws": ["(1+x)^n=1+nx+\\dfrac{n(n-1)}{2!}x^2+\\dfrac{n(n-1)(n-2)}{3!}x^3+\\cdots,\\quad |x|<1"],
            "after": "For $(a+bx)^n$, first write it as $a^n\\left(1+\\tfrac{b}{a}x\\right)^n$. Then the expansion is valid for $\\left|\\tfrac{b}{a}x\\right|<1$."},
   "examples": [{"q": "Find the first three terms of $(4-x)^{\\frac12}$ in ascending powers of $x$, and state where the expansion is valid.",
     "rows": [["(4-x)^{\\frac12}=2\\left(1-\\tfrac x4\\right)^{\\frac12}", "take out $4^{\\frac12}=2$"],
              ["2\\left[1+\\tfrac12\\left(-\\tfrac x4\\right)+\\dfrac{\\frac12\\left(-\\frac12\\right)}{2}\\left(-\\tfrac x4\\right)^2\\right]", "use the formula with $n=\\tfrac12$ and $-\\tfrac x4$ in place of $x$"],
              ["=2-\\tfrac{x}{4}-\\tfrac{x^2}{64}", ""],
              ["\\left|\\tfrac x4\\right|<1\\;\\Rightarrow\\;|x|<4", "where it is valid"]]}],
   "qs": [
    {"stem": "Find the first three terms in ascending powers of $x$, and state the values of $x$ for which each expansion is valid.", "calc": False,
     "hint": "Use the formula with the right $n$. Put brackets round the whole term you substitute for $x$, e.g. $(-2x)^2=4x^2$. For (c), take out $4^{-\\frac12}=\\tfrac12$ first.",
     "web": "Type the interval like |x| < 1/2 or -1/2 < x < 1/2.",
     "parts": [
      {"l": "a", "q": "$(1+x)^{-2}$", "t": "expr", "a": "1-2x+3x^2", "show": "1-2x+3x^2", "form": {"re": EXP, "msg": EXPMSG}, "chk": binom_series(-2, 1, 2)[2], "chkv": 3},
      {"l": "a", "q": "Valid for", "t": "ineq", "a": "-1<x<1", "show": "|x|<1"},
      {"l": "b", "q": "$(1-2x)^{\\frac12}$", "t": "expr", "a": "1-x-x^2/2", "show": "1-x-\\tfrac12x^2", "form": {"re": EXP, "msg": EXPMSG}, "chk": binom_series(0.5, -2, 2)[2], "chkv": -0.5},
      {"l": "b", "q": "Valid for", "t": "ineq", "a": "-1/2<x<1/2", "show": "|x|<\\tfrac12", "hint": "$|-2x|<1$."},
      {"l": "c", "q": "$(4+x)^{-\\frac12}$", "t": "expr", "a": "1/2-x/16+3x^2/256", "show": "\\tfrac12-\\tfrac{x}{16}+\\tfrac{3x^2}{256}", "form": {"re": EXP, "msg": EXPMSG},
       "chk": 0.5 * binom_series(-0.5, 0.25, 2)[2], "chkv": 3 / 256},
      {"l": "c", "q": "Valid for", "t": "ineq", "a": "-4<x<4", "show": "|x|<4", "hint": "$\\left|\\tfrac x4\\right|<1$."}]},
    {"stem": None, "calc": False, "hint": "(a) $1.02=1+x$ with $x=0.02$. (b) Write it as $(1+x)(1-x)^{-1}$ and multiply out, keeping terms up to $x^2$.",
     "parts": [
      {"l": "a", "q": "Use the expansion of $(1+x)^{\\frac12}$, up to the term in $x^2$, to find an approximate value of $\\sqrt{1.02}$.", "t": "num", "a": "1.00995", "show": "1+0.01-0.00005=1.00995",
       "chk": 1 + 0.5 * 0.02 - 0.125 * 0.02 ** 2, "web": "Give the value from your three terms."},
      {"l": "b", "q": "Expand $\\dfrac{1+x}{1-x}$ in ascending powers of $x$ up to the term in $x^2$.", "t": "expr", "a": "1+2x+2x^2", "show": "1+2x+2x^2", "form": {"re": EXP, "msg": EXPMSG}}]}]},
  {"id": "partial", "tab": "Partial fractions", "title": "Partial fractions",
   "note": {"text": "$\\dfrac{px+q}{(ax+b)(cx+d)}\\equiv\\dfrac{A}{ax+b}+\\dfrac{B}{cx+d}$. Multiply through, then substitute the values of $x$ that make each bracket zero."},
   "examples": [{"q": "Write $\\dfrac{x+5}{(x-1)(x+1)}$ in partial fractions.",
     "rows": [["x+5\\equiv A(x+1)+B(x-1)", "multiply through by $(x-1)(x+1)$"],
              ["x=1:\\ 6=2A\\;\\Rightarrow\\;A=3", "the $B$ term vanishes"],
              ["x=-1:\\ 4=-2B\\;\\Rightarrow\\;B=-2", "the $A$ term vanishes"],
              ["\\dfrac{3}{x-1}-\\dfrac{2}{x+1}", ""]]}],
   "qs": [
    {"stem": "Write in partial fractions.", "calc": False,
     "hint": "Multiply through by the denominator, then put in the value of $x$ that makes each bracket zero. For (b), factorise $x^2-9$ first.",
     "web": "Type each fraction with brackets, e.g. 2/(x-1) + 3/(x+2).",
     "parts": [
      {"l": "a", "q": "$\\dfrac{5x+1}{(x-1)(x+2)}$", "t": "expr", "a": "2/(x-1)+3/(x+2)", "show": "\\dfrac{2}{x-1}+\\dfrac{3}{x+2}", "form": PF, "dom": [1.5, 4]},
      {"l": "b", "q": "$\\dfrac{3}{x^2-9}$", "t": "expr", "a": "(1/2)/(x-3)-(1/2)/(x+3)", "show": "\\dfrac{1/2}{x-3}-\\dfrac{1/2}{x+3}", "form": PF, "dom": [3.5, 6]},
      {"l": "c", "q": "$\\dfrac{4x+5}{(2x-1)(x+3)}$", "t": "expr", "a": "2/(2x-1)+1/(x+3)", "show": "\\dfrac{2}{2x-1}+\\dfrac{1}{x+3}", "form": PF, "dom": [1, 4]}]},
    {"stem": None, "calc": False, "hint": "Use your answer to 8(a). $\\displaystyle\\int\\dfrac{k}{x+b}\\,dx=k\\ln|x+b|+C$.",
     "web": "Type ln with modulus signs, e.g. 2ln|x-1|, and finish with + c.",
     "parts": [{"l": "", "q": "Hence find $\\displaystyle\\int\\dfrac{5x+1}{(x-1)(x+2)}\\,dx$.", "t": "expr", "a": "2ln(abs(x-1))+3ln(abs(x+2))", "plusC": True, "dom": [1.5, 4],
                "show": "2\\ln|x-1|+3\\ln|x+2|+C"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 10–12 are Section A (short) and question 13 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 10, "stem": "Six people sit in a row.", "calc": False,
     "hint": "(a) Total − together: $6!-5!\\times2!$. (b) The teams that include both of them choose 1 more person from the other 4.",
     "parts": [
      {"l": "a", "q": "Find the number of arrangements in which two particular people do not sit next to each other.", "t": "num", "a": "480", "show": "720-240=480", "marks": 3,
       "chk": factorial(6) - factorial(5) * 2},
      {"l": "b", "q": "A team of 3 is chosen from the six. Find the number of teams that do not include both of these two people.", "t": "num", "a": "16", "show": "20-4=16", "marks": 2,
       "chk": comb(6, 3) - comb(4, 1)}]},
    {"stem": None, "calc": False, "hint": "Use $n=-\\tfrac13$ and $3x$ in place of $x$: $1+\\left(-\\tfrac13\\right)(3x)+\\dfrac{\\left(-\\frac13\\right)\\left(-\\frac43\\right)}{2}(3x)^2$.",
     "web": "Type the interval like |x| < 1/3.",
     "parts": [
      {"l": "a", "q": "Expand $(1+3x)^{-\\frac13}$ in ascending powers of $x$ up to the term in $x^2$.", "t": "expr", "a": "1-x+2x^2", "show": "1-x+2x^2", "marks": 4,
       "form": {"re": EXP, "msg": EXPMSG}, "chk": binom_series(-1 / 3, 3, 2)[2], "chkv": 2},
      {"l": "b", "q": "State the values of $x$ for which the expansion is valid.", "t": "ineq", "a": "-1/3<x<1/3", "show": "|x|<\\tfrac13", "marks": 1}]},
    {"stem": None, "calc": False,
     "hint": "(b) Write each fraction as a binomial: $\\dfrac{-2}{x+3}=-\\tfrac23\\left(1+\\tfrac x3\\right)^{-1}$ and $\\dfrac{3}{x-1}=-3(1-x)^{-1}$. Expand each up to the term in $x$.",
     "parts": [
      {"l": "a", "q": "Write $\\dfrac{x+11}{(x+3)(x-1)}$ in partial fractions.", "t": "expr", "a": "-2/(x+3)+3/(x-1)", "show": "-\\dfrac{2}{x+3}+\\dfrac{3}{x-1}", "marks": 3, "form": PF, "dom": [1.5, 4]},
      {"l": "b", "q": "Hence find the first two terms in the expansion of $\\dfrac{x+11}{(x+3)(x-1)}$ in ascending powers of $x$.", "t": "expr", "a": "-11/3-25x/9", "show": "-\\tfrac{11}{3}-\\tfrac{25}{9}x", "marks": 4,
       "form": {"re": EXP, "msg": EXPMSG}, "chk": -2 / 3 - 3, "chkv": -11 / 3}]},
    {"stem": None, "calc": True,
     "hint": "(b) $0.98=\\tfrac{98}{100}$ and $98=49\\times2$. (c) Put $x=-0.02$ into your expansion to estimate $\\sqrt{0.98}$, then use (b): $\\sqrt2=\\tfrac{10}{7}\\sqrt{0.98}$.",
     "parts": [
      {"l": "a", "q": "Expand $\\sqrt{1+x}$ in ascending powers of $x$ up to the term in $x^3$.", "t": "expr", "a": "1+x/2-x^2/8+x^3/16", "show": "1+\\tfrac x2-\\tfrac{x^2}{8}+\\tfrac{x^3}{16}", "marks": 3,
       "form": {"re": EXP, "msg": EXPMSG}, "chk": binom_series(0.5, 1, 3)[3], "chkv": 1 / 16},
      {"l": "b", "q": "Show that $\\sqrt{0.98}=\\dfrac{7\\sqrt2}{10}$.", "t": "self", "marks": 2, "show": "$\\sqrt{0.98}=\\sqrt{\\dfrac{98}{100}}=\\dfrac{\\sqrt{49\\times2}}{10}=\\dfrac{7\\sqrt2}{10}$."},
      {"l": "c", "q": "Use your expansion with a suitable value of $x$ to find an approximation for $\\sqrt2$, giving your answer to 7 decimal places.", "t": "num", "a": "1.4142136", "show": "x=-0.02:\\ \\sqrt2\\approx\\tfrac{10}{7}\\times0.9899495=1.4142136", "marks": 4,
       "chk": 10 / 7 * (1 - 0.01 - 0.0004 / 8 - 0.000008 / 16), "tol": 5e-8,
       "form": {"re": r"^1\.4142136$", "msg": "Right value. Now give your answer to 7 decimal places."}},
      {"l": "d", "q": "Explain why substituting $x=1$ into the expansion would not give a valid approximation of $\\sqrt2$.", "t": "self", "marks": 1, "show": "The expansion is only valid for $|x|<1$, and $x=1$ is outside this interval."}]}]}
 ]},
# ================================================================ H2
{
 "id": "H2", "file": "booklets/H02-complex-cartesian.js", "pdf": "pdfs/AA-HL-H02-complex-numbers-cartesian-form.pdf",
 "name": "Complex numbers: Cartesian form",
 "keys": ["i", "x2", "pow", "sqrt", "frac", "br", "pm"],
 "graphs": {
  "q5": {"x": [-3, 4], "y": [-1, 5], "step": 1, "snap": [1, 1], "free": True, "axes": ["Re", "Im"], "fns": [],
         "pts": [[2, 1, "z₁"], [-1, 3, "z₂"], [1, 4, "z₁ + z₂"], [-1, 2, "iz₁"]], "keys": "the four points z₁, z₂, z₁ + z₂ and iz₁"},
  "q8": {"x": [-1, 5], "y": [-2, 3], "step": 1, "snap": [1, 1], "free": True, "axes": ["Re", "Im"], "fns": [],
         "pts": [[2, 2, "z₁"], [1, -1, "z₂"], [4, 0, "z₁z₂"], [0, 2, "z₁/z₂"]], "keys": "the four points z₁, z₂, z₁z₂ and z₁/z₂"},
  "ex3": {"x": [-3, 4], "y": [-2, 4], "step": 1, "axes": ["Re", "Im"], "fns": [], "pts": [[3, 1, "z = 3 + i"], [-1, 3, "iz = −1 + 3i"]]}},
 "sections": [
  {"id": "arithmetic", "tab": "Arithmetic", "title": "Arithmetic with complex numbers",
   "note": {"text": "$z=a+bi$: $\\operatorname{Re}(z)=a$, $\\operatorname{Im}(z)=b$, $z^*=a-bi$, $|z|=\\sqrt{a^2+b^2}$. "
                    "To divide, multiply the numerator and denominator by the conjugate of the denominator."},
   "examples": [{"q": "Write $\\dfrac{5+i}{2-3i}$ in the form $a+bi$.",
     "rows": [["\\dfrac{(5+i)(2+3i)}{(2-3i)(2+3i)}", "multiply top and bottom by the conjugate $2+3i$"],
              ["=\\dfrac{10+15i+2i+3i^2}{4+9}=\\dfrac{7+17i}{13}", "$i^2=-1$, and the bottom is $2^2+3^2$"],
              ["=\\tfrac{7}{13}+\\tfrac{17}{13}i", ""]]}],
   "qs": [
    {"stem": "Simplify", "calc": False, "web": CART, "hint": "$i^2=-1$, so $i^3=-i$ and $i^4=1$. The powers repeat every 4. $i^{-1}=\\dfrac1i=\\dfrac{i}{i^2}$.",
     "parts": [
      {"l": "a", "q": "$i^3$", "t": "cplx", "a": "-i", "form": "cart", "show": "-i", "chk": 1j ** 3, "chkv": -1j},
      {"l": "b", "q": "$i^4$", "t": "cplx", "a": "1", "form": "cart", "show": "1"},
      {"l": "c", "q": "$i^{10}$", "t": "cplx", "a": "-1", "form": "cart", "show": "-1"},
      {"l": "d", "q": "$i^{-1}$", "t": "cplx", "a": "-i", "form": "cart", "show": "-i", "chk": 1 / 1j, "chkv": -1j}]},
    {"stem": "$z=3+4i$ and $w=1-2i$. Find", "calc": False, "hint": "Collect real and imaginary parts. When you multiply, use $i^2=-1$. To divide, multiply top and bottom by $w^*=1+2i$.",
     "parts": [
      {"l": "a", "q": "$z+w$", "t": "cplx", "a": "4+2i", "form": "cart", "show": "4+2i"},
      {"l": "b", "q": "$z-2w$", "t": "cplx", "a": "1+8i", "form": "cart", "show": "1+8i", "chk": (3 + 4j) - 2 * (1 - 2j), "chkv": 1 + 8j},
      {"l": "c", "q": "$zw$", "t": "cplx", "a": "11-2i", "form": "cart", "show": "11-2i", "chk": (3 + 4j) * (1 - 2j), "chkv": 11 - 2j},
      {"l": "d", "q": "$z^*$", "t": "cplx", "a": "3-4i", "form": "cart", "show": "3-4i"},
      {"l": "e", "q": "$\\dfrac{z}{w}$", "t": "cplx", "a": "-1+2i", "form": "cart", "show": "-1+2i", "chk": (3 + 4j) / (1 - 2j), "chkv": -1 + 2j},
      {"l": "f", "q": "$|z|$", "t": "num", "a": "5", "show": "5", "chk": abs(3 + 4j)}]}]},
  {"id": "equations", "tab": "Equations", "title": "Equations",
   "note": {"text": "For $ax^2+bx+c=0$ with $b^2-4ac<0$, use $\\sqrt{-k}=i\\sqrt k$. Two complex numbers are equal when their real parts are equal and their imaginary parts are equal."},
   "examples": [{"q": "Solve $z^2-4z+13=0$.",
     "rows": [["z=\\dfrac{4\\pm\\sqrt{16-52}}{2}=\\dfrac{4\\pm\\sqrt{-36}}{2}", "the quadratic formula"],
              ["=\\dfrac{4\\pm6i}{2}=2\\pm3i", "$\\sqrt{-36}=6i$"]]},
    {"q": "Find $z=a+bi$ such that $z+3z^*=8+4i$.",
     "rows": [["(a+bi)+3(a-bi)=4a-2bi", "write $z$ and $z^*$ in terms of $a$ and $b$"],
              ["4a=8,\\ -2b=4\\;\\Rightarrow\\;z=2-2i", "equate real parts, then imaginary parts"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "hint": "Use the quadratic formula. The discriminant is negative, so $\\sqrt{-k}=i\\sqrt k$.", "web": LIST + " " + CART,
     "parts": [
      {"l": "a", "q": "$z^2+6z+13=0$", "t": "cplx", "a": ["-3+2i", "-3-2i"], "form": "cart", "show": "z=-3\\pm2i", "chk": [(-6 + cmath.sqrt(-16)) / 2, (-6 - cmath.sqrt(-16)) / 2]},
      {"l": "b", "q": "$2z^2-2z+5=0$", "t": "cplx", "a": ["(1+3i)/2", "(1-3i)/2"], "form": "cart", "show": "z=\\dfrac{1\\pm3i}{2}", "chk": [(2 + cmath.sqrt(-36)) / 4, (2 - cmath.sqrt(-36)) / 4]}]},
    {"stem": None, "calc": False,
     "hint": "(a) Divide: $x+iy=\\dfrac{8+i}{2-i}$. (b) Let $(a+bi)^2=5+12i$: then $a^2-b^2=5$ and $2ab=12$. (c) Write $z=a+bi$, so $z^*=a-bi$, and equate real and imaginary parts.",
     "parts": [
      {"l": "a", "q": "Find the real numbers $x$ and $y$ such that $(x+iy)(2-i)=8+i$.", "t": "fill", "pieces": [{"tex": "x="}, {"s": 0}, {"tex": ",\\ \\ y="}, {"s": 1}],
       "slots": [{"a": "3"}, {"a": "2"}], "show": "x=3,\\ y=2", "chk": [((8 + 1j) / (2 - 1j)).real, ((8 + 1j) / (2 - 1j)).imag]},
      {"l": "b", "q": "Find the square roots of $5+12i$ in the form $a+bi$.", "t": "cplx", "a": ["3+2i", "-3-2i"], "form": "cart", "show": "\\pm(3+2i)", "web": LIST,
       "chk": [cmath.sqrt(5 + 12j), -cmath.sqrt(5 + 12j)]},
      {"l": "c", "q": "Find $z=a+bi$ such that $z+2z^*=6-2i$.", "t": "cplx", "a": "2+2i", "form": "cart", "show": "3a-bi=6-2i;\\ z=2+2i"}]}]},
  {"id": "argand", "tab": "Argand diagram", "title": "The Argand diagram",
   "note": {"text": "$a+bi$ is plotted at $(a,\\ b)$. $|z|$ is the distance from the origin; $\\arg z$ is the angle from the positive real axis. "
                    "Multiplying by $i$ rotates a point $90^\\circ$ anticlockwise about the origin."},
   "examples": [{"q": "Plot $z=3+i$ and $iz$ on an Argand diagram.",
     "rows": [["iz=3i+i^2=-1+3i", "multiply out"],
              ["(3,\\ 1)\\text{ and }(-1,\\ 3)", "real part across, imaginary part up: $iz$ is $z$ turned $90^\\circ$ anticlockwise"]], "graph": "ex3"}],
   "qs": [
    {"stem": "$z_1=2+i$ and $z_2=-1+3i$.", "calc": False,
     "hint": "$z_1+z_2=1+4i$ and $iz_1=2i+i^2=-1+2i$. Plot $a+bi$ at $(a,\\ b)$. For (c), $z_1-z_2=3-2i$.",
     "parts": [
      {"l": "a", "q": "Plot $z_1$, $z_2$, $z_1+z_2$ and $iz_1$ on an Argand diagram", "t": "graph", "g": "q5", "show": "(2,\\ 1),\\ (-1,\\ 3),\\ (1,\\ 4),\\ (-1,\\ 2)"},
      {"l": "b", "q": "Describe the geometric relationship between $z_1$ and $iz_1$.", "t": "self", "show": "$iz_1$ is $z_1$ rotated $90^\\circ$ anticlockwise about the origin $O$."},
      {"l": "c", "q": "Find $|z_1-z_2|$.", "t": "num", "a": "sqrt(13)", "exact": True, "show": "\\sqrt{13}", "chk": abs((2 + 1j) - (-1 + 3j))},
      {"l": "c", "q": "Interpret $|z_1-z_2|$ on the diagram.", "t": "self", "show": "It is the distance between the points $z_1$ and $z_2$."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 6–7 are Section A (short) and question 8 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 6, "stem": "$z=\\dfrac{2+3i}{1-i}$.", "calc": False, "hint": "Multiply the top and bottom by $1+i$. Then $|z|=\\sqrt{a^2+b^2}$.",
     "parts": [
      {"l": "a", "q": "Write $z$ in the form $a+bi$.", "t": "cplx", "a": "-1/2+5/2i", "form": "cart", "show": "-\\tfrac12+\\tfrac52i", "marks": 3, "chk": (2 + 3j) / (1 - 1j), "chkv": -0.5 + 2.5j},
      {"l": "b", "q": "Find $|z|$.", "t": "num", "a": "sqrt(26)/2", "exact": True, "show": "\\dfrac{\\sqrt{26}}{2}", "marks": 2, "chk": abs((2 + 3j) / (1 - 1j))}]},
    {"stem": None, "calc": False, "hint": "Let $z=a+bi$. Then $2z+iz^*=(2a+b)+(a+2b)i$. Equate real and imaginary parts.",
     "parts": [{"l": "", "q": "Find the complex number $z$ such that $2z+iz^*=3+3i$.", "t": "cplx", "a": "1+i", "form": "cart", "show": "2a+b=3,\\ a+2b=3;\\ z=1+i", "marks": 4}]},
    {"stem": "$z_1=2+2i$ and $z_2=1-i$.", "calc": False,
     "hint": "(b) Multiply top and bottom by $z_2^*=1+i$. (e) $z_1+pz_2=(2+p)+(2-p)i$: purely imaginary means the real part is 0.",
     "parts": [
      {"l": "a", "q": "Find $z_1z_2$.", "t": "cplx", "a": "4", "form": "cart", "show": "4", "marks": 2, "chk": (2 + 2j) * (1 - 1j), "chkv": 4},
      {"l": "b", "q": "Find $\\dfrac{z_1}{z_2}$.", "t": "cplx", "a": "2i", "form": "cart", "show": "2i", "marks": 2, "chk": (2 + 2j) / (1 - 1j), "chkv": 2j},
      {"l": "c", "q": "Plot $z_1$, $z_2$, $z_1z_2$ and $\\dfrac{z_1}{z_2}$ on an Argand diagram", "t": "graph", "g": "q8", "marks": 2, "show": "(2,\\ 2),\\ (1,\\ -1),\\ (4,\\ 0),\\ (0,\\ 2)"},
      {"l": "d", "q": "Find $|z_1|$.", "t": "num", "a": "2sqrt(2)", "exact": True, "show": "2\\sqrt2", "marks": 1, "chk": abs(2 + 2j)},
      {"l": "d", "q": "Find $|z_2|$.", "t": "num", "a": "sqrt(2)", "exact": True, "show": "\\sqrt2", "marks": 1, "chk": abs(1 - 1j)},
      {"l": "d", "q": "Verify that $|z_1z_2|=|z_1||z_2|$.", "t": "self", "marks": 1, "show": "$|z_1z_2|=|4|=4$ and $|z_1||z_2|=2\\sqrt2\\times\\sqrt2=4$."},
      {"l": "e", "q": "Find the real number $p$ for which $z_1+pz_2$ is purely imaginary.", "t": "num", "a": "-2", "show": "p=-2", "marks": 2}]}]}
 ]},
# ================================================================ H3
{
 "id": "H3", "file": "booklets/H03-complex-polar-de-moivre.js", "pdf": "pdfs/AA-HL-H03-complex-numbers-polar-form-and-de-moivre.pdf",
 "name": "Complex numbers: polar form and De Moivre’s theorem",
 "keys": ["i", "cis", "ei", "pi", "sqrt", "frac", "pow", "br", "pm"],
 "sections": [
  {"id": "polar", "tab": "Polar form", "title": "Polar and Euler form",
   "note": {"text": "$z=r(\\cos\\theta+i\\sin\\theta)=r\\operatorname{cis}\\theta=re^{i\\theta}$ (formula booklet), with $-\\pi<\\theta\\leqslant\\pi$. "
                    "Draw a sketch to find the correct quadrant for $\\theta$."},
   "examples": [{"q": "Write $-1+i$ in the form $r\\operatorname{cis}\\theta$.",
     "rows": [["r=\\sqrt{(-1)^2+1^2}=\\sqrt2", "the modulus"],
              ["\\theta=\\pi-\\tfrac\\pi4=\\tfrac{3\\pi}{4}", "the point $(-1,\\ 1)$ is in the second quadrant; $\\arctan1=\\tfrac\\pi4$"],
              ["-1+i=\\sqrt2\\operatorname{cis}\\tfrac{3\\pi}{4}", ""]]},
    {"q": "$z=4\\operatorname{cis}\\tfrac{\\pi}{3}$ and $w=2\\operatorname{cis}\\tfrac{\\pi}{6}$. Find $zw$ and $\\dfrac zw$.",
     "rows": [["zw=8\\operatorname{cis}\\tfrac{\\pi}{2}", "multiply the moduli, add the arguments"],
              ["\\dfrac zw=2\\operatorname{cis}\\tfrac{\\pi}{6}", "divide the moduli, subtract the arguments"]]}],
   "qs": [
    {"stem": "Write in the form $r\\operatorname{cis}\\theta$.", "calc": False,
     "hint": "$r=\\sqrt{a^2+b^2}$. Sketch the point to see which quadrant it is in, then find $\\theta$ with $-\\pi<\\theta\\leqslant\\pi$.",
     "web": "Type answers like sqrt2 cis(π/4).",
     "parts": [
      {"l": "a", "q": "$1+i$", "t": "cplx", "a": "sqrt(2)cis(pi/4)", "form": "polar", "principal": True, "show": "\\sqrt2\\operatorname{cis}\\tfrac\\pi4", "chk": 1 + 1j, "chkv": sqrt(2) * cmath.exp(1j * pi / 4)},
      {"l": "b", "q": "$-\\sqrt3+i$", "t": "cplx", "a": "2cis(5pi/6)", "form": "polar", "principal": True, "show": "2\\operatorname{cis}\\tfrac{5\\pi}{6}", "chk": -sqrt(3) + 1j, "chkv": 2 * cmath.exp(5j * pi / 6)},
      {"l": "c", "q": "$-2-2i$", "t": "cplx", "a": "2sqrt(2)cis(-3pi/4)", "form": "polar", "principal": True, "show": "2\\sqrt2\\operatorname{cis}\\left(-\\tfrac{3\\pi}{4}\\right)", "chk": -2 - 2j, "chkv": 2 * sqrt(2) * cmath.exp(-3j * pi / 4)},
      {"l": "d", "q": "$-5$", "t": "cplx", "a": "5cis(pi)", "form": "polar", "principal": True, "show": "5\\operatorname{cis}\\pi"},
      {"l": "e", "q": "$3i$", "t": "cplx", "a": "3cis(pi/2)", "form": "polar", "principal": True, "show": "3\\operatorname{cis}\\tfrac\\pi2"}]},
    {"stem": "Write in the form $a+bi$.", "calc": False, "hint": "$r\\operatorname{cis}\\theta=r\\cos\\theta+ir\\sin\\theta$, and $re^{i\\theta}$ is the same number.",
     "parts": [
      {"l": "a", "q": "$4\\operatorname{cis}\\tfrac\\pi3$", "t": "cplx", "a": "2+2sqrt(3)i", "form": "cart", "show": "2+2\\sqrt3i", "chk": 4 * cmath.exp(1j * pi / 3), "chkv": 2 + 2 * sqrt(3) * 1j},
      {"l": "b", "q": "$2e^{-\\frac{i\\pi}{2}}$", "t": "cplx", "a": "-2i", "form": "cart", "show": "-2i", "chk": 2 * cmath.exp(-1j * pi / 2), "chkv": -2j},
      {"l": "c", "q": "$\\sqrt2e^{\\frac{3\\pi i}{4}}$", "t": "cplx", "a": "-1+i", "form": "cart", "show": "-1+i", "chk": sqrt(2) * cmath.exp(3j * pi / 4), "chkv": -1 + 1j}]},
    {"stem": "$z=2\\operatorname{cis}\\tfrac\\pi6$ and $w=3\\operatorname{cis}\\tfrac\\pi4$. Find, in polar form,", "calc": False,
     "hint": "To multiply, multiply the moduli and add the arguments. To divide, divide and subtract. For a power, use De Moivre: raise $r$ to the power and multiply $\\theta$.",
     "parts": [
      {"l": "a", "q": "$zw$", "t": "cplx", "a": "6cis(5pi/12)", "form": "polar", "show": "6\\operatorname{cis}\\tfrac{5\\pi}{12}", "chk": 2 * cmath.exp(1j * pi / 6) * 3 * cmath.exp(1j * pi / 4), "chkv": 6 * cmath.exp(5j * pi / 12)},
      {"l": "b", "q": "$\\dfrac zw$", "t": "cplx", "a": "(2/3)cis(-pi/12)", "form": "polar", "show": "\\tfrac23\\operatorname{cis}\\left(-\\tfrac{\\pi}{12}\\right)", "chk": (2 * cmath.exp(1j * pi / 6)) / (3 * cmath.exp(1j * pi / 4)), "chkv": 2 / 3 * cmath.exp(-1j * pi / 12)},
      {"l": "c", "q": "$z^6$", "t": "cplx", "a": "64cis(pi)", "form": "polar", "show": "64\\operatorname{cis}\\pi", "chk": (2 * cmath.exp(1j * pi / 6)) ** 6, "chkv": -64}]}]},
  {"id": "demoivre", "tab": "De Moivre", "title": "De Moivre’s theorem",
   "note": {"text": "From the formula booklet: $[r\\operatorname{cis}\\theta]^n=r^n\\operatorname{cis}n\\theta=r^ne^{in\\theta}$. "
                    "The $n$th roots of $z$ are equally spaced around a circle, separated by $\\dfrac{2\\pi}{n}$."},
   "examples": [{"q": "Find $\\left(1+\\sqrt3i\\right)^4$ in the form $a+bi$.",
     "rows": [["1+\\sqrt3i=2\\operatorname{cis}\\tfrac\\pi3", "polar form first"],
              ["2^4\\operatorname{cis}\\tfrac{4\\pi}{3}=16\\left(-\\tfrac12-\\tfrac{\\sqrt3}{2}i\\right)", "De Moivre"],
              ["=-8-8\\sqrt3i", ""]]},
    {"q": "Solve $z^3=i$.",
     "rows": [["z^3=\\operatorname{cis}\\left(\\tfrac\\pi2+2k\\pi\\right)", "write $i$ in polar form, adding multiples of $2\\pi$"],
              ["z=\\operatorname{cis}\\left(\\tfrac\\pi6+\\tfrac{2k\\pi}{3}\\right),\\ k=0,1,2", "take the cube root of the modulus and divide the argument by 3"],
              ["z=\\tfrac{\\sqrt3}{2}+\\tfrac12i,\\ -\\tfrac{\\sqrt3}{2}+\\tfrac12i,\\ -i", ""]]}],
   "qs": [
    {"stem": "Evaluate", "calc": False, "hint": "Write each number in polar form, then use De Moivre's theorem. For example, $1+i=\\sqrt2\\operatorname{cis}\\tfrac\\pi4$.",
     "parts": [
      {"l": "a", "q": "$(1+i)^8$", "t": "cplx", "a": "16", "form": "cart", "show": "16", "chk": (1 + 1j) ** 8, "chkv": 16},
      {"l": "b", "q": "$\\left(\\sqrt3+i\\right)^6$", "t": "cplx", "a": "-64", "form": "cart", "show": "-64", "chk": (sqrt(3) + 1j) ** 6, "chkv": -64},
      {"l": "c", "q": "$(1-i)^{-4}$", "t": "cplx", "a": "-1/4", "form": "cart", "show": "-\\tfrac14", "chk": (1 - 1j) ** -4, "chkv": -0.25}]},
    {"stem": "Solve, giving your answers in the form $a+bi$.", "calc": False,
     "hint": "Write the right-hand side in polar form with $+2k\\pi$ on the argument, take the root of the modulus, and divide the argument. There are 3 roots in (a) and 4 in (b).",
     "web": LIST,
     "parts": [
      {"l": "a", "q": "$z^3=8$", "t": "cplx", "a": ["2", "-1+sqrt(3)i", "-1-sqrt(3)i"], "form": "cart", "show": "2,\\ -1\\pm\\sqrt3i",
       "chk": [2 * cmath.exp(0j), 2 * cmath.exp(2j * pi / 3), 2 * cmath.exp(-2j * pi / 3)]},
      {"l": "b", "q": "$z^4=-16$", "t": "cplx", "a": ["sqrt(2)+sqrt(2)i", "sqrt(2)-sqrt(2)i", "-sqrt(2)+sqrt(2)i", "-sqrt(2)-sqrt(2)i"], "form": "cart", "show": "\\pm\\sqrt2\\pm\\sqrt2i",
       "chk": [2 * cmath.exp(1j * pi / 4), 2 * cmath.exp(-1j * pi / 4), 2 * cmath.exp(3j * pi / 4), 2 * cmath.exp(-3j * pi / 4)]}]},
    {"stem": None, "calc": False, "hint": "(a) Use $e^{i\\theta}=\\cos\\theta+i\\sin\\theta$ with $\\theta=\\pi$. (b) Expand $(\\cos\\theta+i\\sin\\theta)^3$ with the binomial theorem and compare real parts with $\\cos3\\theta+i\\sin3\\theta$.",
     "parts": [
      {"l": "a", "q": "Show that $e^{i\\pi}+1=0$.", "t": "self", "show": "$e^{i\\pi}=\\cos\\pi+i\\sin\\pi=-1+0i=-1$, so $e^{i\\pi}+1=0$."},
      {"l": "b", "q": "Use De Moivre’s theorem to show that $\\cos3\\theta=4\\cos^3\\theta-3\\cos\\theta$.", "t": "self",
       "show": "$\\cos3\\theta+i\\sin3\\theta=(\\cos\\theta+i\\sin\\theta)^3$. The real part of the right-hand side is $\\cos^3\\theta-3\\cos\\theta\\sin^2\\theta=\\cos^3\\theta-3\\cos\\theta(1-\\cos^2\\theta)=4\\cos^3\\theta-3\\cos\\theta$."}]}]},
  {"id": "conjugate", "tab": "Conjugate roots", "title": "Conjugate roots",
   "note": {"text": "If a polynomial has real coefficients, its complex roots occur in conjugate pairs. The roots $a\\pm bi$ give the quadratic factor $z^2-2az+\\left(a^2+b^2\\right)$."},
   "examples": [{"q": "$1+2i$ is a root of $z^3-z^2+3z+5=0$. Find the other roots.",
     "rows": [["1-2i\\text{ is also a root}", "real coefficients, so conjugate pairs"],
              ["z^2-2z+5", "the quadratic factor from $1\\pm2i$"],
              ["z^3-z^2+3z+5=(z^2-2z+5)(z+1)", "compare the constant terms: $5\\times1=5$"],
              ["z=1\\pm2i,\\ -1", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "$2+i$ is also a root, so $z^2-4z+5$ is a factor. Divide to find the linear factor.", "web": LIST,
     "parts": [{"l": "", "q": "$2-i$ is a root of $z^3-5z^2+9z-5=0$. Find the other roots.", "t": "cplx", "a": ["2+i", "1"], "form": "cart", "show": "2+i\\text{ and }1"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–9 are Section A (short), question 10 is Section B (longer) and question 11 is in the style of Paper 3. Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "$z=1-\\sqrt3i$.", "calc": False,
     "hint": "(a) The point is in the fourth quadrant. (b) De Moivre: $2^5\\operatorname{cis}\\left(-\\tfrac{5\\pi}{3}\\right)$. (c) $z^n$ is real when $-\\tfrac{n\\pi}{3}$ is a multiple of $\\pi$.",
     "parts": [
      {"l": "a", "q": "Find the modulus of $z$.", "t": "num", "a": "2", "show": "|z|=2", "marks": 1, "chk": abs(1 - sqrt(3) * 1j)},
      {"l": "a", "q": "Find the argument of $z$.", "t": "num", "a": "-pi/3", "exact": True, "show": "\\arg z=-\\tfrac\\pi3", "marks": 1, "chk": cmath.phase(1 - sqrt(3) * 1j)},
      {"l": "b", "q": "Find $z^5$ in the form $a+bi$.", "t": "cplx", "a": "16+16sqrt(3)i", "form": "cart", "show": "32\\operatorname{cis}\\left(-\\tfrac{5\\pi}{3}\\right)=16+16\\sqrt3i", "marks": 3,
       "chk": (1 - sqrt(3) * 1j) ** 5, "chkv": 16 + 16 * sqrt(3) * 1j},
      {"l": "c", "q": "Find the smallest positive integer $n$ for which $z^n$ is real.", "t": "num", "a": "3", "show": "3", "marks": 2,
       "chk": next(n for n in range(1, 20) if abs(((1 - sqrt(3) * 1j) ** n).imag) < 1e-9)}]},
    {"stem": "$3-2i$ is a root of $z^3+az^2+bz+26=0$, where $a,\\ b\\in\\mathbb{R}$.", "calc": False,
     "hint": "$3+2i$ is also a root, giving the factor $z^2-6z+13$. The constant term $26=13\\times2$, so the third factor is $z+2$. Expand to find $a$ and $b$.",
     "parts": [
      {"l": "", "q": "Find $a$ and $b$.", "t": "fill", "pieces": [{"tex": "a="}, {"s": 0}, {"tex": ",\\ \\ b="}, {"s": 1}], "slots": [{"a": "-4"}, {"a": "1"}],
       "show": "a=-4,\\ b=1", "marks": 3},
      {"l": "", "q": "Find the other roots.", "t": "cplx", "a": ["3+2i", "-2"], "form": "cart", "show": "3+2i\\text{ and }-2", "marks": 3, "web": LIST}]},
    {"stem": None, "calc": False,
     "hint": "(a) $1=\\operatorname{cis}2k\\pi$, so $z=\\operatorname{cis}\\tfrac{2k\\pi}{5}$. (b) The roots form a geometric series with ratio $\\omega=\\operatorname{cis}\\tfrac{2\\pi}{5}$. (c) Take the real part of the sum, using $\\cos\\tfrac{8\\pi}{5}=\\cos\\tfrac{2\\pi}{5}$ and $\\cos\\tfrac{6\\pi}{5}=\\cos\\tfrac{4\\pi}{5}$.",
     "parts": [
      {"l": "a", "q": "Solve $z^5=1$, giving your answers in the form $\\operatorname{cis}\\theta$.", "t": "cplx", "a": ["cis(0)", "cis(2pi/5)", "cis(4pi/5)", "cis(6pi/5)", "cis(8pi/5)"], "form": "polar",
       "show": "\\operatorname{cis}\\tfrac{2k\\pi}{5},\\ k=0,1,2,3,4", "marks": 3, "web": LIST + " You can use negative arguments, e.g. cis(-2π/5).",
       "chk": [cmath.exp(2j * k * pi / 5) for k in range(5)]},
      {"l": "b", "q": "Show that the sum of the roots is 0.", "t": "self", "marks": 2,
       "show": "With $\\omega=\\operatorname{cis}\\tfrac{2\\pi}{5}$, the sum is the geometric series $1+\\omega+\\omega^2+\\omega^3+\\omega^4=\\dfrac{1-\\omega^5}{1-\\omega}=0$, because $\\omega^5=1$ and $\\omega\\neq1$."},
      {"l": "c", "q": "Hence show that $\\cos\\tfrac{2\\pi}{5}+\\cos\\tfrac{4\\pi}{5}=-\\tfrac12$.", "t": "self", "marks": 3,
       "show": "The real parts of the roots add to 0: $1+2\\cos\\tfrac{2\\pi}{5}+2\\cos\\tfrac{4\\pi}{5}=0$, since $\\cos\\tfrac{8\\pi}{5}=\\cos\\tfrac{2\\pi}{5}$ and $\\cos\\tfrac{6\\pi}{5}=\\cos\\tfrac{4\\pi}{5}$. Hence $\\cos\\tfrac{2\\pi}{5}+\\cos\\tfrac{4\\pi}{5}=-\\tfrac12$."}]},
    {"stem": "This question explores powers of $1+i$ and a link with the binomial theorem.", "calc": True,
     "hint": "(c) Each time you multiply by $1+i$, the modulus is multiplied by $\\sqrt2$ and the point turns through $\\tfrac\\pi4$. (e) In the binomial expansion of $(1+i)^n$, the term ${}^nC_k\\,i^k$ is real when $k$ is even. (f) Use $n=12$: $\\operatorname{Re}\\left[(1+i)^{12}\\right]=2^6\\cos3\\pi$.",
     "parts": [
      {"l": "a", "q": "Write $1+i$ in the form $re^{i\\theta}$.", "t": "cplx", "a": "sqrt(2)e^(i*pi/4)", "form": "euler", "principal": True, "show": "\\sqrt2e^{\\frac{i\\pi}{4}}", "marks": 1,
       "web": "Type it like sqrt2 e^(iπ/4).", "chk": sqrt(2) * cmath.exp(1j * pi / 4), "chkv": 1 + 1j},
      {"l": "b", "q": "Show that $(1+i)^n=2^{\\frac n2}\\left(\\cos\\tfrac{n\\pi}{4}+i\\sin\\tfrac{n\\pi}{4}\\right)$.", "t": "self", "marks": 2,
       "show": "$(1+i)^n=\\left(\\sqrt2e^{\\frac{i\\pi}{4}}\\right)^n=2^{\\frac n2}e^{\\frac{in\\pi}{4}}=2^{\\frac n2}\\left(\\cos\\tfrac{n\\pi}{4}+i\\sin\\tfrac{n\\pi}{4}\\right)$, by De Moivre's theorem."},
      {"l": "c", "q": "Find $(1+i)^n$ in the form $a+bi$ for $n=1,\\ 2,\\ \\dots,\\ 8$.", "t": "cplx", "a": ["1+i", "2i", "-2+2i", "-4", "-4-4i", "-8i", "8-8i", "16"], "form": "cart", "marks": 2,
       "show": "1+i,\\ 2i,\\ -2+2i,\\ -4,\\ -4-4i,\\ -8i,\\ 8-8i,\\ 16", "web": "Type all eight, in order, separated by commas.", "chk": [(1 + 1j) ** n for n in range(1, 9)]},
      {"l": "c", "q": "Describe the pattern.", "t": "self", "marks": 1, "show": "Each time, the modulus is multiplied by $\\sqrt2$ and the point rotates by $\\tfrac\\pi4$ anticlockwise: the points spiral outwards."},
      {"l": "d", "q": "State the values of $n$ for which $(1+i)^n$ is real.", "t": "self", "marks": 2, "show": "$n$ is a multiple of 4: $\\sin\\tfrac{n\\pi}{4}=0$ when $n=4,\\ 8,\\ 12,\\ \\dots$"},
      {"l": "e", "q": "Use the binomial theorem to show that $\\operatorname{Re}\\left[(1+i)^n\\right]={}^nC_0-{}^nC_2+{}^nC_4-\\cdots$.", "t": "self", "marks": 3,
       "show": "$(1+i)^n=\\sum{}^nC_k\\,i^k$. The term is real when $k$ is even, with $i^0=1$, $i^2=-1$, $i^4=1,\\ \\dots$, so the real part is ${}^nC_0-{}^nC_2+{}^nC_4-\\cdots$."},
      {"l": "f", "q": "Hence find the value of ${}^{12}C_0-{}^{12}C_2+{}^{12}C_4-{}^{12}C_6$ $+\\,{}^{12}C_8-{}^{12}C_{10}+{}^{12}C_{12}$.", "t": "num", "a": "-64", "show": "2^6\\cos3\\pi=-64", "marks": 3,
       "chk": sum((-1) ** (k // 2) * comb(12, k) for k in range(0, 13, 2))}]}]}
 ]},
# ================================================================ H4
{
 "id": "H4", "file": "booklets/H04-proof-systems.js", "pdf": "pdfs/AA-HL-H04-proof-and-systems-of-linear-equations.pdf",
 "name": "Proof and systems of linear equations",
 "keys": ["x2", "pow", "frac", "exp", "lam", "br", "pm"],
 "sections": [
  {"id": "induction", "tab": "Induction", "title": "Proof by induction",
   "note": {"text": "(1) Show the result is true for $n=1$. (2) Assume it is true for $n=k$. (3) Use this to show it is true for $n=k+1$. "
                    "(4) Write a conclusion: since it is true for $n=1$, and true for $n=k$ implies true for $n=k+1$, it is true for all $n\\in\\mathbb{Z}^+$."},
   "examples": [{"q": "Prove by induction that $\\displaystyle\\sum_{r=1}^{n}(2r-1)=n^2$ for all $n\\in\\mathbb{Z}^+$.",
     "rows": [["n=1:\\ \\text{LHS}=1,\\ \\text{RHS}=1^2=1", "true for $n=1$"],
              ["\\text{Assume }\\textstyle\\sum_{r=1}^{k}(2r-1)=k^2", "true for $n=k$"],
              ["\\textstyle\\sum_{r=1}^{k+1}(2r-1)=k^2+(2k+1)=(k+1)^2", "add the next term"],
              ["\\text{true for }n=1\\text{, and true for }k\\Rightarrow\\text{true for }k+1", "so it is true for all $n\\in\\mathbb{Z}^+$"]]}],
   "qs": [
    {"stem": "Prove by induction that, for all $n\\in\\mathbb{Z}^+$,", "calc": False,
     "hint": "In the inductive step, start from the result for $n=k$ and add (or multiply by) what you need to get to $n=k+1$. For (c), write $5^{k+1}-1=5\\left(5^k-1\\right)+4$. For (d), write $x^{k+1}=x\\cdot x^k$.",
     "parts": [
      {"l": "a", "q": "$\\displaystyle\\sum_{r=1}^{n}r(r+1)=\\dfrac{n(n+1)(n+2)}{3}$", "t": "self",
       "show": "$n=1$: $1\\times2=2$ and $\\tfrac{1\\times2\\times3}{3}=2$. Assume true for $n=k$. Then $\\sum_{r=1}^{k+1}r(r+1)=\\dfrac{k(k+1)(k+2)}{3}+(k+1)(k+2)=\\dfrac{(k+1)(k+2)(k+3)}{3}$, the result for $n=k+1$. Conclusion as in the rules box."},
      {"l": "b", "q": "$\\displaystyle\\sum_{r=1}^{n}\\dfrac{1}{r(r+1)}=\\dfrac{n}{n+1}$", "t": "self",
       "show": "$n=1$: $\\tfrac12=\\tfrac12$. Assume true for $n=k$. Then $\\dfrac{k}{k+1}+\\dfrac{1}{(k+1)(k+2)}=\\dfrac{k^2+2k+1}{(k+1)(k+2)}=\\dfrac{k+1}{k+2}$, the result for $n=k+1$. Conclusion."},
      {"l": "c", "q": "$5^n-1$ is divisible by 4", "t": "self",
       "show": "$n=1$: $5-1=4$. Assume $5^k-1=4m$. Then $5^{k+1}-1=5\\left(5^k-1\\right)+4=20m+4=4(5m+1)$, divisible by 4. Conclusion."},
      {"l": "d", "q": "$\\dfrac{d}{dx}\\left(x^n\\right)=nx^{n-1}$, using the product rule", "t": "self",
       "show": "$n=1$: $\\tfrac{d}{dx}(x)=1=1x^0$. Assume $\\tfrac{d}{dx}\\left(x^k\\right)=kx^{k-1}$. Then $\\tfrac{d}{dx}\\left(x\\cdot x^k\\right)=x^k+x\\cdot kx^{k-1}=(k+1)x^k$, the result for $n=k+1$. Conclusion."}]}]},
  {"id": "contradiction", "tab": "Contradiction", "title": "Contradiction and counterexample",
   "note": {"text": "Contradiction: assume the statement is false and show this leads to something impossible. One counterexample is enough to show that a statement is false."},
   "examples": [{"q": "Prove by contradiction that there is no largest odd number.",
     "rows": [["\\text{Assume }N\\text{ is the largest odd number}", "assume the opposite"],
              ["N+2\\text{ is odd and }N+2>N", "build something that breaks the assumption"],
              ["\\text{this contradicts }N\\text{ being the largest}", "so there is no largest odd number"]]}],
   "qs": [
    {"stem": "Prove by contradiction that", "calc": False,
     "hint": "(a) Assume $\\sqrt3=\\tfrac pq$ in lowest terms, so $p^2=3q^2$. (b) Assume $n$ is odd, $n=2k+1$, and look at $n^2$. (c) Assume there is a largest even number $N$.",
     "parts": [
      {"l": "a", "q": "$\\sqrt3$ is irrational", "t": "self",
       "show": "Assume $\\sqrt3=\\tfrac pq$ in lowest terms. Then $p^2=3q^2$, so 3 divides $p^2$ and so 3 divides $p$. Writing $p=3m$ gives $q^2=3m^2$, so 3 divides $q$ too. This contradicts $\\tfrac pq$ being in lowest terms."},
      {"l": "b", "q": "if $n^2$ is even then $n$ is even", "t": "self",
       "show": "Assume $n^2$ is even but $n$ is odd, $n=2k+1$. Then $n^2=4k^2+4k+1=2\\left(2k^2+2k\\right)+1$ is odd, a contradiction."},
      {"l": "c", "q": "there is no largest even number", "t": "self", "show": "Assume $N$ is the largest even number. Then $N+2$ is even and larger than $N$, a contradiction."}]},
    {"stem": "Find a counterexample to each statement.", "calc": False,
     "hint": "(a) Look for a value of $n$ that makes every term a multiple of 41. (b) Try the primes in order: $2^2-1,\\ 2^3-1,\\ \\dots$ (c) Try simple angles such as $\\tfrac\\pi2$.",
     "parts": [
      {"l": "a", "q": "$n^2+n+41$ is prime for all $n\\in\\mathbb{N}$.", "t": "self", "show": "$n=40$ gives $1600+40+41=1681=41^2$, which is not prime."},
      {"l": "b", "q": "$2^p-1$ is prime for every prime $p$.", "t": "self", "show": "$p=11$: $2^{11}-1=2047=23\\times89$, which is not prime."},
      {"l": "c", "q": "$\\sin(A+B)=\\sin A+\\sin B$ for all $A$ and $B$.", "t": "self", "show": "$A=B=\\tfrac\\pi2$: $\\sin\\pi=0$, but $\\sin\\tfrac\\pi2+\\sin\\tfrac\\pi2=2$."}]}]},
  {"id": "systems", "tab": "Linear systems", "title": "Systems of linear equations",
   "note": {"text": "Eliminate one variable to get a $2\\times2$ system, or use your GDC. If you get $0=0$, there are infinitely many solutions: write them in terms of a parameter $\\lambda$. "
                    "If you get $0=c$ with $c\\neq0$, there is no solution. " + SOLVE3},
   "examples": [{"q": "Solve $x+y+z=2$, $\\ x-y+2z=6$, $\\ 2x+y-z=-1$.",
     "rows": [["(1)+(3):\\ 3x+2y=1", "eliminate $z$"],
              ["2\\times(1)-(2):\\ x+3y=-2", "eliminate $z$ again"],
              ["x=1,\\ y=-1", "solve the $2\\times2$ system"],
              ["z=2-1+1=2", "substitute back into (1)"]]},
    {"q": "Find the general solution of $x+y+z=3$, $\\ x+2y+3z=6$, $\\ 2x+3y+4z=9$.",
     "rows": [["(1)+(2)=(3)", "the third equation adds nothing, so there are infinitely many solutions"],
              ["z=\\lambda:\\ y=3-2\\lambda,\\ x=\\lambda", "let $z=\\lambda$ and solve (1) and (2)"],
              ["(x,\\ y,\\ z)=(\\lambda,\\ 3-2\\lambda,\\ \\lambda)", ""]]}],
   "qs": [
    {"stem": "Solve $x+y+z=6$, $\\ 2x-y+z=3$, $\\ x+2y-z=2$.", "calc": False, "hint": "Add the first and third equations to eliminate $z$, then subtract the first from the second.",
     "parts": [{"l": "", "q": "", **xyz(1, 2, 3)}]},
    {"stem": "Use your GDC to solve $2x+3y-z=5$, $\\ x-y+2z=7$, $\\ 3x+y+z=10$.", "calc": True, "hint": SOLVE3,
     "parts": [{"l": "", "q": "", **xyz(1.4, 2, 3.8)}]},
    {"stem": "Consider the system $x+y+z=3$, $\\ x+2y+3z=6$, $\\ 2x+3y+kz=m$.", "calc": False,
     "hint": "(a) The system has no unique solution when the determinant of the coefficients is 0, or when the third equation's left-hand side is (1) + (2). "
             "(b) Then the right-hand sides must match too: $m=3+6$. Let $z=\\lambda$.",
     "parts": [
      {"l": "a", "q": "Find the value of $k$ for which the system does not have a unique solution.", "t": "num", "a": "4", "show": "k=4"},
      {"l": "b", "q": "For this value of $k$, find the value of $m$ for which there are infinitely many solutions.", "t": "num", "a": "9", "show": "m=9"},
      {"l": "b", "q": "Find the general solution.", "t": "vline", "a": "(0,3,0)+λ(1,-2,1)", "show": "(\\lambda,\\ 3-2\\lambda,\\ \\lambda)",
       "web": "Type it like x = λ, y = 3 − 2λ, z = λ, or (λ, 3 − 2λ, λ). Type λ as lambda."},
      {"l": "c", "q": "Describe the solution set when $k$ takes this value and $m=10$.", "t": "self", "show": "There is no solution: the equations are inconsistent ((1) + (2) gives $2x+3y+4z=9$, not 10)."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 7–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 7, "stem": None, "calc": False, "hint": "For the inductive step, write $6^{k+1}+4=6\\left(6^k+4\\right)-20$.",
     "parts": [{"l": "", "q": "Prove by induction that $6^n+4$ is divisible by 5 for all $n\\in\\mathbb{Z}^+$.", "t": "self", "marks": 6,
                "show": "$n=1$: $10$ is divisible by 5. Assume $6^k+4=5m$. Then $6^{k+1}+4=6\\left(6^k+4\\right)-20=30m-20=5(6m-4)$, divisible by 5. Since it is true for $n=1$, and true for $n=k$ implies true for $n=k+1$, it is true for all $n\\in\\mathbb{Z}^+$."}]},
    {"stem": None, "calc": False, "hint": "(a) $4a+6b=2(2a+3b)$. What kind of number is that? (b) Try a negative value of $a$.",
     "parts": [
      {"l": "a", "q": "Prove by contradiction that there are no integers $a$ and $b$ for which $4a+6b=1$.", "t": "self", "marks": 3,
       "show": "Assume such integers exist. Then $4a+6b=2(2a+3b)$ is even, but 1 is odd: a contradiction."},
      {"l": "b", "q": "Give a counterexample to the statement “if $a^2>b^2$ then $a>b$”.", "t": "self", "marks": 1, "show": "$a=-3$, $b=1$: $a^2=9>1=b^2$, but $a<b$."}]},
    {"stem": "Consider the system $x+2y-z=1$, $\\ 2x+y+z=5$, $\\ x-y+kz=4$.", "calc": False,
     "hint": "(a) The determinant of the coefficients is $6-3k$. (b) With $k=2$, equation 3 = equation 2 − equation 1. Let $z=\\lambda$ and solve the first two equations for $x$ and $y$.",
     "parts": [
      {"l": "a", "q": "Find the value of $k$ for which the system does not have a unique solution.", "t": "num", "a": "2", "show": "6-3k=0,\\ k=2", "marks": 3},
      {"l": "b", "q": "For this value of $k$, show that the system has infinitely many solutions.", "t": "self", "marks": 1, "show": "Equation 3 = equation 2 − equation 1 (including the right-hand sides: $5-1=4$), so there are only two independent equations."},
      {"l": "b", "q": "Find the general solution.", "t": "vline", "a": "(3,-1,0)+λ(-1,1,1)", "show": "(3-\\lambda,\\ \\lambda-1,\\ \\lambda)", "marks": 3,
       "web": "Type it like x = 3 − λ, y = λ − 1, z = λ. Type λ as lambda."}]},
    {"stem": "$f(x)=xe^{2x}$.", "calc": False,
     "hint": "(a) Product rule. (b) Differentiate $2^{k-1}(2x+k)e^{2x}$ with the product rule. (c) Put $n=5$ and $x=0$.",
     "parts": [
      {"l": "a", "q": "Find $f'(x)$.", "t": "expr", "a": "e^(2x)(1+2x)", "show": "e^{2x}(1+2x)", "marks": 2},
      {"l": "a", "q": "Find $f''(x)$.", "t": "expr", "a": "e^(2x)(4+4x)", "show": "e^{2x}(4+4x)", "marks": 1},
      {"l": "b", "q": "Prove by induction that $f^{(n)}(x)=2^{n-1}(2x+n)e^{2x}$ for all $n\\in\\mathbb{Z}^+$.", "t": "self", "marks": 7,
       "show": "$n=1$: $2^0(2x+1)e^{2x}=f'(x)$. Assume $f^{(k)}(x)=2^{k-1}(2x+k)e^{2x}$. Then $f^{(k+1)}(x)=2^{k-1}e^{2x}\\left[2+2(2x+k)\\right]=2^k(2x+k+1)e^{2x}$, the result for $n=k+1$. Conclusion."},
      {"l": "c", "q": "Hence find $f^{(5)}(0)$.", "t": "num", "a": "80", "show": "2^4\\times5=80", "marks": 2, "chk": 2 ** 4 * 5}]}]}
 ]},
]
