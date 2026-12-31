from math import isqrt, pi, sqrt
from common import EX, auto, challenge, fig, num, one, parts, pic, pick, section

first = next
rng = range
isp = lambda n: n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
AT, ST, NT = OPT3 = ["Always", "Sometimes", "Never"]


def truth(vals):
    v = [bool(x) for x in vals]
    return 0 if all(v) else 2 if not any(v) else 1


def unshare(end):
    """Undo: each player in turn doubles the other two. Works back from equal amounts."""
    a = [end] * 3
    for loser in (2, 1, 0):
        b = [x / 2 for x in a]
        b[loser] = a[loser] + sum(b[i] for i in range(3) if i != loser)
        a = b
    return a


def meet(d, u, v):
    return 2 * d / (d / u + d / v)


T7 = {"id": "T7", "file": "booklets/T7-use-the-options-or-work-backwards.js", "pdf": "", "name": "Use the options or work backwards", "keys": ["x2", "sqrt", "frac", "br"], "sections": [
  section("backwards", "Work backwards", "Start at the end and undo each step",
    "<b>When to use it:</b> you know how something ended, and want to know how it started. "
    "Write the steps in order. "
    "Then go back from the last step to the first, doing the opposite each time. "
    "The opposite of “take away half” is “double what is left”. "
    "Check by going forwards again.",
    ("I think of a number. I multiply it by 3, take away 5, then divide by 2. The answer is 8. What was my number?", [("8\\times2=16", "undo ÷ 2"), ("16+5=21", "undo − 5"), ("21\\div3=7", "undo × 3")]),
    parts("Find the number I started with.", "Undo the last step first.",
          num("a", "I double it, add 6, then divide by 4. The answer is 5.", 7, "7", first(n for n in rng(99) if (2 * n + 6) / 4 == 5)), num("b", "I take the square root, add 3, then double. The answer is 14.", 16, "16", first(n for n in rng(99) if 2 * (sqrt(n) + 3) == 14)), num("c", "I find a third of it, then half of that. The answer is 8.", 48, "48", first(n for n in rng(99) if n / 3 / 2 == 8))),
    parts("Each day, Omar eats half of his sweets and then gives one to his sister.", "To undo a day, add 1 and then double.",
          num("a", "He has 3 sweets left after one day. How many did he start with?", 8, "(3+1)\\times2=8", first(n for n in rng(0, 200, 2) if n / 2 - 1 == 3)), num("b", "On another occasion, he has 3 left after two days. How many did he start with?", 18, "18", first(n for n in rng(0, 200) if (n / 2 - 1) / 2 - 1 == 3))),
    one("In a sale, a coat has 20% taken off. Then a voucher takes off another £5. The coat now costs £35. What was the original price, in pounds?", 50, "40\\div0.8=50", "Undo the voucher first. Then 80% of the price is what you have.", (35 + 5) / .8),
    parts("The patch of lilies on a pond doubles in area every day. It covers the whole pond on day 30.", "Go back one day at a time from day 30.",
          num("a", "On which day did it cover half of the pond?", 29, "29", first(d for d in rng(31) if 2 ** (30 - d) == 2)), num("b", "On which day did it cover one eighth of the pond?", 27, "27", first(d for d in rng(31) if 2 ** (30 - d) == 8)))),
  section("rule-out", "Rule out options", "Use the options to save time",
    "The five options are extra information, so read them before you start. "
    "Rule options out by last digit, by rough size, or by odd and even. "
    "If only one option is left, you are finished. "
    "This works best in Questions 1–15. The harder options are chosen to catch you out.",
    ("Which of these is $19\\times21$? $\\quad 299\\quad 349\\quad 398\\quad 399\\quad 409$", [("9\\times1=9", "last digit 9: not 398"), ("20\\times20=400", "so close to 400"), ("399", "$20^2-1$, so just under 400")]),
    {**one("", 0, "", "", 0), "stem": "Which of these is equal to $23\\times47$?", "hint": "What is the last digit? Roughly how big is $23\\times47$?", "parts": [pick("", "", ["981", "1071", "1081", "1181", "2081"], 2, "1081", (981, 1071, 1081, 1181, 2081).index(23 * 47))]},
    {**one("", 0, "", "", 0), "stem": "Only one of these is prime. Which is it?", "hint": "Test each one for 3 and 7.", "parts": [pick("", "", ["51", "57", "87", "91", "97"], 4, "97", first(i for i, n in enumerate((51, 57, 87, 91, 97)) if isp(n)))]},
    {**one("", 0, "", "", 0), "stem": "Which of these fractions is the largest?", "hint": "Compare each one with a half.", "parts": [pick("", "", ["2/5", "6/11", "3/7", "4/9", "5/12"], 1, "\\tfrac6{11}", max(rng(5), key=lambda i: (2 / 5, 6 / 11, 3 / 7, 4 / 9, 5 / 12)[i]))]},
    {**one("", 0, "", "", 0), "stem": "$x$ is positive and $\\;x^2-x=56$. What is $x$?", "hint": "Don't solve the equation. Try the options.", "parts": [pick("", "", ["5", "6", "7", "8", "9"], 3, "8", first(i for i, x in enumerate((5, 6, 7, 8, 9)) if x * x - x == 56))]}),
  section("easy-numbers", "Try a number", "Try a number and adjust",
    "If a question has percentages but no amounts, start with 100. "
    "If it gives a speed but no distance, choose a distance that divides nicely. "
    "You can also guess an answer, see how far out it is, and correct it.",
    ("There are 10 animals in a field: hens and goats. They have 28 legs altogether. How many are goats?", [("10\\text{ hens have }20\\text{ legs}", "guess that they are all hens"), ("28-20=8", "8 legs too few"), ("8\\div2=4\\text{ goats}", "swapping a hen for a goat adds 2 legs")]),
    parts("", "Start with 100, or with a 10 by 10 square.",
          num("a", "A price goes up by 50% and then down by 50%. What percentage of the original price is it now?", 75, "75\\%", 100 * 1.5 * .5), num("b", "One pair of opposite sides of a square gets 10% longer. The other pair gets 10% shorter. What percentage of the original area is the new area?", 99, "11\\times9=99", 1.1 * .9 * 100)),
    one("Tickets cost £3 for children and £5 for adults. 20 tickets cost £76 altogether. How many adult tickets were there?", 8, "8", "What would 20 child tickets cost? How much does each swap add?", first(a for a in rng(21) if 5 * a + 3 * (20 - a) == 76)),
    one("The number $a$ is 25% bigger than $b$. By what percentage is $b$ smaller than $a$?", 20, "\\tfrac{25}{125}=20\\%", "Choose $b=100$.", (125 - 100) / 125 * 100),
    one("Zara cycles to school at 10 km/h and comes back by the same route at 15 km/h. Find her average speed for the whole journey, in km/h.", 12, "60\\div5=12", "The answer is not 12.5. Choose a distance that 10 and 15 both divide into.", meet(7, 10, 15))),
  challenge("Don't rely on the options for the hardest questions. Use them to check your answer.",
    auto("1–15", "I think of a positive number, add 4, and square the result. I get 81. What was my number?", ["3", "5", "6", "9", "13"], "Undo the squaring first.", first(n for n in rng(50) if (n + 4) ** 2 == 81)),
    auto("1–15", "A jug is two thirds full. After 5 cups are poured out, it is one quarter full. How many cups does the full jug hold?", ["8", "10", "12", "15", "20"], "The answer must be easy to divide by 3 and by 4.", first(c for c in rng(12, 100, 12) if c * 2 // 3 - 5 == c // 4)),
    auto("1–15", "Three whole numbers in a row multiply to give 2730. What is the middle number?", ["12", "13", "14", "15", "16"], "The middle number cubed is close to 2730. Then check the last digits.", first(n for n in rng(2, 50) if (n - 1) * n * (n + 1) == 2730)),
    auto("16–20", "$x$ is positive and $\\;x+\\sqrt x=90$. What is the value of $x$?", ["25", "36", "64", "72", "81"], "Which options are square numbers?", first(n * n for n in rng(1, 20) if n * n + n == 90)),
    auto("16–20", "$\\sqrt{x+7}+\\sqrt x=7$. What is the value of $x$?", ["2", "4", "9", "16", "18"], "For which options are both $x$ and $x+7$ square numbers?", first(x for x in (2, 4, 9, 16, 18) if abs(sqrt(x + 7) + sqrt(x) - 7) < 1e-9)),
    auto("21–25", "Ava, Ben and Cleo play three rounds of a game. The loser of each round doubles the number of counters that each of the other two has. Ava loses the first round, Ben the second and Cleo the third. They now have 8 counters each. How many did Ava have at the start?", ["7", "8", "12", "13", "16"], "Work back one round at a time. The total number of counters never changes.", unshare(8)[0])),
]}

S = [-3, -2, -1, 1, 2, 3, 4, 5]
xs = [k / 100 for k in rng(1, 400)]
smallp = [p for p in rng(2, 60) if isp(p)]
pairs = [(a / 2, b / 2) for a in rng(1, 12) for b in rng(a + 1, 14)]
trip = [(a, b, c) for a in rng(6) for b in rng(6) for c in rng(6) if (a + b + c) % 2 == 0]
u = .37

T8 = {"id": "T8", "file": "booklets/T8-test-an-example.js", "pdf": "", "name": "Test an example or special case", "keys": ["x2", "sqrt", "frac", "pi", "br"], "sections": [
  section("must", "Must or could?", "Does it always work?",
    "<b>When to use it:</b> the question says “must be”, “always” or “which of these statements”. "
    "One example that fails is enough to show that something isn't always true. "
    "Don't only try 2 and 3. Try 0, 1, a negative number and a fraction such as $\\tfrac12$. "
    "Examples can't prove that something is always true, but they help you see why it might be.",
    ("Is $n^2$ always bigger than $n$?", [("n=5:\\quad 25\\gt5", "true"), ("n=1:\\quad 1=1", "not bigger"), ("n=\\tfrac12:\\quad\\tfrac14\\lt\\tfrac12", "smaller, so the answer is no")]),
    parts("Is each statement always, sometimes or never true?", "Try several examples, including unusual ones.",
          pick("a", "$n$ is an integer. $\\;n^2\\geqslant n$", OPT3, 0, "\\text{Always}", truth(n * n >= n for n in rng(-50, 50))),
          pick("b", "The sum of two prime numbers is even.", OPT3, 1, "\\text{Sometimes: }2+3=5", truth((p + q) % 2 == 0 for p in smallp for q in smallp), hint="Which prime is the odd one out?"),
          pick("c", "$n$ is an integer. $\\;n^2+n\\;$ is odd.", OPT3, 2, "\\text{Never}", truth((n * n + n) % 2 == 1 for n in rng(-50, 50))),
          pick("d", "$x$ is positive. $\\;\\sqrt x\\lt x$", OPT3, 1, "\\text{Sometimes: not when }x\\leqslant1", truth(sqrt(x) < x for x in xs), hint="Try $x=\\frac14$.")),
    parts("Find the smallest example that shows the statement is false.", "Test values in order.",
          num("a", "“When $n$ is a positive integer, $n^2+n+11$ is always prime.” Find the smallest $n$ that fails.", 10, "10^2+10+11=121=11^2", first(n for n in rng(1, 99) if not isp(n * n + n + 11))),
          num("b", "“When $p$ is prime, $2^p-1$ is always prime.” Find the smallest $p$ that fails.", 11, "2^{11}-1=2047=23\\times89", first(p for p in smallp if not isp(2 ** p - 1)))),
    one("$a$ and $b$ are positive numbers and $a\\lt b$. How many of these must be true? <br>$a^2\\lt b^2\\quad$ $\\dfrac1a\\lt\\dfrac1b\\quad$ $a-b\\lt0\\quad$ $a+1\\lt b+1\\quad$ $\\dfrac ab\\gt1$", 3, "a^2\\lt b^2,\\quad a-b\\lt0,\\quad a+1\\lt b+1", "Try $a=1$, $b=2$, then try fractions.",
        sum(all(f(a, b) for a, b in pairs) for f in (lambda a, b: a * a < b * b, lambda a, b: 1 / a < 1 / b, lambda a, b: a - b < 0, lambda a, b: a + 1 < b + 1, lambda a, b: a / b > 1))),
    {**one("", 0, "", "", 0), "stem": "$x$ is between $-1$ and $0$. Which of these is the largest?", "hint": "Try $x=-\\frac12$.", "parts": [pick("", "", ["x", "x²", "x³", "−x", "1/x"], 3, "-x", max(rng(5), key=lambda i: (-u, u * u, -u ** 3, u, -1 / u)[i]))]}),
  section("choose", "Choose easy numbers", "Choose your own numbers",
    "If the answer doesn't depend on the actual numbers, you can choose them. "
    "Pick numbers that fit all the information and make the arithmetic easy. "
    "For fractions, choose a total that all the denominators divide into. "
    "Check that your numbers really do fit what you were told.",
    ("$\\tfrac23$ of a class are girls. $\\tfrac14$ of the girls and $\\tfrac12$ of the boys play tennis. What fraction of the class play tennis?", [("12\\text{ students}:\\ 8\\text{ girls},\\ 4\\text{ boys}", "choose a class of 12"), ("2+2=4\\text{ play tennis}", ""), ("\\tfrac4{12}=\\tfrac13", "")]),
    parts("", "Choose simple values that fit, then work out what you want.",
          num("a", "Half of $x$ is equal to a third of $y$. Find $\\dfrac xy$.", "2/3", "x=2,\\ y=3:\\quad\\tfrac23", (1 / 3) / (1 / 2)), num("b", "$a$ is 40% of $b$, and $b$ is 50% of $c$. What percentage of $c$ is $a$?", 20, "20\\%", .4 * .5 * 100)),
    parts("Find the value of", "Choose a value for $b$, and use it to find $a$.",
          num("a", "$\\dfrac{a+b}{a-b}\\;$ when $a=3b$", 2, "\\tfrac{4b}{2b}=2", (3 * 7 + 7) / (3 * 7 - 7)), num("b", "$\\dfrac{a^2+b^2}{ab}\\;$ when $a=2b$", "5/2", "\\tfrac{5b^2}{2b^2}=\\tfrac52", (14 ** 2 + 49) / (14 * 7))),
    one("In a choir, $\\tfrac35$ are adults. $\\tfrac13$ of the adults and $\\tfrac34$ of the children sing the high part. What fraction of the choir sing the high part?", "1/2", "\\tfrac{4+6}{20}=\\tfrac12", "Choose a choir of 20 people.", 3 / 5 / 3 + 2 / 5 * 3 / 4),
    one("A rectangle has its length increased by 25% and its width decreased by 20%. What percentage of the original area is the new area?", 100, "125\\times0.8=100", "Choose a 100 by 100 rectangle, or 4 by 5.", 1.25 * .8 * 100)),
  section("special", "Special positions", "Move to an easy position",
    "Sometimes a question says “any point” or doesn't fix the diagram, but still has one answer. "
    "Then the answer must be the same in every position. "
    "So move the point to the middle, to a corner, or to an edge. "
    "This finds the answer. It doesn't prove it.",
    ("$P$ is any point inside a square of side 6. $P$ is joined to all four corners. Find the total area of the top and bottom triangles.", [("\\text{Move }P\\text{ to the centre}", "all four triangles are now equal"), ("36\\div4=9", "area of each"), ("9+9=18", "")]),
    one("$P$ is any point inside an equilateral triangle of height 10. Find the sum of the distances from $P$ to the three sides.", 10, "10", "Move $P$ to a corner. What are the three distances?", 3 * 10 / 3),
    one("$AB$ has length 12. A point $P$ is chosen anywhere on $AB$. Semicircles are drawn with diameters $AP$ and $PB$. Find the total length of the two curved arcs.", "6pi", "6\\pi", "Put $P$ in the middle, or let it move to the end of the line.", pi * 5 / 2 + pi * 7 / 2, web="Give your answer in terms of $\\pi$.", **EX),
    pic(one("Two squares have side 4. A corner of one is at the centre of the other, and it can turn about that point. Find the area of the overlap.", 4, "\\tfrac14\\times16=4", "Turn the square until its sides line up with the other square.", (lambda n: 16 * sum(1 for i in rng(n) for j in rng(n) for x, y in [(-2 + 4 * (i + .5) / n, -2 + 4 * (j + .5) / n)] if x * .9063078 + y * .4226183 > 0 and -x * .4226183 + y * .9063078 > 0) / n ** 2)(600), tol=.02), "rot_square", "Two equal squares; a corner of the tilted one is at the centre of the other, and the overlap is shaded", 210),
    one("$P$ is any point on the longest side of a right-angled isosceles triangle. The two equal sides are 5. Lines from $P$ at right angles to the equal sides make a rectangle. Find the perimeter of the rectangle.", 10, "10", "Move $P$ to the middle of the side.", 2 * (1.7 + (5 - 1.7)))),
  challenge("Trying an example is quick, but check a second example before you decide.",
    {**auto("1–15", "$n$ is an integer. Which of these is always odd?", ["1", "2", "3", "4", "5"], "Try $n=1$ and $n=2$.", 1 + first(i for i, f in enumerate((lambda n: n + 1, lambda n: 3 * n, lambda n: n * n, lambda n: 2 * n + 5, lambda n: n * n + 2)) if all(f(n) % 2 for n in S))), "X": ["n + 1", "3n", "n²", "2n + 5", "n² + 2"]},
    {**auto("1–15", "$x$ is between 0 and 1. Which of these is the largest?", ["1", "2", "3", "4", "5"], "Try $x=\\frac14$.", 1 + max(rng(5), key=lambda i: (1 / u, sqrt(u), u, u * u, u ** 3)[i])), "X": ["1/x", "√x", "x", "x²", "x³"]},
    auto("16–20", "$2x=3y=4z$, and none of the numbers is 0. What is the value of $\\;\\dfrac{x+y}z$?", ["5/4", "5/2", "10/3", "7/2", "5"], "Choose a value for $2x$ that 2, 3 and 4 all divide into.", (1 / 2 + 1 / 3) / (1 / 4)),
    auto("16–20", "Last year a club had equal numbers of boys and girls. This year there are 20% more boys and 10% fewer girls. What is the percentage increase in the total?", ["0%", "5%", "10%", "15%", "30%"], "Choose 100 boys and 100 girls last year.", (120 + 90 - 200) / 200 * 100),
    auto("21–25", "$a$, $b$ and $c$ are integers and $a+b+c$ is even. How many of these must be even? <br>$abc\\quad$ $a^2+b^2+c^2\\quad$ $ab+bc+ca\\quad$ $(a-b)(b-c)(c-a)$", ["0", "1", "2", "3", "4"], "Try three even numbers, then one even and two odd.",
         sum(all(f(*t) % 2 == 0 for t in trip) for f in (lambda a, b, c: a * b * c, lambda a, b, c: a * a + b * b + c * c, lambda a, b, c: a * b + b * c + c * a, lambda a, b, c: (a - b) * (b - c) * (c - a)))),
    auto("21–25", "A triangle has sides 13, 13 and 10. $P$ is a point on the side of length 10. What is the sum of the distances from $P$ to the two equal sides?", ["60/13", "8", "120/13", "10", "12"], "Move $P$ to one end of the side. One of the distances becomes 0.", 2 * 60 / 13)),
]}
for q in T8["sections"][-1]["qs"]:          # options that are expressions, not numbers
    if "X" in q:
        X = q.pop("X")
        q["parts"][0]["opts"] = [f"{a})  {o}" for a, o in zip("ABCDE", X)]
BOOKLETS = [T7, T8]
