r"""IB bridging booklets B1-B3 (IGCSE skills IB builds on), from the department's bridging PDFs.

Shown as the Foundations group on the AA SL hub. All sections are kept, including those marked HL
in the PDFs (the user decided SL students should see them too). The worked examples and
"Watch out" notes come from the PDFs. Calculator instructions are for the TI-Nspire CX.
"""
from math import gcd, pi, sqrt

LIST = "Type all the answers, separated by commas."
EXP = r"^(?:[^(]|\^\()*$"                                    # fully expanded
ONEFRAC = r"^[^/]*/[^/]*$"                                   # a single fraction
TOP = r"^-?(?:[^()+\-]|\((?:[^()]|\([^()]*\))*\))*$"          # a product: no + or - outside brackets
POWER = r"^(\(?[0-9.]+(/[0-9]+)?\)?\*?)?x(\^\(?-?[0-9/.]+\)?)?(/[0-9.]+)?$"   # k x^n
SUMPOW = r"^(?!.*/\s*\(?[a-z(])(?!.*sqrt)(?!.*\)\().*$"     # terms a x^n: nothing divided by x, no roots, no brackets multiplied
SURDS = r"^(?:[^()]|sqrt\([0-9]+\))*$"                       # no brackets, except round a number under a root
RAT = r"^(?!.*/\s*\(?[^)]*sqrt).*$"                          # no surd in the denominator
PRIMES = r"^((2|3|5|7|11|13)(\^\(?[0-9]+\)?)?\*)*(2|3|5|7|11|13)(\^\(?[0-9]+\)?)?$"
PF_MSG = "Right value. Now write it as a product of prime factors, e.g. 2^2 × 3."
FULLY = "Right expression, but not fully factorised."
SIMP = "Right value. Now simplify it fully."


def sf(a, k):
    return {"t": "fill", "pieces": [{"s": 0}, {"tex": "\\times10"}, {"s": 1, "sup": True}],
            "slots": [{"a": str(a)}, {"a": str(k)}], "show": f"{a}\\times10^{{{k}}}"}


def surd(k, n):
    """Form check for k sqrt(n)."""
    kk = '' if k == 1 else str(k)
    return {"re": f"^{kk}\\*?sqrt\\(?{n}\\)?$", "msg": "Right value. Now simplify it to the form $k\\sqrt{n}$."}


def kxn(letters):
    return {"re": "^[0-9]*" + letters + "$", "msg": SIMP}


def fact(extra=None, msg=FULLY):
    return {"re": extra or TOP, "msg": msg}


TI_FRAC = "On the TI-Nspire CX, use the fraction template (<b>ctrl ÷</b>) so the whole calculation goes in at once, and round only at the end."

BOOKLETS = [
# ================================================================ B1
{
 "id": "B1", "file": "booklets/B1-number.js", "pdf": "pdfs/IB-Bridging-B1-number.pdf", "name": "Number",
 "keys": ["x2", "pow", "sqrt", "frac", "abs", "pi", "br", "ge", "ne", "pm"],
 "sections": [
  {"id": "rational", "tab": "Rational", "title": "Rational and irrational numbers",
   "note": {"text": "A rational number can be written as a fraction of two integers; as a decimal it terminates or recurs. An irrational number, such as $\\sqrt2$ or $\\pi$, cannot. "
                    "In IB you will also see symbols for sets of numbers, such as $\\mathbb{Z}$ (integers) and $\\mathbb{R}$ (real numbers). These are taught in the course."},
   "examples": [{"q": "Write $0.\\dot4\\dot5$ as a fraction.",
     "rows": [["x=0.454545\\dots,\\quad 100x=45.454545\\dots", "multiply by 100, because two digits recur"],
              ["99x=45\\;\\Rightarrow\\;x=\\dfrac{45}{99}=\\dfrac{5}{11}", "subtract, then simplify"]]}],
   "qs": [
    {"stem": "State whether each number is rational or irrational.", "calc": False,
     "hint": "Can it be written as a fraction of two integers? Square roots of square numbers are whole numbers, and recurring decimals are rational.",
     "parts": [
      {"l": "a", "q": "$\\tfrac38$", "t": "choice", "opts": ["Rational", "Irrational"], "a": 0, "show": "\\text{rational}"},
      {"l": "b", "q": "$\\sqrt{16}$", "t": "choice", "opts": ["Rational", "Irrational"], "a": 0, "show": "\\text{rational}"},
      {"l": "c", "q": "$\\sqrt7$", "t": "choice", "opts": ["Rational", "Irrational"], "a": 1, "show": "\\text{irrational}"},
      {"l": "d", "q": "$0.\\dot1$", "t": "choice", "opts": ["Rational", "Irrational"], "a": 0, "show": "\\text{rational}"},
      {"l": "e", "q": "$\\tfrac{\\pi}{2}$", "t": "choice", "opts": ["Rational", "Irrational"], "a": 1, "show": "\\text{irrational}"},
      {"l": "f", "q": "$-\\sqrt{25}$", "t": "choice", "opts": ["Rational", "Irrational"], "a": 0, "show": "\\text{rational}"}]},
    {"stem": "Write as fractions in their lowest terms.", "calc": False,
     "hint": "Let $x$ be the decimal. Multiply by 10 if one digit recurs, or by 100 if two digits recur, then subtract to remove the recurring part.",
     "web": "Type a fraction like 5/11.",
     "parts": [
      {"l": "a", "q": "$0.\\dot3$", "t": "num", "a": "1/3", "exact": True, "show": "\\tfrac13"},
      {"l": "b", "q": "$0.\\dot7$", "t": "num", "a": "7/9", "exact": True, "show": "\\tfrac79"},
      {"l": "c", "q": "$0.\\dot1\\dot8$", "t": "num", "a": "2/11", "exact": True, "show": "\\tfrac{2}{11}", "hint": "$100x-x=18$, so $x=\\tfrac{18}{99}$. Then simplify."},
      {"l": "d", "q": "$0.2\\dot3$", "t": "num", "a": "7/30", "exact": True, "show": "\\tfrac{7}{30}", "hint": "Only the 3 recurs: $10x=2.333\\dots$ and $100x=23.333\\dots$, so $90x=21$."}]}]},
  {"id": "rounding", "tab": "Rounding", "title": "Rounding and errors",
   "note": {"text": "To round to significant figures (s.f.), start counting at the first non-zero digit. IB answers must be <b>exact or correct to 3 s.f.</b> unless the question says otherwise. "
                    "Keep full values in your calculator during a calculation, and round only at the end.",
            "laws": ["\\text{Percentage error: }\\varepsilon=\\left|\\dfrac{v_A-v_E}{v_E}\\right|\\times100\\%"],
            "after": "$v_A$ is the approximate value and $v_E$ is the exact value (formula booklet). <b>Watch out:</b> zeros at the end can be significant: 7.0049 to 3 s.f. is 7.00, not 7."},
   "examples": [{"q": "Round 0.0045678 to 3 s.f. and 23 451 to 2 s.f.",
     "rows": [["0.0045678=0.00457\\ (3\\text{ s.f.})", "the first significant figure is the 4"],
              ["23\\,451=23\\,000\\ (2\\text{ s.f.})", ""]]},
    {"q": "A length of 7.36 m is estimated as 7 m. Find the percentage error.",
     "rows": [["\\varepsilon=\\left|\\dfrac{7-7.36}{7.36}\\right|\\times100\\%", "$v_A=7$, $v_E=7.36$"],
              ["=4.89\\%\\ (3\\text{ s.f.})", ""]]}],
   "qs": [
    {"stem": "Round each number to 3 significant figures.", "calc": False, "web": "Type numbers without spaces, e.g. 45700.", "hint": "Count three figures from the first non-zero digit, then look at the next digit to round. Keep any zeros needed to show the place value.",
     "parts": [
      {"l": "a", "q": "$3.14159$", "t": "num", "a": "3.14", "show": "3.14", "form": {"re": "^3\\.14$", "msg": "Give exactly 3 significant figures."}},
      {"l": "b", "q": "$0.0072548$", "t": "num", "a": "0.00725", "show": "0.00725", "form": {"re": "^0\\.00725$", "msg": "Give exactly 3 significant figures."}},
      {"l": "c", "q": "$45\\,672$", "t": "num", "a": "45700", "show": "45\\,700", "form": {"re": "^45,?700$", "msg": "Give exactly 3 significant figures, then zeros to keep the place value."}},
      {"l": "d", "q": "$299\\,792\\,458$", "t": "num", "a": "300000000", "show": "300\\,000\\,000", "form": {"re": "^300,?000,?000$|^3(\\.00)?\\*10\\^\\(?8\\)?$", "msg": "Round to 3 s.f., then keep the zeros to show the place value."}},
      {"l": "e", "q": "$0.000\\,019\\,96$", "t": "num", "a": "0.0000200", "show": "0.0000200", "form": {"re": "^0\\.0000200$", "msg": "Nearly. To 3 s.f. the zeros at the end are significant: write 0.0000200."}},
      {"l": "f", "q": "$7.0049$", "t": "num", "a": "7.00", "show": "7.00", "form": {"re": "^7\\.00$", "msg": "Nearly. To 3 s.f. the zeros are significant: write 7.00, not 7."}}]},
    {"stem": "Evaluate, giving your answers to 3 s.f.", "calc": True, "hint": TI_FRAC,
     "parts": [
      {"l": "a", "q": "$\\sqrt{12.5^2+7.3^2}$", "t": "num", "a": "14.5", "show": "14.5", "chk": sqrt(12.5 ** 2 + 7.3 ** 2), "tol": 0.05},
      {"l": "b", "q": "$\\dfrac{2.4\\times10.7}{3.1-0.85}$", "t": "num", "a": "11.4", "show": "11.4", "chk": 2.4 * 10.7 / (3.1 - 0.85), "tol": 0.05}]},
    {"stem": "Find the percentage error when", "calc": True, "hint": "Use $\\varepsilon=\\left|\\dfrac{v_A-v_E}{v_E}\\right|\\times100\\%$. The rounded or estimated value is $v_A$; divide by the exact value.",
     "web": "Type the percentage without the % sign.",
     "parts": [
      {"l": "a", "q": "4.8 is rounded to 5", "t": "num", "a": "4.17", "show": "4.17\\%", "chk": abs(5 - 4.8) / 4.8 * 100, "tol": 0.005,
       "wrong": [{"v": "4", "msg": "Divide by the exact value, 4.8, not by 5."}]},
      {"l": "b", "q": "$\\pi$ is approximated by $\\tfrac{22}{7}$", "t": "num", "a": "0.0402", "show": "0.0402\\%", "chk": abs(22 / 7 - pi) / pi * 100, "tol": 0.00005}]},
    {"stem": "A rectangle measures 12 cm by 8 cm, each correct to the nearest centimetre.", "calc": False,
     "hint": "The bounds are half a unit either side. For the areas, multiply the two lower bounds, then the two upper bounds.",
     "parts": [
      {"l": "a", "q": "Write down the lower and upper bounds of each length.", "t": "fill",
       "pieces": [{"s": 0}, {"tex": "\\leqslant l<"}, {"s": 1}, {"tex": "\\qquad"}, {"s": 2}, {"tex": "\\leqslant w<"}, {"s": 3}],
       "slots": [{"a": "11.5"}, {"a": "12.5"}, {"a": "7.5"}, {"a": "8.5"}], "show": "11.5\\leqslant l<12.5,\\quad 7.5\\leqslant w<8.5"},
      {"l": "b", "q": "Find the smallest and largest possible areas.", "t": "list", "noX": True, "a": ["86.25", "106.25"], "show": "86.25\\text{ cm}^2\\text{ and }106.25\\text{ cm}^2",
       "chk": [11.5 * 7.5, 12.5 * 8.5], "web": "Type both, separated by a comma, without units."}]}]},
  {"id": "standard", "tab": "Standard form", "title": "Standard form",
   "note": {"text": "Standard form is $a\\times10^k$, where $1\\leqslant a<10$ and $k$ is an integer. To multiply, multiply the numbers and add the powers, then adjust so that $1\\leqslant a<10$. "
                    "To add, first write both numbers with the same power of 10."},
   "examples": [{"q": "Work out $(3\\times10^5)\\times(6\\times10^{-2})$ and $3\\times10^4+5\\times10^3$.",
     "rows": [["18\\times10^3=1.8\\times10^4", "multiply the numbers, add the powers, then adjust"],
              ["3\\times10^4+0.5\\times10^4=3.5\\times10^4", "same power of 10 first"]]}],
   "qs": [
    {"stem": "Write in standard form.", "calc": False, "hint": "Move the decimal point so that the number is between 1 and 10, and count the places moved.",
     "parts": [
      {"l": "a", "q": "$45\\,000$", **sf("4.5", "4")},
      {"l": "b", "q": "$0.000\\,302$", **sf("3.02", "-4")},
      {"l": "c", "q": "$26.1\\times10^4$", **sf("2.61", "5"), "hint": "$26.1=2.61\\times10^1$, so the power goes up by 1."},
      {"l": "d", "q": "$0.7\\times10^{-3}$", **sf("7", "-4")}]},
    {"stem": "Calculate, giving your answers in standard form.", "calc": False, "hint": "Multiply or divide the numbers and add or subtract the powers, then adjust so that $1\\leqslant a<10$.",
     "parts": [
      {"l": "a", "q": "$(2\\times10^3)(4.5\\times10^6)$", **sf("9", "9")},
      {"l": "b", "q": "$\\dfrac{8\\times10^5}{2\\times10^{-3}}$", **sf("4", "8")},
      {"l": "c", "q": "$(5\\times10^4)^2$", **sf("2.5", "9"), "hint": "$5^2=25$ and $(10^4)^2=10^8$."},
      {"l": "d", "q": "$6\\times10^{-3}-4\\times10^{-4}$", **sf("5.6", "-3"), "hint": "$4\\times10^{-4}=0.4\\times10^{-3}$."}]},
    {"stem": "The mass of the Earth is $5.97\\times10^{24}$ kg, and the mass of the Moon is $7.35\\times10^{22}$ kg.", "calc": True,
     "hint": "On the TI-Nspire CX you can enter 5.97×10^24 directly. A result such as 6.0435E24 means $6.0435\\times10^{24}$.",
     "parts": [
      {"l": "a", "q": "How many times heavier is the Earth than the Moon?", "t": "num", "a": "81.2", "show": "81.2", "chk": 5.97e24 / 7.35e22, "tol": 0.05},
      {"l": "b", "q": "Find the total mass of the Earth and the Moon, in standard form.", **sf("6.04", "24"), "show": "6.04\\times10^{24}\\text{ kg}"}]}]},
  {"id": "modulus", "tab": "Modulus", "title": "The modulus",
   "note": {"text": "$|x|$ is the distance of $x$ from 0, so it is never negative: $|x|=x$ if $x\\geqslant0$ and $|x|=-x$ if $x<0$. "
                    "$|a-b|$ is the distance between $a$ and $b$ on the number line. So $|x|=k$ (with $k>0$) gives $x=k$ or $x=-k$."},
   "examples": [{"q": "Solve $|x-3|=5$.",
     "rows": [["x-3=5\\ \\text{ or }\\ x-3=-5", "the numbers that are 5 away from 3"],
              ["x=8\\ \\text{ or }\\ x=-2", ""]]}],
   "qs": [
    {"stem": "Evaluate", "calc": False, "hint": "Work out what is inside the modulus first, then make it positive.",
     "parts": [
      {"l": "a", "q": "$|-7|$", "t": "num", "a": "7", "show": "7"},
      {"l": "b", "q": "$|3-10|$", "t": "num", "a": "7", "show": "7"},
      {"l": "c", "q": "$|2|-|-5|$", "t": "num", "a": "-3", "show": "-3", "hint": "$|2|=2$ and $|-5|=5$; the subtraction happens outside the modulus signs."},
      {"l": "d", "q": "$|-2\\times4|$", "t": "num", "a": "8", "show": "8"}]},
    {"stem": "Solve", "calc": False, "hint": "$|\\,\\dots|=k$ means the inside equals $k$ or $-k$. A modulus can never be negative.",
     "web": LIST,
     "parts": [
      {"l": "a", "q": "$|x|=6$", "t": "list", "a": ["6", "-6"], "show": "x=\\pm6"},
      {"l": "b", "q": "$|x+1|=4$", "t": "list", "a": ["3", "-5"], "show": "x=3,\\ -5"},
      {"l": "c", "q": "$|2x-1|=7$", "t": "list", "a": ["4", "-3"], "show": "x=4,\\ -3"},
      {"l": "d", "q": "$|x|=-2$", "t": "choice", "opts": ["x = 2 or x = −2", "x = −2", "No solution"], "a": 2, "show": "\\text{no solution}"}]},
    {"stem": "Write each statement as an inequality without a modulus.", "calc": False, "hint": "$|x|<3$ means $x$ is less than 3 away from 0. $|x-5|\\leqslant2$ means $x$ is at most 2 away from 5.",
     "web": "Type it like -3 < x < 3, or use <= for ⩽.",
     "parts": [
      {"l": "a", "q": "$|x|<3$", "t": "ineq", "a": "-3<x<3", "show": "-3<x<3"},
      {"l": "b", "q": "$|x-5|\\leqslant2$", "t": "ineq", "a": "3<=x<=7", "show": "3\\leqslant x\\leqslant7"}]}]},
  {"id": "primes", "tab": "HCF and LCM", "title": "Prime factors, HCF and LCM",
   "note": {"text": "This section is marked HL in the bridging booklet, but it is useful for SL too. Every whole number greater than 1 can be written as a product of primes in exactly one way. "
                    "<b>HCF:</b> multiply the primes that appear in both numbers, using the <b>lower</b> power of each. <b>LCM:</b> multiply every prime that appears, using the <b>higher</b> power of each."},
   "examples": [{"q": "Find the HCF and LCM of 84 and 90.",
     "rows": [["84=2^2\\times3\\times7,\\quad 90=2\\times3^2\\times5", ""],
              ["\\text{HCF}=2\\times3=6", "lower powers of the shared primes"],
              ["\\text{LCM}=2^2\\times3^2\\times5\\times7=1260", "higher powers of every prime"]]}],
   "qs": [
    {"stem": "Write as products of prime factors.", "calc": False, "hint": "Keep dividing by the smallest prime that goes in (2, 3, 5, 7, …) until you reach 1.",
     "web": "Type it like 2^2×3×5 (× or *).",
     "parts": [
      {"l": "a", "q": "60", "t": "num", "a": "2^2*3*5", "show": "2^2\\times3\\times5", "form": {"re": PRIMES, "msg": PF_MSG}},
      {"l": "b", "q": "126", "t": "num", "a": "2*3^2*7", "show": "2\\times3^2\\times7", "form": {"re": PRIMES, "msg": PF_MSG}},
      {"l": "c", "q": "1001", "t": "num", "a": "7*11*13", "show": "7\\times11\\times13", "form": {"re": PRIMES, "msg": PF_MSG}, "hint": "Try 7 first: $1001=7\\times143$."}]},
    {"stem": "Find the HCF and LCM of", "calc": False, "hint": "Write both numbers as products of primes first. You can type the LCM as a product of primes or as a number.",
     "parts": [
      {"l": "a", "q": "60 and 126", "t": "fill", "pieces": [{"tex": "\\text{HCF}="}, {"s": 0}, {"tex": "\\qquad\\text{LCM}="}, {"s": 1, "wide": True}],
       "slots": [{"a": "6"}, {"a": "1260"}], "show": "6;\\ 1260", "chk": [gcd(60, 126), 60 * 126 // gcd(60, 126)]},
      {"l": "b", "q": "48 and 180", "t": "fill", "pieces": [{"tex": "\\text{HCF}="}, {"s": 0}, {"tex": "\\qquad\\text{LCM}="}, {"s": 1, "wide": True}],
       "slots": [{"a": "12"}, {"a": "720"}], "show": "12;\\ 720", "chk": [gcd(48, 180), 48 * 180 // gcd(48, 180)]},
      {"l": "c", "q": "$2^3\\times3^5\\times7$ and $2^2\\times3\\times5^2$", "t": "fill", "pieces": [{"tex": "\\text{HCF}="}, {"s": 0}, {"tex": "\\qquad\\text{LCM}="}, {"s": 1, "wide": True}],
       "slots": [{"a": "12"}, {"a": "2^3*3^5*5^2*7"}], "show": "2^2\\times3=12;\\ 2^3\\times3^5\\times5^2\\times7", "chk": [12, 340200]}]},
    {"stem": None, "calc": False, "hint": "They flash together at common multiples of 18 and 24. You want the lowest one.",
     "parts": [{"l": "", "q": "Two lights flash every 18 seconds and every 24 seconds. They flash together now. After how many seconds do they next flash together?",
                "t": "num", "a": "72", "show": "72\\text{ s}", "chk": 18 * 24 // gcd(18, 24)}]}]},
  {"id": "exam", "tab": "IB style", "title": "IB-style questions",
   "note": {"text": "Questions 16–18 are Section A (short) and question 19 is Section B (longer). Marks are shown in brackets. Question 18 is marked HL in the bridging booklet."},
   "examples": [],
   "qs": [
    {"num": 16, "stem": "$x=4.2\\times10^5$ and $y=3\\times10^{-2}$. Find, in the form $a\\times10^k$, where $1\\leqslant a<10$ and $k\\in\\mathbb{Z}$,", "calc": False,
     "hint": "Multiply: $4.2\\times3=12.6$ and $5+(-2)=3$, then adjust. Divide: $4.2\\div3=1.4$ and $5-(-2)=7$.",
     "parts": [
      {"l": "a", "q": "$xy$", **sf("1.26", "4"), "marks": 2},
      {"l": "b", "q": "$\\dfrac{x}{y}$", **sf("1.4", "7"), "marks": 2}]},
    {"stem": "The Sun is $1.496\\times10^{11}$ m from the Earth, and light travels at $3.00\\times10^{8}$ m s$^{-1}$.", "calc": True,
     "hint": "Time = distance ÷ speed. Keep the full value (498.666…) on your calculator for (b) and (c).",
     "parts": [
      {"l": "a", "q": "Find the time taken for light to reach the Earth from the Sun, in seconds, correct to 3 s.f.", "t": "num", "a": "499", "show": "499\\text{ s}", "marks": 2},
      {"l": "b", "q": "Write this time in minutes and seconds, to the nearest second.", "t": "fill", "pieces": [{"s": 0}, {"tex": "\\text{ min }"}, {"s": 1}, {"tex": "\\text{ s}"}],
       "slots": [{"a": "8"}, {"a": "19"}], "show": "8\\text{ min }19\\text{ s}", "marks": 1, "hint": "$498.67\\text{ s}=8\\times60+18.67$ s."},
      {"l": "c", "q": "A student estimates the time as 8 minutes. Find the percentage error.", "t": "num", "a": "3.74", "show": "3.74\\%", "marks": 2,
       "chk": abs(480 - 1.496e11 / 3e8) / (1.496e11 / 3e8) * 100, "tol": 0.005, "web": "Type the percentage without the % sign.",
       "hint": "$v_A=480$ s and $v_E=498.666\\ldots$ s."}]},
    {"stem": "This question is marked HL in the bridging booklet.", "calc": False, "hint": "Divide by small primes in turn. Then use the lower powers for the HCF and the higher powers for the LCM.",
     "web": "Type products of primes like 2^2×3×5.",
     "parts": [
      {"l": "a", "q": "Write 252 as a product of prime factors.", "t": "num", "a": "2^2*3^2*7", "show": "2^2\\times3^2\\times7", "marks": 1, "form": {"re": PRIMES, "msg": PF_MSG}},
      {"l": "b", "q": "Write 360 as a product of prime factors.", "t": "num", "a": "2^3*3^2*5", "show": "2^3\\times3^2\\times5", "marks": 1, "form": {"re": PRIMES, "msg": PF_MSG}},
      {"l": "c", "q": "Find the HCF and LCM of 252 and 360.", "t": "fill", "pieces": [{"tex": "\\text{HCF}="}, {"s": 0}, {"tex": "\\qquad\\text{LCM}="}, {"s": 1, "wide": True}],
       "slots": [{"a": "36"}, {"a": "2520"}], "show": "36;\\ 2520", "marks": 2, "chk": [gcd(252, 360), 252 * 360 // gcd(252, 360)]},
      {"l": "d", "q": "Verify that HCF × LCM $=252\\times360$.", "t": "self", "marks": 1, "show": "$36\\times2520=90\\,720$ and $252\\times360=90\\,720$, so they are equal."}]},
    {"stem": "A can is a cylinder with radius 3.6 cm and height 11.2 cm, each measured correct to 1 decimal place.", "calc": True,
     "hint": "$V=\\pi r^2h$. On the TI-Nspire CX, π has its own key. The upper bounds are 3.65 cm and 11.25 cm. For (e), solve $\\pi\\times4^2\\times h=$ your answer to (a).",
     "parts": [
      {"l": "a", "q": "Find the volume of the can, correct to 3 s.f.", "t": "num", "a": "456", "show": "456\\text{ cm}^3", "marks": 2, "chk": pi * 3.6 ** 2 * 11.2, "tol": 0.5},
      {"l": "b", "q": "Write the volume in m$^3$, in standard form.", **sf("4.56", "-4"), "show": "4.56\\times10^{-4}\\text{ m}^3", "marks": 2, "hint": "$1\\text{ m}^3=10^6\\text{ cm}^3$, so divide by $10^6$."},
      {"l": "c", "q": "Find the upper bound of the volume.", "t": "num", "a": "471", "show": "471\\text{ cm}^3", "marks": 2, "chk": pi * 3.65 ** 2 * 11.25, "tol": 0.5},
      {"l": "d", "q": "A manufacturer estimates the volume as 450 cm$^3$. Find the percentage error.", "t": "num", "a": "1.32", "show": "1.32\\%", "marks": 2,
       "chk": abs(450 - pi * 3.6 ** 2 * 11.2) / (pi * 3.6 ** 2 * 11.2) * 100, "tol": 0.005, "web": "Type the percentage without the % sign."},
      {"l": "e", "q": "The can is redesigned to have the same volume but a radius of 4.0 cm. Find its new height.", "t": "num", "a": "9.07", "show": "9.07\\text{ cm}", "marks": 2,
       "chk": 3.6 ** 2 * 11.2 / 16, "tol": 0.005}]}]}
 ]},
# ================================================================ B2
{
 "id": "B2", "file": "booklets/B2-indices-surds.js", "pdf": "pdfs/IB-Bridging-B2-indices-and-surds.pdf", "name": "Indices and surds",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ne", "pm"],
 "sections": [
  {"id": "laws", "tab": "Laws", "title": "Laws of indices",
   "note": {"text": "Deal with the numbers first, then each letter in turn.",
            "laws": ["a^m\\times a^n=a^{m+n}\\qquad a^m\\div a^n=a^{m-n}\\qquad (a^m)^n=a^{mn}\\qquad (ab)^n=a^nb^n"]},
   "examples": [{"q": "Simplify $(2a^3b)^4$ and $\\dfrac{12x^7y^2}{4x^3y}$.",
     "rows": [["(2a^3b)^4=2^4a^{12}b^4=16a^{12}b^4", "every factor in the bracket is raised to the power 4"],
              ["\\dfrac{12x^7y^2}{4x^3y}=3x^4y", "divide the numbers, subtract the powers"]]}],
   "qs": [
    {"stem": "Evaluate", "calc": False, "hint": "A negative number to an odd power is negative. In $-3^2$ only the 3 is squared.",
     "parts": [
      {"l": "a", "q": "$2^5$", "t": "num", "a": "32", "show": "32"},
      {"l": "b", "q": "$(-3)^3$", "t": "num", "a": "-27", "show": "-27"},
      {"l": "c", "q": "$-3^2$", "t": "num", "a": "-9", "show": "-9", "wrong": [{"v": "9", "msg": "In $-3^2$ the power applies only to the 3: $-(3^2)$."}]},
      {"l": "d", "q": "$\\left(\\tfrac23\\right)^3$", "t": "num", "a": "8/27", "show": "\\tfrac{8}{27}"}]},
    {"stem": "Simplify", "calc": False, "hint": "Multiply: add the powers. Divide: subtract them. Power of a power: multiply them. Deal with the numbers separately.",
     "parts": [
      {"l": "a", "q": "$x^4\\times x^5$", "t": "expr", "a": "x^9", "show": "x^9", "dom": [0.5, 2], "form": kxn("x\\^\\(?9\\)?")},
      {"l": "b", "q": "$3x^2\\times4x^5$", "t": "expr", "a": "12x^7", "show": "12x^7", "dom": [0.5, 2], "form": kxn("x\\^\\(?7\\)?")},
      {"l": "c", "q": "$y^9\\div y^3$", "t": "expr", "a": "y^6", "vars": ["y"], "show": "y^6", "dom": [0.5, 2], "form": kxn("y\\^\\(?6\\)?"), "hints": [{"e": "y^3", "msg": "When you divide, subtract the powers: $9-3$."}]},
      {"l": "d", "q": "$(a^3)^4$", "t": "expr", "a": "a^12", "vars": ["a"], "show": "a^{12}", "dom": [0.5, 1.5], "form": kxn("a\\^\\(?12\\)?"), "hints": [{"e": "a^7", "msg": "For a power of a power, multiply the powers."}]},
      {"l": "e", "q": "$(2a^3)^4$", "t": "expr", "a": "16a^12", "vars": ["a"], "show": "16a^{12}", "dom": [0.5, 1.5], "form": kxn("a\\^\\(?12\\)?"), "hints": [{"e": "2a^12", "msg": "The 2 is raised to the power 4 as well."}]},
      {"l": "f", "q": "$\\dfrac{15p^6q^3}{5p^2q}$", "t": "expr", "a": "3p^4q^2", "vars": ["p", "q"], "show": "3p^4q^2", "dom": [0.5, 2],
       "form": {"re": "^3\\*?(p\\^\\(?4\\)?\\*?q\\^\\(?2\\)?|q\\^\\(?2\\)?\\*?p\\^\\(?4\\)?)$", "msg": SIMP}}]}]},
  {"id": "negative", "tab": "Negative", "title": "Zero and negative indices",
   "note": {"text": "", "laws": ["a^0=1\\qquad a^{-n}=\\dfrac{1}{a^n}\\qquad \\left(\\dfrac ab\\right)^{-n}=\\left(\\dfrac ba\\right)^n"],
            "after": "In IB calculus you must write terms such as $\\dfrac{3}{x^2}$ in the form $3x^{-2}$ before you differentiate or integrate. "
                     "<b>Watch out:</b> $\\dfrac{3}{x^2}=3x^{-2}$, but $(3x)^{-2}=\\dfrac{1}{9x^2}$. The power applies only to what it is attached to."},
   "examples": [{"q": "Evaluate $2^{-3}$ and $\\left(\\tfrac23\\right)^{-2}$, and write $\\dfrac{5}{2x^3}$ in the form $ax^n$.",
     "rows": [["2^{-3}=\\dfrac{1}{2^3}=\\dfrac18", ""],
              ["\\left(\\tfrac23\\right)^{-2}=\\left(\\tfrac32\\right)^2=\\tfrac94", "flip the fraction, then square"],
              ["\\dfrac{5}{2x^3}=\\tfrac52x^{-3}", "the number stays on its own"]]}],
   "qs": [
    {"stem": "Evaluate", "calc": False, "hint": "A negative power means one over. For a fraction, flip it and make the power positive.",
     "parts": [
      {"l": "a", "q": "$5^0$", "t": "num", "a": "1", "show": "1"},
      {"l": "b", "q": "$2^{-3}$", "t": "num", "a": "1/8", "show": "\\tfrac18", "wrong": [{"v": "-8", "msg": "A negative power doesn't make the answer negative: $2^{-3}=\\dfrac{1}{2^3}$."}]},
      {"l": "c", "q": "$10^{-2}$", "t": "num", "a": "1/100", "show": "\\tfrac{1}{100}"},
      {"l": "d", "q": "$\\left(\\tfrac14\\right)^{-1}$", "t": "num", "a": "4", "show": "4"},
      {"l": "e", "q": "$\\left(\\tfrac25\\right)^{-2}$", "t": "num", "a": "25/4", "show": "\\tfrac{25}{4}"},
      {"l": "f", "q": "$3^{-1}+3^0$", "t": "num", "a": "4/3", "show": "\\tfrac43"},
      {"l": "g", "q": "$4^{-2}\\times4^3$", "t": "num", "a": "4", "show": "4"},
      {"l": "h", "q": "$(-2)^{-3}$", "t": "num", "a": "-1/8", "show": "-\\tfrac18"}]},
    {"stem": "Write in the form $ax^n$.", "calc": False, "hint": "Move the power of $x$ to the top by making it negative. The number stays where it is: $\\dfrac{1}{4x}=\\tfrac14x^{-1}$.",
     "web": "Type answers like 3x^-2 or (1/4)x^-1.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{1}{x^3}$", "t": "expr", "a": "x^-3", "show": "x^{-3}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "b", "q": "$\\dfrac{3}{x^2}$", "t": "expr", "a": "3x^-2", "show": "3x^{-2}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "c", "q": "$\\dfrac{1}{4x}$", "t": "expr", "a": "x^-1/4", "show": "\\tfrac14x^{-1}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."},
       "hints": [{"e": "4x^-1", "msg": "Only the $x$ moves to the top: $\\dfrac{1}{4x}=\\dfrac14\\times\\dfrac1x$."}]},
      {"l": "d", "q": "$\\dfrac{2}{5x^4}$", "t": "expr", "a": "(2/5)x^-4", "show": "\\tfrac25x^{-4}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "e", "q": "$\\dfrac{x^2}{x^5}$", "t": "expr", "a": "x^-3", "show": "x^{-3}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "f", "q": "$\\dfrac{6x}{2x^3}$", "t": "expr", "a": "3x^-2", "show": "3x^{-2}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "g", "q": "$(2x)^{-3}$", "t": "expr", "a": "(1/8)x^-3", "show": "\\tfrac18x^{-3}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."},
       "hints": [{"e": "2x^-3", "msg": "The 2 is inside the bracket, so it is cubed too: $(2x)^{-3}=\\dfrac{1}{8x^3}$."}]},
      {"l": "h", "q": "$\\dfrac{1}{(3x)^2}$", "t": "expr", "a": "(1/9)x^-2", "show": "\\tfrac19x^{-2}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}}]}]},
  {"id": "fractional", "tab": "Fractional", "title": "Fractional indices",
   "note": {"text": "", "laws": ["a^{\\frac1n}=\\sqrt[n]{a}\\qquad a^{\\frac mn}=\\left(\\sqrt[n]{a}\\right)^m\\qquad \\sqrt x=x^{\\frac12}\\qquad \\dfrac1{\\sqrt x}=x^{-\\frac12}"],
            "after": "To evaluate $a^{\\frac mn}$ without a calculator, take the root first and then the power. A negative index means “one over”."},
   "examples": [{"q": "Evaluate $27^{\\frac23}$ and $8^{-\\frac23}$, and write $\\dfrac{4}{x\\sqrt x}$ in the form $ax^n$.",
     "rows": [["27^{\\frac23}=\\left(\\sqrt[3]{27}\\right)^2=3^2=9", "root first, then the power"],
              ["8^{-\\frac23}=\\dfrac{1}{\\left(\\sqrt[3]{8}\\right)^2}=\\dfrac14", ""],
              ["\\dfrac{4}{x\\sqrt x}=\\dfrac{4}{x^1x^{\\frac12}}=4x^{-\\frac32}", "add the powers on the bottom first"]]},
    {"q": "Write $\\dfrac{x^2+3}{\\sqrt x}$ as a sum of terms of the form $ax^n$.",
     "rows": [["\\dfrac{x^2}{x^{\\frac12}}+\\dfrac{3}{x^{\\frac12}}", "split the fraction"],
              ["=x^{\\frac32}+3x^{-\\frac12}", ""]]}],
   "qs": [
    {"stem": "Evaluate", "calc": False, "hint": "The bottom of the power is the root: take the root first, then raise to the top of the power. Negative: one over.",
     "parts": [
      {"l": "a", "q": "$16^{\\frac12}$", "t": "num", "a": "4", "show": "4"},
      {"l": "b", "q": "$125^{\\frac13}$", "t": "num", "a": "5", "show": "5"},
      {"l": "c", "q": "$27^{\\frac23}$", "t": "num", "a": "9", "show": "9"},
      {"l": "d", "q": "$16^{\\frac34}$", "t": "num", "a": "8", "show": "8"},
      {"l": "e", "q": "$9^{-\\frac12}$", "t": "num", "a": "1/3", "show": "\\tfrac13"},
      {"l": "f", "q": "$8^{-\\frac23}$", "t": "num", "a": "1/4", "show": "\\tfrac14"},
      {"l": "g", "q": "$\\left(\\tfrac94\\right)^{\\frac32}$", "t": "num", "a": "27/8", "show": "\\tfrac{27}{8}"},
      {"l": "h", "q": "$32^{0.6}$", "t": "num", "a": "8", "show": "8", "hint": "$0.6=\\tfrac35$, and $\\sqrt[5]{32}=2$."}]},
    {"stem": "Write in the form $ax^n$.", "calc": False, "hint": "Write each root as a fractional power, then combine the powers of $x$.",
     "web": "Type fractional powers in brackets, e.g. x^(1/3) or 4x^(-3/2).",
     "parts": [
      {"l": "a", "q": "$\\sqrt[3]{x}$", "t": "expr", "a": "x^(1/3)", "show": "x^{\\frac13}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "b", "q": "$\\dfrac{1}{\\sqrt x}$", "t": "expr", "a": "x^(-1/2)", "show": "x^{-\\frac12}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "c", "q": "$\\dfrac{4}{x\\sqrt x}$", "t": "expr", "a": "4x^(-3/2)", "show": "4x^{-\\frac32}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "d", "q": "$\\sqrt{x^5}$", "t": "expr", "a": "x^(5/2)", "show": "x^{\\frac52}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "e", "q": "$\\dfrac{3}{2\\sqrt x}$", "t": "expr", "a": "(3/2)x^(-1/2)", "show": "\\tfrac32x^{-\\frac12}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "f", "q": "$(4x^2)^{\\frac12}$", "t": "expr", "a": "2x", "show": "2x", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "g", "q": "$\\sqrt{9x}$", "t": "expr", "a": "3x^(1/2)", "show": "3x^{\\frac12}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}},
      {"l": "h", "q": "$\\dfrac{x^2}{\\sqrt[3]{x}}$", "t": "expr", "a": "x^(5/3)", "show": "x^{\\frac53}", "dom": [0.5, 2], "form": {"re": POWER, "msg": "Right value. Write it in the form $ax^n$."}}]},
    {"stem": "Write each expression as a sum of terms of the form $ax^n$.", "calc": False, "hint": "Split fractions into separate terms, expand brackets, then write each term as a power of $x$.",
     "web": "Type e.g. x^(3/2) + 3x^(-1/2).",
     "parts": [
      {"l": "a", "q": "$\\dfrac{x^3+2x}{x^2}$", "t": "expr", "a": "x+2x^-1", "show": "x+2x^{-1}", "dom": [0.5, 2], "form": {"re": SUMPOW, "msg": "Right value. Now write each term in the form $ax^n$."}},
      {"l": "b", "q": "$\\dfrac{x^2+3}{\\sqrt x}$", "t": "expr", "a": "x^(3/2)+3x^(-1/2)", "show": "x^{\\frac32}+3x^{-\\frac12}", "dom": [0.5, 2], "form": {"re": SUMPOW, "msg": "Right value. Now write each term in the form $ax^n$."}},
      {"l": "c", "q": "$\\dfrac{(x+1)^2}{x}$", "t": "expr", "a": "x+2+x^-1", "show": "x+2+x^{-1}", "dom": [0.5, 2], "form": {"re": SUMPOW, "msg": "Right value. Now write each term in the form $ax^n$."}},
      {"l": "d", "q": "$\\sqrt x\\left(x-\\dfrac1x\\right)$", "t": "expr", "a": "x^(3/2)-x^(-1/2)", "show": "x^{\\frac32}-x^{-\\frac12}", "dom": [0.5, 2], "form": {"re": SUMPOW, "msg": "Right value. Now write each term in the form $ax^n$."}},
      {"l": "e", "q": "$\\dfrac{2x-5\\sqrt x}{x^2}$", "t": "expr", "a": "2x^-1-5x^(-3/2)", "show": "2x^{-1}-5x^{-\\frac32}", "dom": [0.5, 2], "form": {"re": SUMPOW, "msg": "Right value. Now write each term in the form $ax^n$."}},
      {"l": "f", "q": "$\\dfrac{1-4x^3}{2x}$", "t": "expr", "a": "(1/2)x^-1-2x^2", "show": "\\tfrac12x^{-1}-2x^2", "dom": [0.5, 2], "form": {"re": SUMPOW, "msg": "Right value. Now write each term in the form $ax^n$."}}]}]},
  {"id": "equations", "tab": "Equations", "title": "Equations with the unknown in the index",
   "note": {"text": "Write both sides as powers of the same base, then equate the indices. Common bases: $4=2^2$, $8=2^3$, $9=3^2$, $27=3^3$, $\\tfrac19=3^{-2}$, $\\sqrt2=2^{\\frac12}$."},
   "examples": [{"q": "Solve $8^x=4^{x+1}$.",
     "rows": [["(2^3)^x=(2^2)^{x+1}", "both as powers of 2"],
              ["2^{3x}=2^{2x+2}\\;\\Rightarrow\\;3x=2x+2\\;\\Rightarrow\\;x=2", "equate the indices"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "hint": "Write both sides as powers of 2, 3 or 5, then equate the powers.",
     "parts": [
      {"l": "a", "q": "$2^x=32$", "t": "num", "a": "5", "show": "x=5"},
      {"l": "b", "q": "$3^x=\\tfrac19$", "t": "num", "a": "-2", "show": "x=-2"},
      {"l": "c", "q": "$4^x=8$", "t": "num", "a": "3/2", "show": "x=\\tfrac32", "hint": "$2^{2x}=2^3$."},
      {"l": "d", "q": "$5^{2x-1}=125$", "t": "num", "a": "2", "show": "x=2"},
      {"l": "e", "q": "$9^{x+1}=27^x$", "t": "num", "a": "2", "show": "x=2", "hint": "$3^{2(x+1)}=3^{3x}$."},
      {"l": "f", "q": "$2^x=\\dfrac{1}{\\sqrt2}$", "t": "num", "a": "-1/2", "show": "x=-\\tfrac12"},
      {"l": "g", "q": "$16^x=\\tfrac18$", "t": "num", "a": "-3/4", "show": "x=-\\tfrac34", "hint": "$2^{4x}=2^{-3}$."},
      {"l": "h", "q": "$25^x=5^{x+3}$", "t": "num", "a": "3", "show": "x=3"}]}]},
  {"id": "surds", "tab": "Surds", "title": "Surds",
   "note": {"text": "", "laws": ["\\sqrt{ab}=\\sqrt a\\sqrt b\\qquad \\sqrt{\\dfrac ab}=\\dfrac{\\sqrt a}{\\sqrt b}\\qquad \\sqrt a\\times\\sqrt a=a"],
            "after": "To simplify, look for the largest square factor: $\\sqrt{12}=\\sqrt4\\sqrt3=2\\sqrt3$. Only like surds can be added: $5\\sqrt2+3\\sqrt2=8\\sqrt2$. "
                     "<b>Watch out:</b> $\\sqrt{9+16}=5$, but $\\sqrt9+\\sqrt{16}=7$: you cannot split a square root over +."},
   "examples": [{"q": "Simplify $\\sqrt{50}+\\sqrt{18}$, and expand $(2+\\sqrt3)(4-\\sqrt3)$.",
     "rows": [["\\sqrt{50}+\\sqrt{18}=5\\sqrt2+3\\sqrt2=8\\sqrt2", ""],
              ["(2+\\sqrt3)(4-\\sqrt3)=8-2\\sqrt3+4\\sqrt3-3=5+2\\sqrt3", "$\\sqrt3\\times\\sqrt3=3$"]]}],
   "qs": [
    {"stem": "Simplify", "calc": False, "hint": "Find the largest square number that divides the number under the root.",
     "web": "Type a surd like 2sqrt3 or 2√3.",
     "parts": [
      {"l": "a", "q": "$\\sqrt{12}$", "t": "num", "a": "2sqrt(3)", "exact": True, "show": "2\\sqrt3", "form": surd(2, 3)},
      {"l": "b", "q": "$\\sqrt{72}$", "t": "num", "a": "6sqrt(2)", "exact": True, "show": "6\\sqrt2", "form": surd(6, 2)},
      {"l": "c", "q": "$\\sqrt{50}-\\sqrt8$", "t": "num", "a": "3sqrt(2)", "exact": True, "show": "3\\sqrt2", "form": surd(3, 2)},
      {"l": "d", "q": "$\\sqrt{27}+2\\sqrt{75}$", "t": "num", "a": "13sqrt(3)", "exact": True, "show": "13\\sqrt3", "form": surd(13, 3)},
      {"l": "e", "q": "$\\sqrt6\\times\\sqrt{15}$", "t": "num", "a": "3sqrt(10)", "exact": True, "show": "3\\sqrt{10}", "form": surd(3, 10)},
      {"l": "f", "q": "$\\dfrac{\\sqrt{48}}{\\sqrt3}$", "t": "num", "a": "4", "show": "4"},
      {"l": "g", "q": "$\\left(3\\sqrt2\\right)^2$", "t": "num", "a": "18", "show": "18"},
      {"l": "h", "q": "$\\sqrt{\\dfrac54}$", "t": "num", "a": "sqrt(5)/2", "exact": True, "show": "\\dfrac{\\sqrt5}{2}",
       "form": {"re": "^(sqrt\\(?5\\)?/2|\\(1/2\\)\\*?sqrt\\(?5\\)?)$", "msg": "Right value. Simplify the root on the bottom."}}]},
    {"stem": "Expand and simplify", "calc": False, "hint": "Multiply every term in one bracket by every term in the other. Remember $\\sqrt a\\times\\sqrt a=a$.",
     "parts": [
      {"l": "a", "q": "$\\sqrt3\\left(2+\\sqrt3\\right)$", "t": "num", "a": "2sqrt(3)+3", "exact": True, "show": "2\\sqrt3+3", "form": {"re": SURDS, "msg": "Right value. Now expand the brackets."}},
      {"l": "b", "q": "$\\left(1+\\sqrt2\\right)^2$", "t": "num", "a": "3+2sqrt(2)", "exact": True, "show": "3+2\\sqrt2", "form": {"re": SURDS, "msg": "Right value. Now expand the brackets."},
       "wrong": [{"v": "3", "msg": "$(1+\\sqrt2)^2$ means $(1+\\sqrt2)(1+\\sqrt2)$: don't forget the middle terms."}]},
      {"l": "c", "q": "$\\left(\\sqrt5+\\sqrt2\\right)\\left(\\sqrt5-\\sqrt2\\right)$", "t": "num", "a": "3", "show": "3"},
      {"l": "d", "q": "$\\left(3-\\sqrt5\\right)^2$", "t": "num", "a": "14-6sqrt(5)", "exact": True, "show": "14-6\\sqrt5", "form": {"re": SURDS, "msg": "Right value. Now expand the brackets."}},
      {"l": "e", "q": "$\\left(2+3\\sqrt2\\right)\\left(1-\\sqrt2\\right)$", "t": "num", "a": "-4+sqrt(2)", "exact": True, "show": "-4+\\sqrt2", "form": {"re": SURDS, "msg": "Right value. Now expand the brackets."}},
      {"l": "f", "q": "$\\left(2\\sqrt3-1\\right)\\left(2\\sqrt3+1\\right)$", "t": "num", "a": "11", "show": "11"}]}]},
  {"id": "rationalise", "tab": "Rationalising", "title": "Rationalising the denominator",
   "note": {"text": "For $\\dfrac{k}{\\sqrt a}$, multiply the top and bottom by $\\sqrt a$. For $\\dfrac{k}{a+\\sqrt b}$, multiply the top and bottom by $a-\\sqrt b$, because $\\left(a+\\sqrt b\\right)\\left(a-\\sqrt b\\right)=a^2-b$ has no surd."},
   "examples": [{"q": "Rationalise $\\dfrac{6}{\\sqrt3}$ and $\\dfrac{4}{3-\\sqrt5}$.",
     "rows": [["\\dfrac{6}{\\sqrt3}=\\dfrac{6\\sqrt3}{3}=2\\sqrt3", ""],
              ["\\dfrac{4\\left(3+\\sqrt5\\right)}{\\left(3-\\sqrt5\\right)\\left(3+\\sqrt5\\right)}=\\dfrac{4\\left(3+\\sqrt5\\right)}{9-5}=3+\\sqrt5", "multiply top and bottom by $3+\\sqrt5$"]]}],
   "qs": [
    {"stem": "Rationalise the denominator and simplify.", "calc": False, "hint": "Multiply the top and bottom by $\\sqrt a$, or by the bottom with the sign in the middle changed.",
     "web": "Type e.g. (2+sqrt2)/2 or (11+6√2)/7.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{1}{\\sqrt2}$", "t": "num", "a": "sqrt(2)/2", "exact": True, "show": "\\dfrac{\\sqrt2}{2}", "form": {"re": RAT, "msg": "Right value, but there is still a surd on the bottom."}},
      {"l": "b", "q": "$\\dfrac{10}{\\sqrt5}$", "t": "num", "a": "2sqrt(5)", "exact": True, "show": "2\\sqrt5", "form": {"re": RAT, "msg": "Right value, but there is still a surd on the bottom."}},
      {"l": "c", "q": "$\\dfrac{3}{2\\sqrt6}$", "t": "num", "a": "sqrt(6)/4", "exact": True, "show": "\\dfrac{\\sqrt6}{4}", "form": {"re": RAT, "msg": "Right value, but there is still a surd on the bottom."}},
      {"l": "d", "q": "$\\dfrac{\\sqrt2+1}{\\sqrt2}$", "t": "num", "a": "(2+sqrt(2))/2", "exact": True, "show": "\\dfrac{2+\\sqrt2}{2}", "form": {"re": RAT, "msg": "Right value, but there is still a surd on the bottom."}},
      {"l": "e", "q": "$\\dfrac{1}{\\sqrt5-2}$", "t": "num", "a": "sqrt(5)+2", "exact": True, "show": "\\sqrt5+2", "form": {"re": RAT, "msg": "Right value, but there is still a surd on the bottom."}},
      {"l": "f", "q": "$\\dfrac{6}{3+\\sqrt3}$", "t": "num", "a": "3-sqrt(3)", "exact": True, "show": "3-\\sqrt3", "form": {"re": RAT, "msg": "Right value, but there is still a surd on the bottom."}},
      {"l": "g", "q": "$\\dfrac{3+\\sqrt2}{3-\\sqrt2}$", "t": "num", "a": "(11+6sqrt(2))/7", "exact": True, "show": "\\dfrac{11+6\\sqrt2}{7}", "form": {"re": RAT, "msg": "Right value, but there is still a surd on the bottom."}},
      {"l": "h", "q": "$\\dfrac{\\sqrt7}{\\sqrt7+\\sqrt5}$", "t": "num", "a": "(7-sqrt(35))/2", "exact": True, "show": "\\dfrac{7-\\sqrt{35}}{2}", "form": {"re": RAT, "msg": "Right value, but there is still a surd on the bottom."},
       "hint": "Multiply the top and bottom by $\\sqrt7-\\sqrt5$. The bottom becomes $7-5=2$."}]}]},
  {"id": "exam", "tab": "IB style", "title": "IB-style questions",
   "note": {"text": "Questions 12–14 are Section A (short) and question 15 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 12, "stem": None, "calc": False, "hint": "$8=2^3$ and $\\sqrt2=2^{\\frac12}$. For (b), $4^x=2^{2x}$.",
     "parts": [
      {"l": "a", "q": "Write $8\\sqrt2$ in the form $2^k$.", "t": "fill", "pieces": [{"tex": "8\\sqrt2=2"}, {"s": 0, "sup": True}], "slots": [{"a": "7/2"}], "show": "2^3\\times2^{\\frac12}=2^{\\frac72}", "marks": 2},
      {"l": "b", "q": "Hence solve $4^x=8\\sqrt2$.", "t": "num", "a": "7/4", "show": "2^{2x}=2^{\\frac72};\\ x=\\tfrac74", "marks": 2}]},
    {"stem": "$f(x)=\\dfrac{2x^2+3\\sqrt x}{x}$, $x>0$.", "calc": False, "hint": "Split the fraction: $\\dfrac{2x^2}{x}+\\dfrac{3x^{\\frac12}}{x}$.",
     "parts": [
      {"l": "a", "q": "Write $f(x)$ in the form $ax^p+bx^q$.", "t": "expr", "a": "2x+3x^(-1/2)", "show": "2x+3x^{-\\frac12}", "dom": [0.5, 2], "marks": 2,
       "form": {"re": SUMPOW, "msg": "Right value. Now write each term in the form $ax^n$."}},
      {"l": "b", "q": "Find the exact value of $f(9)$.", "t": "num", "a": "19", "show": "18+1=19", "marks": 2}]},
    {"stem": "The two shorter sides of a right-angled triangle are $\\left(2+\\sqrt3\\right)$ cm and $\\left(2-\\sqrt3\\right)$ cm.", "calc": False,
     "hint": "Pythagoras: square each side and add. The middle terms cancel. For the area, the product is a difference of two squares.",
     "parts": [
      {"l": "a", "q": "Find the exact length of the hypotenuse.", "t": "num", "a": "sqrt(14)", "exact": True, "show": "\\sqrt{14}\\text{ cm}", "marks": 3, "chk": sqrt((2 + sqrt(3)) ** 2 + (2 - sqrt(3)) ** 2)},
      {"l": "b", "q": "Find the area of the triangle.", "t": "num", "a": "1/2", "show": "\\tfrac12(4-3)=\\tfrac12\\text{ cm}^2", "marks": 2}]},
    {"stem": None, "calc": False, "hint": "Write $4^x$ as $(2^x)^2$ so the equation becomes a quadratic in $y=2^x$. Then solve $2^x=$ each value of $y$.",
     "parts": [
      {"l": "a", "q": "Show that $4^x=\\left(2^x\\right)^2$.", "t": "self", "marks": 1, "show": "$4^x=\\left(2^2\\right)^x=2^{2x}=\\left(2^x\\right)^2$."},
      {"l": "b", "q": "Use the substitution $y=2^x$ to solve $4^x-6\\left(2^x\\right)+8=0$.", "t": "list", "a": ["1", "2"], "show": "y^2-6y+8=0;\\ y=2,4;\\ x=1,2", "marks": 4, "web": LIST},
      {"l": "c", "q": "Solve $9^x-4\\left(3^x\\right)+3=0$.", "t": "list", "a": ["0", "1"], "show": "3^x=1\\text{ or }3;\\ x=0,1", "marks": 3, "web": LIST},
      {"l": "d", "q": "Explain why $4^x+3\\left(2^x\\right)+2=0$ has no real solutions.", "t": "self", "marks": 2,
       "show": "With $y=2^x$: $y^2+3y+2=0$, so $y=-1$ or $y=-2$. But $2^x>0$ for all $x$, so there are no solutions."}]}]}
 ]},
# ================================================================ B3
{
 "id": "B3", "file": "booklets/B3-algebraic-manipulation.js", "pdf": "pdfs/IB-Bridging-B3-algebraic-manipulation.pdf", "name": "Algebraic manipulation",
 "keys": ["x2", "pow", "sqrt", "frac", "exp", "br", "ne", "pm"],
 "sections": [
  {"id": "expand", "tab": "Expanding", "title": "Expanding brackets",
   "note": {"text": "Multiply every term in the first bracket by every term in the second, then collect like terms.",
            "laws": ["(a+b)^2=a^2+2ab+b^2\\qquad (a-b)^2=a^2-2ab+b^2\\qquad (a+b)(a-b)=a^2-b^2"],
            "after": "<b>Watch out:</b> $(x+3)^2=x^2+6x+9$, not $x^2+9$. Write the square as two brackets if you are unsure."},
   "examples": [{"q": "Expand $(2x-1)(x+4)$ and $(x+1)^3$.",
     "rows": [["(2x-1)(x+4)=2x^2+8x-x-4=2x^2+7x-4", ""],
              ["(x+1)^3=(x+1)\\left(x^2+2x+1\\right)", "square first, then multiply by the third bracket"],
              ["=x^3+2x^2+x+x^2+2x+1=x^3+3x^2+3x+1", ""]]}],
   "qs": [
    {"stem": "Expand and simplify", "calc": False, "hint": "Multiply every term in one bracket by every term in the other, then collect like terms.",
     "parts": [
      {"l": "a", "q": "$3(2x-5)$", "t": "expr", "a": "6x-15", "show": "6x-15", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}},
      {"l": "b", "q": "$-2x(x-4)$", "t": "expr", "a": "-2x^2+8x", "show": "-2x^2+8x", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}},
      {"l": "c", "q": "$(x+3)(x+5)$", "t": "expr", "a": "x^2+8x+15", "show": "x^2+8x+15", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}},
      {"l": "d", "q": "$(2x-1)(x+4)$", "t": "expr", "a": "2x^2+7x-4", "show": "2x^2+7x-4", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}},
      {"l": "e", "q": "$(x-3)^2$", "t": "expr", "a": "x^2-6x+9", "show": "x^2-6x+9", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}, "hints": [{"e": "x^2+9", "msg": "$(x-3)^2$ means $(x-3)(x-3)$: don't forget the middle term."}]},
      {"l": "f", "q": "$(3x+2)^2$", "t": "expr", "a": "9x^2+12x+4", "show": "9x^2+12x+4", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}, "hints": [{"e": "9x^2+4", "msg": "$(3x+2)^2$ means $(3x+2)(3x+2)$: don't forget the middle term."}]},
      {"l": "g", "q": "$(x+2)(x-2)$", "t": "expr", "a": "x^2-4", "show": "x^2-4", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}},
      {"l": "h", "q": "$(5-2x)(5+2x)$", "t": "expr", "a": "25-4x^2", "show": "25-4x^2", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}},
      {"l": "i", "q": "$2(x+1)^2-(x-3)$", "t": "expr", "a": "2x^2+3x+5", "show": "2x^2+3x+5", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}, "hint": "Expand $(x+1)^2$ first, then double it. The minus sign changes both signs in $(x-3)$."}]},
    {"stem": "Expand and simplify", "calc": False, "hint": "Multiply two brackets first, then multiply the result by the third.",
     "parts": [
      {"l": "a", "q": "$(2x+1)\\left(x^2-3x+4\\right)$", "t": "expr", "a": "2x^3-5x^2+5x+4", "show": "2x^3-5x^2+5x+4", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}},
      {"l": "b", "q": "$(x+1)^3$", "t": "expr", "a": "x^3+3x^2+3x+1", "show": "x^3+3x^2+3x+1", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}},
      {"l": "c", "q": "$(x+2)(x-1)(x-3)$", "t": "expr", "a": "x^3-2x^2-5x+6", "show": "x^3-2x^2-5x+6", "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}},
      {"l": "d", "q": "$\\left(x+\\dfrac1x\\right)^2$", "t": "expr", "a": "x^2+2+1/x^2", "show": "x^2+2+\\dfrac{1}{x^2}", "dom": [0.5, 2], "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."},
       "hint": "The middle term is $2\\times x\\times\\dfrac1x=2$."}]}]},
  {"id": "factorise", "tab": "Factorising", "title": "Factorising",
   "note": {"text": "Always take out the highest common factor first. Then look for a difference of two squares, $a^2-b^2=(a-b)(a+b)$, or a quadratic. "
                    "For $ax^2+bx+c$ with $a\\neq1$, find two numbers that multiply to $ac$ and add to $b$, split the middle term, then factorise in pairs."},
   "examples": [{"q": "Factorise $6x^2+x-2$.",
     "rows": [["ac=-12:\\ 4\\text{ and }-3", "multiply to $-12$ and add to $1$"],
              ["6x^2+4x-3x-2=2x(3x+2)-(3x+2)", "split the middle term, factorise in pairs"],
              ["=(2x-1)(3x+2)", "check by expanding"]]},
    {"q": "Factorise $3(x+1)^2-6(x+1)$.",
     "rows": [["3(x+1)\\bigl[(x+1)-2\\bigr]", "the common factor is $3(x+1)$"],
              ["=3(x+1)(x-1)", ""]]}],
   "qs": [
    {"stem": "Factorise fully", "calc": False, "hint": "Common factor first, then a difference of two squares or two brackets. Check by expanding.",
     "web": "Type brackets like (2x−1)(3x+2).",
     "parts": [
      {"l": "a", "q": "$6x+9$", "t": "expr", "a": "3(2x+3)", "show": "3(2x+3)", "form": fact("^3\\*?\\(2x\\+3\\)$", "Take out the highest common factor, 3.")},
      {"l": "b", "q": "$4x^2-10x$", "t": "expr", "a": "2x(2x-5)", "show": "2x(2x-5)", "form": fact("^2x\\*?\\(2x-5\\)$", "Take out the highest common factor, $2x$.")},
      {"l": "c", "q": "$x^2+7x+12$", "t": "expr", "a": "(x+3)(x+4)", "show": "(x+3)(x+4)", "form": fact()},
      {"l": "d", "q": "$x^2-2x-15$", "t": "expr", "a": "(x-5)(x+3)", "show": "(x-5)(x+3)", "form": fact()},
      {"l": "e", "q": "$x^2-49$", "t": "expr", "a": "(x-7)(x+7)", "show": "(x-7)(x+7)", "form": fact()},
      {"l": "f", "q": "$9x^2-4$", "t": "expr", "a": "(3x-2)(3x+2)", "show": "(3x-2)(3x+2)", "form": fact()},
      {"l": "g", "q": "$2x^2+5x+3$", "t": "expr", "a": "(2x+3)(x+1)", "show": "(2x+3)(x+1)", "form": fact()},
      {"l": "h", "q": "$6x^2+x-2$", "t": "expr", "a": "(2x-1)(3x+2)", "show": "(2x-1)(3x+2)", "form": fact()},
      {"l": "i", "q": "$3x^2-12$", "t": "expr", "a": "3(x-2)(x+2)", "show": "3(x-2)(x+2)", "form": fact("^3\\*?\\(x[+-]2\\)\\*?\\(x[+-]2\\)$", "Nearly: take out 3, then factorise the difference of two squares.")},
      {"l": "j", "q": "$2x^3-8x$", "t": "expr", "a": "2x(x-2)(x+2)", "show": "2x(x-2)(x+2)", "form": fact("^2x\\*?\\(x[+-]2\\)\\*?\\(x[+-]2\\)$", "Nearly: take out $2x$, then factorise the difference of two squares.")},
      {"l": "k", "q": "$4x^2-12x+9$", "t": "expr", "a": "(2x-3)^2", "show": "(2x-3)^2", "form": fact()},
      {"l": "l", "q": "$x^4-16$", "t": "expr", "a": "(x^2+4)(x-2)(x+2)", "show": "\\left(x^2+4\\right)(x-2)(x+2)",
       "form": fact("^(?=(?:.*\\(x[+-]2\\)){2})" + TOP[1:], "Nearly: $x^2-4$ factorises again."), "hint": "$x^4-16=(x^2)^2-4^2$ is a difference of two squares, and so is $x^2-4$."}]},
    {"stem": "These common factors appear often in IB calculus. Factorise fully.", "calc": False, "hint": "Find the common factor, including the lowest power of each bracket, and take it out.",
     "parts": [
      {"l": "a", "q": "$x^2e^x+2xe^x$", "t": "expr", "a": "x*e^x*(x+2)", "show": "xe^x(x+2)", "form": fact(), "hint": "Both terms contain $xe^x$."},
      {"l": "b", "q": "$3(x+1)^2-6(x+1)$", "t": "expr", "a": "3(x+1)(x-1)", "show": "3(x+1)(x-1)", "form": fact("^3\\*?\\(x[+-]1\\)\\*?\\(x[+-]1\\)$", FULLY)},
      {"l": "c", "q": "$2x(x-3)^3+3x^2(x-3)^2$", "t": "expr", "a": "x(x-3)^2(5x-6)", "show": "x(x-3)^2(5x-6)", "form": fact("^(?=.*\\(5x-6\\))" + TOP[1:], FULLY),
       "hint": "The common factor is $x(x-3)^2$. What's left is $2(x-3)+3x$."},
      {"l": "d", "q": "$5x^4-20x^2$", "t": "expr", "a": "5x^2(x-2)(x+2)", "show": "5x^2(x-2)(x+2)", "form": fact("^(?=(?:.*\\(x[+-]2\\)){2})" + TOP[1:], FULLY)}]}]},
  {"id": "simplify", "tab": "Simplifying", "title": "Simplifying algebraic fractions",
   "note": {"text": "Factorise the numerator and the denominator completely, then cancel common <b>factors</b>. To multiply, multiply the tops and the bottoms; to divide, multiply by the reciprocal. "
                    "<b>Watch out:</b> you can only cancel factors, not terms: $\\dfrac{x+3}{3}$ does not simplify to $x$."},
   "examples": [{"q": "Simplify $\\dfrac{x^2-9}{x^2+5x+6}$.",
     "rows": [["\\dfrac{(x-3)(x+3)}{(x+2)(x+3)}", "factorise the top and the bottom"],
              ["=\\dfrac{x-3}{x+2}", "cancel the common factor $(x+3)$"]]}],
   "qs": [
    {"stem": "Simplify", "calc": False, "hint": "Factorise everything first, then cancel any bracket (or number) that is a factor of both the top and the bottom.",
     "web": "Type a fraction like (x−3)/(x+2).",
     "parts": [
      {"l": "a", "q": "$\\dfrac{4x+8}{6}$", "t": "expr", "a": "2(x+2)/3", "show": "\\dfrac{2(x+2)}{3}", "form": {"re": "^(?!.*6).*$", "msg": "Right value. Cancel the common factor 2."}},
      {"l": "b", "q": "$\\dfrac{x^2+3x}{x^2-9}$", "t": "expr", "a": "x/(x-3)", "show": "\\dfrac{x}{x-3}", "form": {"re": "^[^/]*/[^/^]*$", "msg": "Right value. Now cancel the common factor."}},
      {"l": "c", "q": "$\\dfrac{x^2-9}{x^2+5x+6}$", "t": "expr", "a": "(x-3)/(x+2)", "show": "\\dfrac{x-3}{x+2}", "form": {"re": "^[^/]*/[^/^]*$", "msg": "Right value. Now cancel the common factor."}},
      {"l": "d", "q": "$\\dfrac{2x^2-8}{x^2-x-2}$", "t": "expr", "a": "2(x+2)/(x+1)", "show": "\\dfrac{2(x+2)}{x+1}", "form": {"re": "^[^/]*/[^/^]*$", "msg": "Right value. Now cancel the common factor."}},
      {"l": "e", "q": "$\\dfrac{x^2-4}{3x}\\times\\dfrac{6x^2}{x+2}$", "t": "expr", "a": "2x(x-2)", "show": "2x(x-2)", "form": {"re": "^[^/]*$", "msg": "Right value. Now cancel the common factors."}},
      {"l": "f", "q": "$\\dfrac{x+1}{x^2-1}\\div\\dfrac{2}{x-1}$", "t": "num", "a": "1/2", "show": "\\tfrac12", "hint": "Flip the second fraction and multiply: $\\dfrac{x+1}{(x-1)(x+1)}\\times\\dfrac{x-1}{2}$."}]}]},
  {"id": "addsub", "tab": "Adding", "title": "Adding and subtracting algebraic fractions",
   "note": {"text": "This section is marked HL in the bridging booklet, but it is useful for SL too. Write each fraction over a common denominator, then combine the numerators. Use brackets when subtracting."},
   "examples": [{"q": "Write $\\dfrac{3}{x-2}-\\dfrac{2}{x+1}$ as a single fraction.",
     "rows": [["\\dfrac{3(x+1)-2(x-2)}{(x-2)(x+1)}", "common denominator; brackets round each numerator"],
              ["=\\dfrac{3x+3-2x+4}{(x-2)(x+1)}=\\dfrac{x+7}{(x-2)(x+1)}", "the minus changes both signs"]]}],
   "qs": [
    {"stem": "Write as a single fraction in its simplest form.", "calc": False, "hint": "Use the product of the denominators (or a simpler common denominator), and put brackets round each numerator.",
     "web": "Type it like (x+7)/((x−2)(x+1)).",
     "parts": [
      {"l": "a", "q": "$\\dfrac x2+\\dfrac{x-1}{3}$", "t": "expr", "a": "(5x-2)/6", "show": "\\dfrac{5x-2}{6}", "form": {"re": ONEFRAC, "msg": "Right value. Now write it as a single fraction."}},
      {"l": "b", "q": "$\\dfrac1x+\\dfrac1{x+1}$", "t": "expr", "a": "(2x+1)/(x(x+1))", "show": "\\dfrac{2x+1}{x(x+1)}", "form": {"re": ONEFRAC, "msg": "Right value. Now write it as a single fraction."}},
      {"l": "c", "q": "$\\dfrac{3}{x-2}-\\dfrac{2}{x+1}$", "t": "expr", "a": "(x+7)/((x-2)(x+1))", "show": "\\dfrac{x+7}{(x-2)(x+1)}", "form": {"re": ONEFRAC, "msg": "Right value. Now write it as a single fraction."}},
      {"l": "d", "q": "$1-\\dfrac{1}{x+1}$", "t": "expr", "a": "x/(x+1)", "show": "\\dfrac{x}{x+1}", "form": {"re": ONEFRAC, "msg": "Right value. Now write it as a single fraction."}, "hint": "Write 1 as $\\dfrac{x+1}{x+1}$."},
      {"l": "e", "q": "$\\dfrac{2}{x^2-1}+\\dfrac{1}{x+1}$", "t": "expr", "a": "1/(x-1)", "show": "\\dfrac{1}{x-1}", "form": {"re": "^[^/]*/[^/^]*$", "msg": "Right value. Now simplify: the top and bottom have a common factor."},
       "hint": "$x^2-1=(x-1)(x+1)$ is the common denominator. You should be able to cancel at the end."},
      {"l": "f", "q": "$\\dfrac{x}{x-3}-\\dfrac{18}{x^2-9}$", "t": "expr", "a": "(x+6)/(x+3)", "show": "\\dfrac{x+6}{x+3}", "form": {"re": "^[^/]*/[^/^]*$", "msg": "Right value. Now simplify: the top and bottom have a common factor."}}]},
    {"stem": None, "calc": False, "hint": "Multiply every term by $x(x+1)$: $6(x+1)-6x=x(x+1)$.",
     "parts": [{"l": "", "q": "Solve $\\dfrac6x-\\dfrac{6}{x+1}=1$.", "t": "list", "a": ["2", "-3"], "show": "6=x(x+1);\\ x=2\\text{ or }x=-3", "web": LIST}]}]},
  {"id": "exam", "tab": "IB style", "title": "IB-style questions",
   "note": {"text": "Questions 8–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets. Question 10 is marked HL in the bridging booklet."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": None, "calc": False, "hint": "Take out $2x$, then factorise the difference of two squares. For (b), rearrange to $2x^3-18x=0$ and use (a): don't divide by $x$.",
     "parts": [
      {"l": "a", "q": "Factorise fully $2x^3-18x$.", "t": "expr", "a": "2x(x-3)(x+3)", "show": "2x(x-3)(x+3)", "marks": 2, "form": fact("^2x\\*?\\(x[+-]3\\)\\*?\\(x[+-]3\\)$", FULLY)},
      {"l": "b", "q": "Hence solve $2x^3=18x$.", "t": "list", "a": ["0", "3", "-3"], "show": "x=0,\\ \\pm3", "marks": 2, "web": LIST,
       "hint": "Each factor of $2x(x-3)(x+3)=0$ gives a solution, including $2x=0$."}]},
    {"stem": None, "calc": False, "hint": "Expand $(x-1)^2$ first, then multiply by $(x+2)$. The $y$-intercept is the value when $x=0$.",
     "parts": [
      {"l": "a", "q": "Expand $(x+2)(x-1)^2$.", "t": "expr", "a": "x^3-3x+2", "show": "x^3-3x+2", "marks": 3, "form": {"re": EXP, "msg": "Right expression. Now expand the brackets."}},
      {"l": "b", "q": "Hence write down the $y$-intercept of the graph of $y=(x+2)(x-1)^2$.", "t": "num", "a": "2", "show": "2", "marks": 1}]},
    {"stem": "This question is marked HL in the bridging booklet.", "calc": False, "hint": "Use the common denominator $(x-1)(x+1)=x^2-1$. For (b), use (a): $\\dfrac{2}{x^2-1}=\\dfrac14$.",
     "parts": [
      {"l": "a", "q": "Show that $\\dfrac{1}{x-1}-\\dfrac{1}{x+1}=\\dfrac{2}{x^2-1}$.", "t": "self", "marks": 2,
       "show": "$\\dfrac{(x+1)-(x-1)}{(x-1)(x+1)}=\\dfrac{2}{x^2-1}$."},
      {"l": "b", "q": "Hence solve $\\dfrac{1}{x-1}-\\dfrac{1}{x+1}=\\dfrac14$.", "t": "list", "a": ["3", "-3"], "show": "x^2-1=8;\\ x=\\pm3", "marks": 3, "web": LIST}]},
    {"stem": "$f(x)=\\dfrac{x^2-x-6}{x^2-9}$, $x\\neq\\pm3$.", "calc": False,
     "hint": "Factorise the top and bottom and cancel $(x-3)$. For (c), write $x+2$ as $(x+3)-1$.",
     "parts": [
      {"l": "a", "q": "Factorise the numerator and the denominator.", "t": "fill",
       "pieces": [{"tex": "x^2-x-6="}, {"s": 0, "wide": True}, {"tex": "\\qquad x^2-9="}, {"s": 1, "wide": True}],
       "slots": [{"t": "expr", "a": "(x-3)(x+2)", "form": {"re": TOP, "msg": FULLY}}, {"t": "expr", "a": "(x-3)(x+3)", "form": {"re": TOP, "msg": FULLY}}],
       "show": "\\dfrac{(x-3)(x+2)}{(x-3)(x+3)}", "marks": 2},
      {"l": "b", "q": "Hence show that $f(x)=\\dfrac{x+2}{x+3}$.", "t": "self", "marks": 1, "show": "Cancel the common factor $(x-3)$: $f(x)=\\dfrac{x+2}{x+3}$."},
      {"l": "c", "q": "Show that $f(x)=1-\\dfrac{1}{x+3}$.", "t": "self", "marks": 2, "show": "$\\dfrac{x+2}{x+3}=\\dfrac{(x+3)-1}{x+3}=1-\\dfrac{1}{x+3}$."},
      {"l": "d", "q": "Solve $f(x)=\\dfrac34$.", "t": "num", "a": "1", "show": "4x+8=3x+9;\\ x=1", "marks": 2},
      {"l": "e", "q": "Explain why $f(x)$ can never equal 1.", "t": "self", "marks": 1, "show": "$f(x)=1-\\dfrac{1}{x+3}$, and $\\dfrac{1}{x+3}$ is never 0, so $f(x)\\neq1$."}]}]}
 ]},
]
