from fractions import Fraction as Fr
from itertools import combinations
from math import isqrt, sqrt
from common import auto, challenge, num, one, parts, section

rng, first = range, next
sq = lambda n: n >= 0 and isqrt(n) ** 2 == n
mean = lambda *v: sum(v) / len(v)


def fib(a, b, n):
    for _ in range(n - 1):
        a, b = b, a + b
    return a


T6 = {"id": "6", "file": "booklets/06-setting-up-equations.js", "pdf": "", "name": "Setting up equations", "keys": ["x2", "frac", "br"], "sections": [
  section("two", "Two unknowns", "Two unknowns",
    "Give each unknown a letter, and write one equation for each fact. "
    "Multiply one equation so that a letter matches, then subtract. "
    "If the numbers look swapped round, try adding the equations first. "
    "Put your answers back into the story to check them.",
    ("2 adults and 3 children pay £31. 3 adults and 2 children pay £34. Find the price for one child.", [("5a+5c=65", "add the two equations"), ("a+c=13", ""), ("2a+2c=26\\text{, so }c=31-26=5", "compare with the first fact"), ("\\pounds5", "")]),
    parts("3 pens and 2 rulers cost £2.70. 1 pen and 4 rulers cost £2.90.", "Work in pence. Double the first equation so that the rulers match.",
          num("a", "How many pence does a pen cost?", 50, "50\\text{p}", first(p for p in rng(1, 300) for r in rng(1, 200) if 3 * p + 2 * r == 270 and p + 4 * r == 290)), num("b", "How many pence does a ruler cost?", 60, "60\\text{p}", first(r for p in rng(1, 300) for r in rng(1, 200) if 3 * p + 2 * r == 270 and p + 4 * r == 290))),
    one("A room has 20 seats: stools with 3 legs and chairs with 4 legs. There are 71 legs altogether. How many chairs are there?", 11, "71-60=11", "Imagine that all 20 are stools. How many legs are missing?", first(c for c in rng(21) if 4 * c + 3 * (20 - c) == 71)),
    one("Two numbers add up to 50. Their difference is 14. Find the larger number.", 32, "\\tfrac{50+14}2=32", "Add the two equations.", (50 + 14) / 2)),
  section("change", "Before and after", "Before and after",
    "Write down everyone's amount <b>before</b>, then <b>after</b>. "
    "If Ali gives Beth 10, Ali goes down by 10 and Beth goes up by 10. "
    "In 5 years' time, <b>everyone</b> is 5 years older. "
    "Write the equation using the “after” amounts.",
    ("Ali has 3 times as many cards as Beth. He gives her 10, and now they have the same number. How many did Beth have at first?", [("3b-10=b+10", "“after” amounts"), ("2b=20", ""), ("b=10", "")]),
    parts("Tia has 5 times as many shells as Sam. She gives him 12. Now she has twice as many as he has.", "After: Tia has $5s-12$ and Sam has $s+12$.",
          num("a", "How many shells did Sam have at first?", 12, "5s-12=2(s+12)", first(s for s in rng(99) if 5 * s - 12 == 2 * (s + 12))), num("b", "How many shells do they have altogether?", 72, "6\\times12=72", 6 * 12)),
    one("At a bus stop, half of the passengers get off and 6 people get on. There are now 20 people on the bus. How many were on it before the stop?", 28, "28", "Write $\\frac n2+6=20$.", first(n for n in rng(0, 99, 2) if n / 2 + 6 == 20)),
    one("The ages of four cousins add up to 50. In how many years will their ages add up to 90?", 10, "40\\div4=10", "By how much does the total go up each year?", (90 - 50) / 4)),
  section("products", "Products", "Equations with products",
    "Some stories lead to a quadratic equation. "
    "If the answer is a whole number, look for factors instead of using a formula. "
    "For two numbers close together, start near the square root of the product.",
    ("Two whole numbers in a row multiply to give 132. Find the smaller one.", [("n(n+1)=132", ""), ("11^2=121,\\ 12^2=144", "so look near 11"), ("11\\times12=132,\\quad n=11", "")]),
    parts("", "Estimate with a square root, then check.",
          num("a", "Two even numbers in a row multiply to give 168. Find the smaller one. Both are positive.", 12, "12\\times14", first(n for n in rng(2, 99, 2) if n * (n + 2) == 168)), num("b", "The square of a positive number is 72 more than the number. Find the number.", 9, "81=9+72", first(n for n in rng(1, 99) if n * n == n + 72))),
    one("A rectangle is 5 cm longer than it is wide. Its area is 84 cm². Find its perimeter, in cm.", 38, "2(7+12)=38", "Which factor pair of 84 has a difference of 5?", first(2 * (2 * w + 5) for w in rng(1, 50) if w * (w + 5) == 84)),
    parts("", "Each pair is counted twice, so halve the product.",
          num("a", "Everyone at a party shakes hands with everyone else once. There are 45 handshakes. How many people are there?", 10, "\\tfrac{10\\times9}2=45", first(n for n in rng(2, 99) if n * (n - 1) == 90)), num("b", "A polygon has 35 diagonals. How many sides does it have?", 10, "\\tfrac{10\\times7}2=35", first(n for n in rng(3, 99) if n * (n - 3) == 70), hint="From each corner you can draw $n-3$ diagonals."))),
  section("sequences", "Sequences", "Equations from sequences",
    "Call the terms you don't know $a$ and $b$, and write the later terms using them. "
    "<b>Going up in equal steps:</b> from the 3rd to the 7th term is 4 steps. "
    "<b>Adding the last two terms:</b> the sequence is $a,\\ b,\\ a+b,\\ a+2b,\\ 2a+3b,\\dots$",
    ("Each term after the second is the sum of the two terms before it. The 1st term is 3 and the 5th is 27. Find the 2nd term.", [("3,\\ b,\\ 3+b,\\ 3+2b,\\ 6+3b", "write the terms using $b$"), ("6+3b=27", "the 5th term"), ("b=7", "")]),
    one("Each term of a sequence after the second is the sum of the two terms before it. The 1st term is 4 and the 6th is 42. Find the 2nd term.", 6, "3\\times4+5b=42", "Write out all six terms using $b$.", first(b for b in rng(99) if fib(4, b, 6) == 42)),
    parts("A sequence goes up by the same amount each time. The 3rd term is 11 and the 7th term is 27.", "How many steps are there from the 3rd term to the 7th?",
          num("a", "How much does it go up by each time?", 4, "16\\div4=4", (27 - 11) / 4), num("b", "Find the 1st term.", 3, "3", 11 - 2 * 4), num("c", "Which term is equal to 103? Give its position.", 26, "3+25\\times4=103", first(n for n in rng(1, 99) if 3 + 4 * (n - 1) == 103))),
    one("$1+2+3+\\dots+n=210$. Find $n$.", 20, "\\tfrac{20\\times21}2=210", "The sum is $\\frac{n(n+1)}2$.", first(n for n in rng(1, 99) if sum(rng(n + 1)) == 210))),
  challenge("Write down what each letter stands for. Then check which value the question wants.",
    auto("1–15", "Three numbers are in the ratio 1 : 2 : 3 and add up to 72. What is the smallest number?", ["6", "9", "12", "18", "24"], "Call them $x$, $2x$ and $3x$.", 72 / 6),
    auto("1–15", "Elif opens a book. The numbers on the two facing pages add up to 145. What is the number on the left-hand page?", ["71", "72", "73", "74", "145"], "The two numbers are $n$ and $n+1$.", first(n for n in rng(200) if 2 * n + 1 == 145)),
    auto("16–20", "A taxi charges a fixed amount, plus the same amount for each kilometre. A 5 km trip costs £8 and a 12 km trip costs £15. How much does a 20 km trip cost?", ["£20", "£22", "£23", "£25", "£32"], "What do the extra 7 km cost?", 15 + 8 * (15 - 8) / (12 - 5)),
    auto("16–20", "Each term of a sequence after the second is the sum of the two terms before it. The 1st term is 2 and the 7th is 74. What is the 3rd term?", ["8", "9", "10", "11", "12"], "Write the terms using $b$ for the 2nd one. Then check which term you were asked for.", first(2 + b for b in rng(99) if fib(2, b, 7) == 74)),
    auto("21–25", "Two candles have the same length. One burns away steadily in 6 hours, and the other in 4 hours. They are lit at the same time. After how many hours is one candle twice as long as the other?", ["2", "2.4", "3", "3.5", "4"], "After $t$ hours, what fraction of each candle is left?", first(k / 10 for k in rng(1, 40) if abs((1 - k / 60) - 2 * (1 - k / 40)) < 1e-9)),
    auto("21–25", "Dev walks up some stairs one at a time and comes down two at a time. He takes 60 more steps going up than coming down. How many stairs are there?", ["60", "90", "120", "150", "180"], "Call the number of stairs $n$. How many steps does he take each way?", first(n for n in rng(2, 999, 2) if n - n // 2 == 60))),
]}

star = lambda a, b: a * b + a + b
T7 = {"id": "7", "file": "booklets/07-algebraic-shortcuts.js", "pdf": "", "name": "Algebraic shortcuts", "keys": ["x2", "frac", "br"], "sections": [
  section("identities", "Useful identities", "Useful identities",
    "These three rules appear again and again. Know them in both directions. "
    "When you see two squares subtracted, factorise. "
    "When you know $x+y$ and $xy$, square the sum.",
    ("Simplify $(x+3)^2-(x-3)^2$.", [("(x^2+6x+9)-(x^2-6x+9)", "expand"), ("12x", "the squares and the 9s cancel")]),
    parts("", "Expand, or use the difference of two squares.",
          num("a", "$(x+5)^2-(x-5)^2=kx$. Find $k$.", 20, "20", ((7 + 5) ** 2 - (7 - 5) ** 2) / 7), num("b", "Find $(n+1)^2-n^2$ when $n=50$.", 101, "2n+1=101", 51 ** 2 - 50 ** 2), num("c", "$a+b=7$ and $ab=10$. Find $(a-b)^2$.", 9, "49-40=9", (5 - 2) ** 2, hint="$(a-b)^2=(a+b)^2-4ab$")),
    parts("", "Compare with $(x+a)^2=x^2+2ax+a^2$.",
          num("a", "$x^2+6x+c$ is a perfect square. Find $c$.", 9, "(x+3)^2", (6 / 2) ** 2), num("b", "Find the smallest possible value of $x^2-8x+20$.", 4, "(x-4)^2+4", min(x * x / 100 - 8 * x / 10 + 20 for x in rng(100)), hint="Write it as $(x-4)^2+$ something.")),
    parts("$a-b=3$ and $a^2-b^2=33$.", "Factorise $a^2-b^2$.",
          num("a", "Find $a+b$.", 11, "33\\div3=11", 7 + 4), num("b", "Find $a$.", 7, "7", first(a for a in rng(99) for b in rng(99) if a - b == 3 and a * a - b * b == 33))),
    laws=["(a+b)^2=a^2+2ab+b^2", "(a-b)^2=a^2-2ab+b^2", "a^2-b^2=(a+b)(a-b)"]),
  section("fractions", "Simplify first", "Simplify before you substitute",
    "If you are given an awkward value of $x$, simplify the expression first. "
    "Factorise the top and bottom of a fraction, then cancel. "
    "You can cancel factors, but not terms that are added. "
    "If $\\tfrac1x=\\tfrac3{10}$, turn both sides upside down: $x=\\tfrac{10}3$.",
    ("Find the value of $\\dfrac{x^2-9}{x-3}$ when $x=97$.", [("\\dfrac{(x+3)(x-3)}{x-3}=x+3", "factorise and cancel"), ("97+3=100", "")]),
    parts("Find the value of", "Factorise and cancel first.",
          num("a", "$\\dfrac{x^2-25}{x+5}\\;$ when $x=105$", 100, "x-5=100", (105 ** 2 - 25) / 110), num("b", "$\\dfrac{x^2+7x}x\\;$ when $x=93$", 100, "x+7=100", (93 ** 2 + 651) / 93), num("c", "$\\dfrac{x^3-x}{x^2-x}\\;$ when $x=99$", 100, "x+1=100", (99 ** 3 - 99) / (99 ** 2 - 99))),
    parts("Find $x$.", "Work out the other side as one fraction. Then turn both sides upside down.",
          num("a", "$\\dfrac1x=\\dfrac12-\\dfrac15$", "10/3", "\\tfrac{10}3", 1 / .3), num("b", "$\\dfrac2x+3=7$", "1/2", "\\tfrac12", 2 / 4), num("c", "$\\dfrac x{x-3}=4$", 4, "x=4x-12", first(x for x in rng(4, 99) if x == 4 * (x - 3)), hint="Multiply both sides by $x-3$.")),
    one("$x+y=6$ and $xy=4$. Find the value of $\\;\\dfrac xy+\\dfrac yx$.", 7, "\\tfrac{x^2+y^2}{xy}=\\tfrac{36-8}4=7", "Write it as a single fraction. How can you get $x^2+y^2$?", (lambda x, y: x / y + y / x)(3 + sqrt(5), 3 - sqrt(5)))),
  section("multiply", "Multiply equations", "Multiply or divide equations",
    "You can add equations, but you can also <b>multiply</b> or <b>divide</b> them. "
    "This helps when the equations contain products such as $ab$ and $bc$. "
    "Multiply them all together, then take a square root.",
    ("$a$, $b$ and $c$ are positive, with $ab=6$, $bc=10$ and $ca=15$. Find $a$.", [("(abc)^2=6\\times10\\times15=900", "multiply all three"), ("abc=30", ""), ("a=\\dfrac{abc}{bc}=\\dfrac{30}{10}=3", "")]),
    parts("$x$, $y$ and $z$ are positive, with $xy=8$, $yz=12$ and $zx=6$.", "Multiply the three equations together.",
          num("a", "Find $xyz$.", 24, "\\sqrt{576}=24", sqrt(8 * 12 * 6)), num("b", "Find $x$.", 2, "24\\div12=2", sqrt(8 * 6 / 12))),
    parts("$a$ and $b$ are positive, with $a^2b=12$ and $ab^2=18$.", "Multiply the equations, or divide one by the other.",
          num("a", "Find $\\dfrac ba$.", "3/2", "\\tfrac{18}{12}=\\tfrac32", 18 / 12), num("b", "Find $ab$.", 6, "(ab)^3=216", 216 ** (1 / 3))),
    one("A box has faces with areas 6, 10 and 15 cm². Find its volume, in cm³.", 30, "\\sqrt{900}=30", "Call the edges $a$, $b$ and $c$. Which products do you know?", 2 * 3 * 5)),
  section("operations", "New symbols", "New symbols and rules",
    "Some questions make up a new symbol. Don't be put off: just follow the rule. "
    "Work out the brackets first. "
    "The order may matter, so $a\\star b$ might not equal $b\\star a$.",
    ("$a\\star b$ means $a^2-b$. Find $3\\star(2\\star1)$.", [("2\\star1=4-1=3", "brackets first"), ("3\\star3=9-3=6", "")]),
    parts("$a\\star b$ means $ab+a+b$.", "Put the numbers into the rule, one step at a time.",
          num("a", "Find $2\\star3$.", 11, "6+2+3=11", star(2, 3)), num("b", "Find $(1\\star2)\\star3$.", 23, "5\\star3=23", star(star(1, 2), 3)), num("c", "$x\\star4=29$. Find $x$.", 5, "5x+4=29", first(x for x in rng(99) if star(x, 4) == 29))),
    one("$a\\circ b$ means the number halfway between $a$ and $b$. $\\;(x\\circ8)\\circ20=15$. Find $x$.", 12, "x\\circ8=10\\text{, so }x=12", "Work backwards. What number is halfway to 20 when the middle is 15?", first(x for x in rng(99) if ((x + 8) / 2 + 20) / 2 == 15)),
    one("A function has the rule $\\;f(x+1)=2x+5$. Find $f(10)$.", 23, "x=9:\\quad 2\\times9+5=23", "What must $x$ be, so that $x+1$ is 10?", 2 * 9 + 5)),
  challenge("Look at what the question asks for. You may not need the value of every letter.",
    auto("1–15", "What is the value of $x^2-2x$ when $x=-3$?", ["−3", "3", "9", "15", "18"], "Be careful with $-2\\times(-3)$.", 9 + 6),
    auto("1–15", "$x+y=7$ and $x^2+y^2=29$. What is the value of $xy$?", ["6", "10", "12", "20", "22"], "Expand $(x+y)^2$.", (49 - 29) / 2),
    auto("16–20", "$\\dfrac{a+b}{a-b}=3$. What is the value of $\\dfrac ab$?", ["1/3", "1/2", "3/2", "2", "3"], "Multiply both sides by $a-b$ and collect the terms.", first(k / 6 for k in rng(1, 40) if k != 6 and abs((k / 6 + 1) / (k / 6 - 1) - 3) < 1e-9)),
    auto("16–20", "$n$ is a positive integer and $\\;(n+2)^2-n^2=84$. What is the value of $n$?", ["18", "19", "20", "21", "42"], "Use the difference of two squares.", first(n for n in rng(99) if (n + 2) ** 2 - n * n == 84)),
    auto("21–25", "$x+y=6$ and $\\;\\dfrac1x+\\dfrac1y=3$. What is the value of $x^2+y^2$?", ["12", "27", "32", "34", "36"], "Add the two fractions to find $xy$.", 36 - 2 * 6 / 3),
    auto("21–25", "What is the value of $\\;(2+1)(2^2+1)(2^4+1)(2^8+1)$?", ["2¹⁵ − 1", "2¹⁵", "2¹⁶ − 1", "2¹⁶", "2¹⁶ + 1"], "Multiply by $2-1$, which is 1. What does $(2-1)(2+1)$ make?", 3 * 5 * 17 * 257)),
]}

P = rng(1, 60)
T8 = {"id": "8", "file": "booklets/08-whole-number-solutions.js", "pdf": "", "name": "Whole-number solutions", "keys": ["x2", "frac", "br"], "sections": [
  section("linear", "Sums", "Equations like 3x + 4y = 25",
    "One equation with two unknowns has many solutions, but only a few of them are <b>positive integers</b>. "
    "Start with the letter that has the larger number in front of it: it has fewer possibilities. "
    "Once you have one solution, the others follow a pattern.",
    ("$x$ and $y$ are positive integers with $3x+4y=25$. Find all the solutions.", [("y=1:\\ 3x=21,\\ x=7", "try values of $y$"), ("y=4:\\ 3x=9,\\ x=3", "$y$ goes up by 3 and $x$ goes down by 4"), ("(7,1)\\text{ and }(3,4)", "")]),
    parts("$x$ and $y$ are positive integers with $5x+2y=31$.", "Is $x$ odd or even?",
          num("a", "How many solutions are there?", 3, "(1,13),\\ (3,8),\\ (5,3)", sum(5 * x + 2 * y == 31 for x in P for y in P)), num("b", "Find the largest possible value of $y$.", 13, "13", max(y for x in P for y in P if 5 * x + 2 * y == 31))),
    one("Mina buys some 7p stamps and some 4p stamps. She spends exactly 41p. How many stamps does she buy?", 8, "3+5=8", "Try 1, 2, 3, … of the 7p stamps.", first(a + b for a in P for b in P if 7 * a + 4 * b == 41)),
    one("Ten coins are worth £2 altogether. Each is a 5p, a 10p or a 50p coin, and there is at least one of each. How many 5p coins are there?", 4, "4\\times5+3\\times10+3\\times50=200", "Write two equations: one for the number of coins, one for the money. Subtract to remove the 5p coins.", first(a for a in rng(1, 10) for b in rng(1, 10) for c in rng(1, 10) if a + b + c == 10 and 5 * a + 10 * b + 50 * c == 200))),
  section("products", "Products", "Equations with xy",
    "If the equation contains $xy$, try to factorise. "
    "For $xy-x-y$, add 1: $\\;xy-x-y+1=(x-1)(y-1)$. "
    "For a fraction that must be an integer, the bottom must be a factor of the top. "
    "Then list the factor pairs.",
    ("$x$ and $y$ are positive integers, $x\\lt y$ and $xy-x-y=2$. Find them.", [("(x-1)(y-1)=3", "add 1 to both sides"), ("x-1=1,\\quad y-1=3", "3 is prime"), ("x=2,\\quad y=4", "")]),
    one("$x$ and $y$ are positive integers with $xy-x-y=4$. Find $x+y$.", 8, "2+6=8", "Add 1 to both sides and factorise.", first(x + y for x in P for y in P if x * y - x - y == 4)),
    parts("$x$ and $y$ are positive integers with $xy=3x+2y$.", "Rearrange it into $(x-2)(y-3)=6$.",
          num("a", "How many solutions are there?", 4, "4", sum(x * y == 3 * x + 2 * y for x in P for y in P)), num("b", "Find the largest possible value of $y$.", 9, "9", max(y for x in P for y in P if x * y == 3 * x + 2 * y))),
    one("For how many positive integers $n$ is $\\;\\dfrac{24}{n+1}\\;$ an integer?", 7, "n+1=2,3,4,6,8,12,24", "$n+1$ must be a factor of 24. Can $n+1$ be 1?", sum(24 % (n + 1) == 0 for n in P))),
  section("squares", "Squares", "Equations with squares",
    "<b>Adding squares:</b> list the squares and look for pairs. "
    "<b>Subtracting squares:</b> factorise $a^2-b^2$ and use factor pairs. "
    "The factors $a+b$ and $a-b$ are both odd or both even. "
    "Remember these right-angled triangles: 3, 4, 5 and 5, 12, 13 and 8, 15, 17.",
    ("A right-angled triangle has whole-number sides. The shortest is 5. Find the others.", [("c^2-b^2=25", "Pythagoras"), ("(c+b)(c-b)=25\\times1", "$5\\times5$ would make $b=0$"), ("c=13,\\quad b=12", "")]),
    one("A right-angled triangle has whole-number sides. The shortest is 7. Find its perimeter.", 56, "7+24+25=56", "Factorise $c^2-b^2=49$.", first(7 + b + c for b in rng(8, 99) for c in rng(b, 99) if 49 + b * b == c * c)),
    parts("$a$ and $b$ are positive integers with $a\\lt b$.", "List the square numbers and look for pairs.",
          num("a", "How many solutions does $a^2+b^2=65$ have?", 2, "1+64,\\quad16+49", sum(a * a + b * b == 65 for a in P for b in P if a < b)), num("b", "$a^2+b^2=50$. Find $a+b$.", 8, "1+7=8", first(a + b for a in P for b in P if a < b and a * a + b * b == 50))),
    one("$x$ and $y$ are positive integers with $x^2+y=30$. How many solutions are there?", 5, "x=1,2,3,4,5", "How large can $x$ be?", sum(x * x + y == 30 for x in P for y in P))),
  section("limits", "Limits", "Inequalities and limits",
    "An inequality can leave only a few integers. "
    "To count integers from 4 to 9, work out $9-4+1=6$. "
    "Don't forget 0 and the negative integers, unless the question says “positive”. "
    "If the letters can swap places, put them in order: $a\\leqslant b\\leqslant c$.",
    ("How many integers $n$ satisfy both $3n\\gt10$ and $2n+3\\lt20$?", [("n\\geqslant4", "from $3n\\gt10$"), ("n\\leqslant8", "from $2n\\lt17$"), ("8-4+1=5", "")]),
    parts("How many integers $n$ satisfy", "Find the smallest and the largest.",
          num("a", "$5\\lt3n-1\\leqslant20$?", 5, "3,4,5,6,7", sum(5 < 3 * n - 1 <= 20 for n in rng(-50, 50))), num("b", "$n^2\\lt50$?", 15, "-7\\text{ to }7", sum(n * n < 50 for n in rng(-50, 50)))),
    one("Three positive integers have a sum that is equal to their product. What is this sum?", 6, "1+2+3=1\\times2\\times3", "Put them in order, $a\\leqslant b\\leqslant c$. The sum is at most $3c$. So how large can $ab$ be?", first(a + b + c for a in rng(1, 20) for b in rng(a, 20) for c in rng(b, 20) if a + b + c == a * b * c)),
    one("$n$ is an integer. $n$ is more than 10, $2n$ is less than 40, and $3n$ is a multiple of 5. Find $n$.", 15, "15", "Between which two numbers is $n$?", first(n for n in rng(11, 20) if 3 * n % 5 == 0))),
  challenge("Look for a reason why there are only a few possibilities.",
    auto("1–15", "$x$ and $y$ are positive integers. How many solutions does $\\;2x+3y=20\\;$ have?", ["2", "3", "4", "6", "7"], "Is $y$ odd or even?", sum(2 * x + 3 * y == 20 for x in P for y in P)),
    auto("1–15", "A café has tables for 4 people and tables for 6 people. A group of 38 people fills every seat at their tables. What is the smallest number of tables they could use?", ["6", "7", "8", "9", "10"], "Use as many large tables as you can.", min(a + b for a in rng(20) for b in rng(20) if 4 * a + 6 * b == 38)),
    auto("16–20", "$x$ and $y$ are positive integers with $\\;xy+2x+3y=15$. What is the value of $x+y$?", ["3", "4", "5", "6", "8"], "Add 6 to both sides and factorise.", first(x + y for x in P for y in P if x * y + 2 * x + 3 * y == 15)),
    auto("16–20", "For how many positive integers $n$ is $n^2+48$ a square number?", ["0", "1", "2", "3", "4"], "Call the square $m^2$. Then $m^2-n^2=48$. Both factors must be even.", sum(sq(n * n + 48) for n in rng(1, 200))),
    auto("21–25", "For example, $15=4+5+6$. In how many ways can 45 be written as the sum of two or more positive integers in a row?", ["2", "3", "4", "5", "6"], "Take 2 numbers, then 3, then 4 and so on. When does it work?", sum(sum(rng(a, b)) == 45 for a in rng(1, 45) for b in rng(a + 2, 47))),
    auto("21–25", "$x$ and $y$ are positive integers with $\\;\\dfrac1x-\\dfrac1y=\\dfrac16$. How many solutions are there?", ["3", "4", "5", "6", "9"], "$\\frac1x$ is more than $\\frac16$. What does that tell you about $x$?", sum(6 * (y - x) == x * y for x in rng(1, 100) for y in rng(1, 100)))),
]}

inc = lambda n, hi: combinations(rng(1, hi), n)
T9 = {"id": "9", "file": "booklets/09-averages.js", "pdf": "", "name": "Averages", "keys": ["frac", "br"], "sections": [
  section("totals", "Use totals", "Turn a mean into a total",
    "<b>First step:</b> multiply the mean by how many numbers there are. "
    "You can add and subtract totals, but you can't add and subtract means. "
    "When a number joins or leaves, find the total before and after.",
    ("Five numbers have mean 8. A sixth number is added, and the mean becomes 9. What is the sixth number?", [("5\\times8=40", "total before"), ("6\\times9=54", "total after"), ("54-40=14", "")]),
    parts("", "Find the totals before and after.",
          num("a", "Four numbers have mean 7. A fifth number makes the mean 8. Find the fifth number.", 12, "40-28=12", 5 * 8 - 4 * 7), num("b", "Six numbers have mean 10. One is removed, and the mean becomes 9. Which number was removed?", 15, "60-45=15", 60 - 45)),
    one("In a test, 12 boys have a mean mark of 60 and 18 girls have a mean mark of 70. Find the mean mark of all 30 students.", 66, "\\tfrac{720+1260}{30}=66", "It is not 65, because there are more girls. Use totals.", (12 * 60 + 18 * 70) / 30),
    one("Noor has a mean of 72 marks after three tests. What must she score in the fourth test to bring her mean up to 75?", 84, "300-216=84", "What total does she need after four tests?", 4 * 75 - 3 * 72)),
  section("median", "Median, mode, range", "Median, mode and range",
    "Write the numbers in order, with spaces for the ones you don't know. "
    "With 5 numbers, the median is the 3rd. With 6, it is halfway between the 3rd and 4th. "
    "The mode has to appear more often than any other number. "
    "Fill in what you know, then use the total.",
    ("Five integers have mode 4, median 6 and range 5, and the smallest is 4. What is the largest possible total?", [("4,\\ 4,\\ 6,\\ \\_,\\ 9", "mode, median and range"), ("4,\\ 4,\\ 6,\\ 8,\\ 9", "9 can't appear twice, as 4 is the only mode"), ("31", "")]),
    parts("", "Write an equation for the total.",
          num("a", "The numbers 2, 6, $x$, 11, 13 are in order. The mean is equal to the median. Find $x$.", 8, "32+x=5x", first(x for x in rng(6, 12) if (32 + x) / 5 == x)), num("b", "The numbers 1, 4, 4, 9 and $n$ have a mean equal to their mode, which is 4. Find $n$.", 2, "20-18=2", 5 * 4 - 18)),
    one("Five positive integers have median 6. The only mode is 4. What is the smallest possible total?", 29, "4,4,6,7,8", "How many 4s are there? Can 6 appear twice?", min(sum(c) for c in ((a, b, 6, d, e) for a in rng(1, 7) for b in rng(a, 7) for d in rng(6, 12) for e in rng(d, 12)) if c.count(4) > max(c.count(k) for k in set(c) - {4}))),
    one("Six numbers are in order. The smallest is 2, the range is 10, the median is 7 and the mean is 7. Find the sum of the second and fifth numbers.", 14, "42-(2+12)-14=14", "The 3rd and 4th numbers add up to $2\\times7$.", 42 - 2 - 12 - 14)),
  section("extremes", "Largest and smallest", "Largest and smallest possible",
    "The total is fixed. So to make one number as <b>large</b> as possible, make all the others as <b>small</b> as possible. "
    "Check whether the numbers must be different, positive or integers. "
    "If the median is fixed, some numbers can't go below it.",
    ("Five different positive integers have mean 10. What is the largest possible value of any of them?", [("5\\times10=50", "total"), ("1+2+3+4=10", "make the other four as small as possible"), ("50-10=40", "")]),
    parts("Four positive integers have mean 6. Find the largest possible value of any of them if", "The total is 24.",
          num("a", "the four integers are all different", 18, "24-(1+2+3)=18", max(c[3] for c in inc(4, 24) if sum(c) == 24)), num("b", "the median is 5", 13, "1,5,5,13", max(d for a in rng(1, 25) for b in rng(a, 25) for c in rng(b, 25) for d in [24 - a - b - c] if d >= c and b + c == 10), hint="The two middle numbers add up to 10. What is the smallest the first number can be?")),
    one("Each of five tests is marked out of 100. Omar's mean is 90. What is the lowest mark he could have in any one test?", 50, "450-400=50", "Make the other four marks as high as possible.", 450 - 400),
    one("Five different positive integers have median 9. What is the smallest possible mean?", "6.6", "\\tfrac{1+2+9+10+11}5=6.6", "Make each number as small as it can be.", min(sum(c) for c in inc(5, 14) if c[2] == 9) / 5)),
  section("changes", "Changing the data", "What happens if every number changes?",
    "If you add 3 to every number, the mean goes up by 3. "
    "If you double every number, the mean doubles. "
    "If only one number changes, share the change between all of them. "
    "For numbers in equal steps, the mean is halfway between the first and the last.",
    ("The mean of $a$, $b$ and $c$ is 5. Find the mean of $2a+1$, $2b+1$ and $2c+1$.", [("5\\times2=10", "doubling doubles the mean"), ("10+1=11", "adding 1 to each adds 1 to the mean")]),
    parts("The mean of $x$, $y$ and $z$ is 6. Find the mean of", "The total $x+y+z$ is 18.",
          num("a", "$x+1$, $y+2$ and $z+3$", 8, "\\tfrac{18+6}3=8", (18 + 6) / 3), num("b", "$x$, $y$, $z$ and 10", 7, "\\tfrac{28}4=7", 28 / 4)),
    one("The mean of ten numbers is worked out as 15. Then someone notices that one number was typed as 42 instead of 24. What is the correct mean?", "13.2", "15-\\tfrac{18}{10}=13.2", "How much too big was the total?", (150 - 18) / 10),
    parts("Find the mean of", "The numbers go up in equal steps.",
          num("a", "$1,2,3,\\dots,19$", 10, "\\tfrac{1+19}2=10", mean(*rng(1, 20))), num("b", "$5,10,15,\\dots,95$", 50, "\\tfrac{5+95}2=50", mean(*rng(5, 96, 5))))),
  challenge("Write down the total before you do anything else.",
    auto("1–15", "What is the mean of $\\tfrac12$, $\\tfrac13$ and $\\tfrac16$?", ["1/6", "1/4", "1/3", "1/2", "1"], "Add them first.", float((Fr(1, 2) + Fr(1, 3) + Fr(1, 6)) / 3)),
    auto("1–15", "Five even numbers in a row have mean 18. What is the largest of them?", ["18", "20", "22", "24", "26"], "Where is the mean, compared with the five numbers?", first(n + 8 for n in rng(0, 99, 2) if n + 4 == 18)),
    auto("16–20", "A team has 11 players with a mean age of 23. One player, aged 33, is replaced by a new player. The mean age is now 22. How old is the new player?", ["12", "21", "22", "23", "32"], "How much does the total go down by?", 11 * 22 - (11 * 23 - 33)),
    auto("16–20", "Five different positive integers have mean 8 and median 9. What is the largest possible value of any of them?", ["16", "17", "18", "19", "28"], "Make the other numbers as small as possible. Don't forget the 4th one.", max(c[4] for c in inc(5, 41) if sum(c) == 40 and c[2] == 9)),
    auto("21–25", "Five different positive integers have mean 12. What is the largest possible value of the second largest number?", ["25", "26", "27", "28", "51"], "Make the three smallest as small as possible. Then split what is left between the two largest.", max(d for d in rng(4, 60) for e in rng(d + 1, 60) if d + e == 60 - 6)),
    auto("21–25", "When 15 is added to a list of numbers, the mean goes up by 2. When 1 is then added to the new list, the mean goes down by 1. How many numbers were in the original list?", ["3", "4", "5", "6", "8"], "Call the first mean $m$ and the number of values $n$. Write each new total in two ways.", first(n for n in rng(1, 50) for m in rng(50) if m * n + 15 == (m + 2) * (n + 1) and m * n + 16 == (m + 1) * (n + 2)))),
]}
BOOKLETS = [T6, T7, T8, T9]
