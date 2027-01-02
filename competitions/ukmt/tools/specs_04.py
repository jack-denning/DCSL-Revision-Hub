from math import factorial, gcd, isqrt, prod
from common import challenge, mcq, num, one, parts, section

isp = lambda n: n > 1 and all(n % d for d in range(2, isqrt(n) + 1))
facs = lambda n: [d for d in range(1, n + 1) if n % d == 0]
sq = lambda n: isqrt(n) ** 2 == n
PF = r"^((2|3|5|7|11|13|17|19)(\^\(?[0-9]+\)?)?\*)*(2|3|5|7|11|13|17|19)(\^\(?[0-9]+\)?)?$"

BOOKLETS = [{
 "id": "4", "file": "booklets/04-factors-primes-and-remainders.js", "pdf": "", "name": "Factors, primes and remainders", "keys": ["x2", "pow", "br"],
 "sections": [
  section("primes", "Prime factors", "Primes and prime factors",
    "Remember that 1 is not prime, and that 2 is the only even prime. "
    "Break a number into prime factors first: it answers most questions about factors. "
    "<b>Counting factors:</b> add 1 to each power, then multiply. "
    "<b>Squares:</b> every prime has an even power. "
    "Watch out for 91, which is $7\\times13$.",
    ("How many factors does 360 have?", [("360=2^3\\times3^2\\times5", "prime factors"), ("(3+1)\\times(2+1)\\times(1+1)", "add 1 to each power"), ("=24", "")]),
    parts("", "Keep dividing by small primes. Then add 1 to each power and multiply.",
          num("a", "Write 84 as a product of prime factors.", "2^2*3*7", "2^2\\times3\\times7", 84, web="Type it like 2^3 × 5.", form={"re": PF, "msg": "Right value. Now write it as a product of prime factors."}),
          num("b", "How many factors does 84 have?", 12, "3\\times2\\times2=12", len(facs(84))), num("c", "How many factors does 1000 have?", 16, "4\\times4=16", len(facs(1000)))),
    parts("", "Test each number by dividing by 2, 3, 5 and 7.",
          num("a", "Find the smallest prime number greater than 90.", 97, "97", next(n for n in range(91, 200) if isp(n))),
          num("b", "Two primes add up to 45. Find their product.", 86, "2\\times43=86", next(p * (45 - p) for p in range(2, 45) if isp(p) and isp(45 - p)), hint="45 is odd, so one of the primes must be even."),
          num("c", "Find the largest prime factor of 1001.", 13, "1001=7\\times11\\times13", max(p for p in facs(1001) if isp(p)))),
    parts("", "Write the number as a product of primes first.",
          num("a", "360 is multiplied by a positive integer to make a square number. What is the smallest possible integer?", 10, "360=2^3\\times3^2\\times5\\text{, so }10", next(k for k in range(1, 400) if sq(360 * k)), hint="Every prime in a square has an even power. Which primes in 360 need one more?"),
          num("b", "What is the smallest positive integer that is a multiple of 1, 2, 3, 4, 5 and 6?", 60, "60", next(n for n in range(1, 721) if all(n % d == 0 for d in range(1, 7))))),
    one("How many of the factors of $\\;2^4\\times3^2\\times5\\;$ are square numbers?", 6, "3\\times2=6", "In a square factor, the power of 2 can be 0, 2 or 4. What about 3? What about 5?", sum(sq(d) for d in facs(720)))),
  section("tests", "Divisibility tests", "Divisibility tests and multiples",
    "<b>3 and 9:</b> the digits add up to a multiple of 3 or 9. "
    "<b>4 and 8:</b> look at the last two digits for 4, and the last three for 8. "
    "<b>11:</b> add and subtract the digits in turn, and check for a multiple of 11, including 0. "
    "<b>Bigger numbers:</b> test two factors that share no common factor. For 72, test 8 and 9. "
    "Things that happen together again do so at the lowest common multiple.",
    ("The four-digit number ‘5a32’ is a multiple of 9. Find $a$.", [("5+a+3+2=10+a", "add the digits"), ("10+a=18", "the next multiple of 9"), ("a=8", "")]),
    parts("Each number below has a missing digit $n$. Find $n$.", "Use the divisibility test for each number.",
          num("a", "‘73n’ is a multiple of 9", 8, "738", next(n for n in range(10) if (730 + n) % 9 == 0)), num("b", "‘5n3’ is a multiple of 11", 8, "583", next(n for n in range(10) if (503 + 10 * n) % 11 == 0)),
          num("c", "‘62n4’ is a multiple of 24", 6, "6264", next(n for n in range(10) if (6204 + 10 * n) % 24 == 0), hint="A multiple of 24 is a multiple of both 3 and 8.")),
    parts("", "Divide to find how many multiples there are.",
          num("a", "Find the largest three-digit multiple of 7.", 994, "7\\times142=994", 999 - 999 % 7),
          num("b", "How many of the integers from 1 to 100 are multiples of 3 or 5 (or both)?", 47, "33+20-6=47", sum(n % 3 == 0 or n % 5 == 0 for n in range(1, 101)), hint="Which numbers have you counted twice?"),
          num("c", "The number 111…1 is a multiple of 9. All its digits are 1. What is the smallest number of digits it can have?", 9, "9", next(k for k in range(1, 30) if int("1" * k) % 9 == 0))),
    one("Two lights flash together now. One flashes every 12 seconds and the other every 18 seconds. How many more times will they flash together in the next 5 minutes?", 8, "300\\div36=8\\text{ remainder }12",
        "Find the lowest common multiple of 12 and 18.", sum(t % 12 == 0 and t % 18 == 0 for t in range(1, 301)))),
  section("remainders", "Remainders", "Remainders and last digits",
    "You can swap a number for its remainder before you add or multiply. "
    "The last digits of powers repeat in a cycle, so write out the first few. "
    "If $N$ leaves remainder 3 when divided by 5, then $N-3$ is a multiple of 5. "
    "Days of the week are remainders after dividing by 7.",
    ("Find the last digit of $7^{30}$.", [("7,\\ 9,\\ 3,\\ 1,\\ 7,\\ 9,\\dots", "last digits repeat every 4"), ("30=4\\times7+2", "so take the 2nd in the cycle"), ("9", "")]),
    parts("Find", "Find a repeating pattern, or use remainders.",
          num("a", "the remainder when $50\\times51\\times52$ is divided by 7", 6, "1\\times2\\times3=6", 50 * 51 * 52 % 7), num("b", "the remainder when $10^6$ is divided by 9", 1, "1", 10 ** 6 % 9),
          num("c", "the last digit of $3^{23}$", 7, "7", 3 ** 23 % 10), num("d", "the remainder when $2^{50}$ is divided by 7", 4, "4", 2 ** 50 % 7)),
    parts("", "Subtract the remainder. What do you know about the number that is left?",
          num("a", "$N$ leaves remainder 4 when divided by 9. What remainder does $5N$ leave when divided by 9?", 2, "5\\times4=20\\text{, remainder }2", 5 * 13 % 9),
          num("b", "Find the smallest number greater than 10 that leaves remainder 3 when divided by 4, by 5 and by 6.", 63, "60+3=63", next(n for n in range(11, 999) if n % 4 == n % 5 == n % 6 == 3)),
          num("c", "When 100 is divided by a two-digit number $N$, the remainder is 9. Find the smallest possible $N$.", 13, "91=7\\times13", next(n for n in range(10, 100) if 100 % n == 9))),
    {**parts("", "Divide 100 by 7. Whole weeks bring you back to the same day.", {"l": "", "q": "", "t": "choice", "opts": ["Tuesday", "Wednesday", "Friday", "Saturday", "Sunday"], "a": 3, "show": "\\text{Saturday}", "chk": 3 + 100 % 7, "chkv": 5}),
     "stem": "Today is Thursday. What day will it be in 100 days' time?"}),
  section("parity", "Odd, even and squares", "Odd and even, primes and squares",
    "odd + odd = even, and odd × odd = odd. "
    "If three primes have an even total, one of them must be 2. "
    "$a^2-b^2=(a+b)(a-b)$ turns a difference of squares into a factor problem. "
    "If a product of two integers is prime, one of them is 1.",
    ("Find positive integers $a$ and $b$ with $a^2-b^2=7$.", [("(a+b)(a-b)=7", "factorise"), ("a+b=7,\\quad a-b=1", "7 is prime"), ("a=4,\\quad b=3", "add the equations")]),
    one("$n$ is an odd number. How many of these five expressions must be odd? $\\quad{n+1}$ $\\quad n^2$ $\\quad{3n+2}$ $\\quad{n^2+n}$ $\\quad{5n-2}$", 3, "n^2,\\ 3n+2,\\ 5n-2", "Try $n=1$, then check that $n=3$ gives the same result.", sum(v % 2 for v in (6, 25, 17, 30, 23))),
    one("Three different prime numbers add up to 40. What is the largest of them?", 31, "2+7+31", "40 is even, so the three primes can't all be odd.", next(c for a in range(2, 40) for b in range(a + 1, 40) for c in [40 - a - b] if c > b and isp(a) and isp(b) and isp(c))),
    parts("", "Use the difference of two squares, or look at last digits.",
          num("a", "A square number is 9 more than a prime. Find the square number.", 16, "16=7+9", next(n * n for n in range(4, 100) if isp(n * n - 9)), hint="$n^2-9=(n+3)(n-3)$. When can this be prime?"),
          num("b", "For how many integers $n$ from 1 to 100 does $n^2$ end in 6?", 20, "20", sum(n * n % 10 == 6 for n in range(1, 101)), hint="What can the last digit of $n$ be?")),
    parts("$x$ and $y$ are positive integers. How many pairs $(x,y)$ are there with", "Factorise, then list the factor pairs. $x+y$ and $x-y$ are both odd or both even.",
          num("a", "$x^2-y^2=15$?", 2, "(8,7),\\ (4,1)", sum(x * x - y * y == 15 for x in range(1, 50) for y in range(1, 50))), num("b", "$x^2-y^2=14$?", 0, "0", sum(x * x - y * y == 14 for x in range(1, 50) for y in range(1, 50))))),
  challenge("If you see a large power or a factorial, look for a pattern in small cases.",
    mcq("1–15", "Which of these is a multiple of 36?", ["124", "138", "216", "326", "406"], "C", "\\text{C}\\quad 216", "Test for 4 and for 9.", next(n for n in (124, 138, 216, 326, 406) if n % 36 == 0), 216),
    mcq("1–15", "How many prime numbers are there between 20 and 40?", ["3", "4", "5", "6", "7"], "B", "\\text{B}\\quad 4", "List the odd numbers and cross out multiples of 3, 5 and 7.", sum(map(isp, range(20, 41))), 4),
    mcq("16–20", "What is the last digit of $\\;2^{2026}+3^{2026}$?", ["1", "3", "5", "7", "9"], "B", "\\text{B}\\quad 3", "Find each cycle of last digits. Where does 2026 land?", (pow(2, 2026, 10) + pow(3, 2026, 10)) % 10, 3),
    mcq("16–20", "How many of the factors of $6^6$ are square numbers?", ["4", "9", "12", "16", "49"], "D", "\\text{D}\\quad 16", "$6^6=2^6\\times3^6$. Which powers of 2 can a square factor have?", sum(sq(d) for d in facs(6 ** 6)), 16),
    mcq("21–25", "$n!$ means $1\\times2\\times3\\times\\dots\\times n$. What is the smallest value of $n$ for which $n!$ ends in exactly 6 zeros?", ["24", "25", "26", "30", "60"], "B", "\\text{B}\\quad 25", "Each zero needs a 2 and a 5. Which numbers bring in factors of 5?", next(n for n in range(1, 99) if len(str(factorial(n))) - len(str(factorial(n)).rstrip("0")) == 6), 25),
    mcq("21–25", "When 2026 is divided by the positive integer $N$, the remainder is 26. How many possible values of $N$ are there?", ["9", "10", "11", "12", "20"], "C", "\\text{C}\\quad 11", "$N$ must be a factor of 2000. What else must be true about $N$?", sum(2026 % n == 26 for n in range(1, 2027)), 11)),
 ]}]
