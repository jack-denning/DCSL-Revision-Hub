r"""AA SL topic booklets 1-3, from the department's revision booklets (same questions and numbering).

Online, each PDF section is a tab with its rules box, a worked example and the questions; the
Section A and Section B exam-style questions form the last tab, "Exam style".
Calculator instructions are for the TI-Nspire CX (non-CAS).
"""
from math import comb, e, exp, log, log10, sqrt, pi

EXP = r"^(?:[^(]|\^\()*$"                 # fully expanded: no brackets except in powers
LIST = "Type all the answers, separated by commas."
SF_MSG = "Right value. Now write it in the form $a\\times10^k$."


def sf(a, k):
    """A fill-in a x 10^k answer."""
    return {"t": "fill", "pieces": [{"s": 0}, {"tex": "\\times10"}, {"s": 1, "sup": True}],
            "slots": [{"a": str(a)}, {"a": str(k)}], "show": f"{a}\\times10^{{{k}}}"}


NSOLVE = ("On the TI-Nspire CX: in a Calculator page use <b>menu → Algebra → Numerical Solve</b>, "
          "e.g. nSolve(2^x=3^(x−1),x). Or graph both sides in a Graphs page and use <b>menu → Analyze Graph → Intersection</b>.")
FINANCE = ("On the TI-Nspire CX: in a Calculator page open <b>menu → Finance → Finance Solver</b>. "
           "Enter N (the total number of compounding periods), I(%), PV as a <b>negative</b> number, Pmt = 0, "
           "and PpY = CpY = the number of periods per year. Then move to FV and press <b>enter</b> to solve for it.")
NCR = "On the TI-Nspire CX: <b>menu → Probability → Combinations</b> gives nCr, e.g. nCr(7,3)."

BOOKLETS = [
# ================================================================ Topic 1
{
 "id": "1", "file": "booklets/01-exponents-logarithms.js", "pdf": "pdfs/AA-SL-01-exponents-logarithms-standard-form.pdf",
 "name": "Exponents, logarithms and standard form",
 "sections": [
  {"id": "standard", "tab": "Standard form", "title": "Standard form",
   "note": {"text": "$a\\times10^k$ with $1\\leqslant a<10$ and $k\\in\\mathbb{Z}$. A GDC display of 5.2E−4 means $5.2\\times10^{-4}$. "
                    "To multiply, multiply the numbers and add the powers, then adjust so that $1\\leqslant a<10$."},
   "examples": [{"q": "Work out $(4\\times10^{3})(6\\times10^{-7})$, giving your answer in the form $a\\times10^k$.",
     "rows": [["(4\\times6)\\times10^{3+(-7)}=24\\times10^{-4}", "multiply the numbers, add the powers"],
              ["=2.4\\times10^{-3}", "$24=2.4\\times10^1$, so the power goes up by 1"]]}],
   "qs": [
    {"stem": "Work out, giving your answers in the form $a\\times10^k$.", "calc": False,
     "hint": "Multiply or divide the numbers, add or subtract the powers, then adjust so that $1\\leqslant a<10$. To add, first write both numbers with the same power of 10.",
     "parts": [
      {"l": "a", "q": "$(3.2\\times10^{5})(5\\times10^{-8})$", **sf("1.6", "-2"), "chk": [1.6, -2], "wrongs": [{"v": ["16", "-3"], "msg": "Right value, but $a$ must be between 1 and 10: $16\\times10^{-3}=1.6\\times10^{-2}$."}]},
      {"l": "b", "q": "$\\dfrac{8.4\\times10^{6}}{2.1\\times10^{-3}}$", **sf("4", "9"), "hint": "$8.4\\div2.1=4$ and $6-(-3)=9$."},
      {"l": "c", "q": "$6\\times10^{4}+4\\times10^{3}$", **sf("6.4", "4"), "hint": "Write $4\\times10^3$ as $0.4\\times10^4$, then add."}]},
    {"stem": "Light travels at $3\\times10^{8}$ m s$^{-1}$. The Sun is $1.496\\times10^{11}$ m from the Earth.", "calc": True,
     "hint": "Time = distance ÷ speed. On the TI-Nspire CX you can enter 1.496×10^11/(3×10^8) directly.",
     "parts": [{"l": "", "q": "Find the time light takes to reach the Earth, to the nearest second.", "t": "num", "a": "499", "show": "499\\text{ s}",
                "chk": 1.496e11 / 3e8, "tol": 0.5, "web": "Give your answer in seconds."}]}]},
  {"id": "exponents", "tab": "Exponents", "title": "Laws of exponents",
   "note": {"text": "For $a>0$:",
            "laws": ["a^m\\times a^n=a^{m+n}\\qquad \\dfrac{a^m}{a^n}=a^{m-n}\\qquad (a^m)^n=a^{mn}",
                     "a^{-n}=\\dfrac{1}{a^n}\\qquad a^{\\frac{m}{n}}=\\sqrt[n]{a^m}"],
            "after": "To solve an equation such as $2^{x+1}=32$, write both sides as powers of the same base, then equate the powers."},
   "examples": [{"q": "Simplify $\\dfrac{(3x^2)^3}{9x^{-1}}$.",
     "rows": [["\\dfrac{27x^6}{9x^{-1}}", "cube the 3 as well as the $x^2$"],
              ["=3x^{6-(-1)}=3x^7", "divide the numbers, subtract the powers"]]},
    {"q": "Solve $25^{x}=125^{x+1}$.",
     "rows": [["5^{2x}=5^{3(x+1)}", "$25=5^2$ and $125=5^3$"],
              ["2x=3x+3\\;\\Rightarrow\\;x=-3", "equate the powers"]]}],
   "qs": [
    {"stem": "Simplify.", "calc": False,
     "hint": "Multiply: add the powers. Divide: subtract them. Power of a power: multiply them. A negative power means one over; the bottom of a fractional power is a root.",
     "web": "Type powers with ^, e.g. 5^-3 or 8x^2.",
     "parts": [
      {"l": "a", "q": "$5^3\\times5^{-6}$", "t": "num", "a": "5^-3", "show": "5^{-3}", "chk": 5 ** -3, "chkv": 5 ** 3 * 5 ** -6},
      {"l": "b", "q": "$(2x)^4$", "t": "expr", "a": "16x^4", "show": "16x^4", "hints": [{"e": "2x^4", "msg": "The 2 is inside the bracket, so it is raised to the power 4 too."}]},
      {"l": "c", "q": "$2x^{-3}\\times4x^5$", "t": "expr", "a": "8x^2", "show": "8x^2", "dom": [0.5, 3]},
      {"l": "d", "q": "$16^{\\frac34}$", "t": "num", "a": "8", "show": "8", "chk": 16 ** 0.75, "hint": "Take the fourth root first ($2$), then cube it."},
      {"l": "e", "q": "$27^{-\\frac23}$", "t": "num", "a": "1/9", "show": "\\tfrac19", "chk": 27 ** (-2 / 3), "wrong": [{"v": "9", "msg": "That's $27^{\\frac23}$. The negative power means one over it."}]},
      {"l": "f", "q": "$\\dfrac{\\left(x^{\\frac12}\\right)^6}{x^2}$", "t": "expr", "a": "x", "show": "x", "dom": [0.5, 3], "hint": "$\\left(x^{\\frac12}\\right)^6=x^3$."}]},
    {"stem": "Solve.", "calc": False,
     "hint": "Write both sides as powers of the same base (2, 3 or 5), then equate the powers.",
     "parts": [
      {"l": "a", "q": "$2^{x+1}=32$", "t": "num", "a": "4", "show": "x=4", "hint": "$32=2^5$, so $x+1=5$."},
      {"l": "b", "q": "$9^{x}=27^{x-1}$", "t": "num", "a": "3", "show": "x=3", "hint": "$3^{2x}=3^{3(x-1)}$, so $2x=3x-3$."},
      {"l": "c", "q": "$\\left(\\tfrac12\\right)^{x}=8^{x+1}$", "t": "num", "a": "-3/4", "show": "x=-\\tfrac34", "chk": -0.75, "chkv": -0.75, "hint": "$\\tfrac12=2^{-1}$ and $8=2^3$, so $-x=3(x+1)$."}]}]},
  {"id": "logs", "tab": "Logarithms", "title": "Laws of logarithms",
   "note": {"text": "$y=a^x\\Leftrightarrow x=\\log_a y$. In IB, $\\log x$ means $\\log_{10}x$ and $\\ln x$ means $\\log_e x$. These laws are in the formula booklet:",
            "laws": ["\\log_a xy=\\log_a x+\\log_a y\\qquad \\log_a\\dfrac{x}{y}=\\log_a x-\\log_a y",
                     "\\log_a x^m=m\\log_a x\\qquad \\log_a x=\\dfrac{\\log_b x}{\\log_b a}"]},
   "examples": [{"q": "Write $2\\log_3 6-\\log_3 4$ as a single logarithm, and evaluate it.",
     "rows": [["\\log_3 6^2-\\log_3 4=\\log_3 36-\\log_3 4", "the power law first"],
              ["=\\log_3\\dfrac{36}{4}=\\log_3 9", "then the subtraction law"],
              ["=2", "because $3^2=9$"]]}],
   "qs": [
    {"stem": "Find the exact value of", "calc": False, "hint": "Ask: what power of the base gives this number?",
     "parts": [
      {"l": "a", "q": "$\\log_2 32$", "t": "num", "a": "5", "show": "5", "chk": log(32, 2)},
      {"l": "b", "q": "$\\log_3 \\tfrac19$", "t": "num", "a": "-2", "show": "-2", "chk": log(1 / 9, 3)},
      {"l": "c", "q": "$\\log_{10} 0.001$", "t": "num", "a": "-3", "show": "-3", "chk": log10(0.001)},
      {"l": "d", "q": "$\\ln e^4$", "t": "num", "a": "4", "show": "4"},
      {"l": "e", "q": "$\\log_8 2$", "t": "num", "a": "1/3", "show": "\\tfrac13", "chk": log(2, 8), "hint": "$8^{\\frac13}=2$."},
      {"l": "f", "q": "$\\log_4 8$", "t": "num", "a": "3/2", "show": "\\tfrac32", "chk": log(8, 4), "hint": "Write both as powers of 2: $4^x=8$ means $2^{2x}=2^3$."}]},
    {"stem": "Write as a single logarithm.", "calc": False,
     "hint": "Use the power law first ($m\\log x=\\log x^m$), then add (multiply inside) or subtract (divide inside). For (c), write 1 as $\\log_2 2$.",
     "web": "Type logs with brackets, e.g. log(36), ln(5) or log_2(x/y).",
     "parts": [
      {"l": "a", "q": "$2\\log 3+\\log 4$", "t": "num", "a": "log(36)", "exact": True, "show": "\\log 36", "chk": 2 * log10(3) + log10(4), "chkv": log10(36),
       "form": {"re": "^log\\(36\\)$", "msg": "Right value. Now write it as a single logarithm, log(…)."}},
      {"l": "b", "q": "$\\ln 20-2\\ln 2$", "t": "num", "a": "ln(5)", "exact": True, "show": "\\ln 5", "chk": log(20) - 2 * log(2), "chkv": log(5),
       "form": {"re": "^ln\\(?5\\)?$", "msg": "Right value. Now write it as a single logarithm, ln(…)."}},
      {"l": "c", "q": "$3\\log_2 x-\\log_2 y+1$", "t": "expr", "a": "log_2(2x^3/y)", "vars": ["x", "y"], "dom": [0.5, 3], "show": "\\log_2\\dfrac{2x^3}{y}",
       "form": {"re": "^log_2\\((?!.*log).*\\)$", "msg": "Right value. Now write it as a single logarithm, log_2(…)."}}]},
    {"stem": "Given that $\\log_a 2=p$ and $\\log_a 5=q$, write in terms of $p$ and $q$", "calc": False,
     "hint": "Write the number as a product or quotient of 2s and 5s, then use the laws. Remember $\\log_a a=1$.",
     "parts": [
      {"l": "a", "q": "$\\log_a 20$", "t": "expr", "a": "2p+q", "vars": ["p", "q"], "show": "2p+q", "hint": "$20=2^2\\times5$."},
      {"l": "b", "q": "$\\log_a 0.4$", "t": "expr", "a": "p-q", "vars": ["p", "q"], "show": "p-q", "hint": "$0.4=\\tfrac25$."},
      {"l": "c", "q": "$\\log_a (25a)$", "t": "expr", "a": "2q+1", "vars": ["p", "q"], "show": "2q+1", "hint": "$\\log_a(25a)=\\log_a 5^2+\\log_a a$."}]},
    {"stem": "Use the change of base formula to find the exact value of", "calc": False,
     "hint": "Change to a base that both numbers are powers of, e.g. $\\log_9 27=\\dfrac{\\log_3 27}{\\log_3 9}$.",
     "parts": [
      {"l": "a", "q": "$\\log_9 27$", "t": "num", "a": "3/2", "show": "\\tfrac32", "chk": log(27, 9)},
      {"l": "b", "q": "$\\log_8 32$", "t": "num", "a": "5/3", "show": "\\tfrac53", "chk": log(32, 8)},
      {"l": "c", "q": "$\\log_{\\sqrt2} 8$", "t": "num", "a": "6", "show": "6", "chk": log(8, sqrt(2)), "hint": "$\\log_{\\sqrt2}8=\\dfrac{\\log_2 8}{\\log_2\\sqrt2}=\\dfrac{3}{\\frac12}$."}]},
    {"stem": "Find, to 3 significant figures,", "calc": True,
     "hint": "Use the change of base formula with base 10: on the TI-Nspire CX, enter log(10)/log(3), for example.",
     "parts": [
      {"l": "a", "q": "$\\log_3 10$", "t": "num", "a": "log(10)/log(3)", "show": "2.10", "chk": log(10, 3)},
      {"l": "b", "q": "$\\log_7 50$", "t": "num", "a": "log(50)/log(7)", "show": "2.01", "chk": log(50, 7)}]}]},
  {"id": "equations", "tab": "Equations", "title": "Exponential and logarithmic equations",
   "note": {"text": "Take logs of both sides, or rewrite in index form ($\\log_a y=x\\Leftrightarrow y=a^x$). Get the exponential term on its own first. "
                    "Check that your answers do not make the argument of a logarithm negative or zero."},
   "examples": [{"q": "Solve $5e^{2x}-3=37$, giving an exact answer.",
     "rows": [["5e^{2x}=40\\;\\Rightarrow\\;e^{2x}=8", "get $e^{2x}$ on its own"],
              ["2x=\\ln 8\\;\\Rightarrow\\;x=\\tfrac12\\ln 8", "take ln of both sides"]]},
    {"q": "Solve $\\ln x+\\ln(x+3)=\\ln 10$.",
     "rows": [["\\ln x(x+3)=\\ln 10\\;\\Rightarrow\\;x^2+3x-10=0", "combine the logs, then drop them"],
              ["(x+5)(x-2)=0\\;\\Rightarrow\\;x=2", "$x=-5$ is rejected: $\\ln(-5)$ is not defined"]]}],
   "qs": [
    {"stem": "Solve, giving your answers to 3 significant figures.", "calc": True,
     "hint": "Take logs of both sides and bring the power down, e.g. $x\\ln3=\\ln40$. " + NSOLVE,
     "parts": [
      {"l": "a", "q": "$3^{x}=40$", "t": "num", "a": "ln(40)/ln(3)", "show": "x=3.36", "chk": log(40) / log(3)},
      {"l": "b", "q": "$5^{2x-1}=12$", "t": "num", "a": "(1+ln(12)/ln(5))/2", "show": "x=1.27", "chk": (1 + log(12, 5)) / 2},
      {"l": "c", "q": "$2^{x}=3^{x-1}$", "t": "num", "a": "ln(3)/(ln(3)-ln(2))", "show": "x=2.71", "chk": log(3) / log(1.5),
       "hint": "$x\\ln2=(x-1)\\ln3$. Collect the $x$ terms: $x(\\ln3-\\ln2)=\\ln3$."}]},
    {"stem": "Solve, giving exact answers.", "calc": False,
     "hint": "Get the exponential or the log on its own, then take ln of both sides, or rewrite in index form.",
     "parts": [
      {"l": "a", "q": "$e^{2x}=7$", "t": "num", "a": "ln(7)/2", "exact": True, "show": "x=\\tfrac12\\ln 7", "chk": log(7) / 2, "web": "Type it as ln(7)/2."},
      {"l": "b", "q": "$3e^{x}-2=10$", "t": "num", "a": "ln(4)", "exact": True, "show": "x=\\ln 4", "hint": "$3e^x=12$, so $e^x=4$."},
      {"l": "c", "q": "$\\log_2(x+3)=5$", "t": "num", "a": "29", "show": "x=29", "hint": "In index form: $x+3=2^5$."},
      {"l": "d", "q": "$\\ln x+\\ln(x-2)=\\ln 8$", "t": "list", "a": ["4"], "show": "x=4\\ (x=-2\\text{ rejected})",
       "reject": {"-2": "$x=-2$ doesn't work: $\\ln(-2)$ is not defined. Reject it."}, "hint": "$x(x-2)=8$, so $x^2-2x-8=0$. Check each answer in the original equation."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 12–14 are Section A (short) and question 15 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 12, "stem": None, "calc": False, "hint": "Combine the logs: $\\log_3(x+1)(x-1)=1$, so $x^2-1=3^1$. Then check both answers.",
     "parts": [{"l": "", "q": "Solve $\\log_3(x+1)+\\log_3(x-1)=1$.", "t": "list", "a": ["2"], "show": "x=2\\ (x=-2\\text{ rejected})", "marks": 5,
                "reject": {"-2": "$x=-2$ makes $x+1$ and $x-1$ negative, so the logs aren't defined. Reject it."}}]},
    {"stem": None, "calc": False, "hint": "This is a quadratic in $e^x$: $(e^x)^2-5e^x+6=0$. Factorise, then take ln of each answer.",
     "parts": [{"l": "", "q": "Solve $e^{2x}-5e^{x}+6=0$, giving your answers in the form $\\ln k$.", "t": "list", "a": ["ln(2)", "ln(3)"], "exact": True,
                "show": "x=\\ln2,\\ \\ln3", "marks": 5, "web": "Type both, e.g. ln(2), ln(5)."}]},
    {"stem": "Given that $2^a=3$, write the following in terms of $a$.", "calc": False,
     "hint": "$2^a=3$ means $\\log_2 3=a$. Write each log in terms of $\\log_2 3$.",
     "parts": [
      {"l": "a", "q": "$\\log_2 12$", "t": "expr", "a": "2+a", "vars": ["a"], "show": "2+a", "marks": 2, "hint": "$12=4\\times3$, and $\\log_2 4=2$."},
      {"l": "b", "q": "$\\log_4 9$", "t": "expr", "a": "a", "vars": ["a"], "show": "a", "marks": 2, "hint": "Change to base 2: $\\log_4 9=\\dfrac{\\log_2 9}{\\log_2 4}=\\dfrac{2\\log_2 3}{2}$."}]},
    {"stem": "The population of a town is modelled by $P(t)=2000e^{0.035t}$, where $t$ is the time in years.", "calc": True,
     "hint": "For (c) and (d), get $e^{\\dots}$ on its own, then take ln of both sides. " + NSOLVE,
     "parts": [
      {"l": "a", "q": "Write down the initial population.", "t": "num", "a": "2000", "show": "2000", "marks": 1, "hint": "Put $t=0$: $e^0=1$."},
      {"l": "b", "q": "Find the population after 10 years.", "t": "num", "a": "2838", "show": "2838", "chk": 2000 * exp(0.35), "tol": 0.5, "marks": 2},
      {"l": "c", "q": "Find the time taken for the population to double.", "t": "num", "a": "ln(2)/0.035", "show": "\\dfrac{\\ln2}{0.035}=19.8\\text{ years}", "chk": log(2) / 0.035, "marks": 3,
       "hint": "$2000e^{0.035t}=4000$, so $e^{0.035t}=2$."},
      {"l": "d", "q": "A second town has population $Q(t)=3500e^{0.01t}$. Find when the two populations are equal.", "t": "num", "a": "ln(1.75)/0.025",
       "show": "t=22.4\\text{ years}", "chk": log(1.75) / 0.025, "marks": 4, "hint": "Divide both sides by $2000e^{0.01t}$: $e^{0.025t}=1.75$."}]}]}
 ]},
# ================================================================ Topic 2
{
 "id": "2", "file": "booklets/02-sequences-series-finance.js", "pdf": "pdfs/AA-SL-02-sequences-series-financial-applications.pdf",
 "name": "Sequences, series and financial applications",
 "sections": [
  {"id": "arithmetic", "tab": "Arithmetic", "title": "Arithmetic sequences and series",
   "note": {"text": "These are in the formula booklet:",
            "laws": ["u_n=u_1+(n-1)d\\qquad S_n=\\dfrac{n}{2}\\bigl(2u_1+(n-1)d\\bigr)=\\dfrac{n}{2}(u_1+u_n)"]},
   "examples": [{"q": "An arithmetic sequence has $u_4=17$ and $u_{10}=41$. Find $u_1$, $d$ and $S_{12}$.",
     "rows": [["u_1+3d=17,\\quad u_1+9d=41", "write each term with the formula"],
              ["6d=24\\;\\Rightarrow\\;d=4,\\quad u_1=5", "subtract to find $d$"],
              ["S_{12}=\\tfrac{12}{2}(2\\times5+11\\times4)=324", ""]]}],
   "qs": [
    {"stem": "For the sequence $7,\\ 11,\\ 15,\\ \\dots$", "calc": False, "hint": "$u_1=7$ and $d=4$. Use $u_n=u_1+(n-1)d$ and $S_n=\\tfrac n2(2u_1+(n-1)d)$.",
     "parts": [
      {"l": "a", "q": "find $u_{20}$", "t": "num", "a": "83", "show": "83", "chk": 7 + 19 * 4},
      {"l": "b", "q": "find $S_{20}$", "t": "num", "a": "900", "show": "900", "chk": 10 * (14 + 19 * 4)},
      {"l": "c", "q": "find $n$ when $u_n=203$", "t": "num", "a": "50", "show": "n=50", "chk": (203 - 7) / 4 + 1, "hint": "Solve $7+4(n-1)=203$."}]},
    {"stem": "An arithmetic sequence has $u_3=12$ and $u_8=32$.", "calc": False, "hint": "$u_1+2d=12$ and $u_1+7d=32$. Subtract to find $d$.",
     "parts": [
      {"l": "a", "q": "Find $d$.", "t": "num", "a": "4", "show": "d=4"},
      {"l": "b", "q": "Find $u_1$.", "t": "num", "a": "4", "show": "u_1=4"},
      {"l": "c", "q": "Find $S_{10}$.", "t": "num", "a": "220", "show": "S_{10}=220", "chk": 5 * (8 + 9 * 4)}]},
    {"stem": None, "calc": False, "hint": "The terms are $5,\\ 8,\\ 11,\\ \\dots$: an arithmetic series with $u_1=5$, $d=3$ and 20 terms. Or split it: $3\\sum r+\\sum 2$.",
     "parts": [{"l": "", "q": "Find the value of $\\displaystyle\\sum_{r=1}^{20}(3r+2)$.", "t": "num", "a": "670", "show": "670", "chk": sum(3 * r + 2 for r in range(1, 21))}]},
    {"stem": "An arithmetic sequence has $u_1=5$ and $d=3$.", "calc": True,
     "hint": "Solve $\\tfrac n2(10+3(n-1))=1000$ and round <b>up</b> to the next whole number. On the TI-Nspire CX use <b>menu → Algebra → Numerical Solve</b>, or graph $y=\\tfrac x2(10+3(x-1))$ and $y=1000$ and find the intersection.",
     "parts": [{"l": "", "q": "Find the least value of $n$ for which $S_n>1000$.", "t": "num", "a": "25", "show": "n=25",
                "chk": next(n for n in range(1, 100) if n / 2 * (10 + 3 * (n - 1)) > 1000),
                "wrong": [{"v": "24", "msg": "$S_{24}=948$, which is not yet more than 1000."}]}]}]},
  {"id": "geometric", "tab": "Geometric", "title": "Geometric sequences and series",
   "note": {"text": "These are in the formula booklet:",
            "laws": ["u_n=u_1r^{n-1}\\qquad S_n=\\dfrac{u_1(r^n-1)}{r-1}=\\dfrac{u_1(1-r^n)}{1-r}"]},
   "examples": [{"q": "A geometric sequence has $u_1=81$ and $r=\\tfrac13$. Find $u_5$ and $S_5$.",
     "rows": [["u_5=81\\times\\left(\\tfrac13\\right)^4=1", ""],
              ["S_5=\\dfrac{81\\left(1-\\left(\\frac13\\right)^5\\right)}{1-\\frac13}=121", "use the second form when $r<1$"]]}],
   "qs": [
    {"stem": "For the sequence $3,\\ 6,\\ 12,\\ \\dots$", "calc": False, "hint": "$u_1=3$ and $r=2$.",
     "parts": [
      {"l": "a", "q": "find $u_8$", "t": "num", "a": "384", "show": "384", "chk": 3 * 2 ** 7},
      {"l": "b", "q": "find $S_8$", "t": "num", "a": "765", "show": "765", "chk": 3 * (2 ** 8 - 1)}]},
    {"stem": "A geometric sequence has $u_2=12$ and $u_5=-96$.", "calc": False, "hint": "Divide: $\\dfrac{u_5}{u_2}=r^3=-8$.",
     "parts": [
      {"l": "a", "q": "Find $r$.", "t": "num", "a": "-2", "show": "r=-2"},
      {"l": "b", "q": "Find $u_1$.", "t": "num", "a": "-6", "show": "u_1=-6"}]},
    {"stem": None, "calc": True,
     "hint": "On the TI-Nspire CX you can use the Σ template from the templates key, or the formula for $S_n$. For (b), solve $2(1.1)^{n-1}=50$ and round up.",
     "parts": [
      {"l": "a", "q": "Find the value of $\\displaystyle\\sum_{r=1}^{10}4(1.5)^{r-1}$.", "t": "num", "a": "453", "show": "453", "chk": sum(4 * 1.5 ** (r - 1) for r in range(1, 11)), "tol": 0.5},
      {"l": "b", "q": "A geometric sequence has $u_1=2$ and $r=1.1$. Find the smallest $n$ for which $u_n>50$.", "t": "num", "a": "35", "show": "n=35",
       "chk": next(n for n in range(1, 100) if 2 * 1.1 ** (n - 1) > 50)}]}]},
  {"id": "infinity", "tab": "Sum to infinity", "title": "Sum to infinity",
   "note": {"text": "A geometric series has a sum to infinity only when $|r|<1$ (formula booklet):", "laws": ["S_\\infty=\\dfrac{u_1}{1-r}"]},
   "examples": [{"q": "Find the sum to infinity of $8-4+2-\\dots$",
     "rows": [["r=\\dfrac{-4}{8}=-\\tfrac12", "$|r|<1$, so the sum exists"],
              ["S_\\infty=\\dfrac{8}{1-\\left(-\\frac12\\right)}=\\dfrac{8}{\\frac32}=\\dfrac{16}{3}", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Find $r$ by dividing a term by the one before it, then use $S_\\infty=\\dfrac{u_1}{1-r}$.",
     "parts": [
      {"l": "a", "q": "Find the sum to infinity of $24+12+6+\\dots$", "t": "num", "a": "48", "show": "48"},
      {"l": "b", "q": "Find the sum to infinity of $9-6+4-\\dots$", "t": "num", "a": "27/5", "show": "\\tfrac{27}{5}", "chk": 9 / (1 + 2 / 3), "hint": "$r=-\\tfrac23$, so $1-r=\\tfrac53$."},
      {"l": "c", "q": "The series $1+2x+4x^2+\\dots$ is geometric. Find the values of $x$ for which it has a sum to infinity.", "t": "ineq", "a": "-1/2<x<1/2",
       "show": "-\\tfrac12<x<\\tfrac12", "hint": "$r=2x$, and you need $|2x|<1$.", "web": "Type it like -1/2 < x < 1/2."},
      {"l": "d", "q": "Find this sum in terms of $x$.", "t": "expr", "a": "1/(1-2x)", "show": "\\dfrac{1}{1-2x}", "dom": [-0.4, 0.4]}]},
    {"stem": None, "calc": False, "hint": "Write $\\dfrac{u_1}{1-r}=3u_1$ and divide both sides by $u_1$.",
     "parts": [{"l": "", "q": "The sum to infinity of a geometric series is 3 times its first term. Find the common ratio.", "t": "num", "a": "2/3", "show": "r=\\tfrac23"}]}]},
  {"id": "finance", "tab": "Finance", "title": "Financial applications",
   "note": {"text": "Compound interest: $FV=PV\\left(1+\\dfrac{r}{100k}\\right)^{kn}$, where $r$ is the annual rate (%), $k$ is the number of compounding periods per year and $n$ is the number of years. "
                    "Depreciation uses the same idea with $\\left(1-\\dfrac{r}{100}\\right)^n$.",
            "after": FINANCE},
   "examples": [{"q": "\\$2000 is invested at 6% per year, compounded monthly, for 3 years. Find the final value.",
     "rows": [["FV=2000\\left(1+\\dfrac{6}{1200}\\right)^{36}=2000(1.005)^{36}", "$k=12$, $kn=36$"],
              ["=\\$2393.36", "Finance Solver: N = 36, I(%) = 6, PV = −2000, Pmt = 0, PpY = CpY = 12"]]}],
   "qs": [
    {"stem": "\\$5000 is invested at 3.5% per year for 8 years. Find the final value if the interest is compounded", "calc": True,
     "hint": FINANCE, "web": "Give your answers to the nearest cent, without the \\$ sign.",
     "parts": [
      {"l": "a", "q": "annually", "t": "num", "a": "6584.05", "show": "\\$6584.05", "chk": 5000 * 1.035 ** 8, "tol": 0.005},
      {"l": "b", "q": "monthly", "t": "num", "a": "6612.95", "show": "\\$6612.95", "chk": 5000 * (1 + 0.035 / 12) ** 96, "tol": 0.005, "hint": "Monthly: N = 96 and PpY = CpY = 12."}]},
    {"stem": "A car costs \\$28 000 and loses 15% of its value each year.", "calc": True,
     "hint": "Each year the value is multiplied by $0.85$. For (b), solve $28000(0.85)^n<10000$ and round up to a whole number of years.",
     "parts": [
      {"l": "a", "q": "Find its value after 5 years.", "t": "num", "a": "12423.75", "show": "\\$12\\,423.75", "chk": 28000 * 0.85 ** 5, "tol": 0.005},
      {"l": "b", "q": "After how many complete years is it first worth less than \\$10 000?", "t": "num", "a": "7", "show": "7\\text{ years}",
       "chk": next(n for n in range(1, 50) if 28000 * 0.85 ** n < 10000), "wrong": [{"v": "6", "msg": "After 6 years it is still worth \\$10 560."}]}]},
    {"stem": None, "calc": True, "hint": "Solve $\\left(1+\\dfrac{4}{400}\\right)^{4n}=2$. In the Finance Solver put PV = −1, FV = 2, I(%) = 4, PpY = CpY = 4 and solve for N (the number of quarters), then divide by 4.",
     "parts": [{"l": "", "q": "Money is invested at 4% per year, compounded quarterly. Find how long it takes for the investment to double.", "t": "num", "a": "17.4",
                "show": "17.4\\text{ years}", "chk": log(2) / (4 * log(1.01)), "tol": 0.05, "web": "Give your answer in years, to 3 s.f."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 13–14 are Section A (short) and question 15 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 13, "stem": "The sum of the first $n$ terms of an arithmetic sequence is $S_n=3n^2+2n$.", "calc": False,
     "hint": "$u_1=S_1$. For the common difference, find $S_2$, so $u_2=S_2-S_1$.",
     "parts": [
      {"l": "a", "q": "Find $u_1$.", "t": "num", "a": "5", "show": "5", "marks": 1},
      {"l": "b", "q": "Find the common difference.", "t": "num", "a": "6", "show": "S_2=16,\\ u_2=11,\\ d=6", "marks": 3},
      {"l": "c", "q": "Find $u_{10}$.", "t": "num", "a": "59", "show": "59", "marks": 2, "chk": 5 + 9 * 6}]},
    {"stem": "A geometric series has first term 81 and sum to infinity 243.", "calc": True,
     "hint": "$\\dfrac{81}{1-r}=243$. For (b), solve $S_n>240$, which simplifies to $\\left(\\tfrac23\\right)^n<\\tfrac1{81}$; on the TI-Nspire CX use Numerical Solve, then round up.",
     "parts": [
      {"l": "a", "q": "Find the common ratio.", "t": "num", "a": "2/3", "show": "\\tfrac23", "marks": 2},
      {"l": "b", "q": "Find the least number of terms for which the sum exceeds 240.", "t": "num", "a": "11", "show": "11", "marks": 4,
       "chk": next(n for n in range(1, 100) if 81 * (1 - (2 / 3) ** n) / (1 / 3) > 240)}]},
    {"stem": "Ali and Bea both save \\$200 in month 1. Ali saves \\$15 more each month than the month before. Bea saves 5% more each month than the month before.", "calc": True,
     "hint": "Ali's savings are arithmetic ($u_1=200$, $d=15$); Bea's are geometric ($u_1=200$, $r=1.05$). For (e), compare the amounts saved <b>in</b> each month, not the totals: on the TI-Nspire CX, graph $y=200(1.05)^{x-1}$ and $y=200+15(x-1)$ and find the intersection, then round up.",
     "web": "Give money to the nearest cent, without the \\$ sign.",
     "parts": [
      {"l": "a", "q": "Find the amount Ali saves in month 12.", "t": "num", "a": "365", "show": "\\$365", "marks": 2, "chk": 200 + 11 * 15},
      {"l": "b", "q": "Find Ali's total savings after 12 months.", "t": "num", "a": "3390", "show": "\\$3390", "marks": 2, "chk": 6 * (400 + 11 * 15)},
      {"l": "c", "q": "Find the amount Bea saves in month 12.", "t": "num", "a": "342.07", "show": "\\$342.07", "marks": 2, "chk": 200 * 1.05 ** 11, "tol": 0.005},
      {"l": "d", "q": "Find Bea's total savings after 12 months.", "t": "num", "a": "3183.43", "show": "\\$3183.43", "marks": 2, "chk": 200 * (1.05 ** 12 - 1) / 0.05, "tol": 0.005},
      {"l": "e", "q": "Find the first month in which Bea saves more than Ali.", "t": "num", "a": "18", "show": "\\text{month }18", "marks": 3,
       "chk": next(n for n in range(2, 100) if 200 * 1.05 ** (n - 1) > 200 + 15 * (n - 1))}]}]}
 ]},
# ================================================================ Topic 3
{
 "id": "3", "file": "booklets/03-binomial-proof.js", "pdf": "pdfs/AA-SL-03-binomial-theorem-and-proof.pdf",
 "name": "The binomial theorem and proof",
 "sections": [
  {"id": "expansions", "tab": "Expansions", "title": "Binomial expansions",
   "note": {"text": "From the formula booklet:", "laws": ["(a+b)^n=a^n+{}^nC_1a^{n-1}b+\\dots+{}^nC_ra^{n-r}b^r+\\dots+b^n"],
            "after": "Put brackets round each term, e.g. $(-3x)^2=9x^2$. Row $n$ of Pascal's triangle gives the coefficients ${}^nC_0,\\ {}^nC_1,\\ \\dots$ " + NCR},
   "examples": [{"q": "Expand $(1-2x)^4$.",
     "rows": [["1,\\ 4,\\ 6,\\ 4,\\ 1", "row 4 of Pascal's triangle"],
              ["1+4(-2x)+6(-2x)^2+4(-2x)^3+(-2x)^4", "brackets round $-2x$"],
              ["=1-8x+24x^2-32x^3+16x^4", ""]]}],
   "qs": [
    {"stem": "Expand and simplify.", "calc": False, "hint": "Use row 4 or row 3 of Pascal's triangle, and put brackets round each term before raising it to a power.",
     "parts": [
      {"l": "a", "q": "$(x+2)^4$", "t": "expr", "a": "x^4+8x^3+24x^2+32x+16", "show": "x^4+8x^3+24x^2+32x+16", "form": {"re": EXP, "msg": "Right expression. Now expand it fully."}},
      {"l": "b", "q": "$(2-3x)^3$", "t": "expr", "a": "8-36x+54x^2-27x^3", "show": "8-36x+54x^2-27x^3", "form": {"re": EXP, "msg": "Right expression. Now expand it fully."},
       "hint": "Row 3 is $1,\\ 3,\\ 3,\\ 1$: $2^3+3(2^2)(-3x)+3(2)(-3x)^2+(-3x)^3$."}]},
    {"stem": None, "calc": False, "hint": "Row 5 starts $1,\\ 5,\\ \\dots$ (the row starting $1,\\ 1$ is row 1).",
     "parts": [
      {"l": "a", "q": "Write down row 5 of Pascal's triangle.", "t": "list", "noX": True, "a": ["1", "5", "10", "10", "5", "1"], "show": "1,\\ 5,\\ 10,\\ 10,\\ 5,\\ 1", "web": LIST},
      {"l": "b", "q": "Find the first three terms, in ascending powers of $x$, of $(2+x)^6$.", "t": "expr", "a": "64+192x+240x^2", "show": "64+192x+240x^2",
       "form": {"re": EXP, "msg": "Right terms. Now simplify them."}, "hint": "$2^6+{}^6C_1\\,2^5x+{}^6C_2\\,2^4x^2$."},
      {"l": "c", "q": "Hence find an approximate value of $2.01^6$.", "t": "num", "a": "65.944", "show": "65.944", "chk": 64 + 192 * 0.01 + 240 * 0.0001,
       "hint": "$2.01=2+x$ with $x=0.01$. Put $x=0.01$ into your answer to (b).", "web": "Give the value from your three terms."}]}]},
  {"id": "terms", "tab": "Specific terms", "title": "Specific terms",
   "note": {"text": "The general term is ${}^nC_r\\,a^{n-r}b^r$. Write down the power of $x$ in this term and choose $r$ to give the power you need. " + NCR},
   "examples": [{"q": "Find the coefficient of $x^4$ in the expansion of $(2x-3)^6$.",
     "rows": [["{}^6C_r(2x)^{6-r}(-3)^r", "the general term"],
              ["6-r=4\\;\\Rightarrow\\;r=2", "choose $r$ to give $x^4$"],
              ["{}^6C_2\\,(2)^4(-3)^2=15\\times16\\times9=2160", ""]]}],
   "qs": [
    {"stem": "Find", "calc": False, "hint": "Write the general term, simplify the power of $x$, then choose $r$.",
     "parts": [
      {"l": "a", "q": "the coefficient of $x^3$ in $(1+2x)^7$", "t": "num", "a": "280", "show": "280", "chk": comb(7, 3) * 8},
      {"l": "b", "q": "the coefficient of $x^2$ in $(3-x)^5$", "t": "num", "a": "270", "show": "270", "chk": comb(5, 2) * 27, "wrong": [{"v": "-270", "msg": "Check the sign: $(-x)^2=+x^2$."}]},
      {"l": "c", "q": "the term independent of $x$ in $\\left(x+\\dfrac2x\\right)^6$", "t": "num", "a": "160", "show": "160", "chk": comb(6, 3) * 8,
       "hint": "The general term is ${}^6C_r\\,x^{6-r}\\left(\\tfrac2x\\right)^r$, which has power $6-2r$."},
      {"l": "d", "q": "the constant term in $\\left(2x^2-\\dfrac1x\\right)^6$", "t": "num", "a": "60", "show": "60", "chk": comb(6, 4) * 4,
       "hint": "The power of $x$ is $2(6-r)-r=12-3r$."}]},
    {"stem": None, "calc": False, "hint": "The $x^2$ term is ${}^5C_2(ax)^2=10a^2x^2$.",
     "parts": [{"l": "", "q": "The coefficient of $x^2$ in the expansion of $(1+ax)^5$ is 40. Find the possible values of $a$.", "t": "list", "a": ["2", "-2"], "show": "a=\\pm2", "web": LIST}]}]},
  {"id": "proof", "tab": "Proof", "title": "Proof",
   "note": {"text": "Start with one side (usually the more complicated one) and work step by step to the other side. Use $\\equiv$ for an identity, which is true for all values. "
                    "Write consecutive integers as $n,\\ n+1,\\ \\dots$; an even number as $2n$ and an odd number as $2n+1$."},
   "examples": [{"q": "Show that $(x+1)^2-(x-1)^2\\equiv4x$.",
     "rows": [["\\text{LHS}=(x^2+2x+1)-(x^2-2x+1)", "expand both brackets"],
              ["=4x=\\text{RHS}", "so the identity is true for all $x$"]]}],
   "qs": [
    {"stem": "Show that", "calc": False, "hint": "Start from the left-hand side and expand or combine until you reach the right-hand side.",
     "parts": [
      {"l": "a", "q": "$(n+2)^2-n^2\\equiv4(n+1)$", "t": "self", "show": "LHS $=n^2+4n+4-n^2=4n+4=4(n+1)=$ RHS."},
      {"l": "b", "q": "$(x-3)^2+2(x+1)\\equiv x^2-4x+11$", "t": "self", "show": "LHS $=x^2-6x+9+2x+2=x^2-4x+11=$ RHS."},
      {"l": "c", "q": "$\\dfrac1n-\\dfrac1{n+1}\\equiv\\dfrac1{n^2+n}$", "t": "self", "show": "LHS $=\\dfrac{(n+1)-n}{n(n+1)}=\\dfrac{1}{n^2+n}=$ RHS."}]},
    {"stem": None, "calc": False, "hint": "Use algebra for general numbers: three consecutive integers are $n,\\ n+1,\\ n+2$; two consecutive odd numbers are $2n-1$ and $2n+1$.",
     "parts": [
      {"l": "a", "q": "Prove that the sum of any three consecutive integers is divisible by 3.", "t": "self", "show": "$n+(n+1)+(n+2)=3n+3=3(n+1)$, which is a multiple of 3."},
      {"l": "b", "q": "Prove that the difference between the squares of two consecutive odd numbers is a multiple of 8.", "t": "self",
       "show": "$(2n+1)^2-(2n-1)^2=(4n^2+4n+1)-(4n^2-4n+1)=8n$, which is a multiple of 8."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 7–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 7, "stem": None, "calc": False, "hint": "For (b), only two products give $x^3$: $2\\times$(the $x^3$ term) and $-x\\times$(the $x^2$ term).",
     "parts": [
      {"l": "a", "q": "Expand $(1+x)^5$.", "t": "expr", "a": "1+5x+10x^2+10x^3+5x^4+x^5", "show": "1+5x+10x^2+10x^3+5x^4+x^5", "marks": 2,
       "form": {"re": EXP, "msg": "Right expression. Now expand it fully."}},
      {"l": "b", "q": "Hence find the coefficient of $x^3$ in the expansion of $(2-x)(1+x)^5$.", "t": "num", "a": "10", "show": "2\\times10-10=10", "marks": 3}]},
    {"stem": None, "calc": False, "hint": "The $x^5$ term is ${}^7C_2\\,x^5k^2=21k^2x^5$.",
     "parts": [{"l": "", "q": "In the expansion of $(x+k)^7$, the coefficient of $x^5$ is 189. Find the possible values of $k$.", "t": "list", "a": ["3", "-3"], "show": "k=\\pm3", "marks": 4, "web": LIST}]},
    {"stem": None, "calc": False, "hint": "Factorise $n^2+n$. What do you know about two consecutive integers?",
     "parts": [{"l": "", "q": "Prove that $n^2+n$ is even for all integers $n$.", "t": "self", "marks": 3,
                "show": "$n^2+n=n(n+1)$, a product of two consecutive integers. One of them is even, so the product is even."}]},
    {"stem": "Consider the expansion of $\\left(2x-\\dfrac{1}{4x}\\right)^8$.", "calc": False,
     "hint": "The general term is ${}^8C_r(2x)^{8-r}\\left(-\\dfrac1{4x}\\right)^r$, and its power of $x$ is $8-2r$.",
     "parts": [
      {"l": "a", "q": "Write down the general term.", "t": "self", "marks": 2, "show": "${}^8C_r\\,(2x)^{8-r}\\left(-\\dfrac{1}{4x}\\right)^r$"},
      {"l": "b", "q": "Find the constant term.", "t": "num", "a": "35/8", "show": "r=4:\\ \\tfrac{35}{8}", "marks": 3, "chk": comb(8, 4) * 2 ** 4 * (-1 / 4) ** 4},
      {"l": "c", "q": "Find the coefficient of $x^2$.", "t": "num", "a": "-28", "show": "r=3:\\ -28", "marks": 2, "chk": comb(8, 3) * 2 ** 5 * (-1 / 4) ** 3},
      {"l": "d", "q": "Hence find the constant term in the expansion of $(1+x^2)\\left(2x-\\dfrac{1}{4x}\\right)^8$.", "t": "num", "a": "63/16", "show": "\\tfrac{35}{8}-\\tfrac{7}{16}=\\tfrac{63}{16}",
       "marks": 4, "chk": comb(8, 4) * 2 ** 4 / 4 ** 4 + comb(8, 5) * 2 ** 3 * (-1 / 4) ** 5,
       "hint": "The constant term comes from $1\\times$(the constant term) and $x^2\\times$(the $x^{-2}$ term). The $x^{-2}$ term has $r=5$."}]}]}
 ]},
]
