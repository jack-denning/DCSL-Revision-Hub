r"""0580 Extended booklets 1-4 (Number), from the department's revision PDFs.

Each PDF section is a tab (its key-ideas box, a worked example, then the PDF's questions with the same
numbers); the PDF's exam-style questions form the last tab. Answers are the PDF's own answers.
"""
from math import gcd, pi, sqrt
from common import (LIST, NUMS, PRIMES, PF_MSG, sf, bounds, choice, img, venn2, hm, clock)

S = {"simplest": True}          # fraction answers must be in lowest terms
FR = "Type a fraction like 5/11, or a mixed number like 1 5/12."

BOOKLETS = [
# ================================================================ 1
{
 "id": "1", "file": "booklets/01-types-of-number-and-sets.js", "pdf": "pdfs/0580-01-types-of-number-and-sets.pdf", "name": "Types of number and sets",
 "keys": ["x2", "pow", "sqrt", "frac", "pi", "br", "ne"],
 "sections": [
  {"id": "types", "tab": "Types of number", "title": "Types of number",
   "note": {"text": "A prime has exactly two factors. A rational number can be written as $\\tfrac{a}{b}$ with $a$, $b$ integers; $\\sqrt2$ and $\\pi$ are irrational. The reciprocal of $x$ is $\\tfrac1x$. "
                    "<b>HCF:</b> multiply the primes in both numbers, using the lower power of each. <b>LCM:</b> multiply every prime that appears, using the higher power of each."},
   "examples": [{"q": "Find the HCF and LCM of 60 and 84.",
     "rows": [["60=2^2\\times3\\times5,\\quad 84=2^2\\times3\\times7", "write each as a product of primes"],
              ["\\text{HCF}=2^2\\times3=12", "lower powers of the shared primes"],
              ["\\text{LCM}=2^2\\times3\\times5\\times7=420", "higher powers of every prime"]]}],
   "qs": [
    {"stem": "From the list $2,\\ 9,\\ 15,\\ 17,\\ 27,\\ 36,\\ 49,\\ 64,\\ \\sqrt2,\\ \\pi$ write down", "calc": False, "web": "Type the numbers, separated by commas.",
     "hint": "A prime has exactly two factors, 1 and itself. Square numbers are $1^2, 2^2, 3^2, \\dots$ and cube numbers are $1^3, 2^3, 3^3, \\dots$",
     "parts": [
      {"l": "a", "q": "the prime numbers", "t": "list", "noX": True, "a": ["2", "17"], "show": "2,\\ 17"},
      {"l": "b", "q": "the square numbers", "t": "list", "noX": True, "a": ["9", "36", "49", "64"], "show": "9,\\ 36,\\ 49,\\ 64"},
      {"l": "c", "q": "the cube numbers", "t": "list", "noX": True, "a": ["27", "64"], "show": "27,\\ 64"},
      {"l": "d", "q": "the irrational numbers", "t": "list", "noX": True, "a": ["sqrt(2)", "pi"], "show": "\\sqrt2,\\ \\pi", "web": "Type √2 as sqrt2 and π as pi."}]},
    {"stem": "Write each number as a product of its prime factors.", "calc": False, "web": "Type it like 2^3×3^2 (× or *).",
     "hint": "Keep dividing by the smallest prime that goes in (2, 3, 5, 7, …) until you reach 1.",
     "parts": [
      {"l": "a", "q": "72", "t": "num", "a": "2^3*3^2", "show": "2^3\\times3^2", "form": {"re": PRIMES, "msg": PF_MSG}},
      {"l": "b", "q": "180", "t": "num", "a": "2^2*3^2*5", "show": "2^2\\times3^2\\times5", "form": {"re": PRIMES, "msg": PF_MSG}},
      {"l": "c", "q": "1001", "t": "num", "a": "7*11*13", "show": "7\\times11\\times13", "form": {"re": PRIMES, "msg": PF_MSG}, "hint": "Try 7 first: $1001=7\\times143$."}]},
    {"stem": "Find the highest common factor (HCF) and the lowest common multiple (LCM) of", "calc": False,
     "hint": "Write both numbers as products of primes. HCF: the shared primes with the lower powers. LCM: every prime with the higher power.",
     "parts": [
      {"l": "a", "q": "24 and 36", "t": "fill", "pieces": [{"tex": "\\text{HCF}="}, {"s": 0}, {"tex": "\\qquad\\text{LCM}="}, {"s": 1, "wide": True}],
       "slots": [{"a": "12"}, {"a": "72"}], "show": "12;\\ 72", "chk": [gcd(24, 36), 24 * 36 // gcd(24, 36)]},
      {"l": "b", "q": "84 and 90", "t": "fill", "pieces": [{"tex": "\\text{HCF}="}, {"s": 0}, {"tex": "\\qquad\\text{LCM}="}, {"s": 1, "wide": True}],
       "slots": [{"a": "6"}, {"a": "1260"}], "show": "6;\\ 1260", "chk": [gcd(84, 90), 84 * 90 // gcd(84, 90)]},
      {"l": "c", "q": "$2^3\\times3\\times5^2$ and $2^2\\times3^3\\times7$", "t": "fill", "pieces": [{"tex": "\\text{HCF}="}, {"s": 0}, {"tex": "\\qquad\\text{LCM}="}, {"s": 1, "wide": True}],
       "slots": [{"a": "12"}, {"a": "37800"}], "show": "2^2\\times3=12;\\ 2^3\\times3^3\\times5^2\\times7=37\\,800", "chk": [12, 37800],
       "web": "You can type the LCM as a number or as a product of primes."}]},
    {"stem": "One bus leaves a station every 12 minutes and another every 18 minutes. Both leave at 08 00.", "calc": False,
     "hint": "They leave together again after the LCM of 12 and 18 minutes.",
     "parts": [{"l": "", "q": "When do they next leave together?", **clock(8, 36), "chk": [8, 36]}]},
    {"stem": "Write down the reciprocal of", "calc": False, "web": "Type a fraction like 2/3.",
     "hint": "The reciprocal of $x$ is $\\tfrac1x$: turn the fraction upside down. Change a mixed number or a decimal to a fraction first.",
     "parts": [
      {"l": "a", "q": "$5$", "t": "num", "a": "1/5", "exact": True, "show": "\\tfrac15"},
      {"l": "b", "q": "$\\tfrac32$", "t": "num", "a": "2/3", "exact": True, "show": "\\tfrac23"},
      {"l": "c", "q": "$0.25$", "t": "num", "a": "4", "show": "4"},
      {"l": "d", "q": "$1\\tfrac34$", "t": "num", "a": "4/7", "exact": True, "show": "\\tfrac47", "hint": "$1\\tfrac34=\\tfrac74$."}]},
    {"stem": "State whether each number is rational or irrational.", "calc": False,
     "hint": "Can it be written as a fraction of two integers? Square roots of square numbers are whole numbers, and recurring decimals are rational.",
     "parts": [
      {"l": "a", "q": "$\\sqrt{16}$", **choice(["Rational", "Irrational"], 0)},
      {"l": "b", "q": "$\\sqrt{20}$", **choice(["Rational", "Irrational"], 1)},
      {"l": "c", "q": "$\\tfrac37$", **choice(["Rational", "Irrational"], 0)},
      {"l": "d", "q": "$\\pi^2$", **choice(["Rational", "Irrational"], 1)},
      {"l": "e", "q": "$\\sqrt[3]{27}$", **choice(["Rational", "Irrational"], 0)},
      {"l": "f", "q": "$\\sqrt2\\times\\sqrt8$", **choice(["Rational", "Irrational"], 0), "hint": "$\\sqrt2\\times\\sqrt8=\\sqrt{16}$."},
      {"l": "g", "q": "$0.\\dot4$", **choice(["Rational", "Irrational"], 0)},
      {"l": "h", "q": "$3+\\sqrt5$", **choice(["Rational", "Irrational"], 1)}]}]},
  {"id": "sets", "tab": "Sets and Venn diagrams", "title": "Sets and Venn diagrams",
   "note": {"text": "$A\\cap B$: in both. $A\\cup B$: in $A$ or $B$ or both. $A'$: not in $A$. $n(A)$: the number of elements in $A$. $\\mathscr{E}$: the universal set. $\\varnothing$: the empty set. $A\\subseteq B$: $A$ is a subset of $B$. "
                    "For a Venn diagram from numbers, fill in the overlap first, then the rest of each set, then the outside."},
   "examples": [{"q": "In a group of 30, 17 have a cat ($C$), 12 have a dog ($D$) and 5 have both. Find the numbers in each region, and $n(C'\\cap D')$.",
     "rows": [["C\\cap D=5", "start with the overlap"],
              ["C\\text{ only}=17-5=12,\\quad D\\text{ only}=12-5=7", ""],
              ["\\text{neither}=30-(12+5+7)=6,\\text{ so } n(C'\\cap D')=6", "everything left over is outside both circles"]]}],
   "qs": [
    {"stem": "$\\mathscr{E}=\\{1, 2, 3, \\dots, 12\\}$, $A=\\{\\text{even numbers}\\}$, $B=\\{\\text{multiples of }3\\}$.", "calc": False,
     "hint": "List $A$ and $B$ first. $\\cap$ means in both, $\\cup$ means in either, and $A'$ means everything in $\\mathscr{E}$ that is not in $A$.",
     "web": "Type a set like {6, 12}.",
     "parts": [
      {"l": "a", "q": "List $A\\cap B$.", "t": "list", "noX": True, "a": ["6", "12"], "show": "\\{6,\\ 12\\}"},
      {"l": "b", "q": "List $A\\cup B$.", "t": "list", "noX": True, "a": ["2", "3", "4", "6", "8", "9", "10", "12"], "show": "\\{2, 3, 4, 6, 8, 9, 10, 12\\}"},
      {"l": "c", "q": "List $A'$.", "t": "list", "noX": True, "a": ["1", "3", "5", "7", "9", "11"], "show": "\\{1, 3, 5, 7, 9, 11\\}"},
      {"l": "d", "q": "Find $n(A'\\cap B)$.", "t": "num", "a": "2", "show": "2", "hint": "Odd multiples of 3: 3 and 9."},
      {"l": "e", "q": "Is $9\\in A$?", **choice(["Yes", "No"], 1)},
      {"l": "f", "q": "Is $\\{6, 12\\}\\subseteq B$?", **choice(["Yes", "No"], 0)}]},
    {"stem": "In a class of 40 students, 18 play football ($F$), 15 play tennis ($T$) and 6 play both.", "calc": False,
     "hint": "Put 6 in the overlap first. Then $F$ only $=18-6$ and $T$ only $=15-6$. The rest of the 40 go outside.",
     "parts": [
      {"l": "a", "q": "Complete the Venn diagram: find the number in each region.", **venn2(12, 6, 9, 13, 'F', 'T')},
      {"l": "b", "q": "Find $n(F\\cup T)$, $n(F'\\cap T')$ and $n(F\\cap T')$.", "t": "fill",
       "pieces": [{"tex": "n(F\\cup T)="}, {"s": 0}, {"tex": "\\quad n(F'\\cap T')="}, {"s": 1}, {"tex": "\\quad n(F\\cap T')="}, {"s": 2}],
       "slots": [{"a": "27"}, {"a": "13"}, {"a": "12"}], "show": "27;\\ 13;\\ 12"}]},
    {"stem": "Use set notation to describe each shaded region.", "calc": False,
     "hint": "Is the shaded part inside $A$, inside $B$, in both, or outside both? $A\\cap B'$ means in $A$ but not in $B$.",
     "parts": [
      {"l": "a", "q": img('01-q9a', 'Venn diagram: A without the overlap shaded', 200), **choice(["A ∩ B′", "A ∪ B", "A′ ∩ B", "(A ∩ B)′"], 0, "A\\cap B'")},
      {"l": "b", "q": img('01-q9b', 'Venn diagram: outside both circles shaded', 200), **choice(["A′ ∩ B", "(A ∪ B)′", "A ∩ B", "(A ∩ B)′"], 1, "(A\\cup B)'")},
      {"l": "c", "q": img('01-q9c', 'Venn diagram: the overlap of A and B shaded', 200), **choice(["A ∪ B", "A ∩ B′", "A ∩ B", "A′"], 2, "A\\cap B")}]},
    {"stem": "$A=\\{x : x\\text{ is an integer, } -2\\leqslant x<3\\}$ and $B=\\{x : x\\text{ is an integer, } x^2<5\\}$.", "calc": False,
     "hint": "For $B$, try integers: $(-2)^2=4<5$ but $(-3)^2=9$ is too big.", "web": "Type a set like {−1, 0, 1}.",
     "parts": [
      {"l": "a", "q": "List the elements of $A$ and of $B$.", "t": "fill", "pieces": [{"tex": "A=\\{"}, {"s": 0}, {"tex": ","}, {"s": 1}, {"tex": ","}, {"s": 2}, {"tex": ","}, {"s": 3}, {"tex": ","}, {"s": 4}, {"tex": "\\}"}],
       "slots": [{"a": "-2"}, {"a": "-1"}, {"a": "0"}, {"a": "1"}, {"a": "2"}], "show": "A=\\{-2,-1,0,1,2\\}"},
      {"l": "a", "q": "", "t": "list", "noX": True, "a": ["-2", "-1", "0", "1", "2"], "show": "B=\\{-2,-1,0,1,2\\}", "ph": "B = {…}"},
      {"l": "b", "q": "What do you notice?", **choice(["A = B", "A ⊂ B but A ≠ B", "A ∩ B = ∅"], 0, "A=B")}]},
    {"stem": "$\\mathscr{E}=\\{1, 2, 3, \\dots, 15\\}$, $P=\\{\\text{prime numbers}\\}$, $O=\\{\\text{odd numbers}\\}$, $S=\\{\\text{square numbers}\\}$.", "calc": False,
     "hint": "List each set first: $P=\\{2,3,5,7,11,13\\}$, $S=\\{1,4,9\\}$. Then place each number from 1 to 15 in the right region.",
     "parts": [
      {"l": "a", "q": "Draw a three-set Venn diagram showing every element of $\\mathscr{E}$.", "t": "self",
       "show": "$P\\cap O$ only: 3, 5, 7, 11, 13. $P$ only: 2. $O\\cap S$ only: 1, 9. $S$ only: 4. $O$ only: 15. Outside all three: 6, 8, 10, 12, 14. The centre ($P\\cap O\\cap S$) and $P\\cap S$ are empty."},
      {"l": "b", "q": "Find $n(O\\cap S)$ and list $P\\cap O'$.", "t": "fill", "pieces": [{"tex": "n(O\\cap S)="}, {"s": 0}, {"tex": "\\qquad P\\cap O'=\\{"}, {"s": 1}, {"tex": "\\}"}],
       "slots": [{"a": "2"}, {"a": "2"}], "show": "2\\ (1\\text{ and }9);\\quad \\{2\\}"},
      {"l": "c", "q": "Write down $P\\cap S$.", **choice(["{1}", "{4, 9}", "∅", "{2, 4}"], 2, "\\varnothing")}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": None, "calc": False, "hint": "$72=2^3\\times3^2$ and $120=2^3\\times3\\times5$. A square number has every prime to an even power; a cube number has every power a multiple of 3.",
     "parts": [
      {"l": "a", "q": "Find the highest common factor of 72 and 120.", "t": "num", "a": "24", "show": "24", "marks": 2, "chk": gcd(72, 120)},
      {"l": "b", "q": "Find the lowest common multiple of 72 and 120.", "t": "num", "a": "360", "show": "360", "marks": 2, "chk": 72 * 120 // gcd(72, 120)},
      {"l": "c", "q": "Find the smallest positive integer $k$ such that $72k$ is a square number.", "t": "num", "a": "2", "show": "2", "marks": 1},
      {"l": "d", "q": "Find the smallest positive integer $m$ such that $72m$ is a cube number.", "t": "num", "a": "3", "show": "3", "marks": 1}]},
    {"stem": "In a group of 50 students, 28 study French ($F$), 22 study Spanish ($S$) and 9 study neither.", "calc": False,
     "hint": "$50-9=41$ study at least one. $28+22=50$, so $50-41=9$ study both.",
     "parts": [
      {"l": "a", "q": "Complete a Venn diagram to show this information.", **venn2(19, 9, 13, 9, 'F', 'S'), "marks": 3},
      {"l": "b", "q": "A student is chosen at random. Find the probability that they study exactly one of these languages.", "t": "num", "a": "16/25", "show": "\\tfrac{32}{50}=\\tfrac{16}{25}", "marks": 2, "web": "Type a fraction like 3/10."},
      {"l": "c", "q": "Find $n(F'\\cup S')$.", "t": "num", "a": "41", "show": "41", "marks": 1, "hint": "$F'\\cup S'$ is everything except $F\\cap S$."}]},
    {"stem": "60 people were asked whether they drink tea ($T$), coffee ($C$) or juice ($J$). 30 drink tea, 28 drink coffee and 20 drink juice. 12 drink tea and coffee, 10 drink coffee and juice, 8 drink tea and juice, and 5 drink all three.", "calc": False,
     "hint": "Start in the middle with 5. Then each pair-only region is the pair total minus 5, e.g. $T\\cap C$ only $=12-5$. Then each set-only region, then the outside.",
     "parts": [
      {"l": "a", "q": "Draw a Venn diagram to show this information: find the number in each region.", "t": "fill",
       "pieces": [{"tex": "\\text{all three}="}, {"s": 0}, {"tex": "\\quad T\\cap C\\text{ only}="}, {"s": 1}, {"tex": "\\quad C\\cap J\\text{ only}="}, {"s": 2}, {"tex": "\\quad T\\cap J\\text{ only}="}, {"s": 3},
                  {"tex": "\\quad T\\text{ only}="}, {"s": 4}, {"tex": "\\quad C\\text{ only}="}, {"s": 5}, {"tex": "\\quad J\\text{ only}="}, {"s": 6}],
       "slots": [{"a": "5"}, {"a": "7"}, {"a": "5"}, {"a": "3"}, {"a": "15"}, {"a": "11"}, {"a": "7"}], "marks": 4,
       "show": "5;\\ 7;\\ 5;\\ 3;\\ T\\text{ only }15,\\ C\\text{ only }11,\\ J\\text{ only }7"},
      {"l": "b", "q": "How many people drink none of these?", "t": "num", "a": "7", "show": "7", "marks": 1},
      {"l": "c", "q": "Find $n(T\\cap C')$.", "t": "num", "a": "18", "show": "18", "marks": 1, "hint": "Tea but not coffee: $T$ only plus $T\\cap J$ only."}]}]}]},
# ================================================================ 2
{
 "id": "2", "file": "booklets/02-powers-indices-and-standard-form.js", "pdf": "pdfs/0580-02-powers-indices-and-standard-form.pdf", "name": "Powers, indices and standard form",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ne", "pm"],
 "sections": [
  {"id": "powers", "tab": "Powers and roots", "title": "Powers and roots",
   "note": {"text": "Learn the squares from $1^2$ to $15^2$ and the cubes $1^3$, $2^3$, $3^3$, $4^3$, $5^3$ and $10^3$. "
                    "$\\sqrt{x}$ is the positive number whose square is $x$, and $\\sqrt[3]{x}$ is the number whose cube is $x$."},
   "examples": [{"q": "Work out $\\sqrt[3]{64}+4^2$.",
     "rows": [["\\sqrt[3]{64}=4", "because $4^3=64$"], ["4+16=20", ""]]}],
   "qs": [
    {"stem": "Work out", "calc": False, "hint": "Use the squares up to $15^2=225$ and the cubes $2^3=8$, $5^3=125$, $10^3=1000$.",
     "parts": [
      {"l": "a", "q": "$\\sqrt{169}$", "t": "num", "a": "13", "show": "13"},
      {"l": "b", "q": "$\\sqrt[3]{125}$", "t": "num", "a": "5", "show": "5"},
      {"l": "c", "q": "$15^2$", "t": "num", "a": "225", "show": "225"},
      {"l": "d", "q": "$\\sqrt[3]{1000}$", "t": "num", "a": "10", "show": "10"},
      {"l": "e", "q": "$5^2\\times\\sqrt[3]{8}$", "t": "num", "a": "50", "show": "50"},
      {"l": "f", "q": "$\\sqrt{144}-\\sqrt[3]{64}$", "t": "num", "a": "8", "show": "8"}]}]},
  {"id": "rules", "tab": "Rules of indices", "title": "Rules of indices",
   "note": {"text": "The rules of indices:",
            "laws": ["a^m\\times a^n=a^{m+n}", "a^m\\div a^n=a^{m-n}", "(a^m)^n=a^{mn}", "a^0=1", "a^{-n}=\\frac{1}{a^n}", "a^{\\frac1n}=\\sqrt[n]{a}", "a^{\\frac mn}=\\left(\\sqrt[n]{a}\\right)^m"],
            "after": "For a fractional power, take the root first, then the power. A negative power means one over."},
   "examples": [{"q": "Find the value of $8^{-\\frac23}$.",
     "rows": [["8^{\\frac13}=\\sqrt[3]8=2", "root first (the denominator)"], ["8^{\\frac23}=2^2=4", "then the power (the numerator)"], ["8^{-\\frac23}=\\dfrac14", "negative power: one over"]]}],
   "qs": [
    {"stem": "Find the value of", "calc": False, "web": "Type fractions like 1/49.", "hint": "Root first (the denominator of the power), then the power, then one over if the power is negative. For (f), flip the fraction first.",
     "parts": [
      {"l": "a", "q": "$7^0$", "t": "num", "a": "1", "show": "1"},
      {"l": "b", "q": "$7^{-2}$", "t": "num", "a": "1/49", "exact": True, "show": "\\tfrac1{49}"},
      {"l": "c", "q": "$81^{\\frac12}$", "t": "num", "a": "9", "show": "9"},
      {"l": "d", "q": "$8^{\\frac23}$", "t": "num", "a": "4", "show": "4"},
      {"l": "e", "q": "$16^{-\\frac34}$", "t": "num", "a": "1/8", "exact": True, "show": "\\tfrac18"},
      {"l": "f", "q": "$\\left(\\tfrac{27}{8}\\right)^{-\\frac23}$", "t": "num", "a": "4/9", "exact": True, "show": "\\tfrac49", "hint": "$\\left(\\tfrac{27}{8}\\right)^{-\\frac23}=\\left(\\tfrac{8}{27}\\right)^{\\frac23}$, and $\\sqrt[3]{\\tfrac{8}{27}}=\\tfrac23$."}]},
    {"stem": "Write as a single power of 2.", "calc": False, "web": "Type it like 2^-1 or 2^(1/2).",
     "hint": "Write every number as a power of 2 first: $8=2^3$, $4=2^2$, $\\sqrt2=2^{\\frac12}$. Then add or subtract the powers.",
     "parts": [
      {"l": "a", "q": "$2^{-3}\\times2^4$", "t": "num", "a": "2^1", "show": "2^1", "form": {"re": "^2\\^", "msg": "Right value. Now write it as a power of 2."}},
      {"l": "b", "q": "$(2^3)^2$", "t": "num", "a": "2^6", "show": "2^6", "form": {"re": "^2\\^", "msg": "Right value. Now write it as a power of 2."}},
      {"l": "c", "q": "$2^3\\div2^4$", "t": "num", "a": "2^-1", "show": "2^{-1}", "form": {"re": "^2\\^", "msg": "Right value. Now write it as a power of 2."}},
      {"l": "d", "q": "$8\\times4^{-1}$", "t": "num", "a": "2^1", "show": "2^1", "form": {"re": "^2\\^", "msg": "Right value. Now write it as a power of 2."}},
      {"l": "e", "q": "$\\sqrt2$", "t": "num", "a": "2^(1/2)", "show": "2^{\\frac12}", "form": {"re": "^2\\^", "msg": "Right value. Now write it as a power of 2."}},
      {"l": "f", "q": "$\\dfrac{1}{4\\sqrt2}$", "t": "num", "a": "2^(-5/2)", "show": "2^{-\\frac52}", "form": {"re": "^2\\^", "msg": "Right value. Now write it as a power of 2."}, "hint": "$4\\sqrt2=2^2\\times2^{\\frac12}=2^{\\frac52}$, so one over it is $2^{-\\frac52}$."}]}]},
  {"id": "algebra", "tab": "Indices in algebra", "title": "Indices in algebra",
   "note": {"text": "Deal with the numbers and each letter separately. To solve an index equation, write both sides as powers of the same base, then make the powers equal."},
   "examples": [{"q": "Solve $4^{x}=32$.",
     "rows": [["(2^2)^x=2^5", "both sides as powers of 2"], ["2x=5", "the powers are equal"], ["x=\\tfrac52", ""]]},
    {"q": "Simplify $(3x^2)^3\\times2x^{-4}$.",
     "rows": [["27x^6\\times2x^{-4}", "cube the 3 and the $x^2$ separately"], ["=54x^2", "numbers: $27\\times2$; powers: $6+(-4)$"]]}],
   "qs": [
    {"stem": "Simplify", "calc": False, "web": "Type powers like 6x^2 or 12x^-1.", "hint": "Multiply (or divide) the numbers, then add (or subtract) the powers of $x$. A power outside a bracket applies to the number too.",
     "parts": [
      {"l": "a", "q": "$3x^4\\times2x^{-2}$", "t": "expr", "a": "6x^2", "show": "6x^2"},
      {"l": "b", "q": "$12x^5\\div4x^2$", "t": "expr", "a": "3x^3", "show": "3x^3"},
      {"l": "c", "q": "$(2x^3)^4$", "t": "expr", "a": "16x^12", "show": "16x^{12}"},
      {"l": "d", "q": "$(25x^4)^{\\frac12}$", "t": "expr", "a": "5x^2", "show": "5x^2", "dom": [0.5, 3]},
      {"l": "e", "q": "$\\left(\\dfrac{2x^5}{3}\\right)^3$", "t": "expr", "a": "8x^15/27", "show": "\\dfrac{8x^{15}}{27}", "dom": [0.5, 1.3]},
      {"l": "f", "q": "$4x^{\\frac12}\\times3x^{-\\frac32}$", "t": "expr", "a": "12x^-1", "show": "12x^{-1}", "dom": [0.5, 3]}]},
    {"stem": "Solve", "calc": False, "web": "Type a fraction like 1/5 if you need one.", "hint": "Write both sides as powers of the same number (2, 3 or 5), then set the powers equal.",
     "parts": [
      {"l": "a", "q": "$2^x=32$", "t": "num", "a": "5", "show": "x=5"},
      {"l": "b", "q": "$3^x=\\tfrac19$", "t": "num", "a": "-2", "show": "x=-2"},
      {"l": "c", "q": "$32^x=2$", "t": "num", "a": "1/5", "show": "x=\\tfrac15"},
      {"l": "d", "q": "$5^{x+1}=25^x$", "t": "num", "a": "1", "show": "x=1", "hint": "$25^x=5^{2x}$, so $x+1=2x$."},
      {"l": "e", "q": "$4^x=8$", "t": "num", "a": "3/2", "show": "x=\\tfrac32"},
      {"l": "f", "q": "$9^{x-1}=27^x$", "t": "num", "a": "-2", "show": "x=-2", "hint": "$3^{2(x-1)}=3^{3x}$, so $2x-2=3x$."}]}]},
  {"id": "standard", "tab": "Standard form", "title": "Standard form",
   "note": {"text": "Standard form is $A\\times10^n$ with $1\\leqslant A<10$ and $n$ an integer. To multiply or divide, work with the numbers and the powers of 10 separately, then adjust so that $1\\leqslant A<10$. "
                    "To add or subtract, write the numbers in full (or with the same power of 10) first."},
   "examples": [{"q": "Work out $(6\\times10^5)\\times(4\\times10^{-2})$.",
     "rows": [["24\\times10^3", "$6\\times4=24$ and $5+(-2)=3$"], ["=2.4\\times10^4", "adjust: $24=2.4\\times10^1$"]]}],
   "qs": [
    {"stem": "Write in standard form.", "calc": False, "hint": "Move the decimal point so the number is between 1 and 10, and count the places moved.",
     "parts": [
      {"l": "a", "q": "$45\\,000$", **sf("4.5", "4")},
      {"l": "b", "q": "$0.0032$", **sf("3.2", "-3")},
      {"l": "c", "q": "$670\\times10^5$", **sf("6.7", "7"), "hint": "$670=6.7\\times10^2$, so the power goes up by 2."},
      {"l": "d", "q": "$0.05\\times10^{-2}$", **sf("5", "-4")}]},
    {"stem": "Work out, giving your answers in standard form.", "calc": False, "hint": "Multiply or divide the numbers and add or subtract the powers, then adjust. To add, write $3\\times10^3$ as $0.3\\times10^4$.",
     "parts": [
      {"l": "a", "q": "$(3\\times10^4)\\times(4\\times10^5)$", **sf("1.2", "10")},
      {"l": "b", "q": "$(8\\times10^6)\\div(2\\times10^{-3})$", **sf("4", "9")},
      {"l": "c", "q": "$5\\times10^4+3\\times10^3$", **sf("5.3", "4")},
      {"l": "d", "q": "$(6\\times10^{-3})^2$", **sf("3.6", "-5"), "hint": "$6^2=36$ and $(10^{-3})^2=10^{-6}$."}]},
    {"stem": "The mass of the Earth is $5.97\\times10^{24}$ kg and the mass of the Moon is $7.35\\times10^{22}$ kg.", "calc": True,
     "hint": "Use the ×10ˣ key on your calculator. A display such as 6.0435×10²⁴ means $6.0435\\times10^{24}$.",
     "parts": [
      {"l": "a", "q": "How many times heavier is the Earth than the Moon?", "t": "num", "a": "81.2", "show": "81.2", "chk": 5.97e24 / 7.35e22, "tol": 0.05},
      {"l": "b", "q": "Find the total mass of the Earth and the Moon, in standard form.", **sf("6.04", "24", "kg")}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": None, "calc": False, "hint": "(a) Root, power, then one over. (b) Apply the power $\\tfrac34$ to 16 and to each power. (c) $\\tfrac1{16}=2^{-4}$.",
     "parts": [
      {"l": "a", "q": "Find the value of $27^{-\\frac23}$.", "t": "num", "a": "1/9", "exact": True, "show": "\\tfrac19", "marks": 2},
      {"l": "b", "q": "Simplify $\\left(16x^8y^{-4}\\right)^{\\frac34}$.", "t": "expr", "a": "8x^6y^-3", "show": "8x^6y^{-3}", "marks": 2, "dom": [0.5, 2], "vars": ["x", "y"]},
      {"l": "c", "q": "Solve $2^{3x-1}=\\tfrac1{16}$.", "t": "num", "a": "-1", "show": "x=-1", "marks": 2}]},
    {"stem": "$p=4\\times10^5$ and $q=5\\times10^{-2}$. Giving your answers in standard form, find", "calc": False,
     "hint": "For $p+3000$, write $p$ in full: $400\\,000+3000$.",
     "parts": [
      {"l": "a", "q": "$pq$", **sf("2", "4"), "marks": 2},
      {"l": "b", "q": "$p\\div q$", **sf("8", "6"), "marks": 2},
      {"l": "c", "q": "$p+3000$", **sf("4.03", "5"), "marks": 1}]},
    {"stem": "Light travels at $3.00\\times10^8$ metres per second.", "calc": True,
     "hint": "Time = distance ÷ speed. For (b), a year is $365\\times24\\times60\\times60$ seconds.",
     "parts": [
      {"l": "a", "q": "The Sun is $1.50\\times10^{11}$ m from the Earth. Find the time light takes to travel from the Sun to the Earth, in minutes and seconds.",
       "t": "fill", "pieces": [{"s": 0}, {"tex": "\\text{ min }"}, {"s": 1}, {"tex": "\\text{ s}"}], "slots": [{"a": "8"}, {"a": "20"}], "show": "500\\text{ s}=8\\text{ min }20\\text{ s}", "marks": 3, "chk": [8, 20]},
      {"l": "b", "q": "A light-year is the distance light travels in one year (365 days). Find one light-year in metres, in standard form.", **sf("9.46", "15", "m"), "marks": 2}]},
    {"stem": None, "calc": False, "hint": "(a) Write everything as a power of 5: $25^{x+1}=5^{2x+2}$. (b) $\\sqrt3=3^{\\frac12}$ and $81=3^4$.",
     "parts": [
      {"l": "a", "q": "Solve $5^x\\times25^{x+1}=125$.", "t": "num", "a": "1/3", "show": "5^{3x+2}=5^3,\\ x=\\tfrac13", "marks": 3},
      {"l": "b", "q": "Find $n$ when $\\left(\\sqrt3\\right)^n=81$.", "t": "num", "a": "8", "show": "n=8", "marks": 2}]}]}]},
# ================================================================ 3
{
 "id": "3", "file": "booklets/03-fractions-decimals-and-ordering.js", "pdf": "pdfs/0580-03-fractions-decimals-and-ordering.pdf", "name": "Fractions, decimals and ordering",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ne"],
 "sections": [
  {"id": "fractions", "tab": "Fractions", "title": "Calculating with fractions",
   "note": {"text": "Change mixed numbers to improper fractions first. Add and subtract with a common denominator. To multiply, multiply the tops and the bottoms. To divide, multiply by the reciprocal."},
   "examples": [{"q": "Work out $2\\tfrac14\\div1\\tfrac12$.",
     "rows": [["\\tfrac94\\div\\tfrac32", "improper fractions first"], ["=\\tfrac94\\times\\tfrac23=\\tfrac{18}{12}", "multiply by the reciprocal"], ["=\\tfrac32=1\\tfrac12", "simplify"]]}],
   "qs": [
    {"stem": "Work out, giving each answer as a fraction in its simplest form or a mixed number.", "calc": False, "web": FR,
     "hint": "Change mixed numbers to improper fractions. Use a common denominator to add or subtract; to divide, turn the second fraction upside down and multiply.",
     "parts": [
      {"l": "a", "q": "$\\tfrac23+\\tfrac34$", "t": "num", "a": "17/12", "exact": True, **S, "show": "1\\tfrac{5}{12}"},
      {"l": "b", "q": "$3\\tfrac12-1\\tfrac35$", "t": "num", "a": "19/10", "exact": True, **S, "show": "1\\tfrac{9}{10}"},
      {"l": "c", "q": "$2\\tfrac23\\times1\\tfrac18$", "t": "num", "a": "3", "exact": True, **S, "show": "3"},
      {"l": "d", "q": "$4\\tfrac12\\div1\\tfrac45$", "t": "num", "a": "5/2", "exact": True, **S, "show": "2\\tfrac12"},
      {"l": "e", "q": "$\\left(\\tfrac34\\right)^2-\\tfrac13$", "t": "num", "a": "11/48", "exact": True, **S, "show": "\\tfrac{11}{48}"}]},
    {"stem": None, "calc": False, "hint": "$1\\tfrac56=\\tfrac{11}6$ and $2\\tfrac34=\\tfrac{11}4$. Multiply by the reciprocal of the second fraction.",
     "parts": [{"l": "", "q": "Without using a calculator, show that $1\\tfrac56\\div2\\tfrac34=\\tfrac23$.", "t": "self",
                "show": "$\\tfrac{11}{6}\\div\\tfrac{11}{4}=\\tfrac{11}{6}\\times\\tfrac{4}{11}=\\tfrac46=\\tfrac23$"}]}]},
  {"id": "recurring", "tab": "Recurring decimals", "title": "Recurring decimals",
   "note": {"text": "For $x=0.\\dot4\\dot5$: $100x=45.\\dot4\\dot5$, so $99x=45$ and $x=\\tfrac{45}{99}=\\tfrac5{11}$. Multiply by $10^n$, where $n$ is the length of the repeating block. "
                    "If the decimal starts recurring later, subtract two multiples that have the same recurring part, e.g. $100x-10x$."},
   "examples": [{"q": "Write $0.2\\dot7$ as a fraction.",
     "rows": [["x=0.2777\\dots", ""], ["100x=27.777\\dots,\\quad 10x=2.777\\dots", "both have the same recurring part"], ["90x=25\\;\\Rightarrow\\;x=\\tfrac{25}{90}=\\tfrac5{18}", "subtract, then simplify"]]}],
   "qs": [
    {"stem": "Write as a decimal.", "calc": False, "hint": "Divide the top by the bottom. For a recurring decimal, type enough digits: 0.4545 or 0.5833 is fine.",
     "parts": [
      {"l": "a", "q": "$\\tfrac38$", "t": "num", "a": "0.375", "show": "0.375"},
      {"l": "b", "q": "$\\tfrac5{11}$", "t": "num", "a": "5/11", "show": "0.\\dot4\\dot5", "web": "Type at least 4 decimal places, e.g. 0.4545."},
      {"l": "c", "q": "$\\tfrac7{12}$", "t": "num", "a": "7/12", "show": "0.58\\dot3", "web": "Type at least 4 decimal places."}]},
    {"stem": "Write as a fraction in its simplest form.", "calc": False, "web": "Type a fraction like 7/9.",
     "hint": "One recurring digit: multiply by 10. Two: by 100. Three: by 1000. Then subtract to remove the recurring part.",
     "parts": [
      {"l": "a", "q": "$0.\\dot7$", "t": "num", "a": "7/9", "exact": True, **S, "show": "\\tfrac79"},
      {"l": "b", "q": "$0.\\dot3\\dot6$", "t": "num", "a": "4/11", "exact": True, **S, "show": "\\tfrac4{11}"},
      {"l": "c", "q": "$0.1\\dot7$", "t": "num", "a": "8/45", "exact": True, **S, "show": "\\tfrac8{45}", "hint": "$100x-10x=17.\\dot7-1.\\dot7=16$, so $x=\\tfrac{16}{90}$."},
      {"l": "d", "q": "$0.\\dot12\\dot3$", "t": "num", "a": "41/333", "exact": True, **S, "show": "\\tfrac{41}{333}"},
      {"l": "e", "q": "$1.\\dot2$", "t": "num", "a": "11/9", "exact": True, **S, "show": "\\tfrac{11}9", "hint": "$0.\\dot2=\\tfrac29$, so $1.\\dot2=1\\tfrac29$."}]},
    {"stem": None, "calc": False, "hint": "Let $x=0.4\\dot3$. Then $100x=43.\\dot3$ and $10x=4.\\dot3$.",
     "parts": [{"l": "", "q": "Show that $0.4\\dot3=\\dfrac{13}{30}$.", "t": "self",
                "show": "$100x-10x=43.\\dot3-4.\\dot3=39$, so $90x=39$ and $x=\\tfrac{39}{90}=\\tfrac{13}{30}$."}]}]},
  {"id": "ordering", "tab": "Ordering", "title": "Ordering and the four operations",
   "note": {"text": "Convert to decimals to compare. Order of operations: brackets, indices, $\\times\\ \\div$, then $+\\ -$. "
                    "Multiplying or dividing two negatives gives a positive."},
   "examples": [{"q": "Work out $8-2\\times(-3)^2$.",
     "rows": [["(-3)^2=9", "indices first"], ["2\\times9=18", "then multiply"], ["8-18=-10", "then subtract"]]}],
   "qs": [
    {"stem": "Write in order of size, smallest first.", "calc": False, "hint": "Change each one to a decimal: $\\tfrac58=0.625$, $62\\%=0.62$, $0.\\dot6=0.666\\dots$",
     "parts": [
      {"l": "a", "q": "$0.6,\\ \\tfrac58,\\ 62\\%,\\ 0.\\dot6$", "t": "choice", "opts": ["0.6, 62%, 5/8, 0.6̇", "0.6, 5/8, 62%, 0.6̇", "0.6̇, 5/8, 62%, 0.6", "62%, 0.6, 5/8, 0.6̇"], "a": 0, "show": "0.6,\\ 62\\%,\\ \\tfrac58,\\ 0.\\dot6"},
      {"l": "b", "q": "$-3,\\ 0.5,\\ -\\tfrac12,\\ -2.8,\\ 0$", "t": "choice", "opts": ["−2.8, −3, −1/2, 0, 0.5", "−3, −2.8, −1/2, 0, 0.5", "−1/2, −2.8, −3, 0, 0.5", "0, −1/2, 0.5, −2.8, −3"], "a": 1, "show": "-3,\\ -2.8,\\ -\\tfrac12,\\ 0,\\ 0.5"}]},
    {"stem": "Write one of the symbols $=$, $<$ or $>$ between each pair.", "calc": False, "hint": "Work out both sides. $(-2)^3=-8$ and $-2^3=-(2^3)=-8$.",
     "parts": [
      {"l": "a", "q": "$2^3\\ \\square\\ 3^2$", **choice(["<", "=", ">"], 0, "<")},
      {"l": "b", "q": "$0.\\dot3\\ \\square\\ \\tfrac13$", **choice(["<", "=", ">"], 1, "=")},
      {"l": "c", "q": "$(-2)^3\\ \\square\\ -2^3$", **choice(["<", "=", ">"], 1, "=")},
      {"l": "d", "q": "$\\tfrac47\\ \\square\\ 0.57$", **choice(["<", "=", ">"], 2, ">"), "hint": "$\\tfrac47=0.5714\\dots$"}]},
    {"stem": "Work out", "calc": False, "hint": "Brackets, then indices, then $\\times\\ \\div$, then $+\\ -$. Take care with signs.",
     "parts": [
      {"l": "a", "q": "$5-3\\times(-4)$", "t": "num", "a": "17", "show": "17"},
      {"l": "b", "q": "$(-6)^2\\div(2-5)$", "t": "num", "a": "-12", "show": "-12"},
      {"l": "c", "q": "$2+3\\times4^2-10$", "t": "num", "a": "40", "show": "40"}]},
    {"stem": None, "calc": False, "hint": "Try the brackets in different places. Which pair makes the first part 10?",
     "parts": [{"l": "", "q": "Insert one pair of brackets to make $6+4\\times5-2=48$ correct.", "t": "choice",
                "opts": ["6 + (4 × 5) − 2", "(6 + 4) × 5 − 2", "6 + 4 × (5 − 2)", "(6 + 4 × 5) − 2"], "a": 1, "show": "(6+4)\\times5-2=48"}]},
    {"stem": None, "calc": False, "hint": "Start at $-7$, add 12, then subtract 15.",
     "parts": [{"l": "", "q": "The temperature at midnight was $-7\\,^\\circ$C. By noon it had risen by $12\\,^\\circ$C. By evening it had fallen by $15\\,^\\circ$C from the noon temperature. Find the evening temperature.",
                "t": "num", "a": "-10", "show": "-10\\,^\\circ\\text{C}", "web": "Type the number without the units."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": None, "calc": False, "hint": "(a) Two digits recur, so use $100x-x$. (b) $0.3\\dot2\\dot4=\\tfrac3{10}+\\tfrac1{10}\\times0.\\dot2\\dot4$.",
     "parts": [
      {"l": "a", "q": "Write $0.\\dot2\\dot4$ as a fraction in its simplest form.", "t": "num", "a": "8/33", "exact": True, **S, "show": "\\tfrac{24}{99}=\\tfrac8{33}", "marks": 2},
      {"l": "b", "q": "Hence write $0.3\\dot2\\dot4$ as a fraction in its simplest form.", "t": "num", "a": "107/330", "exact": True, **S, "show": "\\tfrac3{10}+\\tfrac8{330}=\\tfrac{107}{330}", "marks": 2}]},
    {"stem": None, "calc": False, "hint": "Multiply first: $1\\tfrac23\\times\\tfrac3{10}=\\tfrac53\\times\\tfrac3{10}$. Then add $2\\tfrac14$.", "web": FR,
     "parts": [{"l": "", "q": "Without using a calculator, work out $2\\tfrac14+1\\tfrac23\\times\\tfrac3{10}$. Give your answer as a mixed number.", "t": "num", "a": "11/4", "exact": True, **S,
                "show": "\\tfrac94+\\tfrac12=2\\tfrac34", "marks": 3}]},
    {"stem": None, "calc": False, "hint": "The 42 litres used are $\\tfrac35-\\tfrac14$ of the tank.",
     "parts": [{"l": "", "q": "A water tank is $\\tfrac35$ full. After 42 litres are used, it is $\\tfrac14$ full. Find the capacity of the tank.", "t": "num", "a": "120",
                "show": "\\tfrac35-\\tfrac14=\\tfrac7{20}\\text{ of the tank is }42\\text{ L; capacity }120\\text{ L}", "marks": 3, "chk": 42 / (3 / 5 - 1 / 4)}]},
    {"stem": None, "calc": False, "hint": "Compare to 4 decimal places: $\\tfrac37=0.4285\\dots$, $0.\\dot42\\dot8=0.4284\\dots$, $42.9\\%=0.429$.",
     "parts": [{"l": "", "q": "Write these in order of size, smallest first: $\\ \\tfrac37,\\ \\ 0.428,\\ \\ 0.\\dot42\\dot8,\\ \\ 42.9\\%$", "t": "choice", "marks": 2,
                "opts": ["0.428, 0.4̇28̇, 3/7, 42.9%", "0.428, 3/7, 0.4̇28̇, 42.9%", "3/7, 0.428, 0.4̇28̇, 42.9%", "0.4̇28̇, 0.428, 42.9%, 3/7"], "a": 0,
                "show": "0.428,\\ 0.\\dot42\\dot8,\\ \\tfrac37,\\ 42.9\\%"}]}]}]},
# ================================================================ 4
{
 "id": "4", "file": "booklets/04-estimation-and-limits-of-accuracy.js", "pdf": "pdfs/0580-04-estimation-and-limits-of-accuracy.pdf", "name": "Estimation and limits of accuracy",
 "keys": ["x2", "pow", "sqrt", "frac", "pi", "br", "ge"],
 "sections": [
  {"id": "rounding", "tab": "Rounding", "title": "Rounding and estimating",
   "note": {"text": "To round to significant figures (s.f.), start counting at the first non-zero digit. Zeros at the end of a decimal can be significant: 39.0 to 1 d.p. keeps its zero. "
                    "To estimate, round every number to 1 significant figure, then calculate."},
   "examples": [{"q": "Estimate $\\dfrac{58.7\\times4.12}{0.193}$.",
     "rows": [["\\approx\\dfrac{60\\times4}{0.2}", "each number to 1 s.f."], ["=\\dfrac{240}{0.2}=1200", "dividing by 0.2 is multiplying by 5"]]}],
   "qs": [
    {"stem": "Round", "calc": False, "web": "Type numbers without spaces, e.g. 278000.", "hint": "Look at the digit after the last one you keep: 5 or more rounds up. Keep zeros that show the place value or the accuracy.",
     "parts": [
      {"l": "a", "q": "5764 to the nearest thousand", "t": "num", "a": "6000", "show": "6000", "form": {"re": "^6,?000$", "msg": "Round to the nearest thousand."}},
      {"l": "b", "q": "38.96 to 1 decimal place", "t": "num", "a": "39.0", "show": "39.0", "form": {"re": "^39\\.0$", "msg": "Nearly: to 1 decimal place, write 39.0, not 39."}},
      {"l": "c", "q": "0.004 975 3 to 2 significant figures", "t": "num", "a": "0.0050", "show": "0.0050", "form": {"re": "^0\\.0050$", "msg": "Nearly: to 2 s.f. the zero at the end is significant, so write 0.0050."}},
      {"l": "d", "q": "278 452 to 3 significant figures", "t": "num", "a": "278000", "show": "278\\,000", "form": {"re": "^278,?000$", "msg": "Give 3 significant figures, then zeros to keep the place value."}}]},
    {"stem": "By rounding each number to 1 significant figure, estimate the value of", "calc": False, "hint": "Round each number to 1 s.f. first (e.g. 9.79 → 10, 0.765 → 0.8), then work it out.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{41.3}{9.79\\times0.765}$", "t": "num", "a": "5", "show": "\\dfrac{40}{10\\times0.8}=5"},
      {"l": "b", "q": "$\\dfrac{6.12\\times39.8}{0.198}$", "t": "num", "a": "1200", "show": "\\dfrac{6\\times40}{0.2}=1200"},
      {"l": "c", "q": "$\\sqrt{48.7+51.6}$", "t": "num", "a": "10", "show": "\\sqrt{100}=10"},
      {"l": "d", "q": "$297^2$", "t": "num", "a": "90000", "show": "300^2=90\\,000"}]},
    {"stem": "Work out, giving your answers correct to 3 significant figures.", "calc": True, "hint": "Put brackets round the top and the bottom (or use the fraction key), and round only at the end.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{\\sqrt{12.4^2-5.7^2}}{3.1}$", "t": "num", "a": "3.55", "show": "3.55", "chk": sqrt(12.4 ** 2 - 5.7 ** 2) / 3.1, "tol": 0.005},
      {"l": "b", "q": "$\\dfrac{2.3+4.15}{1.7^2-0.84}$", "t": "num", "a": "3.15", "show": "3.15", "chk": (2.3 + 4.15) / (1.7 ** 2 - 0.84), "tol": 0.005}]}]},
  {"id": "bounds", "tab": "Bounds", "title": "Upper and lower bounds",
   "note": {"text": "7.4 to 1 d.p. means $7.35\\leqslant x<7.45$: the bounds are half a unit either side. "
                    "For the greatest value of $a+b$ or $ab$, use both upper bounds. For the greatest value of $a-b$ or $\\tfrac ab$, use upper $a$ and lower $b$."},
   "examples": [{"q": "$p=20$ and $q=4$, each to the nearest whole number. Find the upper bound of $\\tfrac pq$.",
     "rows": [["19.5\\leqslant p<20.5,\\quad 3.5\\leqslant q<4.5", "half a unit either side"], ["\\text{upper bound}=\\dfrac{20.5}{3.5}=5.86\\ (3\\text{ s.f.})", "biggest top, smallest bottom"]]}],
   "qs": [
    {"stem": "Write down the lower and upper bounds of", "calc": False, "hint": "Halve the unit it is rounded to, then go that far below and above.",
     "parts": [
      {"l": "a", "q": "64 cm, to the nearest cm", **bounds("63.5", "64.5", unit="cm")},
      {"l": "b", "q": "3.7 kg, to 1 decimal place", **bounds("3.65", "3.75", unit="kg")},
      {"l": "c", "q": "2400 m, to the nearest 100 m", **bounds("2350", "2450", unit="m")},
      {"l": "d", "q": "0.36, to 2 significant figures", **bounds("0.355", "0.365")}]},
    {"stem": None, "calc": False, "hint": "Lower bound $\\leqslant l<$ upper bound.", "web": "Type it like 13.5 <= l < 14.5.",
     "parts": [{"l": "", "q": "The length, $l$ cm, of a pencil is 14 cm, correct to the nearest centimetre. Write this as an inequality.", "t": "ineq", "a": "13.5<=l<14.5", "vars": ["l"], "show": "13.5\\leqslant l<14.5"}]},
    {"stem": "A rectangle measures 12 cm by 8 cm, each correct to the nearest centimetre. Find", "calc": False, "hint": "The bounds of the sides are 11.5 to 12.5 and 7.5 to 8.5.",
     "parts": [
      {"l": "a", "q": "the upper bound of the perimeter", "t": "num", "a": "42", "show": "42\\text{ cm}", "chk": 2 * (12.5 + 8.5)},
      {"l": "b", "q": "the lower bound of the area", "t": "num", "a": "86.25", "show": "86.25\\text{ cm}^2", "chk": 11.5 * 7.5}]},
    {"stem": "$a=6$ and $b=2$, each correct to the nearest whole number. Find", "calc": False, "hint": "To make a subtraction big, take the biggest $a$ and the smallest $b$. To make a division small, take the smallest top and the biggest bottom.",
     "parts": [
      {"l": "a", "q": "the upper bound of $a-b$", "t": "num", "a": "5", "show": "6.5-1.5=5", "chk": 6.5 - 1.5},
      {"l": "b", "q": "the lower bound of $\\dfrac ab$", "t": "num", "a": "2.2", "show": "\\dfrac{5.5}{2.5}=2.2", "chk": 5.5 / 2.5}]},
    {"stem": "A distance of 120 m is measured correct to the nearest 10 m. The time taken to run it is 15.4 s, correct to 1 decimal place.", "calc": True,
     "hint": "Speed = distance ÷ time. Distance: 115 to 125. Time: 15.35 to 15.45. Lower speed: smallest distance ÷ largest time.",
     "parts": [{"l": "", "q": "Find the lower and upper bounds of the average speed.", **bounds("7.44", "8.14", unit="m/s"), "chk": [115 / 15.45, 125 / 15.35], "tol": 0.005,
                "show": "\\text{lower }\\tfrac{115}{15.45}=7.44\\text{ m/s},\\ \\text{upper }\\tfrac{125}{15.35}=8.14\\text{ m/s}", "web": "Give each correct to 3 s.f."}]}]},
  {"id": "calculator", "tab": "Using a calculator", "title": "Using a calculator",
   "note": {"text": "Do not round in the middle of a calculation. In time, 3.25 hours means 3 hours 15 minutes, because 0.25 of an hour is 15 minutes. In money, a display of 4.8 means \\$4.80."},
   "examples": [{"q": "Write 1.4 hours in hours and minutes.",
     "rows": [["0.4\\times60=24", "change the decimal part to minutes"], ["1.4\\text{ h}=1\\text{ h }24\\text{ min}", ""]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "Multiply the decimal part of an hour by 60 to get minutes, or divide minutes by 60 to get a decimal of an hour.",
     "parts": [
      {"l": "a", "q": "Write 3.25 hours in hours and minutes.", **hm(3, 15)},
      {"l": "b", "q": "Write 2 hours 40 minutes in hours.", "t": "num", "a": "8/3", "show": "2.\\dot6\\text{ h}", "web": "Type it as a fraction or to 3 s.f."},
      {"l": "c", "q": "A calculator shows 4.8 for a cost in dollars. Write the cost.", "t": "num", "a": "4.80", "show": "\\$4.80", "form": {"re": "^4\\.80$", "msg": "Money needs two decimal places: write 4.80."}, "web": "Type the amount, e.g. 2.50."},
      {"l": "d", "q": "Work out $4\\times3$ hours 45 minutes, in hours.", "t": "num", "a": "15", "show": "15\\text{ hours}"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "The radius of a circle is 6.4 cm, correct to 1 decimal place.", "calc": True, "hint": "Area $=\\pi r^2$. Use the upper bound of the radius.",
     "parts": [
      {"l": "a", "q": "Write down the lower and upper bounds of the radius.", **bounds("6.35", "6.45", unit="cm"), "marks": 2},
      {"l": "b", "q": "Find the upper bound of the area of the circle.", "t": "num", "a": "131", "show": "131\\text{ cm}^2", "marks": 2, "chk": pi * 6.45 ** 2, "tol": 0.5}]},
    {"stem": None, "calc": False, "hint": "Round to 1 s.f.: 20, 3 and 0.5.",
     "parts": [{"l": "", "q": "By rounding each number to 1 significant figure, estimate $\\dfrac{19.6\\times3.02}{0.509}$. Show your working.", "t": "num", "a": "120", "show": "\\dfrac{20\\times3}{0.5}=120", "marks": 2}]},
    {"stem": None, "calc": True, "hint": "Fuel consumption = distance ÷ fuel. For the lower bound, use the smallest distance and the largest amount of fuel.",
     "parts": [{"l": "", "q": "A car travels 250 km, correct to the nearest 10 km. It uses 18 litres of fuel, correct to the nearest litre. Find the lower bound of the fuel consumption in kilometres per litre.",
                "t": "num", "a": "13.2", "show": "\\dfrac{245}{18.5}=13.2\\text{ km/l}", "marks": 3, "chk": 245 / 18.5, "tol": 0.05}]},
    {"stem": "The area of a square is $50\\text{ cm}^2$, correct to the nearest square centimetre.", "calc": True, "hint": "The area is between 49.5 and 50.5. The side is the square root of the area.",
     "parts": [
      {"l": "a", "q": "Find the upper bound of the length of a side.", "t": "num", "a": "7.11", "show": "\\sqrt{50.5}=7.11\\text{ cm}", "marks": 2, "chk": sqrt(50.5), "tol": 0.005},
      {"l": "b", "q": "Find the lower bound of the perimeter.", "t": "num", "a": "28.1", "show": "4\\sqrt{49.5}=28.1\\text{ cm}", "marks": 2, "chk": 4 * sqrt(49.5), "tol": 0.05}]}]}]},
]
