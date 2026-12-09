r"""0580 Extended booklets 11-13 (Algebra), from the department's revision PDFs."""
from common import choice, img, LIST, NUMS, EXPANDED, EXP_MSG

N = {"vars": ["n"]}
EXPD = {"form": {"re": EXPANDED, "msg": EXP_MSG}}
INEQ = "Type it like -2 < x <= 3 (<= for ⩽, >= for ⩾)."


def side(line, opts, a):
    return {"l": "", "q": f"For the line ${line}$:", **choice(opts, a, opts[a].replace('⩽', '\\leqslant ').replace('⩾', '\\geqslant '))}


BOOKLETS = [
# ================================================================ 11
{
 "id": "11", "file": "booklets/11-inequalities.js", "pdf": "pdfs/0580-11-inequalities.pdf", "name": "Inequalities",
 "keys": ["x2", "frac", "br", "ge", "ne"],
 "sections": [
  {"id": "numberline", "tab": "Number lines", "title": "Number lines and integer values",
   "note": {"text": "Open circle for $<$ or $>$; closed circle for $\\leqslant$ or $\\geqslant$. For integer values, check whether each end is included."},
   "examples": [{"q": "List the integers $n$ that satisfy $-1<2n+3\\leqslant9$.",
     "rows": [["-4<2n\\leqslant6", "subtract 3 from every part"], ["-2<n\\leqslant3", "divide every part by 2"], ["n=-1,\\ 0,\\ 1,\\ 2,\\ 3", "$-2$ is not included; 3 is"]]}],
   "qs": [
    {"stem": "Write down the inequality shown on each number line.", "calc": False, "web": INEQ, "hint": "An open circle means the number is not included ($<$ or $>$); a filled circle means it is ($\\leqslant$ or $\\geqslant$).",
     "parts": [
      {"l": "a", "q": img('11-q1a', 'Number line from −2 (open circle) to 3 (filled circle)', 280), "t": "ineq", "a": "-2<x<=3", "show": "-2<x\\leqslant3"},
      {"l": "b", "q": img('11-q1b', 'Number line with an arrow to the left from 1 (filled circle)', 280), "t": "ineq", "a": "x<=1", "show": "x\\leqslant1"}]},
    {"stem": "List the integers $n$ that satisfy", "calc": False, "web": NUMS, "hint": "For (b) and (c), solve first, doing the same to every part of the inequality.",
     "parts": [
      {"l": "a", "q": "$-3\\leqslant n<2$", "t": "list", "letter": "n", "a": ["-3", "-2", "-1", "0", "1"], "show": "-3,\\ -2,\\ -1,\\ 0,\\ 1"},
      {"l": "b", "q": "$2<2n\\leqslant9$", "t": "list", "letter": "n", "a": ["2", "3", "4"], "show": "2,\\ 3,\\ 4"},
      {"l": "c", "q": "$-5<3n+1\\leqslant7$", "t": "list", "letter": "n", "a": ["-1", "0", "1", "2"], "show": "-1,\\ 0,\\ 1,\\ 2"}]}]},
  {"id": "solving", "tab": "Solving inequalities", "title": "Solving inequalities",
   "note": {"text": "Solve like an equation, but reverse the inequality sign when you multiply or divide by a negative number."},
   "examples": [{"q": "Solve $4-3x>13$.",
     "rows": [["-3x>9", "subtract 4"], ["x<-3", "divide by $-3$: the sign turns round"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "web": INEQ, "hint": "Do the same to both sides (or all three parts). If you divide by a negative number, turn the sign round.",
     "parts": [
      {"l": "a", "q": "$3x<2x+4$", "t": "ineq", "a": "x<4", "show": "x<4"},
      {"l": "b", "q": "$5-2x\\geqslant11$", "t": "ineq", "a": "x<=-3", "show": "x\\leqslant-3"},
      {"l": "c", "q": "$-3\\leqslant3x-2<7$", "t": "ineq", "a": "-1/3<=x<3", "show": "-\\tfrac13\\leqslant x<3"},
      {"l": "d", "q": "$\\dfrac{x+1}{3}>\\dfrac{2x-1}{5}$", "t": "ineq", "a": "x<8", "show": "x<8", "hint": "Multiply both sides by 15: $5(x+1)>3(2x-1)$."},
      {"l": "e", "q": "$2(x-3)<5x+6$", "t": "ineq", "a": "x>-4", "show": "x>-4"}]},
    {"stem": None, "calc": False, "hint": "Solve $7-3x>2x-9$ first: $16>5x$.",
     "parts": [{"l": "", "q": "Find the largest integer $x$ such that $7-3x>2x-9$.", "t": "num", "a": "3", "show": "x<3.2,\\text{ so }3"}]}]},
  {"id": "regions", "tab": "Regions", "title": "Regions",
   "note": {"text": "Solid line for $\\leqslant$ or $\\geqslant$; broken line for $<$ or $>$. Test a point, such as $(0, 0)$, to decide which side of each line is wanted."},
   "examples": [{"q": "Which side of $x+y=4$ is the region $x+y<4$, and how is the line drawn?",
     "rows": [["(0,0):\\ 0+0=0<4", "test the origin"], ["\\text{the side containing }(0,0)", "broken line, because $<$"]]}],
   "qs": [
    {"stem": "Write down the three inequalities that define the shaded region $R$.", "calc": False, "fig": img('11-q5', 'Region R between x = 1, y = x and the broken line y = 4', 220),
     "hint": "Find the equation of each line, then decide which side $R$ is on. Is each line solid or broken?",
     "parts": [
      side("x=1", ["x ⩾ 1", "x ⩽ 1", "x > 1", "x < 1"], 0),
      side("y=x", ["y ⩾ x", "y ⩽ x", "y > x", "y < x"], 0),
      side("y=4", ["y ⩽ 4", "y < 4", "y ⩾ 4", "y > 4"], 1)]},
    {"stem": None, "calc": False, "hint": "Points must be strictly inside: $x\\geqslant1$, $y\\geqslant2$ and $x+y\\leqslant4$ for whole numbers.",
     "parts": [
      {"l": "a", "q": "On a grid, draw the lines $x=0$, $y=1$ and $x+y=5$, and shade the region where $x\\geqslant0$, $y\\geqslant1$ and $x+y\\leqslant5$.", "t": "self",
       "show": "The region is the triangle with vertices $(0, 1)$, $(4, 1)$ and $(0, 5)$. All three lines are solid."},
      {"l": "b", "q": "List the points with integer coordinates that satisfy $x>0$, $y>1$ and $x+y<5$.", "t": "points", "a": ["(1, 2)", "(1, 3)", "(2, 2)"], "show": "(1,\\ 2),\\ (1,\\ 3),\\ (2,\\ 2)",
       "web": "Type the points like (1, 2), (2, 2)."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": None, "calc": False, "hint": "(a) $-15\\leqslant5x$. (b) The second inequality gives $x<1.5$. The integers must satisfy both.",
     "parts": [
      {"l": "a", "q": "Solve $4-3x\\leqslant2x+19$.", "t": "ineq", "a": "x>=-3", "show": "x\\geqslant-3", "marks": 2, "web": INEQ},
      {"l": "b", "q": "List the integers that satisfy both $4-3x\\leqslant2x+19$ and $2x+1<4$.", "t": "list", "a": ["-3", "-2", "-1", "0", "1"], "show": "-3,\\ -2,\\ -1,\\ 0,\\ 1", "marks": 2, "web": NUMS}]},
    {"stem": "The diagram shows the lines $y=1$, $y=2x$ and $x+y=6$. Write down the three inequalities that define the shaded region.", "calc": False,
     "fig": img('11-q8', 'Shaded triangle between y = 1, y = 2x and x + y = 6', 220), "hint": "Test a point inside the shaded region, such as $(2, 2)$, in each line's equation. All three lines are solid.",
     "parts": [
      {**side("y=1", ["y ⩾ 1", "y ⩽ 1", "y > 1", "y < 1"], 0), "marks": 3},
      side("y=2x", ["y ⩾ 2x", "y ⩽ 2x", "y > 2x", "y < 2x"], 1),
      side("x+y=6", ["x + y ⩾ 6", "x + y ⩽ 6", "x + y > 6", "x + y < 6"], 1)]},
    {"stem": None, "calc": False, "hint": "Subtract 2 from every part, then divide every part by $-3$ and turn both signs round.",
     "parts": [
      {"l": "a", "q": "Solve $-7<2-3x\\leqslant11$.", "t": "ineq", "a": "-3<=x<3", "show": "-3\\leqslant x<3", "marks": 3, "web": INEQ},
      {"l": "b", "q": "Show your answer on a number line.", **choice(["Closed circle at −3, open circle at 3", "Open circle at −3, closed circle at 3", "Closed circles at −3 and 3", "Open circles at −3 and 3"], 0,
       "\\text{closed circle at }-3,\\text{ open circle at }3"), "marks": 1}]},
    {"stem": "A rectangle has sides $(x+3)$ cm and $(2x-1)$ cm. Its perimeter is less than 40 cm.", "calc": False,
     "hint": "Perimeter $=2(x+3)+2(2x-1)=6x+4<40$. Also each side must be positive: $2x-1>0$.",
     "parts": [{"l": "", "q": "Find the range of possible values of $x$.", "t": "ineq", "a": "1/2<x<6", "show": "\\tfrac12<x<6", "marks": 3, "web": INEQ}]}]}]},
# ================================================================ 12
{
 "id": "12", "file": "booklets/12-sequences.js", "pdf": "pdfs/0580-12-sequences.pdf", "name": "Sequences",
 "keys": ["x2", "pow", "sqrt", "frac", "br"],
 "sections": [
  {"id": "continuing", "tab": "Continuing sequences", "title": "Continuing sequences",
   "note": {"text": "Look at the differences between terms, or the ratio between terms. Learn the square numbers, cube numbers, triangle numbers and the Fibonacci sequence (add the two previous terms)."},
   "examples": [{"q": "Write down the next two terms of $1, 3, 6, 10, \\dots$",
     "rows": [["\\text{differences }2, 3, 4, \\dots", "the differences go up by 1"], ["10+5=15,\\quad 15+6=21", "triangle numbers"]]}],
   "qs": [
    {"stem": "Write down the next two terms and describe the rule.", "calc": False, "hint": "Find the difference between terms. If that isn't constant, try the ratio, or square numbers, or adding the previous two terms.",
     "parts": [
      {"l": "a", "q": "$7,\\ 11,\\ 15,\\ 19,\\ \\dots$", "t": "fill", "pieces": [{"s": 0}, {"tex": ",\\ "}, {"s": 1}], "slots": [{"a": "23"}, {"a": "27"}], "show": "23,\\ 27;\\ \\text{add 4}"},
      {"l": "a", "q": "Rule:", **choice(["Add 4", "Multiply by 2", "Square numbers", "Add the two previous terms"], 0)},
      {"l": "b", "q": "$3,\\ 6,\\ 12,\\ 24,\\ \\dots$", "t": "fill", "pieces": [{"s": 0}, {"tex": ",\\ "}, {"s": 1}], "slots": [{"a": "48"}, {"a": "96"}], "show": "48,\\ 96;\\ \\text{multiply by 2}"},
      {"l": "b", "q": "Rule:", **choice(["Add 3", "Multiply by 2", "Add 6", "Add the two previous terms"], 1)},
      {"l": "c", "q": "$1,\\ 4,\\ 9,\\ 16,\\ \\dots$", "t": "fill", "pieces": [{"s": 0}, {"tex": ",\\ "}, {"s": 1}], "slots": [{"a": "25"}, {"a": "36"}], "show": "25,\\ 36;\\ \\text{square numbers}"},
      {"l": "c", "q": "Rule:", **choice(["Add 5", "Multiply by 4", "Square numbers", "Cube numbers"], 2)},
      {"l": "d", "q": "$2,\\ 3,\\ 5,\\ 8,\\ 13,\\ \\dots$", "t": "fill", "pieces": [{"s": 0}, {"tex": ",\\ "}, {"s": 1}], "slots": [{"a": "21"}, {"a": "34"}], "show": "21,\\ 34"},
      {"l": "d", "q": "Rule:", **choice(["Add 1, 2, 3, …", "Multiply by 1.5", "Add the two previous terms", "Prime numbers"], 2)}]}]},
  {"id": "linear", "tab": "Linear sequences", "title": "Linear sequences",
   "note": {"text": "If the difference is $d$, the $n$th term is $dn+c$. Find $c$ using the first term. To check whether a number is a term, set the $n$th term equal to it: $n$ must be a whole number."},
   "examples": [{"q": "Find the $n$th term of $9, 13, 17, 21, \\dots$",
     "rows": [["d=4,\\text{ so }4n+c", "the difference is 4"], ["4(1)+c=9\\;\\Rightarrow\\;c=5", "use the first term"], ["n\\text{th term}=4n+5", ""]]}],
   "qs": [
    {"stem": "Find the $n$th term.", "calc": False, "web": "Type it like 3n + 2.", "hint": "The difference $d$ gives $dn$. Then add or subtract to get the first term right when $n=1$.",
     "parts": [
      {"l": "a", "q": "$5,\\ 8,\\ 11,\\ 14,\\ \\dots$", "t": "expr", "a": "3n+2", **N, "show": "3n+2"},
      {"l": "b", "q": "$20,\\ 16,\\ 12,\\ 8,\\ \\dots$", "t": "expr", "a": "24-4n", **N, "show": "24-4n"},
      {"l": "c", "q": "$-3,\\ 2,\\ 7,\\ 12,\\ \\dots$", "t": "expr", "a": "5n-8", **N, "show": "5n-8"}]},
    {"stem": "The $n$th term of a sequence is $4n-1$.", "calc": False, "hint": "Substitute $n=10$. For (b), solve $4n-1=150$: is $n$ a whole number?",
     "parts": [
      {"l": "a", "q": "Find the 10th term.", "t": "num", "a": "39", "show": "39"},
      {"l": "b", "q": "Is 150 a term? Explain.", **choice(["Yes", "No"], 1, "\\text{no: }4n=151\\text{ gives }n\\text{ not a whole number}")},
      {"l": "c", "q": "Find the first term greater than 100.", "t": "num", "a": "103", "show": "103"}]},
    {"stem": "Pattern 1 uses 6 sticks, pattern 2 uses 11 sticks and pattern 3 uses 16 sticks.", "calc": False, "hint": "The difference is 5, so the $n$th term is $5n+c$.",
     "parts": [
      {"l": "a", "q": "Find the $n$th term.", "t": "expr", "a": "5n+1", **N, "show": "5n+1"},
      {"l": "b", "q": "How many sticks are in pattern 20?", "t": "num", "a": "101", "show": "101"},
      {"l": "c", "q": "Which pattern uses 156 sticks?", "t": "num", "a": "31", "show": "31"}]}]},
  {"id": "nonlinear", "tab": "Quadratic and other sequences", "title": "Quadratic, cubic and exponential sequences",
   "note": {"text": "A constant second difference $2a$ means the $n$th term starts $an^2$. Subtract $an^2$ from each term and find the linear part. "
                    "Compare with $n^3$ for cubic sequences. A constant ratio $r$ gives $ar^{n-1}$."},
   "examples": [{"q": "Find the $n$th term of $3, 8, 15, 24, 35, \\dots$",
     "rows": [["\\text{differences }5, 7, 9, 11;\\ \\text{second difference }2", "so it starts $1n^2$"], ["\\text{terms}-n^2:\\ 2, 4, 6, 8, 10", "this is $2n$"], ["n\\text{th term}=n^2+2n", ""]]}],
   "qs": [
    {"stem": "Find the $n$th term.", "calc": False, "web": "Type it like 2n^2 + 1 or 3×2^(n-1).", "hint": "Work out the first and second differences. Half the second difference is the number in front of $n^2$. For (d), compare with the cubes $1, 8, 27, \\dots$",
     "parts": [
      {"l": "a", "q": "$2,\\ 5,\\ 10,\\ 17,\\ 26,\\ \\dots$", "t": "expr", "a": "n^2+1", **N, "show": "n^2+1"},
      {"l": "b", "q": "$3,\\ 9,\\ 19,\\ 33,\\ 51,\\ \\dots$", "t": "expr", "a": "2n^2+1", **N, "show": "2n^2+1"},
      {"l": "c", "q": "$4,\\ 10,\\ 18,\\ 28,\\ 40,\\ \\dots$", "t": "expr", "a": "n^2+3n", **N, "show": "n^2+3n"},
      {"l": "d", "q": "$2,\\ 9,\\ 28,\\ 65,\\ 126,\\ \\dots$", "t": "expr", "a": "n^3+1", **N, "show": "n^3+1"},
      {"l": "e", "q": "$3,\\ 6,\\ 12,\\ 24,\\ \\dots$", "t": "expr", "a": "3*2^(n-1)", **N, "show": "3\\times2^{n-1}"}]},
    {"stem": None, "calc": False, "hint": "(a) $2=1\\times2$, $6=2\\times3$, $12=3\\times4$. (b) Each term is one more than the matching term in (a).",
     "parts": [
      {"l": "a", "q": "Find the $n$th term of $2, 6, 12, 20, 30, \\dots$", "t": "expr", "a": "n(n+1)", **N, "show": "n(n+1)"},
      {"l": "b", "q": "Hence find the $n$th term of $3, 7, 13, 21, 31, \\dots$", "t": "expr", "a": "n^2+n+1", **N, "show": "n^2+n+1"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "The first five terms of a sequence are $7, 12, 19, 28, 39$.", "calc": False, "hint": "The second difference is 2, so the $n$th term starts $n^2$. For (c), solve $n^2+2n+4=199$.",
     "parts": [
      {"l": "a", "q": "Write down the next term.", "t": "num", "a": "52", "show": "52", "marks": 1},
      {"l": "b", "q": "Find the $n$th term.", "t": "expr", "a": "n^2+2n+4", **N, "show": "n^2+2n+4", "marks": 3},
      {"l": "c", "q": "Which term is equal to 199?", "t": "num", "a": "13", "show": "n^2+2n-195=0;\\ 13\\text{th}", "marks": 2}]},
    {"stem": "Find the $n$th term of each sequence.", "calc": False, "hint": "Compare each one with the cube numbers $1, 8, 27, 64$. For (d), each term is half the one before.",
     "parts": [
      {"l": "a", "q": "$1,\\ 8,\\ 27,\\ 64,\\ \\dots$", "t": "expr", "a": "n^3", **N, "show": "n^3", "marks": 1},
      {"l": "b", "q": "$3,\\ 10,\\ 29,\\ 66,\\ \\dots$", "t": "expr", "a": "n^3+2", **N, "show": "n^3+2", "marks": 1},
      {"l": "c", "q": "$2,\\ 16,\\ 54,\\ 128,\\ \\dots$", "t": "expr", "a": "2n^3", **N, "show": "2n^3", "marks": 1},
      {"l": "d", "q": "$\\tfrac12,\\ \\tfrac14,\\ \\tfrac18,\\ \\tfrac1{16},\\ \\dots$", "t": "expr", "a": "(1/2)^n", **N, "show": "\\left(\\tfrac12\\right)^n", "marks": 1}]},
    {"stem": "The $n$th term of a sequence is $T_n=3\\times2^n+1$.", "calc": False, "hint": "(b) $3\\times2^n+1=769$ gives $2^n=256$.",
     "parts": [
      {"l": "a", "q": "Find $T_5$.", "t": "num", "a": "97", "show": "97", "marks": 1},
      {"l": "b", "q": "Find $n$ when $T_n=769$.", "t": "num", "a": "8", "show": "2^n=256,\\ n=8", "marks": 2}]},
    {"stem": None, "calc": False, "hint": "From the 5th term to the 12th term is 7 steps, which add $58-23=35$. So the difference is 5.",
     "parts": [{"l": "", "q": "The 5th term of a linear sequence is 23 and the 12th term is 58. Find the $n$th term.", "t": "expr", "a": "5n-2", **N, "show": "5n-2", "marks": 3}]}]}]},
# ================================================================ 13
{
 "id": "13", "file": "booklets/13-proportion.js", "pdf": "pdfs/0580-13-proportion.pdf", "name": "Proportion",
 "keys": ["x2", "pow", "sqrt", "frac", "br"],
 "sections": [
  {"id": "direct", "tab": "Direct proportion", "title": "Direct proportion",
   "note": {"text": "$y\\propto x$ means $y=kx$; $y\\propto x^2$ means $y=kx^2$; $y\\propto\\sqrt x$ means $y=k\\sqrt x$. Use the given pair of values to find $k$ first."},
   "examples": [{"q": "$y$ is directly proportional to $x^2$, and $y=20$ when $x=2$. Find $y$ when $x=5$.",
     "rows": [["y=kx^2:\\ 20=k\\times4,\\ k=5", "find $k$ first"], ["y=5x^2=5\\times25=125", ""]]}],
   "qs": [
    {"stem": "$y$ is directly proportional to $x$, and $y=12$ when $x=3$.", "calc": False, "hint": "$y=kx$: $12=3k$, so $k=4$.", "web": "Type the formula like 4x.",
     "parts": [
      {"l": "a", "q": "Find a formula for $y$.", "t": "expr", "a": "4x", "show": "y=4x"},
      {"l": "b", "q": "Find $y$ when $x=7$.", "t": "num", "a": "28", "show": "28"},
      {"l": "c", "q": "Find $x$ when $y=50$.", "t": "num", "a": "12.5", "show": "12.5"}]},
    {"stem": "$y$ is directly proportional to $x^2$, and $y=18$ when $x=3$.", "calc": False, "hint": "$y=kx^2$: $18=9k$, so $k=2$.",
     "parts": [
      {"l": "a", "q": "Find a formula for $y$.", "t": "expr", "a": "2x^2", "show": "y=2x^2"},
      {"l": "b", "q": "Find $y$ when $x=5$.", "t": "num", "a": "50", "show": "50"},
      {"l": "c", "q": "Find $x$ when $y=72$ and $x>0$.", "t": "num", "a": "6", "show": "6"}]},
    {"stem": "$y$ is directly proportional to $\\sqrt x$, and $y=12$ when $x=9$.", "calc": False, "hint": "$y=k\\sqrt x$: $12=3k$, so $k=4$.",
     "parts": [
      {"l": "a", "q": "Find a formula for $y$.", "t": "expr", "a": "4sqrt(x)", "dom": [1, 9], "show": "y=4\\sqrt x"},
      {"l": "b", "q": "Find $y$ when $x=25$.", "t": "num", "a": "20", "show": "20"},
      {"l": "c", "q": "Find $x$ when $y=6$.", "t": "num", "a": "9/4", "show": "\\tfrac94"}]},
    {"stem": None, "calc": False, "hint": "(a) $y=k\\sqrt[3]x$ and $\\sqrt[3]8=2$. (b) $y=kx^3$ and $2^3=8$.",
     "parts": [
      {"l": "a", "q": "$y\\propto\\sqrt[3]x$, and $y=6$ when $x=8$. Find $y$ when $x=64$.", "t": "num", "a": "12", "show": "y=3\\sqrt[3]x;\\ 12"},
      {"l": "b", "q": "$y\\propto x^3$, and $y=16$ when $x=2$. Find $y$ when $x=3$.", "t": "num", "a": "54", "show": "y=2x^3;\\ 54"}]}]},
  {"id": "inverse", "tab": "Inverse proportion", "title": "Inverse proportion",
   "note": {"text": "$y\\propto\\dfrac1x$ means $y=\\dfrac kx$; $y\\propto\\dfrac1{x^2}$ means $y=\\dfrac k{x^2}$. If $y\\propto x^2$ and $x$ is doubled, $y$ is multiplied by $2^2=4$."},
   "examples": [{"q": "$y$ is inversely proportional to $x$, and $y=10$ when $x=3$. Find $y$ when $x=5$.",
     "rows": [["y=\\dfrac kx:\\ 10=\\dfrac k3,\\ k=30", ""], ["y=\\dfrac{30}5=6", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "$y=\\dfrac kx$: $6=\\dfrac k4$, so $k=24$.",
     "parts": [{"l": "", "q": "$y$ is inversely proportional to $x$, and $y=6$ when $x=4$. Find $y$ when $x=8$.", "t": "num", "a": "3", "show": "y=\\dfrac{24}x;\\ 3"}]},
    {"stem": "$y$ is inversely proportional to $x^2$, and $y=5$ when $x=2$.", "calc": False, "hint": "$y=\\dfrac k{x^2}$: $5=\\dfrac k4$, so $k=20$.",
     "parts": [
      {"l": "a", "q": "Find a formula for $y$.", "t": "expr", "a": "20/x^2", "show": "y=\\dfrac{20}{x^2}", "web": "Type it like 20/x^2."},
      {"l": "b", "q": "Find $y$ when $x=4$.", "t": "num", "a": "1.25", "show": "1.25"},
      {"l": "c", "q": "Find $x$ when $y=0.2$ and $x>0$.", "t": "num", "a": "10", "show": "10"}]},
    {"stem": None, "calc": False, "hint": "Replace $x$ with $2x$ (or $9x$) in the formula and see what happens to $y$.",
     "parts": [
      {"l": "a", "q": "$y\\propto x^2$. What happens to $y$ when $x$ is doubled?", **choice(["y is doubled", "y is multiplied by 4", "y is halved", "y is divided by 4"], 1)},
      {"l": "b", "q": "$y\\propto\\dfrac1{\\sqrt x}$. What happens to $y$ when $x$ is multiplied by 9?", **choice(["y is multiplied by 3", "y is divided by 9", "y is divided by 3", "y is multiplied by 9"], 2)}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "The force, $F$ newtons, between two magnets is inversely proportional to the square of the distance, $d$ cm, between them. $F=80$ when $d=3$.", "calc": False,
     "hint": "$F=\\dfrac k{d^2}$: $80=\\dfrac k9$, so $k=720$.",
     "parts": [
      {"l": "a", "q": "Find a formula for $F$ in terms of $d$.", "t": "expr", "a": "720/d^2", "vars": ["d"], "show": "F=\\dfrac{720}{d^2}", "marks": 2},
      {"l": "b", "q": "Find $F$ when $d=4$.", "t": "num", "a": "45", "show": "45", "marks": 1},
      {"l": "c", "q": "Find $d$ when $F=20$.", "t": "num", "a": "6", "show": "6", "marks": 2}]},
    {"stem": "The mass, $m$ g, of a ball bearing is proportional to the cube of its radius, $r$ cm. A ball bearing of radius 2 cm has mass 32 g.", "calc": False,
     "hint": "$m=kr^3$: $32=8k$, so $k=4$.",
     "parts": [
      {"l": "a", "q": "Find the mass of a ball bearing of radius 3 cm.", "t": "num", "a": "108", "show": "m=4r^3;\\ 108\\text{ g}", "marks": 3},
      {"l": "b", "q": "Find the radius of a ball bearing of mass 500 g.", "t": "num", "a": "5", "show": "5\\text{ cm}", "marks": 2}]},
    {"stem": "$y$ is directly proportional to $(x+1)^2$, and $y=36$ when $x=2$.", "calc": False, "hint": "$y=k(x+1)^2$: $36=9k$, so $k=4$.",
     "parts": [
      {"l": "a", "q": "Find $y$ when $x=4$.", "t": "num", "a": "100", "show": "y=4(x+1)^2;\\ 100", "marks": 2},
      {"l": "b", "q": "Find the positive value of $x$ when $y=16$.", "t": "num", "a": "1", "show": "1", "marks": 2}]},
    {"stem": "$w$ is inversely proportional to the square root of $v$.", "calc": False, "hint": "An increase of 300% means $v$ is multiplied by 4. Then $\\sqrt v$ is multiplied by 2.",
     "parts": [
      {"l": "", "q": "When $v$ increases by 300%, find the percentage change in $w$.", **choice(["50% decrease", "75% decrease", "50% increase", "300% decrease"], 0, "v\\text{ is multiplied by 4, so }w\\text{ is halved: a 50\\% decrease}"), "marks": 3}]}]}]},
]
