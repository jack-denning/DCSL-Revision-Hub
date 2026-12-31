"""The two IMC-style practice papers: 25 new questions each, options A to E. Written to exam/papers.js by build.py.
q(topic, stem, options, chk, solution): the right letter is found by evaluating the options against chk, an independent
working. If the options are words, chk is ('i', index) with the index worked out separately."""
from itertools import combinations, combinations_with_replacement, product
from math import acos, cos, degrees, dist, pi, prod, radians, sin, sqrt
from fractions import Fraction as Fr
from common import fig, optval, poly_area

rng, first = range, next


def q(topic, stem, opts, chk, sol, pic=None):
    assert len(opts) == 5 and len(set(opts)) == 5, stem
    if isinstance(chk, tuple):
        i = chk[1]
    else:
        v = [optval(o) for o in opts]
        hit = [k for k, x in enumerate(v) if x is not None and abs(x - float(chk)) < 1e-9 * max(1, abs(float(chk)))]
        assert len(hit) == 1 and None not in v, (stem, opts, float(chk), v)
        i = hit[0]
    return {"topic": topic, "q": stem, "opts": opts, "a": i, "sol": sol, **({"fig": fig(*pic).replace('src="', 'src="../')} if pic else {})}


def ang(p, v, r):
    a = (p[0] - v[0], p[1] - v[1]); b = (r[0] - v[0], r[1] - v[1])
    return round(degrees(acos((a[0] * b[0] + a[1] * b[1]) / (dist(p, v) * dist(r, v)))), 7)


def clock_gap(h, m):
    t, n = h * 60 + m, 0
    while True:
        t, n = (t + 1) % 1440, n + 1
        s = f'{t // 60:02}{t % 60:02}'
        if s == s[::-1]:
            return n


def pent_angle():
    P = [(0, 0), (4, 0)]
    for k in rng(1, 4):
        P.append((P[-1][0] + 4 * cos(radians(72 * k)), P[-1][1] + 4 * sin(radians(72 * k))))
    return ang((2, 2 * sqrt(3)), P[4], P[3])


def last(ns):
    """Rub out any two numbers and write their sum minus 1, until one is left."""
    while len(ns) > 1:
        ns = ns[2:] + [ns[0] + ns[1] - 1]
    return ns[0]


prime = lambda n: n > 1 and all(n % d for d in rng(2, n))
wk = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

A = [
 q("1", "What is the value of $2027-202.7$?", ["1824.3", "1824.7", "1825.3", "1834.3", "2006.73"], 2027 * .9, "$2027-200=1827$, and $1827-2.7=1824.3$."),
 q("2", "What is one half of $\\tfrac13$ plus one third of $\\tfrac12$?", ["1/6", "1/5", "1/4", "3/10", "1/3"], Fr(1, 3), "Each part is $\\tfrac16$, and $\\tfrac16+\\tfrac16=\\tfrac13$."),
 q("10", "Three angles meet at a point and fill the space around it. They are in the ratio 2 : 3 : 4. What is the size of the largest angle?", ["80°", "120°", "144°", "160°", "180°"], 360 * 4 / 9, "$360\\div9=40$, and $4\\times40=160$."),
 q("4", "Two prime numbers add up to 31. What is the difference between them?", ["23", "25", "27", "29", "31"], first(31 - 2 * a for a in rng(2, 16) if prime(a) and prime(31 - a)), "31 is odd, so one of the primes is even. The only even prime is 2, so the numbers are 2 and 29."),
 q("1", "A film starts at 19:45 and lasts for 135 minutes. At what time does it finish?", ["22:00", "22:10", "22:15", "22:20", "22:40"], ("i", ["22:00", "22:10", "22:15", "22:20", "22:40"].index(f"{(19 * 60 + 45 + 135) // 60}:{(19 * 60 + 45 + 135) % 60:02}")), "135 minutes is 2 hours 15 minutes. 19:45 plus 2 hours is 21:45, and another 15 minutes makes 22:00."),
 q("5", "What is the value of $\\sqrt{0.01}+0.2^2$?", ["0.05", "0.14", "0.41", "0.5", "0.6"], .1 + .04, "$\\sqrt{0.01}=0.1$ and $0.2^2=0.04$."),
 q("11", "Each square of the grid has side 1. What is the area of the shaded arrow?", ["6", "7", "8", "9", "10"], poly_area([(0, 1), (3, 1), (3, 0), (5, 2), (3, 4), (3, 3), (0, 3)]), "The rectangle has area $3\\times2=6$. The triangle has area $\\tfrac12\\times4\\times2=4$.", ("arrow_grid", "An arrow on a square grid. Its body is 3 wide and 2 high. Its head is a triangle with base 4 and height 2.", 250)),
 q("9", "The mean of 4, 7 and $x$ is $x-1$. What is the value of $x$?", ["5", "6", "7", "8", "9"], first(x for x in rng(99) if 11 + x == 3 * (x - 1)), "$11+x=3(x-1)$, so $14=2x$ and $x=7$."),
 q("16", "A 24-hour clock shows 15:51. The digits read the same forwards and backwards. After how many minutes will this next happen?", ["101", "110", "151", "251", "310"], clock_gap(15, 51), "16:61, 17:71, 18:81 and 19:91 aren't real times. The next one is 20:02, which is 4 hours 11 minutes later."),
 q("6", "A rope 90 cm long is cut into three pieces. The second piece is 10 cm longer than the first. The third piece is twice as long as the second. How long is the longest piece, in cm?", ["15", "25", "40", "50", "60"], first(2 * (x + 10) for x in rng(90) if x + x + 10 + 2 * (x + 10) == 90), "Call the first piece $x$. Then $x+(x+10)+(2x+20)=90$, so $x=15$. The longest is $2\\times25=50$."),
 q("15", "One fair spinner has the numbers 1, 2 and 3. Another has the numbers 1, 2, 3 and 4. Both are spun. What is the probability that the two numbers add up to 5?", ["1/6", "1/5", "1/4", "1/3", "5/12"], Fr(sum(a + b == 5 for a, b in product(rng(1, 4), rng(1, 5))), 12), "There are 12 equally likely results. Three of them work: 1 and 4, 2 and 3, 3 and 2."),
 q("3", "What is 12.5% of 88 plus 87.5% of 8?", ["18", "19", "20", "88", "96"], .125 * 88 + .875 * 8, "These are $\\tfrac18$ of 88 and $\\tfrac78$ of 8, so $11+7=18$."),
 q("13", "A circle just fits inside a square. The perimeter of the square is 24. What is the circumference of the circle?", ["3π", "6π", "9π", "12π", "36π"], pi * 24 / 4, "The square has side 6, and this is the diameter of the circle."),
 q("7", "What is the value of $a^3-a^2$ when $a=-2$?", ["−12", "−4", "4", "10", "12"], (-2) ** 3 - (-2) ** 2, "$(-2)^3=-8$ and $(-2)^2=4$, so $-8-4=-12$."),
 q("4", "What is the smallest positive integer that has exactly 6 factors?", ["12", "16", "18", "20", "24"], first(n for n in rng(1, 99) if sum(n % d == 0 for d in rng(1, n + 1)) == 6), "The factors of 12 are 1, 2, 3, 4, 6 and 12. No smaller number has more than 4 factors."),
 q("12", "A right-angled triangle has two equal sides. Its longest side is 10. What is its area?", ["20", "25", "25√2", "50", "100"], sqrt(50) ** 2 / 2, "If the equal sides are $x$, then $2x^2=100$. The area is $\\tfrac12x^2=25$."),
 q("8", "$x$ and $y$ are positive integers and $x+2y\\lt8$. How many pairs $(x,y)$ are possible?", ["7", "8", "9", "10", "12"], sum(x + 2 * y < 8 for x in rng(1, 9) for y in rng(1, 9)), "If $y=1$, $x$ can be 1 to 5. If $y=2$, $x$ can be 1 to 3. If $y=3$, $x=1$. That makes $5+3+1=9$."),
 q("11", "In triangle $ABC$, $AD$ is one third of $AB$, and $E$ is the midpoint of $AC$. What fraction of the triangle is shaded?", ["2/3", "3/4", "4/5", "5/6", "7/8"], Fr(5, 6) if abs(poly_area([(0, 0), (7, 0), (4.5, 2.5), (4 / 3, 10 / 3)]) / 17.5 - 5 / 6) < 1e-9 else 0, "Triangle $ADE$ is $\\tfrac13\\times\\tfrac12=\\tfrac16$ of the whole triangle. The rest is shaded.", ("tri_cut", "Triangle ABC with D on AB, close to A, and E at the midpoint of AC. The part below DE is shaded.", 240)),
 q("14", "The line $y=2x+k$ passes through the midpoint of $(2,9)$ and $(6,-1)$. What is the value of $k$?", ["−8", "−4", "0", "4", "12"], (9 - 1) / 2 - 2 * (2 + 6) / 2, "The midpoint is $(4,4)$. So $4=8+k$ and $k=-4$."),
 q("3", "If Mo walks to school at 4 km/h, he arrives 10 minutes late. If he jogs at 6 km/h, he arrives 10 minutes early. How far is it to school, in km?", ["2", "2.5", "3", "3.5", "4"], (20 / 60) / (1 / 4 - 1 / 6), "The two journeys differ by 20 minutes. Each kilometre takes 15 minutes at 4 km/h and 10 minutes at 6 km/h, so each kilometre saves 5 minutes. The distance is $20\\div5=4$ km."),
 q("13", "Three circles of radius 2 touch each other. A band is stretched tightly around them. How long is the band?", ["12", "12 + 2π", "12 + 4π", "6 + 4π", "24 + 4π"], 3 * 4 + 3 * 2 * radians(120), "Each straight part is as long as the distance between two centres, which is 4. The three curved parts make one whole circle of radius 2.", ("band", "Three equal circles, each touching the other two, with a tight band around the outside.", 190)),
 q("10", "$ABCDE$ is a regular pentagon and $ABF$ is an equilateral triangle. What is the size of angle $FED$?", ["36°", "42°", "48°", "54°", "66°"], pent_angle(), "Angle $EAF=108-60=48$. Since $AE=AF$, angle $AEF=(180-48)\\div2=66$. So angle $FED=108-66=42$.", ("pent_tri", "A regular pentagon with an equilateral triangle ABF drawn inside it on the bottom side AB. F is joined to E.", 230)),
 q("7", "$x$ and $y$ are positive numbers with $\\;x+\\dfrac1y=4\\;$ and $\\;y+\\dfrac1x=1$. What is the value of $\\dfrac xy$?", ["1", "2", "3", "4", "5"], 2 / .5 if 2 + 1 / .5 == 4 and .5 + 1 / 2 == 1 else 0, "Multiply the equations: $xy+2+\\dfrac1{xy}=4$. This gives $xy=1$, so $\\dfrac1y=x$. Then $2x=4$, so $x=2$ and $y=\\tfrac12$."),
 q("13", "$ABCD$ is a square of side 4. A circle passes through $A$ and $B$ and touches $CD$. What is the radius of the circle?", ["2.5", "2√2", "3", "3.2", "4"], first(r / 1000 for r in rng(2001, 4000) if abs(4 + (4 - r / 1000) ** 2 - (r / 1000) ** 2) < 1e-9), "The centre is $r$ above $CD$, so it is $4-r$ below $AB$. Pythagoras gives $2^2+(4-r)^2=r^2$, so $20=8r$.", ("sq_circ", "A square ABCD and a circle that passes through the top two corners A and B and touches the bottom side CD.", 200)),
 q("15", "A fair coin is tossed five times. What is the probability that there are never two heads in a row?", ["5/16", "3/8", "13/32", "7/16", "1/2"], Fr(sum('HH' not in ''.join(t) for t in product('HT', repeat=5)), 32), "Let $N$ be the number of sequences without two heads in a row. A sequence ends in T, or in TH. So each $N$ is the sum of the two before it: 2, 3, 5, 8, 13 for one to five tosses. There are 32 sequences of five tosses."),
]

B = [
 q("1", "What is the value of $99+98+97-96-95-94$?", ["0", "3", "6", "9", "12"], 99 + 98 + 97 - 96 - 95 - 94, "Pair them up: $(99-96)+(98-95)+(97-94)=3+3+3$."),
 q("3", "What is 15% of 60 plus 60% of 15?", ["18", "27", "30", "45", "75"], 9 + 9, "The two parts are equal. $10\\%$ of 60 is 6 and $5\\%$ is 3, so each part is 9."),
 q("4", "Which of these numbers is a multiple of 9?", ["1234", "2345", "3456", "4567", "5678"], ("i", first(i for i, n in enumerate([1234, 2345, 3456, 4567, 5678]) if n % 9 == 0)), "The digits of a multiple of 9 add up to a multiple of 9. Here $3+4+5+6=18$."),
 q("2", "Which of these fractions is between $\\tfrac25$ and $\\tfrac12$?", ["1/4", "1/3", "3/8", "3/7", "3/5"], ("i", [Fr(2, 5) < x < Fr(1, 2) for x in (Fr(1, 4), Fr(1, 3), Fr(3, 8), Fr(3, 7), Fr(3, 5))].index(True)), "$\\tfrac37$ is less than $\\tfrac12$, because 3 is less than half of 7. Also $\\tfrac25=\\tfrac{14}{35}$ and $\\tfrac37=\\tfrac{15}{35}$, so $\\tfrac37$ is the larger of these. The others are less than $\\tfrac25$ or more than $\\tfrac12$."),
 q("10", "One acute angle of a right-angled triangle is four times the other. What is the size of the smallest angle?", ["15°", "18°", "20°", "22.5°", "36°"], 90 / 5, "The two acute angles add up to 90°. So $5x=90$."),
 q("1", "A tap drips once every 4 seconds. Each drip is 0.25 ml. How much water drips in one hour?", ["225 ml", "250 ml", "900 ml", "2250 ml", "3600 ml"], ("i", [225, 250, 900, 2250, 3600].index(3600 // 4 * .25)), "One hour is 3600 seconds, so there are 900 drips. A quarter of 900 is 225."),
 q("14", "The point $(2,-3)$ is reflected in the $y$-axis. Its image is then moved 5 units up. Where does it finish?", ["(−2, −8)", "(−2, 2)", "(2, 8)", "(2, 2)", "(3, 3)"], ("i", [(-2, -8), (-2, 2), (2, 8), (2, 2), (3, 3)].index((-2, -3 + 5))), "The reflection gives $(-2,-3)$. Moving 5 up gives $(-2,2)$."),
 q("6", "Five less than three times a number is equal to nine more than the number. What is the number?", ["2", "3.5", "4", "7", "14"], first(n for n in rng(99) if 3 * n - 5 == n + 9), "$3n-5=n+9$, so $2n=14$ and $n=7$."),
 q("11", "A square has the same perimeter as a rectangle measuring 12 cm by 4 cm. How much larger is the area of the square, in cm²?", ["0", "4", "8", "12", "16"], 8 * 8 - 48, "The perimeter is 32, so the square has side 8 and area 64. The rectangle has area 48."),
 q("15", "A café has five flavours of ice cream. Kit chooses two scoops, which can be the same flavour or different flavours. The order of the scoops doesn't matter. How many choices are there?", ["10", "15", "20", "25", "32"], len(list(combinations_with_replacement(rng(5), 2))), "There are 10 pairs of different flavours, and 5 choices with both scoops the same."),
 q("5", "What is the value of $0.2^3\\div0.02$?", ["0.4", "0.6", "3", "4", "40"], 8 / 20, "$0.2^3=0.008$. Multiply both numbers by 1000: $8\\div20=0.4$."),
 q("9", "Six numbers have a mean of 12. When the smallest and the largest are removed, the mean of the other four is 11. What is the sum of the smallest and the largest?", ["14", "23", "24", "26", "28"], 72 - 44, "The totals are $6\\times12=72$ and $4\\times11=44$."),
 q("13", "A circle of radius 6 is divided into eight equal sectors. What is the shaded area?", ["4.5π", "9π", "12π", "13.5π", "18π"], pi * 36 * 3 / 8, "The circle has area $36\\pi$, and $\\tfrac38$ of it is shaded.", ("sectors8", "A circle cut into eight equal sectors, with three of them shaded.", 170)),
 q("16", "Every ball in a bag is red, blue or green. All except four of the balls are red. All except five are blue. All except five are green. How many balls are in the bag?", ["5", "6", "7", "9", "14"], first(r + b + g for r, b, g in product(rng(9), repeat=3) if (b + g, r + g, r + b) == (4, 5, 5)), "Blue and green make 4, red and green make 5, and red and blue make 5. Adding these counts every ball twice, so there are $14\\div2=7$."),
 q("6", "A quiz has 20 questions. Each right answer scores 4 points and each wrong answer loses 1 point. Isla answers every question and scores 55. How many did she get right?", ["11", "13", "14", "15", "16"], first(r for r in rng(21) if 4 * r - (20 - r) == 55), "All right would score 80. Each wrong answer costs 5 points, so $25\\div5=5$ were wrong."),
 q("4", "All the factors of 20 are multiplied together. What is the result?", ["400", "800", "2000", "4000", "8000"], prod(d for d in rng(1, 21) if 20 % d == 0), "The factors pair up: $1\\times20$, $2\\times10$ and $4\\times5$. So the product is $20^3$."),
 q("12", "Ada walks 5 km north, then 12 km east, then 4 km north. How far is she from where she started, in km?", ["13", "15", "17", "21", "25"], dist((0, 0), (12, 9)), "She is 9 km north and 12 km east of the start. A 9, 12, 15 triangle is 3 times a 3, 4, 5 triangle."),
 q("7", "$x\\gt y$, $\\;xy=12\\;$ and $\\;x^2+y^2=40$. What is the value of $x-y$?", ["4", "6", "8", "12", "16"], sqrt(40 - 24), "$(x-y)^2=x^2+y^2-2xy=40-24=16$."),
 q("11", "Rectangle $ABCD$ has area 24, and $M$ is the midpoint of $CD$. What is the shaded area?", ["8", "9", "10", "12", "16"], poly_area([(0, 4), (6, 4), (2, 4 / 3)]), "The shaded triangle is similar to the one on $DM$, in the ratio 2 : 1. So its height is $\\tfrac23$ of the height of the rectangle, and its area is $\\tfrac12\\times\\tfrac23\\times24=8$.", ("rect_cross", "Rectangle ABCD with lines AM and BD crossing. The triangle between AB and the crossing point is shaded.", 280)),
 q("15", "How many three-digit numbers have digits that multiply to give 12?", ["6", "9", "10", "12", "15"], sum(prod(map(int, str(n))) == 12 for n in rng(100, 1000)), "The digits are 1, 2, 6 (6 orders), 1, 3, 4 (6 orders) or 2, 2, 3 (3 orders)."),
 q("13", "A circle touches all three sides of an equilateral triangle of side 6. What is the area of the circle?", ["2π", "3π", "4π", "6π", "9π"], pi * (2 * (sqrt(3) / 4 * 36) / 18) ** 2, "Join the centre to a corner and to the midpoint of a side. This makes a 30°, 60°, 90° triangle with a side of 3, so the radius is $\\tfrac3{\\sqrt3}=\\sqrt3$.", ("in_circle", "An equilateral triangle with a shaded circle that touches all three sides.", 200)),
 q("2", "What is the value of $\\left(1-\\tfrac1{2^2}\\right)$ $\\times\\left(1-\\tfrac1{3^2}\\right)$ $\\times\\left(1-\\tfrac1{4^2}\\right)$ $\\times\\cdots$ $\\times\\left(1-\\tfrac1{10^2}\\right)$?", ["1/10", "1/2", "11/20", "3/5", "9/10"], prod(1 - Fr(1, n * n) for n in rng(2, 11)), "Each bracket is $\\left(1-\\tfrac1n\\right)\\left(1+\\tfrac1n\\right)$. The minus parts cancel to $\\tfrac1{10}$ and the plus parts cancel to $\\tfrac{11}2$."),
 q("8", "For how many positive integers $n$ is $\\;\\dfrac{n+10}{n-2}\\;$ an integer?", ["4", "5", "6", "7", "12"], sum(n != 2 and (n + 10) % (n - 2) == 0 for n in rng(1, 200)), "$\\dfrac{n+10}{n-2}=1+\\dfrac{12}{n-2}$, so $n-2$ is a factor of 12. It can be 1, 2, 3, 4, 6 or 12. It can also be $-1$, when $n=1$."),
 q("12", "A triangle has sides 13, 14 and 15. What is its area?", ["78", "84", "90", "91", "97.5"], sqrt(21 * 8 * 7 * 6), "Draw the height to the side of 14. It splits the triangle into 5, 12, 13 and 9, 12, 15 triangles, since $5+9=14$. The area is $\\tfrac12\\times14\\times12=84$."),
 q("16", "The numbers 1 to 10 are written on a board. In each move, two numbers $a$ and $b$ are rubbed out, and $a+b-1$ is written instead. After nine moves, one number is left. What is it?", ["36", "45", "46", "54", "55"], last(list(rng(1, 11))), "The total starts at 55, and each move makes it 1 less. After nine moves it is $55-9=46$."),
]
assert len(A) == len(B) == 25 and last(list(rng(10, 0, -1))) == 46
PAPERS = [{"id": "A", "name": "Practice paper A", "qs": A}, {"id": "B", "name": "Practice paper B", "qs": B}]
