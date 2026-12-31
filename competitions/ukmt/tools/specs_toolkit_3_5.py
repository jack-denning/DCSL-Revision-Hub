from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import factorial, prod, sqrt
from common import auto, challenge, num, one, parts, pic, section

first = next
rng = range


def cyc(f, x, n):
    """The nth term, starting from x."""
    for _ in range(n - 1):
        x = f(x)
    return x


T3 = {"id": "T3", "file": "booklets/T3-spot-the-structure.js", "pdf": "", "name": "Spot the structure", "keys": ["x2", "pow", "frac", "br"], "sections": [
  section("numbers", "In numbers", "Structure in numbers",
    "<b>When to use it:</b> the calculation looks far too long to do by hand. "
    "That is a clue: something must cancel, pair up or repeat. "
    "Write out the first few terms without working them out, and look for a pattern. "
    "Adding equal powers is multiplying: $2^5+2^5=2\\times2^5=2^6$.",
    ("Work out $\\left(1-\\tfrac12\\right)\\left(1-\\tfrac13\\right)\\left(1-\\tfrac14\\right)$.", [("\\tfrac12\\times\\tfrac23\\times\\tfrac34", "work out each bracket"), ("\\tfrac14", "the 2s and 3s cancel")]),
    parts("Work out", "Write each bracket as a single fraction, then cancel.",
          num("a", "$\\left(1-\\tfrac12\\right)\\left(1-\\tfrac13\\right)\\dots\\left(1-\\tfrac1{10}\\right)$", "1/10", "\\tfrac1{10}", float(prod(1 - Fr(1, k) for k in rng(2, 11)))), num("b", "$\\left(1+\\tfrac12\\right)\\left(1+\\tfrac13\\right)\\dots\\left(1+\\tfrac19\\right)$", 5, "\\tfrac{10}2=5", float(prod(1 + Fr(1, k) for k in rng(2, 10))))),
    parts("Work out", "Pair up the terms.",
          num("a", "$(2+4+6+\\dots+100)$ $-\\,(1+3+5+\\dots+99)$", 50, "50\\times1=50", sum(rng(2, 101, 2)) - sum(rng(1, 100, 2))), num("b", "$20^2-19^2+18^2-17^2$ $+\\dots+2^2-1^2$", 210, "39+35+\\dots+3=210", sum(n * n if n % 2 == 0 else -n * n for n in rng(1, 21)), hint="Use $a^2-b^2=(a+b)(a-b)$ on each pair. What does it leave you to add?")),
    parts("Find $n$.", "How many equal powers are being added? Write that number as a power.",
          num("a", "$2^{10}+2^{10}=2^n$", 11, "11", first(n for n in rng(50) if 2 ** n == 2 ** 11)), num("b", "$3^8+3^8+3^8=3^n$", 9, "9", first(n for n in rng(50) if 3 ** n == 3 * 3 ** 8)), num("c", "$2^{12}-2^{11}=2^n$", 11, "11", first(n for n in rng(50) if 2 ** n == 2 ** 12 - 2 ** 11), hint="Write $2^{12}$ as $2\\times2^{11}$.")),
    parts("Work out", "$1001\\times47=47047$. What happens when you multiply by 1001?",
          num("a", "$123\\,123\\div1001$", 123, "123", 123123 / 1001), num("b", "$454\\,545\\div10\\,101$", 45, "45", 454545 / 10101))),
  section("blocks", "In algebra", "Treat a block as one thing",
    "You often don't need $x$ at all. "
    "Look for the expression you were given inside the one you want. "
    "Then swap the whole block for its value. "
    "Squaring $x+\\frac1x$ is useful, because $x\\times\\frac1x=1$.",
    ("$x+\\dfrac1x=3$. Find $x^2+\\dfrac1{x^2}$.", [("\\left(x+\\tfrac1x\\right)^2=x^2+2+\\tfrac1{x^2}", "square the block"), ("9=x^2+\\tfrac1{x^2}+2", ""), ("x^2+\\tfrac1{x^2}=7", "")]),
    parts("", "Find the given expression hiding inside the one you want.",
          num("a", "$3x+2y=7$. Find $9x+6y+4$.", 25, "3\\times7+4=25", 9 * 1 + 6 * 2 + 4), num("b", "$x^2+5x=4$. Find $2x^2+10x-3$.", 5, "2\\times4-3=5", (lambda x: 2 * x * x + 10 * x - 3)((-5 + sqrt(41)) / 2)), num("c", "$x^2+5x=4$. Find $(x+2)(x+3)$.", 10, "4+6=10", (lambda x: (x + 2) * (x + 3))((-5 + sqrt(41)) / 2), hint="Expand the brackets first.")),
    parts("$x+\\dfrac1x=4$. Find", "Square both sides of the equation you were given.",
          num("a", "$x^2+\\dfrac1{x^2}$", 14, "16-2=14", (lambda x: x ** 2 + x ** -2)(2 + sqrt(3))), num("b", "$x^4+\\dfrac1{x^4}$", 194, "14^2-2=194", (lambda x: x ** 4 + x ** -4)(2 + sqrt(3)), hint="Do the same thing again, starting with your answer to (a).")),
    parts("$2^x=5$. Find", "Use the laws of indices to find $2^x$ inside each one.",
          num("a", "$2^{x+3}$", 40, "5\\times8=40", 5 * 2 ** 3), num("b", "$2^{x-1}$", "2.5", "5\\div2=2.5", 5 / 2), num("c", "$4^x$", 25, "\\left(2^x\\right)^2=25", 5 ** 2)),
    parts("$\\dfrac ab=\\dfrac23\\;$ and $\\;\\dfrac bc=\\dfrac45$. Find", "Multiply fractions so that something cancels, or split a fraction into two.",
          num("a", "$\\dfrac ac$", "8/15", "\\tfrac23\\times\\tfrac45=\\tfrac8{15}", 8 / 15), num("b", "$\\dfrac{a+b}b$", "5/3", "\\tfrac23+1=\\tfrac53", (8 + 12) / 12))),
  section("patterns", "In patterns", "Patterns and cycles",
    "Work out the first five or six terms before you do anything else. "
    "If the terms repeat, find the length of the cycle, then use the remainder. "
    "If the pattern grows by the same amount each time, find how much each step adds. "
    "The first $n$ odd numbers add up to $n^2$.",
    ("The letters ABCDE are repeated: ABCDEABCDE… Find the 88th letter.", [("88=5\\times17+3", "the cycle has length 5"), ("\\text{C}", "the 3rd letter in the cycle")]),
    one("A sequence starts with 2. To get the next term, subtract the last term from 1, then divide 1 by the result. So the second term is $\\dfrac1{1-2}=-1$. Find the 50th term.", -1, "-1", "Write out the first four terms. How long is the cycle?", float(cyc(lambda x: 1 / (1 - x), Fr(2), 50))),
    pic(parts("Squares are made in a row from matchsticks, as shown.", "How many matchsticks does each extra square need?",
          num("a", "How many matchsticks are needed for 20 squares?", 61, "3\\times20+1=61", 4 + 19 * 3), num("b", "What is the largest number of squares that can be made with 100 matchsticks?", 33, "33", max(n for n in rng(1, 100) if 4 + 3 * (n - 1) <= 100))), "match_squares", "Four squares in a row made from matchsticks", 230),
    parts("", "The first $n$ odd numbers add up to $n^2$.",
          num("a", "Work out $1+3+5+\\dots+39$.", 400, "20^2=400", sum(rng(1, 40, 2))), num("b", "$1+3+5+\\dots+k=900$. Find $k$.", 59, "59", first(k for k in rng(1, 200, 2) if sum(rng(1, k + 1, 2)) == 900), hint="How many odd numbers are there? What is the last one?")),
    one("$\\dfrac17=0.142857142857\\dots$ and the digits keep repeating. Find the 50th digit after the decimal point.", 4, "4", "The cycle has length 6. Find the remainder.", 10 ** 50 // 7 % 10)),
  challenge("If a question has a very large number in it, try the same question with a small number first.",
    auto("1–15", "What is half of $2^{20}$?", ["1²⁰", "2¹⁰", "4¹⁰", "2¹⁹", "2²¹"], "$2^{20}$ is twenty 2s multiplied together. What does halving do?", 2 ** 20 / 2),
    auto("1–15", "$5a-3b=8$. What is the value of $15a-9b-20$?", ["4", "6", "8", "12", "24"], "What do you multiply $5a-3b$ by?", 15 * 1.6 - 20),
    auto("16–20", "A sequence starts with 1. If a term is even, halve it to get the next term. If it is odd, add 5. What is the 100th term?", ["1", "2", "3", "4", "8"], "Write out terms until one repeats.", cyc(lambda x: x // 2 if x % 2 == 0 else x + 5, 1, 100)),
    auto("16–20", "What is the value of $\\dfrac1{1\\times2}+\\dfrac1{2\\times3}$ $+\\,\\dfrac1{3\\times4}+\\dots+\\dfrac1{19\\times20}$?", ["9/10", "19/20", "1", "20/19", "21/20"], "$\\frac1{2\\times3}=\\frac12-\\frac13$. Do the others split in the same way?", float(sum(Fr(1, k * (k + 1)) for k in rng(1, 20)))),
    auto("21–25", "$x-\\dfrac1x=3$. What is the value of $x^2+\\dfrac1{x^2}$?", ["7", "8", "9", "10", "11"], "Square both sides. Be careful with the sign of the middle term.", (lambda x: x * x + 1 / x / x)((3 + sqrt(13)) / 2)),
    auto("21–25", "What is the value of $\\dfrac1{\\sqrt1+\\sqrt2}+\\dfrac1{\\sqrt2+\\sqrt3}$ $+\\,\\dots+\\dfrac1{\\sqrt{99}+\\sqrt{100}}$?", ["1", "3", "9", "10", "99"], "Multiply the top and bottom of the second fraction by $\\sqrt3-\\sqrt2$.", sum(1 / (sqrt(k) + sqrt(k + 1)) for k in rng(1, 100)))),
]}


def paths(a, b):
    return 1 if a == 0 or b == 0 else paths(a - 1, b) + paths(a, b - 1)


def stairs(n):
    return 1 if n < 2 else stairs(n - 1) + stairs(n - 2)


tri = lambda P: sum(a + b > P - a - b for a in rng(1, P) for b in rng(a, P) if P - a - b >= b)
coins = lambda t, c: sum(1 for n in product(*[rng(t // k + 1) for k in c]) if sum(x * y for x, y in zip(n, c)) == t)
stamps = [n for n in rng(1, 100) if not any(5 * a + 7 * b == n for a in rng(20) for b in rng(20))]

T4 = {"id": "T4", "file": "booklets/T4-list-cases-systematically.js", "pdf": "", "name": "List cases systematically", "keys": ["frac", "br"], "sections": [
  section("lists", "Orderly lists", "Make an orderly list",
    "<b>When to use it:</b> the question asks “how many?” and the answer looks quite small. "
    "Choose an order and stick to it, for example smallest first. "
    "Change one thing at a time. "
    "Don't jump about: that is how cases get missed or counted twice.",
    ("How many ways are there to make 20p using only 5p and 10p coins?", [("\\text{two 10p coins}", "start with as many 10p coins as possible"), ("\\text{one 10p and two 5p}", ""), ("\\text{four 5p}", ""), ("3\\text{ ways}", "")]),
    parts("", "Go up through the first digit: 1, 2, 3, …",
          num("a", "How many two-digit numbers have digits that add up to 12?", 7, "39,48,57,66,75,84,93", sum(n // 10 + n % 10 == 12 for n in rng(10, 100))), num("b", "How many three-digit numbers have digits that add up to 3?", 6, "102,111,120,201,210,300", sum(sum(map(int, str(n))) == 3 for n in rng(100, 1000)))),
    one("How many ways are there to make 30p using only 5p, 10p and 20p coins?", 6, "6", "First use one 20p coin. Then use none.", coins(30, (5, 10, 20))),
    parts("The sides of a triangle are whole numbers. How many different triangles have", "List the sides smallest first. The two shorter sides must add up to more than the longest.",
          num("a", "perimeter 12?", 3, "2,5,5\\quad 3,4,5\\quad 4,4,4", tri(12)), num("b", "perimeter 15?", 7, "7", tri(15))),
    parts("A large square is made from 16 small squares in a 4 by 4 grid.", "Sort the squares by size: 1 by 1, 2 by 2, and so on.",
          num("a", "How many squares measuring 2 by 2 can you find?", 9, "3\\times3=9", 3 * 3), num("b", "How many squares are there altogether, of all sizes?", 30, "16+9+4+1=30", sum(k * k for k in rng(1, 5))))),
  section("choices", "Multiply choices", "Multiply the choices",
    "If you make one choice and then another, multiply the numbers of choices. "
    "If a choice is restricted, make that choice first. "
    "If the order doesn't matter, divide by the number of times each group has been counted. "
    "<b>Probability:</b> count the ways you want, then divide by all the ways.",
    ("How many ways can 4 people stand in a line?", [("4\\times3\\times2\\times1", "4 choices for first place, then 3, then 2, then 1"), ("=24", "")]),
    parts("The letters of the word MATHS are put in a different order.", "How many choices are there for each place?",
          num("a", "How many different arrangements are there, including MATHS?", 120, "5\\times4\\times3\\times2\\times1=120", len(set(permutations("MATHS")))), num("b", "How many of them start with M?", 24, "24", sum(p[0] == "M" for p in permutations("MATHS")))),
    parts("Three-digit numbers are made from the digits 1, 2, 3, 4 and 5. No digit is used twice in a number.", "Deal with any restricted digit first.",
          num("a", "How many different numbers can be made?", 60, "5\\times4\\times3=60", len(list(permutations("12345", 3)))), num("b", "How many of them are even?", 24, "2\\times4\\times3=24", sum(int(p[2]) % 2 == 0 for p in permutations("12345", 3)), hint="What can the last digit be? Choose it first.")),
    parts("", "Each pair gets counted twice if you count from both sides.",
          num("a", "Five people all shake hands with each other once. How many handshakes are there?", 10, "10", len(list(combinations(rng(5), 2)))), num("b", "How many ways are there to choose 2 captains from 8 players?", 28, "28", len(list(combinations(rng(8), 2))))),
    parts("Two ordinary fair dice are rolled.", "There are 36 equally likely results. List the ones you want.",
          num("a", "How many of the 36 results give a total of 7?", 6, "6", sum(a + b == 7 for a in rng(1, 7) for b in rng(1, 7))), num("b", "Find the probability that the total is 9 or more.", "5/18", "\\tfrac{10}{36}=\\tfrac5{18}", sum(a + b >= 9 for a in rng(1, 7) for b in rng(1, 7)) / 36))),
  section("cut-down", "Cut down the cases", "Cut down the number of cases",
    "Start with the part that has the fewest possibilities. "
    "Use odd and even, size or factors to rule cases out before you list. "
    "If the numbers are all different, write them in order of size so nothing is counted twice.",
    ("Three different positive integers multiply to give 12. Find all the possibilities.", [("1\\times2\\times6", "smallest first: start with 1"), ("1\\times3\\times4", ""), ("\\text{two possibilities}", "starting with 2 needs $2\\times2\\times3$, which repeats a 2")]),
    one("Four different positive integers add up to 12. How many different sets of four numbers are there?", 2, "1,2,3,6\\quad 1,2,4,5", "Write them smallest first. How big can the smallest be?", sum(sum(c) == 12 for c in combinations(rng(1, 13), 4))),
    parts("You have plenty of 5p stamps and 7p stamps.", "List what you can make. Once you find five amounts in a row, you can make everything after that.",
          num("a", "What is the largest whole number of pence that you <b>can't</b> make exactly?", 23, "23", max(stamps)), num("b", "How many whole numbers of pence can't be made?", 12, "12", len(stamps))),
    one("Five positive integers have mean 5 and median 4. The only mode is 3. What is the largest number the list can contain?", 10, "3,3,4,5,10", "Write the numbers in order. Which ones do you know straight away?",
        max(c[4] for c in ((a, b, 4, d, 25 - a - b - 4 - d) for a in rng(1, 5) for b in rng(a, 5) for d in rng(4, 25)) if c[4] >= c[3] and c.count(3) > max(c.count(k) for k in set(c) - {3}))),
    one("A robot moves on a grid from one corner to the opposite corner. It must go 3 squares right and 2 squares up, in any order. How many different routes are there?", 10, "10", "You are arranging the letters RRRUU. Where can the two U moves go?", paths(3, 2))),
  challenge("Set out your list neatly, so that you can see if a case is missing.",
    auto("1–15", "A palindrome reads the same forwards and backwards, such as 373. How many three-digit palindromes are there?", ["81", "90", "99", "100", "900"], "How many choices are there for the first digit? For the middle digit?", sum(str(n) == str(n)[::-1] for n in rng(100, 1000))),
    auto("1–15", "How many ways can 10 be written as the sum of three different positive integers? The order doesn't matter.", ["2", "3", "4", "5", "8"], "Write the numbers smallest first.", sum(sum(c) == 10 for c in combinations(rng(1, 10), 3))),
    auto("16–20", "Four fair coins are tossed. What is the probability of getting exactly two heads?", ["1/8", "1/6", "1/4", "3/8", "1/2"], "There are 16 equally likely results. List the ones with two heads.", sum(sum(c) == 2 for c in product((0, 1), repeat=4)) / 16),
    auto("16–20", "The digits of the number 258 get larger from left to right. How many three-digit numbers have this property?", ["72", "84", "90", "120", "504"], "If you choose three different digits, how many ways are there to put them in order of size?", sum(str(n)[0] < str(n)[1] < str(n)[2] for n in rng(100, 1000))),
    auto("21–25", "A 2 by 2 grid has four squares. Each square is painted red, blue or green. Squares that share an edge must have different colours. How many ways can the grid be painted?", ["6", "12", "18", "24", "36"], "Take two cases: two diagonally opposite squares are the same colour, or they are different.", sum(a != b and b != c and c != d and d != a for a, b, c, d in product(rng(3), repeat=4))),
    auto("21–25", "Ines climbs a staircase of 8 steps. Each time, she goes up either 1 step or 2 steps. How many different ways can she climb it?", ["21", "28", "32", "34", "55"], "Try 1, 2, 3, 4 and 5 steps first. What do you notice about the answers?", stairs(8))),
]}

T5 = {"id": "T5", "file": "booklets/T5-multiples-last-digits-and-factor-pairs.js", "pdf": "", "name": "Multiples, last digits and factor pairs", "keys": ["x2", "pow", "br"], "sections": [
  section("multiples", "Use multiples", "Must it be a multiple?",
    "<b>When to use it:</b> the answer is a whole number of people, coins or objects. "
    "If $\\tfrac38$ of a class wear glasses, the class size is a multiple of 8. "
    "In $4x+6y=50$, both terms on the left are even: use facts like this to rule out cases. "
    "Remainders help too: if there is always one too few, add one.",
    ("In a class of fewer than 40, $\\tfrac38$ walk to school and $\\tfrac16$ cycle. How many are in the class?", [("\\text{a multiple of 8 and of 6}", "both groups are whole numbers of people"), ("24,\\ 48,\\ 72,\\dots", ""), ("24", "the only one below 40")]),
    parts("", "What must the number be a multiple of?",
          num("a", "In a year group of between 40 and 100 students, $\\tfrac25$ play chess and $\\tfrac37$ play an instrument. How many students are there?", 70, "70", first(n for n in rng(40, 100) if n % 5 == 0 == n % 7)),
          num("b", "Fewer than 50 eggs are put into boxes. In boxes of 6, there are 5 left over. In boxes of 5, there are 4 left over. How many eggs are there?", 29, "30-1=29", first(n for n in rng(1, 50) if n % 6 == 5 and n % 5 == 4), hint="What happens if you add one more egg?")),
    parts("$x$ and $y$ are positive integers and $3x+5y=34$.", "$34-5y$ must be a multiple of 3. Try $y=1,2,3,\\dots$",
          num("a", "How many different pairs $(x,y)$ are there?", 2, "(8,2),\\ (3,5)", sum(3 * x + 5 * y == 34 for x in rng(1, 40) for y in rng(1, 40))), num("b", "Find the largest possible value of $x$.", 8, "8", max(x for x in rng(1, 40) for y in rng(1, 40) if 3 * x + 5 * y == 34))),
    parts("", "Write each number using $n$ and look for a common factor.",
          num("a", "Five whole numbers in a row add up to 435. Find the largest.", 89, "87+2=89", first(n + 4 for n in rng(400) if 5 * n + 10 == 435)), num("b", "$a$ and $b$ are positive integers. Find the remainder when $6a+9b+4$ is divided by 3.", 1, "1", (6 * 2 + 9 * 5 + 4) % 3)),
    one("Apples cost 35p each and bananas cost 20p each. Lena spends exactly £2.95 and buys more than one apple. How many pieces of fruit does she buy?", 11, "5+6=11", "Divide everything by 5p: $7a+4b=59$. Is $a$ odd or even?", first(a + b for a in rng(2, 20) for b in rng(20) if 35 * a + 20 * b == 295))),
  section("last-digits", "Use last digits", "Last digits and zeros",
    "The last digit of a product depends only on the last digits of the numbers. "
    "Square numbers can only end in 0, 1, 4, 5, 6 or 9. "
    "Each zero at the end of a number comes from a factor of 2 and a factor of 5. "
    "Once a product includes 2 and 5, it ends in 0.",
    ("Find the last digit of $1!+2!+3!+\\dots+50!$, where $4!$ means $1\\times2\\times3\\times4$.", [("1+2+6+24=33", "add the first four"), ("5!,\\ 6!,\\ 7!,\\dots\\text{ all end in 0}", "each one has factors 2 and 5"), ("3", "")]),
    parts("Find the last digit of", "Keep only the last digit at each step.",
          num("a", "$2\\times4\\times6\\times8$", 4, "4", 2 * 4 * 6 * 8 % 10), num("b", "$9^{99}$", 9, "9", pow(9, 99, 10)), num("c", "$11^5+12^2+13^3$", 2, "1+4+7=12", (11 ** 5 + 12 ** 2 + 13 ** 3) % 10)),
    parts("$N=2^5\\times5^7\\times3$.", "Pair up the 2s and the 5s.",
          num("a", "How many zeros are at the end of $N$?", 5, "5", len(str(2 ** 5 * 5 ** 7 * 3)) - len(str(2 ** 5 * 5 ** 7 * 3).rstrip("0"))), num("b", "How many digits does $N$ have altogether?", 7, "75\\times10^5=7\\,500\\,000", len(str(2 ** 5 * 5 ** 7 * 3)))),
    parts("Find the smallest positive integer $n$ for which", "Go through the last digits of the times table.",
          num("a", "$7n$ ends in 3", 9, "63", first(n for n in rng(1, 20) if 7 * n % 10 == 3)), num("b", "$13n$ ends in 1", 7, "91", first(n for n in rng(1, 20) if 13 * n % 10 == 1)), num("c", "$n^2$ ends in 9 and $n$ is greater than 10", 13, "169", first(n for n in rng(11, 99) if n * n % 10 == 9))),
    one("Two whole numbers in a row are multiplied together. How many different last digits can the answer have?", 3, "0,\\ 2,\\ 6", "Try $1\\times2$, $2\\times3$, $3\\times4$ and so on, up to $10\\times11$.", len({n * (n + 1) % 10 for n in rng(1, 50)}))),
  section("factor-pairs", "Use factor pairs", "Turn it into a product",
    "If two whole numbers multiply to give a known number, there are only a few possibilities. "
    "So try to write the problem as (something) × (something) = number. "
    "To factorise $xy+x+y$, add 1: $\\;xy+x+y+1=(x+1)(y+1)$. "
    "Then list the factor pairs.",
    ("$x$ and $y$ are positive integers with $x\\lt y$ and $xy+x+y=14$. Find $x$ and $y$.", [("(x+1)(y+1)=15", "add 1 to both sides"), ("x+1=3,\\quad y+1=5", "$1\\times15$ would make $x=0$"), ("x=2,\\quad y=4", "")]),
    parts("The sides of a rectangle are whole numbers. Its area is 36.", "List the factor pairs of 36.",
          num("a", "How many different rectangles are there? Count the square as a rectangle.", 5, "5", sum(36 % a == 0 for a in rng(1, 7))), num("b", "What is the smallest possible perimeter?", 24, "24", min(2 * (a + 36 // a) for a in rng(1, 37) if 36 % a == 0))),
    one("$x$ and $y$ are positive integers with $xy+x+y=34$. Find $x+y$.", 10, "4+6=10", "Add 1 to both sides and factorise.", first(x + y for x in rng(1, 40) for y in rng(1, 40) if x * y + x + y == 34)),
    one("The ages of three children multiply to give 36 and add up to 11. How old is the oldest?", 6, "2,3,6", "List the sets of three numbers that multiply to give 36. Work out each total.", first(c for a in rng(1, 37) for b in rng(a, 37) for c in rng(b, 37) if a * b * c == 36 and a + b + c == 11)),
    parts("$x$ and $y$ are positive integers with $x\\leqslant y$ and $\\dfrac1x+\\dfrac1y=\\dfrac13$.", "Multiply by $3xy$, then rearrange into $(x-3)(y-3)=9$.",
          num("a", "How many different pairs $(x,y)$ are there?", 2, "(4,12),\\ (6,6)", sum(3 * (x + y) == x * y for x in rng(1, 50) for y in rng(x, 50))), num("b", "Find the largest possible value of $y$.", 12, "12", max(y for x in rng(1, 50) for y in rng(x, 50) if 3 * (x + y) == x * y)))),
  challenge("When the answer is a whole number, use that fact to rule out options.",
    auto("1–15", "One of these is a square number. Which is it?", ["2342", "3137", "4356", "5478", "6093"], "Which last digits are possible for a square?", 66 ** 2),
    auto("1–15", "$x$ and $y$ are positive integers. Which of these could be the value of $4x+6y$?", ["35", "50", "57", "63", "81"], "Is $4x+6y$ odd or even?", first(n for n in (35, 50, 57, 63, 81) if any(4 * x + 6 * y == n for x in rng(1, 30) for y in rng(1, 30)))),
    auto("16–20", "Sami has fewer than 100 marbles. In groups of 3 there are 2 left over, in groups of 4 there are 3 left over, and in groups of 5 there are 4 left over. How many are left over when he puts them in groups of 7?", ["1", "2", "3", "4", "5"], "What happens if he has one more marble?", first(n for n in rng(1, 100) if n % 3 == 2 and n % 4 == 3 and n % 5 == 4) % 7),
    auto("16–20", "$x$ and $y$ are positive integers. How many pairs $(x,y)$ satisfy $\\;xy=2x+2y$?", ["0", "1", "2", "3", "4"], "Rearrange it into $(x-2)(y-2)=4$.", sum(x * y == 2 * x + 2 * y for x in rng(1, 50) for y in rng(1, 50))),
    auto("21–25", "For how many integers $n$ is $\\;\\dfrac{n+9}{n-3}\\;$ also an integer?", ["4", "6", "8", "12", "24"], "Write the fraction as $1+\\frac{12}{n-3}$. Remember that $n-3$ can be negative.", sum(n != 3 and (n + 9) % (n - 3) == 0 for n in rng(-200, 200) if n != 3)),
    auto("21–25", "What are the last two digits of $\\;1\\times3\\times5\\times7\\times\\dots\\times99$?", ["05", "15", "25", "55", "75"], "The product is odd and a multiple of 25, so it ends in 25 or 75. What is its remainder when divided by 4?", prod(rng(1, 100, 2)) % 100)),
]}
BOOKLETS = [T3, T4, T5]
