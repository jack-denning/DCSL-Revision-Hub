from fractions import Fraction as Fr
from math import isqrt, sqrt
from common import auto, challenge, num, one, parts, pick, section

rng, first = range, next
F = lambda a, b=1: float(Fr(a, b))
hms = "Think about how much is done in one hour."

T2 = {"id": "2", "file": "booklets/02-fractions-and-decimals.js", "pdf": "", "name": "Fractions and decimals", "keys": ["frac", "br"], "sections": [
  section("calc", "Calculate", "Calculating with fractions",
    "Change mixed numbers into top-heavy fractions first. "
    "Cancel before you multiply. "
    "In a fraction with fractions inside it, work out the top and the bottom separately. "
    "You can also multiply the top and bottom by the same number to clear the small fractions.",
    ("Work out $\\dfrac{\\frac12+\\frac13}{\\frac12-\\frac13}$.", [("\\dfrac{3+2}{3-2}", "multiply the top and bottom by 6"), ("=5", "")]),
    parts("Work out", "Find a common denominator, or cancel first.",
          num("a", "$\\tfrac12+\\tfrac13-\\tfrac14$", "7/12", "\\tfrac7{12}", F(1, 2) + F(1, 3) - F(1, 4)), num("b", "$\\tfrac34\\div\\tfrac38$", 2, "2", .75 / .375), num("c", "$1\\tfrac12\\times2\\tfrac23$", 4, "\\tfrac32\\times\\tfrac83=4", 1.5 * 8 / 3), num("d", "$\\tfrac23$ of $\\tfrac34$ of 60", 30, "30", 60 * .75 * 2 / 3)),
    parts("Work out", "Start with the smallest fractions inside, and work outwards.",
          num("a", "$\\dfrac{\\frac12+\\frac14}{\\frac12-\\frac14}$", 3, "3", .75 / .25), num("b", "$\\dfrac1{\\frac13+\\frac16}$", 2, "2", 1 / (1 / 3 + 1 / 6)), num("c", "$1+\\dfrac1{1+\\frac12}$", "5/3", "\\tfrac53", 1 + 1 / 1.5)),
    parts("Find $n$.", "Get the fraction with $n$ in it on its own.",
          num("a", "$\\dfrac14+\\dfrac1n=\\dfrac13$", 12, "12", 1 / (1 / 3 - 1 / 4)), num("b", "$\\dfrac n{15}=\\dfrac25+\\dfrac13$", 11, "11", 15 * (.4 + 1 / 3)))),
  section("size", "Size and order", "Comparing fractions",
    "Compare fractions with $\\tfrac12$ or 1 before you try anything harder. "
    "If the tops are the same, the larger bottom gives the smaller fraction. "
    "<b>Halfway</b> between two numbers is their mean: add them and divide by 2.",
    ("Which number is halfway between $\\tfrac15$ and $\\tfrac13$?", [("\\tfrac15+\\tfrac13=\\tfrac8{15}", "add"), ("\\tfrac8{15}\\div2=\\tfrac4{15}", "halve: the answer is not $\\tfrac14$")]),
    parts("", "Use a common denominator.",
          num("a", "Which number is halfway between $\\tfrac16$ and $\\tfrac14$?", "5/24", "\\tfrac5{24}", (1 / 6 + 1 / 4) / 2), num("b", "Which number is one third of the way from $\\tfrac12$ to $\\tfrac45$?", "3/5", "\\tfrac12+\\tfrac13\\times\\tfrac3{10}=\\tfrac35", .5 + .3 / 3)),
    parts("How many integers $n$ satisfy", "Make the denominators match, or the numerators.",
          num("a", "$\\dfrac12\\lt\\dfrac n{24}\\lt\\dfrac34$?", 5, "13,14,15,16,17", sum(Fr(1, 2) < Fr(n, 24) < Fr(3, 4) for n in rng(30))), num("b", "$\\dfrac14\\lt\\dfrac3n\\lt\\dfrac12$?", 5, "7,8,9,10,11", sum(Fr(1, 4) < Fr(3, n) < Fr(1, 2) for n in rng(1, 50)), hint="Write $\\frac14=\\frac3{12}$ and $\\frac12=\\frac36$.")),
    parts("Look at these numbers: $\\;0.3\\quad\\tfrac13\\quad0.33\\quad\\tfrac3{11}\\quad0.303$", "Write the two fractions as decimals.",
          pick("a", "Which is the largest?", ["0.3", "1/3", "0.33", "3/11", "0.303"], 1, "\\tfrac13", max(rng(5), key=lambda i: (.3, 1 / 3, .33, 3 / 11, .303)[i])), pick("b", "Which is the smallest?", ["0.3", "1/3", "0.33", "3/11", "0.303"], 3, "\\tfrac3{11}", min(rng(5), key=lambda i: (.3, 1 / 3, .33, 3 / 11, .303)[i])))),
  section("decimals", "Decimals", "Decimals and recurring decimals",
    "Learn these: $\\tfrac18=0.125$, $\\tfrac19=0.111\\dots$ and $\\tfrac1{11}=0.0909\\dots$. "
    "To change a recurring decimal into a fraction, multiply so that one whole cycle moves past the decimal point. Then subtract. "
    "To divide by a decimal, turn it into a fraction first.",
    ("Write $0.363636\\dots$ as a fraction.", [("x=0.3636\\dots", ""), ("100x=36.3636\\dots", "the cycle has 2 digits"), ("99x=36", "subtract"), ("x=\\tfrac{36}{99}=\\tfrac4{11}", "")]),
    parts("Write as a fraction.", "How many digits are in the cycle?",
          num("a", "$0.2222\\dots$", "2/9", "\\tfrac29", F(2, 9)), num("b", "$0.454545\\dots$", "5/11", "\\tfrac{45}{99}=\\tfrac5{11}", F(45, 99)), num("c", "$0.1666\\dots$", "1/6", "\\tfrac16", .1 + F(6, 90))),
    parts("Work out", "Use fractions, or count decimal places.",
          num("a", "$0.2\\times0.3\\times0.4$", "0.024", "0.024", 24 / 1000), num("b", "$1\\div0.04$", 25, "25", 100 / 4), num("c", "$\\tfrac3{40}$ as a decimal", "0.075", "0.075", 3 / 40), num("d", "$0.375\\times16$", 6, "\\tfrac38\\times16=6", 3 / 8 * 16)),
    one("Find the 10th digit after the decimal point when $\\tfrac7{11}$ is written as a decimal.", 3, "0.6363\\dots", "$\\frac7{11}=\\frac{63}{99}$. What is the cycle?", 7 * 10 ** 10 // 11 % 10)),
  section("amounts", "Fractions of amounts", "Fractions of what is left",
    "Always ask: a fraction <b>of what</b>? "
    "After $\\tfrac13$ has gone, $\\tfrac23$ is left. The next fraction is taken from that. "
    "Multiply the fractions that are left. "
    "Then match the result with the amount you know.",
    ("Nia reads $\\tfrac13$ of a book on Monday and $\\tfrac14$ of the rest on Tuesday. 90 pages are left. How long is the book?", [("\\tfrac23\\times\\tfrac34=\\tfrac12", "the fraction left"), ("\\tfrac12\\text{ of the book}=90", ""), ("180\\text{ pages}", "")]),
    one("Jo spends $\\tfrac25$ of her money on a book. She spends $\\tfrac13$ of what is left on lunch. She now has £8. How many pounds did she have at the start?", 20, "\\tfrac35\\times\\tfrac23=\\tfrac25\\text{, so }\\pounds20", "What fraction of her money is left after each step?", 8 / (.6 * 2 / 3)),
    parts("A tank is $\\tfrac34$ full. One third of the water is used.", "One third <b>of the water</b>, not of the tank.",
          num("a", "What fraction of the tank is full now?", "1/2", "\\tfrac12", .75 * 2 / 3), num("b", "Then 10 litres are added, and the tank is $\\tfrac58$ full. How many litres does the full tank hold?", 80, "80", 10 / (5 / 8 - .5))),
    one("$\\tfrac58$ of the members of a club are adults. There are 9 children. How many adults are there?", 15, "15", "What fraction are children? So how big is $\\frac18$ of the club?", 9 / 3 * 5)),
  challenge("Look for something to cancel before you work anything out.",
    auto("1–15", "What is a half of a third of a quarter of 480?", ["10", "15", "20", "24", "40"], "Multiply $2\\times3\\times4$ first.", 480 / 24),
    auto("1–15", "What is the value of $\\;\\dfrac3{1-\\frac14}$?", ["9/4", "11/4", "3", "4", "12"], "Work out the bottom first.", 3 / .75),
    auto("16–20", "What is the value of $\\;\\dfrac1{1+\\frac1{1+\\frac12}}$?", ["2/5", "1/2", "3/5", "2/3", "5/3"], "Start at the bottom and work up.", 1 / (1 + 1 / 1.5)),
    auto("16–20", "The same number is added to the top and the bottom of $\\tfrac14$. The new fraction is equal to $\\tfrac45$. What number was added?", ["3", "8", "11", "12", "15"], "Adding the same number doesn't change the difference between the top and the bottom.", first(n for n in rng(1, 99) if Fr(1 + n, 4 + n) == Fr(4, 5))),
    auto("21–25", "What is the value of $\\;0.121212\\dots+0.212121\\dots$?", ["3/10", "33/100", "1/3", "11/30", "4/11"], "Line the two decimals up and add the digits.", F(12, 99) + F(21, 99)),
    auto("21–25", "In a village, $\\tfrac23$ of the men are married to $\\tfrac35$ of the women. What fraction of these men and women are married?", ["1/2", "3/5", "5/8", "12/19", "19/30"], "The number of married men equals the number of married women. Choose a number for it that 2 and 3 both divide into.", first(F(2 * k, m + w) for k in [6] for m in [k * 3 // 2] for w in [k * 5 // 3]))),
]}

T3 = {"id": "3", "file": "booklets/03-percentages-ratio-and-rates.js", "pdf": "", "name": "Percentages, ratio and rates", "keys": ["frac", "br"], "sections": [
  section("percent", "Percentages", "Percentages and multipliers",
    "To increase by 20%, multiply by 1.2. To decrease by 20%, multiply by 0.8. "
    "For two changes in a row, multiply the multipliers. Don't add the percentages. "
    "To undo a change, divide by the multiplier. "
    "A useful trick: $a\\%$ of $b$ is the same as $b\\%$ of $a$.",
    ("A price is cut by 30%, and then by another 10%. What is the total percentage cut?", [("0.7\\times0.9=0.63", "multiply the multipliers"), ("63\\%\\text{ is left}", ""), ("37\\%\\text{ cut}", "not 40%")]),
    parts("Work out", "Find 10% or 1% first, or turn the question round.",
          num("a", "36% of 25", 9, "25\\%\\text{ of }36=9", .36 * 25), num("b", "35% of 40", 14, "14", .35 * 40), num("c", "the number that has 15% equal to 24", 160, "160", 24 / .15)),
    parts("", "Write each change as a multiplier.",
          num("a", "A number goes up by 20%, and then by 25%. What is the total percentage increase?", 50, "1.2\\times1.25=1.5", (1.2 * 1.25 - 1) * 100), num("b", "After a 20% cut, a game costs £48. How many pounds did it cost before?", 60, "48\\div0.8=60", 48 / .8)),
    one("A shop raises its prices by 25%. By what percentage must it now cut them to get back to the original prices?", 20, "\\tfrac{25}{125}=20\\%", "Start with a price of £100.", (1 - 1 / 1.25) * 100)),
  section("ratio", "Ratio", "Ratio",
    "Write the parts as $3x$ and $4x$. Then use the total or the difference to find $x$. "
    "To join two ratios, make the shared part the same in both. "
    "If only one part changes, keep the other part fixed.",
    ("$a:b=2:3$ and $b:c=4:5$. Find $a:c$.", [("a:b=8:12", "make both $b$ parts 12"), ("b:c=12:15", ""), ("a:c=8:15", "")]),
    parts("$a:b=3:4$ and $b:c=6:5$.", "Make the $b$ parts equal to 12.",
          num("a", "Find $\\dfrac ac$.", "9/10", "9:12:10", 3 / 4 * 6 / 5), num("b", "$a+b+c=62$. Find $b$.", 24, "2\\times12=24", 62 * 12 / 31)),
    one("In a class, the ratio of girls to boys is 3 : 2. Five more boys join, and the numbers are then equal. How many students were in the class at the start?", 25, "15+10=25", "Use $3x$ and $2x$. The number of girls doesn't change.", first(5 * x for x in rng(1, 50) if 3 * x == 2 * x + 5)),
    one("Orange paint is made from red and yellow in the ratio 2 : 3. Green paint is made from yellow and blue in the ratio 1 : 1. One litre of orange is mixed with one litre of green. What fraction of the mixture is yellow?", "11/20", "\\left(\\tfrac35+\\tfrac12\\right)\\div2=\\tfrac{11}{20}", "How much yellow is in each litre?", (.6 + .5) / 2)),
  section("speed", "Speed", "Speed, distance and time",
    "Check the units before you start. 15 minutes is $\\tfrac14$ of an hour. "
    "<b>Moving towards each other:</b> add the speeds. "
    "<b>One catching the other:</b> subtract the speeds. "
    "A train passes a point when it has moved its own length.",
    ("Change 90 km/h into metres per second.", [("90\\,000\\text{ m in }3600\\text{ s}", ""), ("\\dfrac{90\\,000}{3600}=25\\text{ m/s}", "")]),
    parts("Find", "Write the distance and the time in the units you want.",
          num("a", "72 km/h in m/s", 20, "20", 72000 / 3600), num("b", "5 m/s in km/h", 18, "18", 5 * 3600 / 1000), num("c", "the speed, in km/h, of a bus that goes 15 km in 12 minutes", 75, "15\\times5=75", 15 / (12 / 60))),
    parts("A train is 150 m long and travels at 30 m/s.", "How far does the front of the train move from start to finish?",
          num("a", "How many seconds does it take to pass a signal post?", 5, "5", 150 / 30), num("b", "How many seconds is any part of the train on a bridge 300 m long?", 15, "450\\div30=15", (300 + 150) / 30, hint="It starts when the front reaches the bridge. It ends when the back leaves it.")),
    parts("Ravi and Kim are 24 km apart on a straight road. Ravi walks at 5 km/h and Kim at 3 km/h.", "How much does the gap between them change each hour?",
          num("a", "They walk towards each other. After how many hours do they meet?", 3, "24\\div8=3", 24 / 8), num("b", "They walk in the same direction, with Kim in front. After how many hours does Ravi catch up?", 12, "24\\div2=12", 24 / 2))),
  section("rates", "Working together", "Working together",
    "Ask how much of the job each person does in <b>one hour</b>. "
    "Add those amounts, because they work at the same time. "
    "Then turn the answer upside down to get the time. "
    "For several workers at the same rate, count worker-days.",
    ("Tap A fills a bath in 3 hours. Tap B fills it in 6 hours. How long do they take together?", [("\\tfrac13+\\tfrac16=\\tfrac12", "the part filled in one hour"), ("2\\text{ hours}", "turn $\\tfrac12$ upside down")]),
    one("One pump empties a pool in 4 hours. Another empties it in 12 hours. How many hours do they take together?", 3, "\\tfrac14+\\tfrac1{12}=\\tfrac13", hms, 1 / (1 / 4 + 1 / 12)),
    parts("", "Find the total work first, in worker-days or hen-days.",
          num("a", "6 painters take 10 days to paint a building. How many days would 4 painters take?", 15, "60\\div4=15", 6 * 10 / 4), num("b", "5 hens lay 5 eggs in 5 days. At the same rate, how many eggs do 10 hens lay in 10 days?", 20, "20", 5 / 25 * 100)),
    one("A tap fills a tank in 4 hours. A leak would empty the full tank in 6 hours. The tank starts empty. How many hours does it take to fill with the leak open?", 12, "\\tfrac14-\\tfrac16=\\tfrac1{12}", "What fraction goes in during one hour? What fraction leaks out?", 1 / (1 / 4 - 1 / 6))),
  challenge("Ask “a percentage of what?” every time.",
    auto("1–15", "What is 10% of 20% of 5000?", ["10", "50", "100", "150", "1000"], "Find 20% first.", 5000 * .02),
    auto("1–15", "In a class, 60% of the students are girls. There are 12 boys. How many students are in the class?", ["18", "20", "24", "30", "42"], "What percentage are boys?", 12 / .4),
    auto("16–20", "$x$ is 20% more than $y$, and $y$ is 25% less than $z$. What percentage of $z$ is $x$?", ["80%", "90%", "95%", "100%", "105%"], "Choose $z=100$.", 1.2 * .75 * 100),
    auto("16–20", "Standing still on a moving escalator, Hana gets to the top in 60 seconds. When it is switched off, she walks up it in 30 seconds. How many seconds does it take if she walks up while it is moving?", ["15", "20", "30", "45", "90"], "What fraction of the way does each method take her in one second?", 1 / (1 / 60 + 1 / 30)),
    auto("21–25", "Lena beats Mia by 10 metres in a 100 metre race. They race again at the same speeds, but Lena starts 10 metres behind the start line. By how many metres does Lena win?", ["0", "0.5", "0.9", "1", "10"], "How far does Mia run while Lena runs 110 metres?", round(100 - 110 * .9, 9)),
    auto("21–25", "100 kg of fruit is 99% water. It is left in the sun until it is 98% water. What is the mass of the fruit now, in kg?", ["49", "50", "90", "98", "99"], "The part that isn't water doesn't change. How heavy is it?", round(1 / .02, 9))),
]}

sqs = [n * n for n in rng(1, 100)]
T5 = {"id": "5", "file": "booklets/05-powers-and-roots.js", "pdf": "", "name": "Powers and roots", "keys": ["x2", "pow", "sqrt", "frac", "br"], "sections": [
  section("laws", "Laws of powers", "Laws of powers",
    "Most power questions become easy when every number is written with the <b>same base</b>. "
    "Learn the powers of 2 up to $2^{10}=1024$, and the powers of 3 up to $3^5=243$.",
    ("Write $8^4\\times4$ as a power of 2.", [("8^4=(2^3)^4=2^{12}", "same base"), ("4=2^2", ""), ("2^{12}\\times2^2=2^{14}", "add the powers")]),
    parts("Find $n$.", "Write everything with the same base.",
          num("a", "$(3^2)^4=3^n$", 8, "8", first(n for n in rng(40) if 3 ** n == 9 ** 4)), num("b", "$4^5=2^n$", 10, "10", first(n for n in rng(40) if 2 ** n == 4 ** 5)), num("c", "$9^3\\times3=3^n$", 7, "7", first(n for n in rng(40) if 3 ** n == 9 ** 3 * 3)), num("d", "$\\dfrac{2^{10}}{4^3}=2^n$", 4, "4", first(n for n in rng(40) if 2 ** n == 1024 / 64))),
    parts("Work out", "A negative power means “1 over”. A fraction power means a root.",
          num("a", "$\\left(\\tfrac12\\right)^{-3}$", 8, "8", .5 ** -3), num("b", "$27^{\\frac23}$", 9, "3^2=9", 27 ** (2 / 3)), num("c", "$5^0+5^{-1}$", "6/5", "\\tfrac65", 1 + 1 / 5)),
    parts("Find $x$.", "Write both sides as powers of 2.",
          num("a", "$2^{x+1}=32$", 4, "4", first(x for x in rng(20) if 2 ** (x + 1) == 32)), num("b", "$4^x=8$", "3/2", "2x=3", first(k / 2 for k in rng(20) if 2 ** k == 8))),
    laws=["a^m\\times a^n=a^{m+n}", "a^m\\div a^n=a^{m-n}", "(a^m)^n=a^{mn}", "a^{-n}=\\dfrac1{a^n}"]),
  section("roots", "Roots", "Square roots",
    "Take out the largest square factor: $\\sqrt{72}=\\sqrt{36\\times2}=6\\sqrt2$. "
    "You can add roots only when the number under the root is the same. "
    "Be careful: $\\sqrt{9+16}$ is 5, not $3+4$.",
    ("Write $\\sqrt{12}+\\sqrt{27}$ in the form $k\\sqrt3$.", [("2\\sqrt3+3\\sqrt3", "take out the square factors 4 and 9"), ("5\\sqrt3", "")]),
    parts("Find $k$.", "Look for a square factor in each number.",
          num("a", "$\\sqrt{50}=k\\sqrt2$", 5, "5", sqrt(50 / 2)), num("b", "$\\sqrt8+\\sqrt{18}=k\\sqrt2$", 5, "2+3=5", (sqrt(8) + sqrt(18)) / sqrt(2)), num("c", "$\\sqrt{75}-\\sqrt{12}=k\\sqrt3$", 3, "5-2=3", (sqrt(75) - sqrt(12)) / sqrt(3))),
    parts("Work out", "Work under the root sign first.",
          num("a", "$\\sqrt{5^2+12^2}$", 13, "13", sqrt(169)), num("b", "$\\sqrt{0.09}$", "0.3", "0.3", sqrt(.09)), num("c", "$\\sqrt{2\\tfrac14}$", "3/2", "\\sqrt{\\tfrac94}=\\tfrac32", sqrt(2.25))),
    parts("Work out", "Expand the brackets.",
          num("a", "$(\\sqrt5+1)(\\sqrt5-1)$", 4, "5-1=4", (sqrt(5) + 1) * (sqrt(5) - 1)), num("b", "$(\\sqrt3+\\sqrt{12})^2$", 27, "(3\\sqrt3)^2=27", (sqrt(3) + sqrt(12)) ** 2)),
    laws=["\\sqrt{ab}=\\sqrt a\\times\\sqrt b", "\\left(\\sqrt a\\right)^2=a"]),
  section("compare", "How big?", "Comparing sizes",
    "To compare powers, give them the same power or the same base. "
    "To compare roots, square them. "
    "To count the digits in a product, pair up 2s and 5s to make 10s.",
    ("Which is larger, $2^{30}$ or $3^{20}$?", [("2^{30}=(2^3)^{10}=8^{10}", "make the powers match"), ("3^{20}=(3^2)^{10}=9^{10}", ""), ("3^{20}\\text{ is larger}", "")]),
    {**parts("", "Write each one as something to the power 10.", pick("", "", ["2⁶⁰", "3⁴⁰", "5³⁰", "10²⁰", "80¹⁰"], 2, "5^{30}=125^{10}", max(rng(5), key=lambda i: (2 ** 60, 3 ** 40, 5 ** 30, 10 ** 20, 80 ** 10)[i]))), "stem": "Which of these is the largest?"},
    parts("", "Square the whole numbers and compare.",
          num("a", "$n\\lt\\sqrt{200}\\lt n+1$, where $n$ is an integer. Find $n$.", 14, "196\\lt200\\lt225", isqrt(200)), num("b", "How many integers are between $\\sqrt{10}$ and $\\sqrt{90}$?", 6, "4,5,6,7,8,9", sum(10 < n * n < 90 for n in rng(1, 20)))),
    parts("", "Look for powers of 10.",
          num("a", "Find the smallest integer $n$ for which $2^n\\gt1000$.", 10, "10", first(n for n in rng(40) if 2 ** n > 1000), hint="Keep doubling: 2, 4, 8, 16, …"), num("b", "How many digits does $2^{10}\\times5^8$ have?", 9, "4\\times10^8", len(str(2 ** 10 * 5 ** 8))))),
  section("squares", "Squares and cubes", "Square and cube numbers",
    "Know the squares up to $15^2=225$ and the cubes up to $5^3=125$. "
    "A number is a square when all its prime factors have even powers. "
    "It is a cube when all the powers are multiples of 3. "
    "So it is both when all the powers are multiples of 6.",
    ("How many square numbers are there between 50 and 500?", [("8^2=64\\text{ is the first}", ""), ("22^2=484\\text{ is the last}", ""), ("22-8+1=15", "count both ends")]),
    parts("", "Use the powers of the prime factors.",
          num("a", "Find the smallest integer greater than 1 that is both a square and a cube.", 64, "2^6=64", first(n for n in rng(2, 999) if n in sqs and any(k ** 3 == n for k in rng(20)))), num("b", "How many square numbers are there between 100 and 1000, not including 100?", 21, "11^2\\text{ to }31^2", sum(100 < s < 1000 for s in sqs))),
    parts("$a$, $b$ and $c$ are positive integers.", "Write the number as a product of prime factors.",
          num("a", "$2^a\\times3^b=144$. Find $a+b$.", 6, "2^4\\times3^2", first(a + b for a in rng(1, 9) for b in rng(1, 9) if 2 ** a * 3 ** b == 144)), num("b", "$2^a\\times3^b\\times5^c=1800$. Find $a+b+c$.", 7, "2^3\\times3^2\\times5^2", first(a + b + c for a in rng(1, 9) for b in rng(1, 9) for c in rng(1, 9) if 2 ** a * 3 ** b * 5 ** c == 1800))),
    parts("The first $n$ cubes add up to $(1+2+\\dots+n)^2$. For example, $1^3+2^3=9=(1+2)^2$.", "Add $1+2+3+\\dots$ first.",
          num("a", "Work out $1^3+2^3+3^3+4^3$.", 100, "10^2=100", 1 + 8 + 27 + 64), num("b", "$1^3+2^3+\\dots+9^3=k^2$, and $k$ is positive. Find $k$.", 45, "45", sqrt(sum(k ** 3 for k in rng(1, 10)))))),
  challenge("If you see different bases, such as 4, 8 and 16, change them all to the same one.",
    auto("1–15", "What is the value of $\\;2^3\\times3^2$?", ["36", "48", "72", "216", "7776"], "Work out each power first.", 8 * 9),
    auto("1–15", "What is the value of $\\;\\sqrt{10+\\sqrt{30+\\sqrt{36}}}$?", ["4", "5", "6", "7", "8"], "Start with the innermost root.", sqrt(10 + sqrt(30 + 6))),
    auto("16–20", "What is a quarter of $4^{10}$?", ["1¹⁰", "4⁵", "2¹⁶", "2¹⁸", "2¹⁹"], "Dividing by 4 takes away one factor of 4. Then change the base.", 4 ** 9),
    auto("16–20", "$9^x=27^4$. What is the value of $x$?", ["4", "6", "8", "9", "12"], "Write both sides as powers of 3.", first(x for x in rng(30) if 9 ** x == 27 ** 4)),
    auto("21–25", "$a$ and $b$ are positive integers and $\\;2^a+2^b=160$. What is the value of $a+b$?", ["10", "11", "12", "13", "40"], "Which powers of 2 are less than 160? Try the largest first.", first(a + b for a in rng(1, 9) for b in rng(1, 9) if 2 ** a + 2 ** b == 160)),
    auto("21–25", "What is the value of $\\;\\sqrt{3+2\\sqrt2}$?", ["√5", "1 + √2", "2√2", "3", "3√2"], "Try squaring some of the options.", sqrt(3 + 2 * sqrt(2)))),
]}
BOOKLETS = [T2, T3, T5]
