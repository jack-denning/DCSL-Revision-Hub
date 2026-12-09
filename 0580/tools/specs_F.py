r"""0580 Foundations F1-F7: the Year 9 skills that 0580 builds on. New booklets (no department PDF),
so the printable PDF is made from the same spec by tools/build_foundations.py.

Each booklet: 2-3 short sections (key idea, one worked example, questions) and Exam style.
Keep to plain parts here (num, list, expr, ineq, fill, choice, points): the PDF builder lists choice
options in brackets, and 'self' parts are not used.
"""
from common import choice

LIST = "Type all the answers, separated by commas."
FR = "Type a fraction like 3/4."
PC = "Type the percentage without the % sign."
DEG = "Type the angle without the ° sign."
S = {"simplest": True}

BOOKLETS = [
# ================================================================ F1
{
 "id": "F1", "slug": "number-skills", "file": "booklets/F1-number-skills.js", "pdf": "pdfs/0580-F1-number-skills.pdf", "name": "Number skills",
 "keys": ["x2", "sqrt", "frac", "br"],
 "sections": [
  {"id": "negatives", "tab": "Negatives and BIDMAS", "title": "Negative numbers and the order of operations",
   "note": {"text": "Adding a negative is the same as subtracting: $5+(-3)=2$. Subtracting a negative is the same as adding: $5-(-3)=8$. "
                    "Multiplying or dividing: same signs give a positive, different signs give a negative. "
                    "Order of operations: brackets, indices, then $\\times$ and $\\div$, then $+$ and $-$."},
   "examples": [{"q": "Work out $10-3\\times(2-6)$.",
     "rows": [["2-6=-4", "brackets first"], ["3\\times(-4)=-12", "then multiply"], ["10-(-12)=22", "subtracting a negative is adding"]]}],
   "qs": [
    {"stem": "Work out", "calc": False, "hint": "Change $-(-a)$ into $+a$. For $\\times$ and $\\div$, work out the sign first: two negatives make a positive.",
     "parts": [
      {"l": "a", "q": "$-4+9$", "t": "num", "a": "5", "show": "5"},
      {"l": "b", "q": "$-3-8$", "t": "num", "a": "-11", "show": "-11"},
      {"l": "c", "q": "$7-(-5)$", "t": "num", "a": "12", "show": "12"},
      {"l": "d", "q": "$-6\\times-4$", "t": "num", "a": "24", "show": "24"},
      {"l": "e", "q": "$-36\\div9$", "t": "num", "a": "-4", "show": "-4"},
      {"l": "f", "q": "$(-2)^3$", "t": "num", "a": "-8", "show": "-8"}]},
    {"stem": "Work out", "calc": False, "hint": "Brackets, then powers, then $\\times\\ \\div$, then $+\\ -$.",
     "parts": [
      {"l": "a", "q": "$4+5\\times2$", "t": "num", "a": "14", "show": "14"},
      {"l": "b", "q": "$(4+5)\\times2$", "t": "num", "a": "18", "show": "18"},
      {"l": "c", "q": "$20-3^2\\times2$", "t": "num", "a": "2", "show": "2"},
      {"l": "d", "q": "$\\dfrac{18-4}{9-2}$", "t": "num", "a": "2", "show": "2"}]}]},
  {"id": "rounding", "tab": "Rounding", "title": "Rounding and estimating",
   "note": {"text": "To round, look at the next digit: 5 or more rounds up. Decimal places (d.p.) count after the decimal point. Significant figures (s.f.) count from the first non-zero digit. "
                    "To estimate, round every number to 1 significant figure."},
   "examples": [{"q": "Round 0.04682 to 2 significant figures, and 7.3951 to 2 decimal places.",
     "rows": [["0.04682\\approx0.047", "the first significant figure is the 4"], ["7.3951\\approx7.40", "keep the zero: 2 d.p. means two digits after the point"]]}],
   "qs": [
    {"stem": "Round", "calc": False, "hint": "Count the places (or significant figures), then look at the next digit.",
     "parts": [
      {"l": "a", "q": "3.476 to 1 decimal place", "t": "num", "a": "3.5", "show": "3.5", "form": {"re": "^3\\.5$", "msg": "Give exactly 1 decimal place."}},
      {"l": "b", "q": "12.0951 to 2 decimal places", "t": "num", "a": "12.10", "show": "12.10", "form": {"re": "^12\\.10$", "msg": "Nearly: 2 d.p. keeps the zero, so write 12.10."}},
      {"l": "c", "q": "4876 to 2 significant figures", "t": "num", "a": "4900", "show": "4900"},
      {"l": "d", "q": "0.008314 to 1 significant figure", "t": "num", "a": "0.008", "show": "0.008"}]},
    {"stem": "Estimate, by rounding each number to 1 significant figure.", "calc": False, "hint": "Round first, then work out the easier calculation.",
     "parts": [
      {"l": "a", "q": "$38.2\\times5.9$", "t": "num", "a": "240", "show": "40\\times6=240"},
      {"l": "b", "q": "$\\dfrac{612}{19.7}$", "t": "num", "a": "30", "show": "\\tfrac{600}{20}=30"},
      {"l": "c", "q": "$\\dfrac{4.87\\times21.3}{0.52}$", "t": "num", "a": "200", "show": "\\tfrac{5\\times20}{0.5}=200"}]}]},
  {"id": "factors", "tab": "Factors and multiples", "title": "Factors, multiples and primes",
   "note": {"text": "A factor divides a number exactly; a multiple is in its times table. A prime number has exactly two factors, 1 and itself (1 is not prime). "
                    "Square numbers: 1, 4, 9, 16, 25, … Cube numbers: 1, 8, 27, 64, 125, …"},
   "examples": [{"q": "List the factors of 18, and the first four multiples of 6.",
     "rows": [["1,\\ 2,\\ 3,\\ 6,\\ 9,\\ 18", "work in pairs: $1\\times18$, $2\\times9$, $3\\times6$"], ["6,\\ 12,\\ 18,\\ 24", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "web": LIST, "hint": "Find factors in pairs that multiply to the number. A prime has no factors except 1 and itself.",
     "parts": [
      {"l": "a", "q": "List all the factors of 24.", "t": "list", "noX": True, "a": ["1", "2", "3", "4", "6", "8", "12", "24"], "show": "1, 2, 3, 4, 6, 8, 12, 24"},
      {"l": "b", "q": "List the prime numbers between 20 and 40.", "t": "list", "noX": True, "a": ["23", "29", "31", "37"], "show": "23, 29, 31, 37"},
      {"l": "c", "q": "Which number is a multiple of 7 and a square number, and is less than 100?", "t": "num", "a": "49", "show": "49"},
      {"l": "d", "q": "Work out $\\sqrt{81}+2^3$.", "t": "num", "a": "17", "show": "9+8=17"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "These questions use the skills in this booklet the way 0580 questions do. Marks are in brackets."},
   "examples": [],
   "qs": [
    {"stem": "At 6 a.m. the temperature was $-5\\,^\\circ$C. By noon it was $8\\,^\\circ$C.", "calc": False, "hint": "The rise is $8-(-5)$. For (b), $8-11$.",
     "parts": [
      {"l": "a", "q": "By how many degrees did the temperature rise?", "t": "num", "a": "13", "show": "13\\,^\\circ\\text{C}", "marks": 1},
      {"l": "b", "q": "By midnight it had fallen by 11 degrees from noon. Find the temperature at midnight.", "t": "num", "a": "-3", "show": "-3\\,^\\circ\\text{C}", "marks": 1}]},
    {"stem": None, "calc": True, "hint": "Put brackets round the top and the bottom, or use the fraction key. Give the full display first, then round.",
     "parts": [
      {"l": "a", "q": "Work out $\\dfrac{14.6+3.8^2}{2.1\\times4.5}$. Give your answer correct to 2 decimal places.", "t": "num", "a": "3.07", "show": "3.07", "marks": 2, "chk": (14.6 + 3.8 ** 2) / (2.1 * 4.5), "tol": 0.005},
      {"l": "b", "q": "Write your answer to part (a) correct to 1 significant figure.", "t": "num", "a": "3", "show": "3", "marks": 1}]},
    {"stem": None, "calc": False, "hint": "Insert the brackets so that the part worked out first gives the target.",
     "parts": [{"l": "", "q": "Insert one pair of brackets to make $3+4\\times5-1=19$ true.", **choice(["(3 + 4) × 5 − 1", "3 + 4 × (5 − 1)", "3 + (4 × 5) − 1", "(3 + 4 × 5) − 1"], 1, "3+4\\times(5-1)=19"), "marks": 1}]}]}]},
# ================================================================ F2
{
 "id": "F2", "slug": "fractions-decimals-and-percentages", "file": "booklets/F2-fractions-decimals-and-percentages.js", "pdf": "pdfs/0580-F2-fractions-decimals-and-percentages.pdf", "name": "Fractions, decimals and percentages",
 "keys": ["frac", "br"],
 "sections": [
  {"id": "fractions", "tab": "Fractions", "title": "Working with fractions",
   "note": {"text": "Simplify by dividing the top and bottom by the same number. To add or subtract, use a common denominator. To multiply, multiply the tops and the bottoms. "
                    "To find a fraction of an amount, divide by the bottom and multiply by the top."},
   "examples": [{"q": "Work out $\\tfrac23+\\tfrac14$, and find $\\tfrac35$ of 40.",
     "rows": [["\\tfrac8{12}+\\tfrac3{12}=\\tfrac{11}{12}", "common denominator 12"], ["40\\div5\\times3=24", "divide by the bottom, multiply by the top"]]}],
   "qs": [
    {"stem": "Work out, giving each answer in its simplest form.", "calc": False, "web": FR, "hint": "Use a common denominator to add or subtract. To multiply, multiply straight across, then simplify.",
     "parts": [
      {"l": "a", "q": "Simplify $\\tfrac{18}{24}$.", "t": "num", "a": "3/4", **S, "show": "\\tfrac34"},
      {"l": "b", "q": "$\\tfrac25+\\tfrac13$", "t": "num", "a": "11/15", **S, "show": "\\tfrac{11}{15}"},
      {"l": "c", "q": "$\\tfrac56-\\tfrac14$", "t": "num", "a": "7/12", **S, "show": "\\tfrac7{12}"},
      {"l": "d", "q": "$\\tfrac34\\times\\tfrac25$", "t": "num", "a": "3/10", **S, "show": "\\tfrac3{10}"}]},
    {"stem": None, "calc": False, "hint": "Divide by the denominator, then multiply by the numerator.",
     "parts": [
      {"l": "a", "q": "Find $\\tfrac34$ of 60.", "t": "num", "a": "45", "show": "45"},
      {"l": "b", "q": "Find $\\tfrac27$ of 84 kg.", "t": "num", "a": "24", "show": "24\\text{ kg}"}]}]},
  {"id": "convert", "tab": "Converting", "title": "Fractions, decimals and percentages",
   "note": {"text": "Percent means out of 100: $35\\%=\\tfrac{35}{100}=0.35$. To change a fraction to a decimal, divide the top by the bottom. Learn: $\\tfrac12=0.5=50\\%$, $\\tfrac14=0.25=25\\%$, $\\tfrac15=0.2=20\\%$, $\\tfrac1{10}=0.1=10\\%$."},
   "examples": [{"q": "Write $\\tfrac38$ as a decimal and as a percentage.",
     "rows": [["3\\div8=0.375", ""], ["0.375\\times100=37.5\\%", "multiply by 100 for a percentage"]]}],
   "qs": [
    {"stem": "Copy and complete.", "calc": False, "hint": "Fraction → decimal: divide. Decimal → percentage: × 100. Percentage → fraction: put it over 100 and simplify.",
     "parts": [
      {"l": "a", "q": "$\\tfrac{7}{20}$ as a decimal", "t": "num", "a": "0.35", "show": "0.35"},
      {"l": "b", "q": "0.06 as a percentage", "t": "num", "a": "6", "show": "6\\%", "web": PC},
      {"l": "c", "q": "45% as a fraction in its simplest form", "t": "num", "a": "9/20", **S, "show": "\\tfrac9{20}", "web": FR},
      {"l": "d", "q": "$\\tfrac58$ as a percentage", "t": "num", "a": "62.5", "show": "62.5\\%", "web": PC}]},
    {"stem": None, "calc": False, "hint": "Change them all to decimals to compare.",
     "parts": [{"l": "", "q": "Write in order, smallest first: $\\ 0.7,\\ \\tfrac23,\\ 72\\%,\\ \\tfrac34$",
                **choice(["2/3, 0.7, 72%, 3/4", "0.7, 2/3, 72%, 3/4", "2/3, 72%, 0.7, 3/4", "72%, 0.7, 3/4, 2/3"], 0, "\\tfrac23,\\ 0.7,\\ 72\\%,\\ \\tfrac34")}]}]},
  {"id": "percentages", "tab": "Percentages", "title": "Percentages of amounts",
   "note": {"text": "Without a calculator, build percentages from 10% and 1%. With a calculator, use a decimal: 17% of 300 is $0.17\\times300$. "
                    "To write one number as a percentage of another, divide and multiply by 100."},
   "examples": [{"q": "Find 35% of 80 without a calculator.",
     "rows": [["10\\%=8,\\quad 5\\%=4", ""], ["35\\%=3\\times8+4=28", "30% + 5%"]]}],
   "qs": [
    {"stem": "Find", "calc": False, "hint": "Find 10% (divide by 10) and 1% (divide by 100), then build up.",
     "parts": [
      {"l": "a", "q": "20% of 45", "t": "num", "a": "9", "show": "9"},
      {"l": "b", "q": "15% of 240", "t": "num", "a": "36", "show": "36"},
      {"l": "c", "q": "4% of 350", "t": "num", "a": "14", "show": "14"}]},
    {"stem": None, "calc": True, "hint": "Divide the part by the whole, then multiply by 100.", "web": PC,
     "parts": [
      {"l": "a", "q": "Write 27 as a percentage of 60.", "t": "num", "a": "45", "show": "45\\%"},
      {"l": "b", "q": "A test is out of 80. Lena scores 58. Find her percentage score.", "t": "num", "a": "72.5", "show": "72.5\\%"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "These questions use the skills in this booklet the way 0580 questions do. Marks are in brackets."},
   "examples": [],
   "qs": [
    {"stem": "A school has 840 students. $\\tfrac38$ of them walk to school and 25% come by bus. The rest come by car.", "calc": False,
     "hint": "Find $\\tfrac38$ of 840 and 25% of 840, then subtract both from 840.",
     "parts": [
      {"l": "a", "q": "How many students walk?", "t": "num", "a": "315", "show": "315", "marks": 2},
      {"l": "b", "q": "How many students come by car?", "t": "num", "a": "315", "show": "840-315-210=315", "marks": 2},
      {"l": "c", "q": "What fraction of the students come by bus? Give it in its simplest form.", "t": "num", "a": "1/4", **S, "show": "\\tfrac14", "marks": 1, "web": FR}]},
    {"stem": None, "calc": False, "hint": "Write each as a fraction over 10 or a decimal.",
     "parts": [{"l": "", "q": "Work out $\\tfrac{3}{5}+0.25$, giving your answer as a fraction in its simplest form.", "t": "num", "a": "17/20", **S, "show": "\\tfrac{17}{20}", "marks": 2, "web": FR}]}]}]},
# ================================================================ F3
{
 "id": "F3", "slug": "algebra-basics", "file": "booklets/F3-algebra-basics.js", "pdf": "pdfs/0580-F3-algebra-basics.pdf", "name": "Algebra basics",
 "keys": ["x2", "pow", "frac", "br"],
 "sections": [
  {"id": "simplify", "tab": "Simplifying", "title": "Simplifying and substituting",
   "note": {"text": "Collect like terms: $3x+5x=8x$, but $3x+5y$ cannot be simplified. $ab$ means $a\\times b$, and $x^2$ means $x\\times x$. "
                    "To substitute, replace each letter by its value, in brackets if it is negative."},
   "examples": [{"q": "Simplify $4a+3b-a+5b$, then find its value when $a=2$ and $b=-1$.",
     "rows": [["3a+8b", "collect the $a$ terms and the $b$ terms"], ["3(2)+8(-1)=6-8=-2", "substitute"]]}],
   "qs": [
    {"stem": "Simplify", "calc": False, "hint": "Collect each kind of term separately. Multiply the numbers, then the letters.",
     "parts": [
      {"l": "a", "q": "$5x+2y-3x+y$", "t": "expr", "a": "2x+3y", "vars": ["x", "y"], "show": "2x+3y"},
      {"l": "b", "q": "$4a\\times3b$", "t": "expr", "a": "12ab", "vars": ["a", "b"], "show": "12ab"},
      {"l": "c", "q": "$x^2+3x-2x^2+x$", "t": "expr", "a": "4x-x^2", "show": "4x-x^2"},
      {"l": "d", "q": "$12x^2\\div4x$", "t": "expr", "a": "3x", "show": "3x"}]},
    {"stem": "$p=3$, $q=-2$ and $r=5$. Find the value of", "calc": False, "hint": "Put each value in brackets. $q^2=(-2)^2=4$.",
     "parts": [
      {"l": "a", "q": "$2p+r$", "t": "num", "a": "11", "show": "11"},
      {"l": "b", "q": "$pq$", "t": "num", "a": "-6", "show": "-6"},
      {"l": "c", "q": "$q^2+r$", "t": "num", "a": "9", "show": "9"},
      {"l": "d", "q": "$\\dfrac{r-q}{p+4}$", "t": "num", "a": "1", "show": "1"}]}]},
  {"id": "brackets", "tab": "Brackets", "title": "Expanding and factorising",
   "note": {"text": "To expand, multiply each term inside the bracket by the term outside: $3(x-4)=3x-12$. To factorise, take out the highest common factor: $6x+9=3(2x+3)$."},
   "examples": [{"q": "Expand and simplify $4(x+2)-3(x-1)$.",
     "rows": [["4x+8-3x+3", "$-3\\times-1=+3$"], ["x+11", "collect like terms"]]}],
   "qs": [
    {"stem": "Expand and simplify", "calc": False, "hint": "Multiply every term inside by the number outside. Take care with a negative outside.",
     "parts": [
      {"l": "a", "q": "$5(2x-3)$", "t": "expr", "a": "10x-15", "show": "10x-15"},
      {"l": "b", "q": "$x(x+7)$", "t": "expr", "a": "x^2+7x", "show": "x^2+7x"},
      {"l": "c", "q": "$2(3x+1)+4(x-2)$", "t": "expr", "a": "10x-6", "show": "10x-6"},
      {"l": "d", "q": "$6(x+1)-2(x-5)$", "t": "expr", "a": "4x+16", "show": "4x+16"}]},
    {"stem": "Factorise fully.", "calc": False, "hint": "Find the highest common factor of every term, including letters.",
     "parts": [
      {"l": "a", "q": "$8x+12$", "t": "expr", "a": "4(2x+3)", "show": "4(2x+3)", "form": {"re": "^4\\(", "msg": "Right, but not fully factorised: take out 4."}},
      {"l": "b", "q": "$x^2-5x$", "t": "expr", "a": "x(x-5)", "show": "x(x-5)", "form": {"re": "^x\\(", "msg": "Take out the common factor $x$."}},
      {"l": "c", "q": "$6x^2+15x$", "t": "expr", "a": "3x(2x+5)", "show": "3x(2x+5)", "form": {"re": "^3x\\(", "msg": "Right, but not fully factorised: take out $3x$."}}]}]},
  {"id": "indices", "tab": "Index laws", "title": "Simple index laws",
   "note": {"text": "When multiplying, add the powers: $x^3\\times x^4=x^7$. When dividing, subtract the powers: $x^6\\div x^2=x^4$. A power of a power: multiply, $(x^2)^3=x^6$."},
   "examples": [{"q": "Simplify $2x^3\\times5x^2$.",
     "rows": [["2\\times5=10,\\quad x^3\\times x^2=x^5", "numbers, then powers"], ["10x^5", ""]]}],
   "qs": [
    {"stem": "Simplify", "calc": False, "web": "Type powers like x^7.", "hint": "Multiply: add the powers. Divide: subtract. Bracket: multiply.",
     "parts": [
      {"l": "a", "q": "$x^5\\times x^3$", "t": "expr", "a": "x^8", "show": "x^8"},
      {"l": "b", "q": "$y^9\\div y^4$", "t": "expr", "a": "y^5", "vars": ["y"], "show": "y^5"},
      {"l": "c", "q": "$(a^3)^4$", "t": "expr", "a": "a^12", "vars": ["a"], "show": "a^{12}"},
      {"l": "d", "q": "$3x^2\\times4x^5$", "t": "expr", "a": "12x^7", "show": "12x^7"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "These questions use the skills in this booklet the way 0580 questions do. Marks are in brackets."},
   "examples": [],
   "qs": [
    {"stem": "A rectangle has length $(2x+3)$ cm and width $x$ cm.", "calc": False, "hint": "Perimeter: add all four sides. Area: length × width, then expand.",
     "parts": [
      {"l": "a", "q": "Write an expression for its perimeter, in its simplest form.", "t": "expr", "a": "6x+6", "show": "6x+6", "marks": 2},
      {"l": "b", "q": "Write an expression for its area, expanded.", "t": "expr", "a": "2x^2+3x", "show": "2x^2+3x", "marks": 1},
      {"l": "c", "q": "Find the area when $x=4$.", "t": "num", "a": "44", "show": "44\\text{ cm}^2", "marks": 1}]},
    {"stem": None, "calc": False, "hint": "Substitute $u=3$, $a=-2$ and $t=5$: $v=3+(-2)(5)$.",
     "parts": [{"l": "", "q": "$v=u+at$. Find $v$ when $u=3$, $a=-2$ and $t=5$.", "t": "num", "a": "-7", "show": "-7", "marks": 2}]}]}]},
# ================================================================ F4
{
 "id": "F4", "slug": "solving-simple-equations", "file": "booklets/F4-solving-simple-equations.js", "pdf": "pdfs/0580-F4-solving-simple-equations.pdf", "name": "Solving simple equations",
 "keys": ["frac", "br"],
 "sections": [
  {"id": "steps", "tab": "One and two steps", "title": "One- and two-step equations",
   "note": {"text": "Do the same to both sides to keep the equation balanced. Undo the operations in reverse order: deal with $+$ and $-$ first, then $\\times$ and $\\div$."},
   "examples": [{"q": "Solve $4x-7=21$.",
     "rows": [["4x=28", "add 7 to both sides"], ["x=7", "divide both sides by 4"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "web": "Type a fraction like 7/2 if you need one.", "hint": "Undo the $+$ or $-$ first, then the $\\times$ or $\\div$.",
     "parts": [
      {"l": "a", "q": "$x+9=4$", "t": "num", "a": "-5", "show": "x=-5"},
      {"l": "b", "q": "$\\dfrac x3=6$", "t": "num", "a": "18", "show": "x=18"},
      {"l": "c", "q": "$5x+2=27$", "t": "num", "a": "5", "show": "x=5"},
      {"l": "d", "q": "$2x-9=-2$", "t": "num", "a": "7/2", "show": "x=\\tfrac72"},
      {"l": "e", "q": "$\\dfrac x4+3=8$", "t": "num", "a": "20", "show": "x=20"}]}]},
  {"id": "both", "tab": "Both sides", "title": "Unknowns on both sides and brackets",
   "note": {"text": "Expand any brackets first. Then collect the $x$ terms on the side with more $x$s, and the numbers on the other side."},
   "examples": [{"q": "Solve $3(x+4)=5x-2$.",
     "rows": [["3x+12=5x-2", "expand"], ["14=2x", "subtract $3x$, add 2"], ["x=7", ""]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "hint": "Expand, then move the $x$ terms to one side and the numbers to the other.",
     "parts": [
      {"l": "a", "q": "$7x-3=4x+9$", "t": "num", "a": "4", "show": "x=4"},
      {"l": "b", "q": "$2(x-5)=8$", "t": "num", "a": "9", "show": "x=9"},
      {"l": "c", "q": "$5(x+1)=3(x+7)$", "t": "num", "a": "8", "show": "x=8"},
      {"l": "d", "q": "$10-x=2x+1$", "t": "num", "a": "3", "show": "x=3"}]}]},
  {"id": "forming", "tab": "Forming equations", "title": "Forming equations",
   "note": {"text": "Use a letter for the unknown, write the information as an equation, then solve it. Check that your answer makes sense in the question."},
   "examples": [{"q": "I think of a number, multiply it by 3 and add 5. The answer is 26. Find the number.",
     "rows": [["3n+5=26", "write the equation"], ["3n=21,\\quad n=7", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Write the equation in words first, then in symbols.",
     "parts": [
      {"l": "a", "q": "I think of a number, double it and subtract 7. The answer is 15. Find the number.", "t": "num", "a": "11", "show": "2n-7=15,\\ n=11"},
      {"l": "b", "q": "The angles of a triangle are $x^\\circ$, $2x^\\circ$ and $60^\\circ$. Find $x$.", "t": "num", "a": "40", "show": "3x+60=180,\\ x=40"},
      {"l": "c", "q": "A pen costs \\$$p$ and a ruler costs \\$2 more than a pen. Together they cost \\$5. Find $p$.", "t": "num", "a": "1.5", "show": "2p+2=5,\\ p=1.50"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "These questions use the skills in this booklet the way 0580 questions do. Marks are in brackets."},
   "examples": [],
   "qs": [
    {"stem": "The perimeter of a rectangle is 46 cm. Its length is $(x+5)$ cm and its width is $x$ cm.", "calc": False, "hint": "$2(x+5)+2x=46$.",
     "parts": [
      {"l": "a", "q": "Find $x$.", "t": "num", "a": "9", "show": "4x+10=46,\\ x=9", "marks": 2},
      {"l": "b", "q": "Find the area of the rectangle, in cm².", "t": "num", "a": "126", "show": "14\\times9=126\\text{ cm}^2", "marks": 1}]},
    {"stem": None, "calc": False, "hint": "Expand both brackets, then collect terms.",
     "parts": [{"l": "", "q": "Solve $4(2x-1)-3(x+2)=5$.", "t": "num", "a": "3", "show": "5x-10=5,\\ x=3", "marks": 3}]}]}]},
# ================================================================ F5
{
 "id": "F5", "slug": "coordinates-and-straight-line-graphs", "file": "booklets/F5-coordinates-and-straight-line-graphs.js", "pdf": "pdfs/0580-F5-coordinates-and-straight-line-graphs.pdf", "name": "Coordinates and straight-line graphs",
 "keys": ["frac", "br"],
 "sections": [
  {"id": "coordinates", "tab": "Coordinates", "title": "Coordinates and midpoints",
   "note": {"text": "Coordinates are written $(x, y)$: across first, then up. The midpoint of two points is halfway along each coordinate: $\\left(\\dfrac{x_1+x_2}2,\\ \\dfrac{y_1+y_2}2\\right)$."},
   "examples": [{"q": "Find the midpoint of $(-2, 5)$ and $(6, 1)$.",
     "rows": [["\\dfrac{-2+6}2=2,\\quad\\dfrac{5+1}2=3", "average each coordinate"], ["(2,\\ 3)", ""]]}],
   "qs": [
    {"stem": "Find the midpoint of", "calc": False, "web": "Type coordinates like (2, 3).", "hint": "Add the two $x$-coordinates and halve; then do the same for $y$.",
     "parts": [
      {"l": "a", "q": "$(2, 4)$ and $(8, 10)$", "t": "point", "a": "(5, 7)", "show": "(5,\\ 7)"},
      {"l": "b", "q": "$(-3, 1)$ and $(5, -7)$", "t": "point", "a": "(1, -3)", "show": "(1,\\ -3)"},
      {"l": "c", "q": "$(0, 0)$ and $(7, 3)$", "t": "point", "a": "(3.5, 1.5)", "show": "(3.5,\\ 1.5)"}]},
    {"stem": "$A$ is $(1, 2)$, $B$ is $(5, 2)$ and $C$ is $(5, 6)$. $ABCD$ is a square.", "calc": False, "hint": "Sketch the points. The square's sides are 4 units long.",
     "parts": [{"l": "", "q": "Find the coordinates of $D$.", "t": "point", "a": "(1, 6)", "show": "(1,\\ 6)", "web": "Type coordinates like (2, 3)."}]}]},
  {"id": "tables", "tab": "Plotting lines", "title": "Plotting straight lines",
   "note": {"text": "To draw $y=2x+1$, make a table of values: choose $x$-values, work out each $y$, then plot the points and join them with a ruled line. "
                    "Lines $x=a$ are vertical; lines $y=b$ are horizontal."},
   "examples": [{"q": "Complete a table of values for $y=3-x$ for $x=0, 1, 2$.",
     "rows": [["x=0:\\ y=3;\\quad x=1:\\ y=2;\\quad x=2:\\ y=1", "substitute each $x$"], ["\\text{plot }(0,3),\\ (1,2),\\ (2,1)\\text{ and join}", ""]]}],
   "qs": [
    {"stem": "Complete the table of values for $y=2x-3$.", "calc": False, "hint": "Substitute each $x$: double it, then subtract 3.",
     "parts": [{"l": "", "q": "", "t": "fill",
                "pieces": [{"tex": "x=-1:\\ y="}, {"s": 0}, {"tex": "\\quad x=0:\\ y="}, {"s": 1}, {"tex": "\\quad x=2:\\ y="}, {"s": 2}, {"tex": "\\quad x=4:\\ y="}, {"s": 3}],
                "slots": [{"a": "-5"}, {"a": "-3"}, {"a": "1"}, {"a": "5"}], "grid": {"head": ["$x$", "$-1$", "$0$", "$2$", "$4$"], "label": "$y$"}, "show": "-5,\\ -3,\\ 1,\\ 5"}]},
    {"stem": None, "calc": False, "hint": "A vertical line has the same $x$ all the way along; a horizontal line has the same $y$.",
     "parts": [
      {"l": "a", "q": "Write down the equation of the vertical line through $(4, -1)$.", "t": "line", "a": "x=4", "show": "x=4", "web": "Type it like x = 2."},
      {"l": "b", "q": "Does the point $(3, 7)$ lie on the line $y=2x+1$?", **choice(["Yes", "No"], 0, "\\text{yes: }2(3)+1=7")}]}]},
  {"id": "gradient", "tab": "Gradient", "title": "Gradient and y = mx + c",
   "note": {"text": "Gradient $=\\dfrac{\\text{change in }y}{\\text{change in }x}$. In $y=mx+c$, $m$ is the gradient and $c$ is where the line crosses the $y$-axis. A line going down from left to right has a negative gradient."},
   "examples": [{"q": "Find the gradient of the line through $(1, 3)$ and $(4, 12)$.",
     "rows": [["\\dfrac{12-3}{4-1}=\\dfrac93=3", "up 9, across 3"]]}],
   "qs": [
    {"stem": None, "calc": False, "web": "Type a fraction like -1/2 if you need one.", "hint": "Change in $y$ ÷ change in $x$. For $y=mx+c$, read off the number in front of $x$ and the number on its own.",
     "parts": [
      {"l": "a", "q": "Find the gradient of the line through $(0, 1)$ and $(2, 7)$.", "t": "num", "a": "3", "show": "3"},
      {"l": "b", "q": "Find the gradient of the line through $(-1, 4)$ and $(3, 2)$.", "t": "num", "a": "-1/2", "show": "-\\tfrac12"},
      {"l": "c", "q": "Write down the gradient and the $y$-intercept of $y=5x-2$.", "t": "fill", "pieces": [{"tex": "m="}, {"s": 0}, {"tex": "\\quad c="}, {"s": 1}], "slots": [{"a": "5"}, {"a": "-2"}], "show": "5;\\ -2"},
      {"l": "d", "q": "Write down the equation of the line with gradient $-2$ that crosses the $y$-axis at 6.", "t": "eqn", "a": "y=-2x+6", "show": "y=-2x+6", "web": "Type it like y = 3x + 1."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "These questions use the skills in this booklet the way 0580 questions do. Marks are in brackets."},
   "examples": [],
   "qs": [
    {"stem": "The line $L$ passes through $(0, -1)$ and $(3, 5)$.", "calc": False, "hint": "Gradient first, then the $y$-intercept is where $x=0$.",
     "parts": [
      {"l": "a", "q": "Find the gradient of $L$.", "t": "num", "a": "2", "show": "2", "marks": 2},
      {"l": "b", "q": "Write down the equation of $L$.", "t": "eqn", "a": "y=2x-1", "show": "y=2x-1", "marks": 1, "web": "Type it like y = 3x + 1."},
      {"l": "c", "q": "Find the coordinates of the point on $L$ where $x=6$.", "t": "point", "a": "(6, 11)", "show": "(6,\\ 11)", "marks": 1, "web": "Type coordinates like (2, 3)."}]}]}]},
# ================================================================ F6
{
 "id": "F6", "slug": "angles-area-and-perimeter", "file": "booklets/F6-angles-area-and-perimeter.js", "pdf": "pdfs/0580-F6-angles-area-and-perimeter.pdf", "name": "Angles, area and perimeter",
 "keys": ["frac", "pi", "br"],
 "sections": [
  {"id": "angles", "tab": "Angle facts", "title": "Angle facts",
   "note": {"text": "Angles on a straight line add up to 180°. Angles around a point add up to 360°. Angles in a triangle add up to 180°. Vertically opposite angles are equal. "
                    "An isosceles triangle has two equal angles; an equilateral triangle has three angles of 60°."},
   "examples": [{"q": "Two angles of a triangle are 48° and 75°. Find the third angle.",
     "rows": [["180-48-75=57^\\circ", "angles in a triangle add up to 180°"]]}],
   "qs": [
    {"stem": "Find the missing angle.", "calc": False, "web": DEG, "hint": "Choose the right total: 180° for a line or a triangle, 360° for a point.",
     "parts": [
      {"l": "a", "q": "Two angles on a straight line; one is 127°.", "t": "num", "a": "53", "show": "53^\\circ"},
      {"l": "b", "q": "Three angles at a point are 90°, 145° and $x$.", "t": "num", "a": "125", "show": "125^\\circ"},
      {"l": "c", "q": "An isosceles triangle has a top angle of 50°. Find each base angle.", "t": "num", "a": "65", "show": "65^\\circ"},
      {"l": "d", "q": "Two lines cross. One angle is 38°. Find the angle vertically opposite it.", "t": "num", "a": "38", "show": "38^\\circ"}]}]},
  {"id": "area", "tab": "Area and perimeter", "title": "Area and perimeter",
   "note": {"text": "Perimeter: the distance all the way round. Rectangle area $=l\\times w$. Triangle area $=\\tfrac12\\times b\\times h$, where $h$ is the perpendicular height. "
                    "For an L-shape, split it into rectangles and add."},
   "examples": [{"q": "An L-shape is a 10 cm by 6 cm rectangle with a 4 cm by 2 cm rectangle cut from one corner. Find its area.",
     "rows": [["10\\times6=60", "the whole rectangle"], ["60-4\\times2=52\\text{ cm}^2", "subtract the corner"]]}],
   "qs": [
    {"stem": "Find", "calc": False, "hint": "Area of a rectangle: length × width. Triangle: half of base × height. Perimeter: add every side.",
     "parts": [
      {"l": "a", "q": "the area of a rectangle 9 cm by 4 cm", "t": "num", "a": "36", "show": "36\\text{ cm}^2"},
      {"l": "b", "q": "the perimeter of a rectangle 9 cm by 4 cm", "t": "num", "a": "26", "show": "26\\text{ cm}"},
      {"l": "c", "q": "the area of a triangle with base 10 cm and height 7 cm", "t": "num", "a": "35", "show": "35\\text{ cm}^2"},
      {"l": "d", "q": "the side of a square with area 64 cm²", "t": "num", "a": "8", "show": "8\\text{ cm}"}]}]},
  {"id": "circles", "tab": "Circles", "title": "Circles",
   "note": {"text": "Circumference $C=\\pi d=2\\pi r$. Area $A=\\pi r^2$. The diameter is twice the radius. Use the $\\pi$ key on your calculator."},
   "examples": [{"q": "A circle has diameter 12 cm. Find its circumference and area.",
     "rows": [["C=\\pi\\times12=37.7\\text{ cm}", ""], ["r=6,\\quad A=\\pi\\times6^2=113\\text{ cm}^2", "halve the diameter first"]]}],
   "qs": [
    {"stem": "Give your answers correct to 3 significant figures.", "calc": True, "hint": "Circumference $=\\pi d$; area $=\\pi r^2$. Halve the diameter to get the radius.",
     "parts": [
      {"l": "a", "q": "Find the circumference of a circle with diameter 8 cm.", "t": "num", "a": "8pi", "show": "25.1\\text{ cm}"},
      {"l": "b", "q": "Find the area of a circle with radius 5 cm.", "t": "num", "a": "25pi", "show": "78.5\\text{ cm}^2"},
      {"l": "c", "q": "Find the area of a circle with diameter 14 cm.", "t": "num", "a": "49pi", "show": "154\\text{ cm}^2"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "These questions use the skills in this booklet the way 0580 questions do. Marks are in brackets."},
   "examples": [],
   "qs": [
    {"stem": "The angles of a quadrilateral are $x^\\circ$, $2x^\\circ$, $3x^\\circ$ and $90^\\circ$.", "calc": False, "hint": "Angles in a quadrilateral add up to 360°.",
     "parts": [{"l": "", "q": "Find the largest angle.", "t": "num", "a": "135", "show": "6x+90=360,\\ x=45;\\ 135^\\circ", "marks": 3, "web": DEG}]},
    {"stem": "A garden is a rectangle 12 m by 8 m. A circular pond of radius 2 m is in the middle; the rest is grass.", "calc": True, "hint": "Grass = rectangle − circle.",
     "parts": [
      {"l": "a", "q": "Find the area of the grass, in m², correct to 3 significant figures.", "t": "num", "a": "96-4pi", "show": "96-4\\pi=83.4\\text{ m}^2", "marks": 3},
      {"l": "b", "q": "Fencing goes all the way round the garden. Find its length, in m.", "t": "num", "a": "40", "show": "40\\text{ m}", "marks": 1}]}]}]},
# ================================================================ F7
{
 "id": "F7", "slug": "data-and-probability-basics", "file": "booklets/F7-data-and-probability-basics.js", "pdf": "pdfs/0580-F7-data-and-probability-basics.pdf", "name": "Data and probability basics",
 "keys": ["frac", "br"],
 "sections": [
  {"id": "averages", "tab": "Averages", "title": "Mean, median, mode and range",
   "note": {"text": "Mean = total ÷ number of values. Median = the middle value when the values are in order. Mode = the most common value. Range = largest − smallest."},
   "examples": [{"q": "Find the mean and median of 4, 9, 2, 7, 3.",
     "rows": [["\\text{mean}=\\dfrac{25}5=5", "add, then divide by how many"], ["2,\\ 3,\\ 4,\\ 7,\\ 9:\\ \\text{median}=4", "order them first"]]}],
   "qs": [
    {"stem": "For the data $6, 2, 9, 6, 4, 11, 6, 8$ find", "calc": False, "hint": "Put the 8 values in order. With an even number of values, the median is halfway between the middle two.",
     "parts": [
      {"l": "a", "q": "the mode", "t": "num", "a": "6", "show": "6"},
      {"l": "b", "q": "the median", "t": "num", "a": "6", "show": "6"},
      {"l": "c", "q": "the mean", "t": "num", "a": "6.5", "show": "6.5"},
      {"l": "d", "q": "the range", "t": "num", "a": "9", "show": "9"}]}]},
  {"id": "tables", "tab": "Frequency tables", "title": "Frequency tables",
   "note": {"text": "In a frequency table, the frequency says how many times each value occurs. Total of the values $=\\sum(\\text{value}\\times\\text{frequency})$; mean = that total ÷ total frequency."},
   "examples": [{"q": "Values 1, 2, 3 have frequencies 4, 5, 1. Find the mean.",
     "rows": [["1\\times4+2\\times5+3\\times1=17", "total of the values"], ["\\dfrac{17}{10}=1.7", "divide by the total frequency"]]}],
   "qs": [
    {"stem": "The table shows the number of pets owned by 25 students.", "calc": False, "web": '<table class="dtab"><tr><th>Pets</th><th>0</th><th>1</th><th>2</th><th>3</th></tr><tr><th>Frequency</th><td>7</td><td>10</td><td>6</td><td>2</td></tr></table>',
     "hint": "The mode has the highest frequency. The median is the 13th value. For the mean, multiply each number of pets by its frequency, add, and divide by 25.",
     "parts": [
      {"l": "a", "q": "Write down the mode.", "t": "num", "a": "1", "show": "1"},
      {"l": "b", "q": "Find the median.", "t": "num", "a": "1", "show": "1"},
      {"l": "c", "q": "Find the mean.", "t": "num", "a": "1.12", "show": "\\tfrac{28}{25}=1.12"}]}]},
  {"id": "probability", "tab": "Probability", "title": "Probability",
   "note": {"text": "Probability is between 0 (impossible) and 1 (certain). $P(\\text{event})=\\dfrac{\\text{number of ways it can happen}}{\\text{total number of outcomes}}$. $P(\\text{not }A)=1-P(A)$."},
   "examples": [{"q": "A fair dice is rolled. Find $P(\\text{more than }4)$.",
     "rows": [["5\\text{ and }6:\\ 2\\text{ ways out of }6", ""], ["P=\\tfrac26=\\tfrac13", ""]]}],
   "qs": [
    {"stem": "A bag has 3 red, 5 blue and 2 white beads. One bead is taken at random.", "calc": False, "web": FR, "hint": "There are 10 beads altogether.",
     "parts": [
      {"l": "a", "q": "Find $P(\\text{blue})$.", "t": "num", "a": "1/2", "show": "\\tfrac12"},
      {"l": "b", "q": "Find $P(\\text{not red})$.", "t": "num", "a": "7/10", "show": "\\tfrac7{10}"},
      {"l": "c", "q": "Find $P(\\text{green})$.", "t": "num", "a": "0", "show": "0"}]},
    {"stem": None, "calc": False, "hint": "The probabilities of all the outcomes add up to 1.",
     "parts": [{"l": "", "q": "The probability that a bus is late is 0.15. Find the probability that it is not late.", "t": "num", "a": "0.85", "show": "0.85"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "These questions use the skills in this booklet the way 0580 questions do. Marks are in brackets."},
   "examples": [],
   "qs": [
    {"stem": "The mean of four numbers is 9. Three of the numbers are 5, 12 and 7.", "calc": False, "hint": "The four numbers add up to $4\\times9$.",
     "parts": [{"l": "", "q": "Find the fourth number.", "t": "num", "a": "12", "show": "36-24=12", "marks": 2}]},
    {"stem": "A spinner has sections numbered 1 to 4. The table shows some of the probabilities.", "calc": False,
     "web": '<table class="dtab"><tr><th>Number</th><th>1</th><th>2</th><th>3</th><th>4</th></tr><tr><th>Probability</th><td>0.3</td><td>0.25</td><td>0.2</td><td></td></tr></table>',
     "hint": "The four probabilities add up to 1. Expected number = probability × number of spins.",
     "parts": [
      {"l": "a", "q": "Find the probability of a 4.", "t": "num", "a": "0.25", "show": "0.25", "marks": 2},
      {"l": "b", "q": "The spinner is spun 200 times. How many times would you expect a 1?", "t": "num", "a": "60", "show": "60", "marks": 1}]}]}]},
]
