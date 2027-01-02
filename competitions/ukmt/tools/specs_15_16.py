from itertools import combinations, permutations, product
from common import auto, challenge, mcq, num, one, parts, pic, pick, section
from figs import LATIN

rng, first = range, next
dice = list(product(rng(1, 7), repeat=2))
frac = lambda ok, all_: sum(map(ok, all_)) / len(all_)

T15 = {"id": "15", "file": "booklets/15-counting-patterns-and-probability.js", "pdf": "", "name": "Counting, patterns and probability", "keys": ["frac", "br"], "sections": [
  section("choices", "Choices", "Counting choices",
    "Count the choices for each step, then <b>multiply</b>. "
    "Deal with the step that has a rule first. "
    "If two things must stay together, treat them as one block. Then count the orders inside the block. "
    "Sometimes it's easier to count what you <b>don't</b> want and subtract.",
    ("How many three-digit numbers have only odd digits?", [("5\\times5\\times5", "1, 3, 5, 7 or 9 each time"), ("125", "")]),
    parts("", "Multiply the number of choices at each step.",
          num("a", "Leo has 4 shirts, 3 pairs of trousers and 2 hats. He wears one of each. How many outfits can he make?", 24, "24", 4 * 3 * 2), num("b", "A code is one of the letters A to E, followed by two different digits from 0 to 9. How many codes are there?", 450, "5\\times10\\times9", 5 * len(list(permutations(rng(10), 2))))),
    parts("Five friends, including Ana and Bea, stand in a line. How many orders are there if Ana and Bea are", "Treat Ana and Bea as one block.",
          num("a", "next to each other?", 48, "4!\\times2=48", sum(abs(p.index(0) - p.index(1)) == 1 for p in permutations(rng(5)))), num("b", "not next to each other?", 72, "120-48=72", sum(abs(p.index(0) - p.index(1)) > 1 for p in permutations(rng(5))))),
    one("How many three-digit numbers have at least one digit equal to 5?", 252, "900-8\\times9\\times9=252", "Count the three-digit numbers with no 5s.", sum('5' in str(n) for n in rng(100, 1000)))),
  section("overlap", "Overlaps", "Overlaps",
    "If you add two groups together, you count the overlap <b>twice</b>. So subtract it once. "
    "Draw a Venn diagram and fill in the overlap first. "
    "Don't forget anyone who is in neither group.",
    ("In a class of 30, 18 students study French, 15 study Spanish and 5 study neither. How many study both?", [("30-5=25", "study at least one"), ("18+15-25=8", "the overlap was counted twice")]),
    parts("40 people were asked about drinks. 25 like tea, 22 like coffee and 6 like neither.", "How many like at least one of the drinks?",
          num("a", "How many like both?", 13, "25+22-34=13", 25 + 22 - 34), num("b", "How many like tea but not coffee?", 12, "25-13=12", 25 - 13)),
    parts("How many whole numbers from 1 to 60 are", "How many numbers are multiples of both? They are the multiples of 12.",
          num("a", "multiples of 4 or 6 (or both)?", 20, "15+10-5=20", sum(n % 4 == 0 or n % 6 == 0 for n in rng(1, 61))), num("b", "multiples of 4 but not of 6?", 10, "15-5=10", sum(n % 4 == 0 and n % 6 > 0 for n in rng(1, 61)))),
    parts("In a school, 80% of the students play a sport and 70% play an instrument. What percentage do both? Find", "Use 100 students. How many could do neither?",
          num("a", "the smallest possible value", 50, "80+70-100=50", 80 + 70 - 100), num("b", "the largest possible value", 70, "70", min(80, 70)))),
  section("patterns", "Patterns", "Patterns",
    "For a repeating pattern, divide by the length of the cycle and look at the <b>remainder</b>. "
    "For a growing pattern, work out what is added each time. "
    "Check your rule with the first two or three cases.",
    ("The letters ABCD are repeated: ABCDABCD… What is the 50th letter?", [("50=12\\times4+2", "remainder 2"), ("\\text{B}", "the 2nd letter in the cycle")]),
    parts("Beads are put on a string in this order, again and again: red, blue, blue, green.", "Divide by 4 and look at the remainder.",
          pick("a", "What colour is the 75th bead?", ["red", "blue", "green"], 1, "75=18\\times4+3", [0, 1, 1, 2][74 % 4]), num("b", "How many of the first 75 beads are blue?", 38, "18\\times2+2=38", sum(i % 4 in (1, 2) for i in rng(75)))),
    parts("Square tiles are placed in a ring to make the edge of a larger square. An edge that is 4 tiles long uses 12 tiles.", "Don't count the corners twice.",
          num("a", "How many tiles are needed for an edge that is 10 tiles long?", 36, "4\\times10-4=36", 100 - 64), num("b", "A ring uses 100 tiles. How many tiles long is its edge?", 26, "4n-4=100", first(n for n in rng(2, 99) if n * n - (n - 2) ** 2 == 100))),
    parts("The whole numbers are written in rows. Row 1 is 1. Row 2 is 2, 3. Row 3 is 4, 5, 6. Each row has one more number than the row before.", "What is the last number in each row?",
          num("a", "What is the first number in row 10?", 46, "1+2+\\dots+9=45", sum(rng(10)) + 1), num("b", "Which row contains 100?", 14, "1+\\dots+13=91", first(n for n in rng(1, 50) if sum(rng(n + 1)) >= 100)))),
  section("probability", "Probability", "Probability",
    "If all the results are equally likely, count the ones you want and divide by the total. "
    "<b>And:</b> multiply. <b>Or:</b> add, if both can't happen. "
    "For “at least one”, find the probability of <b>none</b> and subtract from 1. "
    "When something is taken and not put back, the numbers change.",
    ("A bag has 3 red and 2 blue counters. Two are taken out. What is the probability that they are the same colour?", [("\\tfrac35\\times\\tfrac24=\\tfrac3{10}", "both red"), ("\\tfrac25\\times\\tfrac14=\\tfrac1{10}", "both blue"), ("\\tfrac3{10}+\\tfrac1{10}=\\tfrac25", "")]),
    parts("A bag has 4 red and 5 blue counters. Two are taken out at random, one after the other. Find the probability that", "How many counters are left for the second one?",
          num("a", "both are red", "1/6", "\\tfrac49\\times\\tfrac38=\\tfrac16", frac(lambda c: max(c) < 4, list(combinations(rng(9), 2)))), num("b", "they are different colours", "5/9", "2\\times\\tfrac49\\times\\tfrac58=\\tfrac59", frac(lambda c: c[0] < 4 <= c[1], list(combinations(rng(9), 2))))),
    parts("Two ordinary fair dice are rolled. Find the probability that", "There are 36 equally likely results.",
          num("a", "the two numbers multiply to give an even number", "3/4", "1-\\tfrac14=\\tfrac34", frac(lambda d: d[0] * d[1] % 2 == 0, dice), hint="When is the product odd?"), num("b", "the two numbers differ by exactly 1", "5/18", "\\tfrac{10}{36}=\\tfrac5{18}", frac(lambda d: abs(d[0] - d[1]) == 1, dice))),
    one("The probability that Kai wins a game is $\\tfrac13$ each time. He plays twice. Find the probability that he wins at least once.", "5/9", "1-\\left(\\tfrac23\\right)^2=\\tfrac59", "Find the probability that he loses both.", frac(lambda c: 0 in c, list(product(rng(3), repeat=2))))),
  challenge("Before you count, decide on an order that can't miss anything.",
    auto("1–15", "Jun writes down all the whole numbers from 1 to 100. How many times does she write the digit 7?", ["10", "11", "19", "20", "21"], "Count the units digits and the tens digits separately.", sum(str(n).count('7') for n in rng(1, 101))),
    auto("1–15", "One of the factors of 36 is chosen at random. What is the probability that it is a square number?", ["1/4", "1/3", "4/9", "1/2", "5/9"], "List all the factors. 36 is one of them.", frac(lambda n: n in (1, 4, 9, 16, 25, 36), [n for n in rng(1, 37) if 36 % n == 0])),
    auto("16–20", "The digits 1, 2, 3 and 4 are each used once to make a four-digit number. In how many of these numbers is the 1 somewhere to the left of the 2?", ["6", "8", "12", "16", "18"], "Swap the 1 and the 2 in any of the numbers. What do you notice?", sum(p.index(1) < p.index(2) for p in permutations(rng(1, 5)))),
    auto("16–20", "In how many ways can six people be split into three pairs for a game?", ["6", "12", "15", "20", "90"], "Choose a partner for the first person. Then take the next person who is left.", 5 * 3 * 1),
    auto("21–25", "Two different numbers are chosen at random from 1, 2, 3, 4, 5, 6 and 7. What is the probability that their sum is even?", ["2/7", "3/7", "24/49", "1/2", "4/7"], "The two numbers must be both odd or both even.", frac(lambda c: sum(c) % 2 == 0, list(combinations(rng(1, 8), 2)))),
    pic(auto("21–25", "Three of these nine dots are joined to make a triangle. How many different triangles can be made?", ["72", "76", "80", "81", "84"], "Count all the ways to choose three dots. Then subtract those that are in a straight line.", sum((b[0] - a[0]) * (c[1] - a[1]) != (c[0] - a[0]) * (b[1] - a[1]) for a, b, c in combinations(list(product(rng(3), repeat=2)), 3))), "dots3", "Nine dots in a 3 by 3 square grid.", 140)),
]}

two = lambda ok: first(r for r in product(rng(10), repeat=2) if ok(*r))
six = [(100 * a + 10 * b + c, 100 * d + 10 * e + f) for a, b, c, d, e, f in permutations(rng(1, 7))]


def truth(n, says):
    """All the ways n people can be truthful (True) or lying, where says(i, t) is person i's statement."""
    return [t for t in product([True, False], repeat=n) if all(says(i, t) == t[i] for i in rng(n))]


def latin_x():
    rows = list(permutations(rng(1, 5)))
    out = set()
    for g in product(rows, repeat=4):
        if all(len({r[j] for r in g}) == 4 for j in rng(4)) and all(not isinstance(v, int) or g[i][j] == v for i, r in enumerate(LATIN) for j, v in enumerate(r)):
            out |= {g[i][j] for i, r in enumerate(LATIN) for j, v in enumerate(r) if v == '*x*'}
    assert len(out) == 1, out
    return out.pop()


wk = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
start = [s for s in rng(7) if all(sum((s + d) % 7 == k for d in rng(31)) == 4 for k in (0, 4))]
assert len(start) == 1
race = [p for p in permutations("ABCDE") for i in [p.index] if i("D") < i("B") < i("A") < i("C") and i("D") < i("E") < i("B")]
assert len(race) == 1
pqr = [(p, q, r) for p, q, r in permutations(rng(10), 3) if p and 111 * p + 11 * q + r == 700]
assert len(pqr) == 1
box = [b for b in "RBG" if (b == "R") + (b != "B") + (b != "R") == 1]
assert box == ["B"]
kth = truth(5, lambda i, t: t.count(False) == i + 1); line = truth(6, lambda i, t: not any(t[1:]) if i == 0 else not t[i - 1]); ten = truth(10, lambda i, t: t.count(False) >= i + 1)
assert len(kth) == len(line) == len(ten) == 1

T16 = {"id": "16", "file": "booklets/16-logic-and-number-puzzles.js", "pdf": "", "name": "Logic and number puzzles", "keys": ["br"], "sections": [
  section("digits", "Missing digits", "Missing digits",
    "Start with the <b>units</b> column, because nothing is carried into it. "
    "Then look at the first digit: what is the most that could be carried? "
    "If there are only a few possibilities, try each one. "
    "$AB$ here means a two-digit number, so its value is $10A+B$.",
    ("$A3+4B=91$, where $A$ and $B$ are digits. Find $A$ and $B$.", [("3+B=11,\\quad B=8", "units: 3 + B ends in 1"), ("A+4+1=9,\\quad A=4", "tens, with 1 carried")]),
    parts("$7A+B5=132$, where $A$ and $B$ are digits.", "$A+5$ ends in 2.",
          num("a", "Find $A$.", 7, "7+5=12", two(lambda a, b: 70 + a + 10 * b + 5 == 132)[0]), num("b", "Find $B$.", 5, "77+55=132", two(lambda a, b: 70 + a + 10 * b + 5 == 132)[1])),
    parts("$A2\\times9=4B8$, where $A$ and $B$ are digits.", "Roughly how big must $A2$ be?",
          num("a", "Find $A$.", 5, "52\\times9=468", two(lambda a, b: (10 * a + 2) * 9 == 408 + 10 * b)[0]), num("b", "Find $B$.", 6, "6", two(lambda a, b: (10 * a + 2) * 9 == 408 + 10 * b)[1])),
    parts("The digits 1, 2, 3, 4, 5 and 6 are each used once to make two three-digit numbers.", "Which digits matter most?",
          num("a", "Find the largest possible sum of the two numbers.", 1173, "\\text{for example }642+531", max(a + b for a, b in six)), num("b", "Find the smallest possible difference between them.", 47, "412-365=47", min(abs(a - b) for a, b in six), hint="The hundreds digits should be next to each other. Then make the larger number as small as you can."))),
  section("truth", "True or false", "True or false?",
    "Suppose one statement is <b>true</b>, and follow what it means. "
    "If you reach a contradiction, that statement must be false. "
    "Look for two statements that can't both be true, or one that must be true.",
    ("Al says “Bo is lying.” Bo says “Cy is lying.” Cy says “Al and Bo are both lying.” Who is telling the truth?", [("\\text{Suppose Al is truthful.}", "then Bo lies, so Cy is truthful"), ("\\text{But then Al is lying.}", "contradiction, so Al lies"), ("\\text{Only Bo is telling the truth.}", "check: Cy's statement is false")]),
    {**parts("", "Try the coin in each box, and count the true statements.", pick("", "", ["red", "blue", "green"], 1, "\\text{only the green label is true}", "RBG".index(box[0]))), "stem": "A coin is in one of three boxes. Each box has a label. Red: “The coin is in this box.” Blue: “The coin is not in this box.” Green: “The coin is not in the red box.” Exactly one label is true. Which box is the coin in?"},
    one("Five people each make a statement. Person 1 says “Exactly one of us is lying.” Person 2 says “Exactly two of us are lying.” This goes on up to Person 5, who says “Exactly five of us are lying.” Which person is telling the truth? Type the number.", 4, "\\text{four people are lying}", "Can two of these statements both be true? Can they all be false?", kth[0].index(True) + 1),
    one("Six people stand in a line. Each person except the first says “The person in front of me is lying.” The first person says “Everyone behind me is lying.” How many of them are telling the truth?", 3, "\\text{the 2nd, 4th and 6th}", "Suppose the first person is telling the truth. What about the second and third?", line[0].count(True))),
  section("grids", "Grids", "Grids and number puzzles",
    "Find the row or column with the fewest gaps. "
    "In a 3 by 3 magic square, every row, column and diagonal has the same total. This total is <b>3 times the middle number</b>. "
    "If you can't find a number directly, call it $x$.",
    ("In a magic square, every row, column and diagonal has the same total. Find $x$." + pic({}, "magic_ex", "A 3 by 3 grid. The top row is 4, blank, 8. The middle number is 5. The bottom right number is x.", 150)["fig"], [("3\\times5=15", "total"), ("4+5+x=15", "diagonal"), ("x=6", "")]),
    pic(parts("In this magic square, every row, column and diagonal has the same total.", "One row is complete.",
          num("a", "Find the total of each row.", 33, "17+3+13=33", 17 + 3 + 13), num("b", "Find $x$.", 19, "33-3-11=19", 33 - 14)), "magic", "A 3 by 3 grid. The top row is 17, 3, 13. The middle number is 11. The bottom middle number is x.", 150),
    pic(one("Each row and each column contains the numbers 1, 2, 3 and 4, once each. Find $x$.", latin_x(), str(latin_x()), "Start with the squares where only one number is possible.", latin_x()), "latin", "A 4 by 4 grid with some numbers filled in. The square marked x is in the third row and second column.", 190),
    pic(one("The number in each brick is the sum of the two numbers below it. Find $x$.", 6, "3+3x+15+2=38", "Fill in the other bricks using $x$.", first(x for x in rng(50) if 3 + 3 * x + 3 * 5 + 2 == 38)), "pyramid", "A pyramid of bricks. The bottom row is 3, x, 5, 2. The top brick is 38.", 270)),
  section("certain", "Making sure", "Making sure",
    "“How many must you take <b>to be sure</b>?” means that you should think about the worst luck possible. "
    "Work out how many you could take without getting what you want. Then add 1. "
    "In a knock-out competition, every match knocks out exactly one player.",
    ("A drawer has 10 black socks and 10 white socks. How many must you take, without looking, to be sure of a matching pair?", [("1\\text{ black and }1\\text{ white}", "the worst luck"), ("2+1=3", "")]),
    parts("A bag has 5 red, 6 blue and 7 green balls. You take balls without looking. How many must you take to be sure of getting", "What is the worst luck you could have?",
          num("a", "two balls of the same colour?", 4, "3+1=4", 3 * 1 + 1), num("b", "three balls of the same colour?", 7, "6+1=7", 3 * 2 + 1), num("c", "a red ball?", 14, "6+7+1=14", 6 + 7 + 1)),
    one("50 players enter a knock-out competition. The loser of each match is out, and there are no draws. How many matches are needed to find the winner?", 49, "50-1=49", "How many players must be knocked out?", 50 - 1),
    parts("One coin is slightly heavier than the others, which all weigh the same. You have a balance with two pans. How many weighings do you need, to be sure of finding the heavy coin, if there are", "Put the coins into three equal groups. What does the balance tell you?",
          num("a", "9 coins?", 2, "9\\to3\\to1", first(k for k in rng(9) if 3 ** k >= 9)), num("b", "27 coins?", 3, "27\\to9\\to3\\to1", first(k for k in rng(9) if 3 ** k >= 27)))),
  challenge("If you get stuck, choose one possibility and follow it until it works or fails.",
    mcq("1–15", "Amy, Ben, Cal, Dee and Eli run a race, and there are no ties. Ben is behind Dee but ahead of Amy. Cal is behind Amy. Eli is between Dee and Ben. Who finishes third?", ["Amy", "Ben", "Cal", "Dee", "Eli"], "B", "\\text{B}\\quad\\text{Dee, Eli, Ben, Amy, Cal}", "Write the order for each fact, then join them.", "ABCDE".index(race[0][2]), 1),
    auto("1–15", "The pages of a book are numbered from 1 to 120. How many digits are printed altogether?", ["120", "240", "252", "261", "360"], "Count the one-digit, two-digit and three-digit numbers separately.", sum(len(str(n)) for n in rng(1, 121))),
    auto("16–20", "$P$, $Q$ and $R$ are different digits, and $\\;PQR+PQ+P=700$. Here $PQR$ is a three-digit number and $PQ$ is a two-digit number. What is the value of $P+Q+R$?", ["8", "9", "10", "11", "12"], "Write the sum as $111P+11Q+R$.", sum(pqr[0])),
    mcq("16–20", "A month with 31 days has exactly four Mondays and exactly four Fridays. On which day of the week is the 20th?", ["Monday", "Wednesday", "Thursday", "Saturday", "Sunday"], "E", "\\text{E}", "In a month with 31 days, three days of the week appear five times. Which three?", ["Monday", "Wednesday", "Thursday", "Saturday", "Sunday"].index(wk[(start[0] + 19) % 7]), 4),
    auto("21–25", "Ten statements are written in a list. The first says “At least one of these ten statements is false.” The second says “At least two of these ten statements are false.” This goes on up to the tenth, which says “At least ten of these ten statements are false.” How many of the statements are true?", ["0", "1", "5", "9", "10"], "If $n$ statements are false, which ones are true?", ten[0].count(True)),
    pic(auto("21–25", "The numbers 1 to 9 are placed in the circles, one in each. The five numbers in the row add up to 26, and so do the five numbers in the column. Which number is in the shaded circle?", ["3", "5", "6", "7", "9"], "Add the row and the column. Which number have you counted twice?", 2 * 26 - sum(rng(1, 10))), "plus9", "Nine circles in the shape of a plus sign, with five in the row and five in the column. The middle circle is shaded.", 210)),
]}
BOOKLETS = [T15, T16]
