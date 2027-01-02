"""The UKMT diagnostic questions: two per skill, typed answers, no calculator. Written to diagnostic/items.js by build_diag.py.
Each one tests a single skill and should take about a minute. All are new: never copy a UKMT question.
i(skill, question, answer, chk, ...): chk is a second, independent working of the answer (a pair for a point)."""
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import acos, comb, degrees, dist, gcd, pi, prod, sqrt
from common import EX, poly_area

rng, first = range, next
P, N = rng(1, 200), rng(-99, 100)
PI, DEG = "Give your answer in terms of $\\pi$.", "Give your answer in degrees."
POINT = {"type": "Type a point as (x, y)."}
ITEMS = []


def i(skill, q, a, chk, type=None, fig=None, **k):
    pt = isinstance(chk, tuple)
    part = {"t": "point" if pt else "num", "a": str(a), **k}
    ITEMS.append({"skill": skill, "q": q, "part": part, "chk": chk, "type": type, "fig": fig})


count = lambda ok, *r: sum(bool(ok(*x)) for x in product(*r))
factors = lambda n: [d for d in rng(1, n + 1) if n % d == 0]
prime = lambda n: n > 1 and len(factors(n)) == 2


def fib(a, b, n):
    for _ in range(n - 1):
        a, b = b, a + b
    return a


# ---- toolkit
i("T1", "If you add 7 to a number, you get the same answer as when you take the number away from 31. What is the number?", 12, first(n for n in P if n + 7 == 31 - n))
i("T1", "A rectangle is 5 cm longer than it is wide. Its perimeter is 46 cm. Find its width, in cm.", 9, first(w for w in P if 2 * (w + w + 5) == 46))
i("T2", "A triangle has sides 17, 17 and 16. Find its area.", 120, sqrt(25 * 8 * 8 * 9))
i("T2", "Every angle in this shape is a right angle. Find its area.", 43, poly_area([(0, 0), (9, 0), (9, 3), (4, 3), (4, 7), (0, 7)]), fig=("dg_lshape", "An L-shape. The bottom is 9, the right side is 3, the top is 4 and the left side is 7.", 260))
i("T3", "$4a+6b=15$. Find the value of $12a+18b-5$.", 40, 12 * 3 + 18 * .5 - 5)
i("T3", "Work out $\\;(37+39+41+43+45)-(35+37+39+41+43)$.", 10, sum((37, 39, 41, 43, 45)) - sum((35, 37, 39, 41, 43)))
i("T4", "How many two-digit numbers have a tens digit that is exactly 3 more than the units digit?", 7, sum(n // 10 == n % 10 + 3 for n in rng(10, 100)))
i("T4", "How many different ways are there to make 25p using only 2p and 5p coins?", 3, count(lambda a, b: 2 * a + 5 * b == 25, rng(20), rng(9)))
i("T5", "A club has between 20 and 50 members. Exactly $\\tfrac16$ of them play golf and exactly $\\tfrac49$ play tennis. How many members are there?", 36, first(n for n in rng(20, 51) if n % 6 == 0 and 4 * n % 9 == 0))
i("T5", "Two positive integers multiply to give 72. Their difference is 6. Find the larger one.", 12, first(a for a in P for b in P if a * b == 72 and a - b == 6))
i("T6", "$a+b=14$, $\\;b+c=19\\;$ and $\\;c+a=23$. Find $a+b+c$.", 28, 9 + 5 + 14)
i("T6", "$5x+2y=27\\;$ and $\\;2x+5y=22$. Find $x+y$.", 7, float(Fr(27 * 5 - 22 * 2, 21) + Fr(22 * 5 - 27 * 2, 21)))
i("T7", "I think of a number. I subtract 4, multiply by 3, and then add 5. The answer is 32. What was my number?", 13, first(n for n in P if (n - 4) * 3 + 5 == 32))
i("T7", "Every minute, half of the people in a hall leave, and then 2 people come in. After two minutes, there are 10 people in the hall. How many were there at the start?", 28, first(n for n in P if (n / 2 + 2) / 2 + 2 == 10))
i("T8", "$a=3b$, and $b$ is not 0. Find the value of $\\;\\dfrac{a+5b}{a-b}$.", 4, (21 + 35) / (21 - 7))
i("T8", "$x$ is a number between 0 and 1. How many of these are always larger than $x$? $\\quad x^2\\quad\\sqrt x\\quad\\dfrac1x\\quad2x$", 3, sum(all(f(k / 50) > k / 50 for k in rng(1, 50)) for f in (lambda x: x * x, sqrt, lambda x: 1 / x, lambda x: 2 * x)))

# ---- number
i("1.order", "Work out $\\;3-(4-(5-9))$.", -5, 3 - (4 - (5 - 9)))
i("1.order", "Work out $\\;18\\div(2-5)+4\\times(-3)$.", -18, 18 / (2 - 5) + 4 * -3)
i("1.shortcuts", "Work out $\\;64\\times27+36\\times27$.", 2700, 64 * 27 + 36 * 27)
i("1.shortcuts", "Work out $\\;53^2-47^2$.", 600, 53 ** 2 - 47 ** 2)
i("1.size", "A machine makes 3 thousand bolts every hour. How many hours does it take to make 0.6 million bolts?", 200, 600000 / 3000)
i("1.size", "How many minutes are there in 1.35 hours?", 81, 1.35 * 60)
i("1.digits", "Find the last digit of $\\;47\\times53+29^2$.", 2, (47 * 53 + 29 ** 2) % 10)
i("1.digits", "$46\\times37=1702$. Use this to work out $\\;17.02\\div0.37$.", 46, 17.02 / .37)
i("2.calc", "Work out $\\;2\\tfrac13-1\\tfrac34$.", "7/12", 7 / 3 - 7 / 4)
i("2.calc", "Work out $\\;\\left(\\tfrac14+\\tfrac16\\right)\\div\\tfrac56$.", "1/2", (1 / 4 + 1 / 6) / (5 / 6))
i("2.size", "How many integers $n$ satisfy $\\;\\dfrac13\\lt\\dfrac n{12}\\lt\\dfrac56$?", 5, sum(Fr(1, 3) < Fr(n, 12) < Fr(5, 6) for n in N))
i("2.size", "Which fraction is exactly halfway between $\\tfrac38$ and $\\tfrac12$?", "7/16", (3 / 8 + 1 / 2) / 2)
i("2.decimals", "Write $0.272727\\dots$ as a fraction.", "3/11", 27 / 99)
i("2.decimals", "Work out $\\;0.6\\div0.015$.", 40, 600 / 15)
i("2.amounts", "Sana spends $\\tfrac14$ of her money. Then she spends $\\tfrac23$ of what is left. What fraction of her money does she still have?", "1/4", 3 / 4 * 1 / 3)
i("2.amounts", "$\\tfrac37$ of a number is 24. What is $\\tfrac58$ of the number?", 35, 24 / 3 * 7 * 5 / 8)
i("3.percent", "A number is increased by 50%, and then decreased by 20%. What is the overall percentage increase?", 20, (1.5 * .8 - 1) * 100)
i("3.percent", "After a rise of 15%, a ticket costs £92. How many pounds did it cost before the rise?", 80, 92 / 1.15)
i("3.ratio", "$a:b=2:5\\;$ and $\\;b:c=3:4$. Find the value of $\\dfrac ca$.", "10/3", 5 / 2 * 4 / 3)
i("3.ratio", "A bag has only red and blue beads, in the ratio 4 : 7. There are 18 more blue beads than red. How many beads are in the bag?", 66, 18 / 3 * 11)
i("3.speed", "A car travels 24 km in 18 minutes. Find its speed in km/h.", 80, 24 / (18 / 60))
i("3.speed", "Two trains are 210 km apart. They travel towards each other at 60 km/h and 80 km/h. After how many hours do they meet?", "3/2", 210 / 140)
i("3.rates", "One pipe fills a tank in 6 hours. Another fills it in 12 hours. How many hours do they take together?", 4, 1 / (1 / 6 + 1 / 12))
i("3.rates", "8 builders take 9 days to build a wall. At the same rate, how many days would 12 builders take?", 6, 8 * 9 / 12)
i("4.primes", "How many factors does 200 have?", 12, len(factors(200)))
i("4.primes", "What is the largest prime factor of 390?", 13, max(d for d in factors(390) if prime(d)))
i("4.tests", "The four-digit number ‘2$a$58’ is a multiple of 9. Find the digit $a$.", 3, first(a for a in rng(10) if (2058 + 100 * a) % 9 == 0))
i("4.tests", "What is the smallest positive integer that is a multiple of 12, 15 and 18?", 180, first(n for n in rng(1, 999) if n % 12 == n % 15 == n % 18 == 0))
i("4.remainders", "What is the last digit of $8^{35}$?", 2, 8 ** 35 % 10)
i("4.remainders", "When $N$ is divided by 8, the remainder is 5. What is the remainder when $3N$ is divided by 8?", 7, 3 * 13 % 8)
i("4.parity", "$a$ and $b$ are positive integers and $\\;a^2-b^2=13$. Find $a$.", 7, first(a for a in P for b in P if a * a - b * b == 13))
i("4.parity", "Two prime numbers add up to 39. What is the larger one?", 37, first(a for a in P for b in P if prime(a) and prime(b) and a + b == 39 and a > b))
i("5.laws", "$4^3\\times8=2^n$. Find $n$.", 9, first(n for n in P if 2 ** n == 4 ** 3 * 8))
i("5.laws", "$\\dfrac{9^6}{3^5}=3^n$. Find $n$.", 7, first(n for n in P if 3 ** n == 9 ** 6 // 3 ** 5))
i("5.roots", "$\\sqrt{45}+\\sqrt{20}=k\\sqrt5$. Find $k$.", 5, (sqrt(45) + sqrt(20)) / sqrt(5))
i("5.roots", "Work out $\\;(\\sqrt7+2)(\\sqrt7-2)$.", 3, (sqrt(7) + 2) * (sqrt(7) - 2))
i("5.compare", "$n$ is an integer and $\\;n\\lt\\sqrt{150}\\lt n+1$. Find $n$.", 12, first(n for n in P if n * n < 150 < (n + 1) ** 2))
i("5.compare", "What is the smallest integer $n$ for which $\\;3^n\\gt500$?", 6, first(n for n in P if 3 ** n > 500))
i("5.squares", "How many square numbers are there between 200 and 600?", 10, sum(200 < n * n < 600 for n in P))
i("5.squares", "54 is multiplied by a positive integer to make a square number. What is the smallest possible integer?", 6, first(n for n in P if sqrt(54 * n).is_integer()))

# ---- algebra
i("6.two", "3 apples and 2 bananas cost £1.70. 1 apple and 2 bananas cost £1.10. How many pence does one apple cost?", 30, (170 - 110) / 2)
i("6.two", "A farm has only sheep and hens. They have 17 heads and 46 legs altogether. How many sheep are there?", 6, first(s for s in rng(18) if 4 * s + 2 * (17 - s) == 46))
i("6.change", "Kofi has 4 times as many stickers as Lena. He gives her 15, and now they have the same number. How many did Lena have at first?", 10, first(n for n in P if 4 * n - 15 == n + 15))
i("6.change", "Mr Hill is 32 and his daughter is 5. In how many years will he be 4 times as old as she is?", 4, first(n for n in P if 32 + n == 4 * (5 + n)))
i("6.products", "Two positive whole numbers in a row multiply to give 240. Find the smaller one.", 15, first(n for n in P if n * (n + 1) == 240))
i("6.products", "A garden is a rectangle with area 105 m². It is 8 m longer than it is wide. Find its width, in metres.", 7, first(n for n in P if n * (n + 8) == 105))
i("6.sequences", "Each term of a sequence after the second is the sum of the two terms before it. The 1st term is 5 and the 5th term is 37. Find the 2nd term.", 9, first(b for b in P if fib(5, b, 5) == 37))
i("6.sequences", "A sequence goes up by the same amount each time. The 2nd term is 9 and the 6th term is 33. Find the 10th term.", 57, 33 + 4 * (33 - 9) / 4)
i("7.identities", "$x+y=8\\;$ and $\\;xy=11$. Find $x^2+y^2$.", 42, (4 + sqrt(5)) ** 2 + (4 - sqrt(5)) ** 2)
i("7.identities", "$a+b=15\\;$ and $\\;a^2-b^2=45$. Find $a$.", 9, first(a for a in N for b in N if a + b == 15 and a * a - b * b == 45))
i("7.fractions", "Find the value of $\\;\\dfrac{x^2-36}{x-6}\\;$ when $x=44$.", 50, (44 ** 2 - 36) / 38)
i("7.fractions", "$\\dfrac1x=\\dfrac13+\\dfrac14$. Find $x$.", "12/7", 1 / (1 / 3 + 1 / 4))
i("7.multiply", "$x$, $y$ and $z$ are positive, with $\\;xy=10$, $\\;yz=14\\;$ and $\\;zx=35$. Find $z$.", 7, sqrt(14 * 35 / 10))
i("7.multiply", "$a$ and $b$ are positive, with $\\;a^2b=75\\;$ and $\\;ab^2=45$. Find $ab$.", 15, (75 * 45) ** (1 / 3))
i("7.operations", "$a\\star b$ means $2a-b$. Find $\\;3\\star(1\\star5)$.", 9, (lambda s: s(3, s(1, 5)))(lambda a, b: 2 * a - b))
i("7.operations", "A function has the rule $\\;f(x-1)=3x+2$. Find $f(4)$.", 17, 3 * 5 + 2)
i("8.linear", "$x$ and $y$ are positive integers. How many solutions does $\\;3x+7y=40\\;$ have?", 2, count(lambda x, y: 3 * x + 7 * y == 40, P, P))
i("8.linear", "Pencils cost 9p each and rubbers cost 5p each. Tom buys some of each and spends exactly 62p. How many items does he buy?", 10, first(a + b for a in P for b in P if 9 * a + 5 * b == 62))
i("8.products", "$x$ and $y$ are positive integers and $\\;xy+x+y=20$. Find $x+y$.", 8, first(x + y for x in P for y in P if x * y + x + y == 20))
i("8.products", "For how many positive integers $n$ is $\\;\\dfrac{30}{n+2}\\;$ an integer?", 6, sum(30 % (n + 2) == 0 for n in P))
i("8.squares", "$a$ and $b$ are positive integers and $\\;a^2+b^2=73$. Find $a+b$.", 11, first(a + b for a in P for b in P if a * a + b * b == 73))
i("8.squares", "$x$ and $y$ are positive integers. How many solutions does $\\;x^2-y^2=21\\;$ have?", 2, count(lambda x, y: x * x - y * y == 21, P, P))
i("8.limits", "How many integers $n$ satisfy $\\;-4\\lt2n+1\\leqslant9$?", 7, sum(-4 < 2 * n + 1 <= 9 for n in N))
i("8.limits", "How many integers $n$ satisfy $\\;n^2\\lt30$?", 11, sum(n * n < 30 for n in N))
i("9.totals", "Five numbers have mean 12. When a sixth number is added, the mean becomes 11. What is the sixth number?", 6, 6 * 11 - 5 * 12)
i("9.totals", "In a quiz, 8 girls have a mean score of 15 and 12 boys have a mean score of 10. Find the mean score of all 20 students.", 12, (8 * 15 + 12 * 10) / 20)
i("9.median", "The five numbers 3, 5, 8, 11 and $x$ have a mean equal to their median, and $x$ is more than 8. Find $x$.", 13, first(x for x in rng(9, 99) if (27 + x) / 5 == sorted((3, 5, 8, 11, x))[2]))
i("9.median", "Four numbers have median 10. The smallest is 4 and the range is 14. Find the mean of the four numbers.", "10.5", (4 + 2 * 10 + 18) / 4)
i("9.extremes", "Four different positive integers have mean 8. What is the largest that any of them can be?", 26, max(c[3] for c in combinations(rng(1, 33), 4) if sum(c) == 32))
i("9.extremes", "Each of three tests is marked out of 50. Ivy's mean mark is 44. What is the lowest mark she could have in any one test?", 32, 3 * 44 - 100)
i("9.changes", "The mean of $p$, $q$ and $r$ is 7. Find the mean of $3p-1$, $3q-1$ and $3r-1$.", 20, (3 * 21 - 3) / 3)
i("9.changes", "The mean of 12 numbers is 20. One of the numbers is changed from 50 to 26. What is the new mean?", 18, (240 - 24) / 12)

# ---- geometry
i("10.triangles", "$PQ=PR$, and $QRS$ is a straight line. Find angle $QPR$, in degrees.", 56, 180 - 2 * (180 - 118), fig=("dg_ext", "Isosceles triangle PQR with QR extended to S. Angle PRS is 118 degrees.", 300))
i("10.triangles", "The angles of a triangle are in the ratio 1 : 3 : 5. Find the largest angle, in degrees.", 100, 180 * 5 / 9)
i("10.polygons", "Each exterior angle of a regular polygon is 15°. How many sides does it have?", 24, 360 / 15)
i("10.polygons", "A regular hexagon and a square share a side. Find the angle marked ?, in degrees.", 150, 360 - 90 - 120, fig=("dg_hexsq", "A regular hexagon and a square that share a side. The angle between them at the top is marked.", 260))
i("10.circles", "$O$ is the centre of the circle. Find angle $AOB$, in degrees.", 124, 180 - 2 * 28, fig=("dg_radii", "Triangle OAB in a circle with centre O. Angle OAB is 28 degrees.", 220))
i("10.circles", "Find the smaller angle between the hands of a clock at 2:30. " + DEG, 105, 180 - 2.5 * 30)
i("10.algebra", "The angles of a quadrilateral, in degrees, are $x$, $2x$, $3x$ and $x+10$. Find $x$.", 50, first(x for x in P if 7 * x + 10 == 360))
i("10.algebra", "The angles of a triangle are three even numbers in a row. Find the largest angle, in degrees.", 62, first(n + 4 for n in rng(2, 180, 2) if 3 * n + 6 == 180))
i("11.triangles", "Triangle $ABC$ has area 48, and $BD:DC=1:3$. Find the shaded area.", 12, 48 / 4, fig=("dg_cevian", "Triangle ABC with D on BC, close to B. Triangle ABD is shaded.", 280))
i("11.triangles", "Rectangle $ABCD$ has area 36. $P$ is a point on the side $AB$. Find the area of triangle $PCD$.", 18, poly_area([(2, 4), (9, 0), (0, 0)]))
i("11.subtract", "The square has side 8. Find the shaded area.", 32, poly_area([(0, 0), (8, 5), (8, 8), (3, 8)]), fig=("dg_sub", "A square of side 8. Two white right-angled triangles are cut off: one is 8 by 5 and the other is 8 by 3. The rest is shaded.", 240))
i("11.subtract", "Two squares have sides 6 and 5. They overlap, and the area of the overlap is 4. What is the total area covered by the squares?", 57, 36 + 25 - 4)
i("11.scaling", "Two similar triangles have sides in the ratio 3 : 5. The smaller triangle has area 18. Find the area of the larger triangle.", 50, 18 * 25 / 9)
i("11.scaling", "Every side of a square is made 10% longer. By what percentage does the area increase?", 21, (1.1 ** 2 - 1) * 100)
i("11.algebra", "A rectangle is 3 times as long as it is wide. Its area is 48. Find its perimeter.", 32, first(8 * w for w in P if 3 * w * w == 48))
i("11.algebra", "A square is cut into 3 identical rectangles by two parallel cuts. Each rectangle has perimeter 40. Find the side of the square.", 15, first(s for s in P if 2 * (s + s / 3) == 40))
i("12.pythagoras", "The longest side of a right-angled triangle is 26, and another side is 10. Find the third side.", 24, sqrt(26 ** 2 - 10 ** 2))
i("12.pythagoras", "The longest side of a right-angled triangle is 1 more than another side. The third side is 7. Find the longest side.", 25, first(c for c in P if 49 + (c - 1) ** 2 == c * c))
i("12.special", "Find the diagonal of a square of side 7. Give an exact answer.", "7sqrt(2)", sqrt(98), "Type a root like 3√5.", **EX)
i("12.special", "Find the height of an equilateral triangle of side 10. Give an exact answer.", "5sqrt(3)", sqrt(75), "Type a root like 3√2.", **EX)
i("12.similar", "$DE$ is parallel to $BC$. Find the length of $BC$.", 12, 4 * 9 / 3, fig=("dg_par", "Triangle ABC with D on AB and E on AC. AD is 3, DB is 6 and DE is 4.", 300))
i("12.similar", "A post 1.2 m tall has a shadow 0.8 m long. At the same time, a flagpole has a shadow 6 m long. How many metres tall is the flagpole?", 9, 1.2 / .8 * 6)
i("12.solids", "A box measures 1 by 4 by 8. Find the length of the longest diagonal inside it.", 9, sqrt(1 + 16 + 64))
i("12.solids", "A cube has volume 64 cm³. Find its surface area, in cm².", 96, 6 * 4 ** 2)
i("13.parts", "A sector has radius 6 and angle 60°. Find its area. " + PI, "6pi", pi * 36 / 6, **EX)
i("13.parts", "Two circles have the same centre. Their radii are 4 and 7. Find the area of the ring between them. " + PI, "33pi", pi * (49 - 16), **EX)
i("13.touching", "Circles of radius 4 and 1 touch each other, and both touch a straight line. Find the distance marked ?.", 4, sqrt(5 ** 2 - 3 ** 2), fig=("dg_touch", "A large circle and a small circle touch each other and sit on a line. The distance along the line between the points where they touch it is marked.", 270))
i("13.touching", "Three circles of radius 5 fit exactly inside a rectangle. Find the perimeter of the rectangle.", 80, 2 * (30 + 10), fig=("dg_row", "Three equal circles in a row, each touching the next, inside a rectangle.", 300))
i("13.shaded", "A quarter circle of radius 8 is drawn inside a square of side 8. Find the shaded area. " + PI, "64-16pi", 64 - pi * 64 / 4, fig=("dg_corner", "A square of side 8 with a white quarter circle centred at one corner. The rest is shaded.", 210), **EX)
i("13.shaded", "A circle touches the curved edge of a semicircle and the middle of its diameter. Find the shaded area. " + PI, "9pi", pi * 36 / 2 - pi * 9, fig=("dg_semi", "A semicircle with diameter 12. A white circle inside it touches the curve and the middle of the diameter. The rest is shaded.", 290), **EX)
i("13.right-angles", "A chord of length 24 is drawn in a circle of radius 13. How far is the chord from the centre of the circle?", 5, sqrt(169 - 144), fig=("dg_chord", "A circle of radius 13 with a chord of length 24. The distance from the centre to the chord is marked.", 220))
i("13.right-angles", "A rectangle measuring 12 by 16 is drawn inside a circle. All four corners are on the circle. Find the radius of the circle.", 10, dist((0, 0), (12, 16)) / 2)
i("14.points", "Find the distance between $(-3,2)$ and $(5,17)$.", 17, dist((-3, 2), (5, 17)))
i("14.points", "$(2,5)$ is the midpoint of $(-4,1)$ and $(p,q)$. Find $p$.", 8, 2 * 2 + 4)
i("14.lines", "Find the gradient of the line through $(2,1)$ and $(6,13)$.", 3, (13 - 1) / (6 - 2))
i("14.lines", "The lines $y=3x-2$ and $x+y=10$ cross at a point. Find its $x$-coordinate.", 3, first(x for x in N if x + 3 * x - 2 == 10))
i("14.reflections", "The point $(4,7)$ is reflected in the line $x=1$. Find the $x$-coordinate of its image.", -2, 2 * 1 - 4)
i("14.reflections", "The point $(-3,8)$ is reflected in the line $y=x$, and then in the $x$-axis. Where does it finish?", "(8,3)", (8, 3), **POINT)
i("14.symmetry", "The point $(5,2)$ is turned 90° anticlockwise about the origin. Where does it finish?", "(-2,5)", (-2, 5), **POINT)
i("14.symmetry", "The point $(1,4)$ is turned 180° about the point $(3,2)$. Where does it finish?", "(5,0)", (2 * 3 - 1, 2 * 2 - 4), **POINT)

# ---- counting and logic
i("15.choices", "How many three-digit numbers have only even digits? (0 is even.)", 100, sum(all(int(c) % 2 == 0 for c in str(n)) for n in rng(100, 1000)))
i("15.choices", "Two people are chosen from a group of 9. How many different pairs are possible?", 36, comb(9, 2))
i("15.overlap", "In a class of 28 students, 16 study art, 14 study music and 3 study neither. How many study both?", 5, 16 + 14 - 25)
i("15.overlap", "How many whole numbers from 1 to 50 are multiples of 2 or 5 (or both)?", 30, sum(n % 2 == 0 or n % 5 == 0 for n in rng(1, 51)))
i("15.patterns", "Pattern 1 uses 5 tiles, Pattern 2 uses 9 and Pattern 3 uses 13. It goes on in the same way. How many tiles does Pattern 20 use?", 81, 5 + 4 * 19)
i("15.patterns", "Shapes are drawn in this order, again and again: circle, square, triangle, star. How many of the first 50 shapes are circles?", 13, sum(k % 4 == 0 for k in rng(50)))
i("15.probability", "A bag has 5 green and 3 yellow counters. Two are taken out at random, one after the other. Find the probability that both are green.", "5/14", comb(5, 2) / comb(8, 2))
i("15.probability", "Two ordinary fair dice are rolled. Find the probability that at least one of them shows a 6.", "11/36", sum(6 in d for d in product(rng(1, 7), repeat=2)) / 36)
i("16.digits", "$4A+B7=121$, where $4A$ and $B7$ are two-digit numbers. Find $A+B$.", 11, first(a + b for a in rng(10) for b in rng(1, 10) if 40 + a + 10 * b + 7 == 121))
i("16.digits", "$3A\\times6=2B8$, where $3A$ is a two-digit number and $2B8$ is a three-digit number. Find the digit $A$.", 8, first(a for a in rng(10) if str((30 + a) * 6)[0] == '2' and (30 + a) * 6 % 10 == 8))
i("16.truth", "$N$ is a multiple of 9 between 30 and 60. Exactly one of these statements is false. “$N$ is odd.” “$N$ is less than 50.” “$N$ is more than 50.” Find $N$.", 45, first(n for n in rng(36, 60, 9) if (n % 2 == 1) + (n < 50) + (n > 50) == 2))
i("16.truth", "A prize is in one of three boxes. Box 1 is labelled “The prize is in Box 2.” Box 2 is labelled “The prize is not in this box.” Box 3 is labelled “The prize is not in this box.” Only one label is true. Which box has the prize? Type the number.", 3, first(b for b in (1, 2, 3) if (b == 2) + (b != 2) + (b != 3) == 1))
i("16.grids", "In a 3 by 3 magic square, every row, column and diagonal has the same total. The middle number is 8 and the top left number is 5. What is the bottom right number?", 11, 3 * 8 - 8 - 5)
i("16.grids", "The number in each brick is the sum of the two numbers below it. Find $x$.", 10, first(x for x in P if (4 + x) + (x + 6) == 30), fig=("dg_bricks", "A pyramid of bricks. The bottom row is 4, x, 6. The top brick is 30.", 250))
i("16.certain", "A drawer has 6 red, 8 blue and 10 green socks. You take socks without looking. How many must you take to be sure of getting a blue one?", 17, 6 + 10 + 1)
i("16.certain", "A knock-out competition has 36 matches altogether. The loser of each match is out, and there are no draws. How many players enter?", 37, first(n for n in P if n - 1 == 36))
