from math import atan2, pi, sqrt
from common import EX, PI, fig, mcq, num, one, parts


def area(inside, x0, x1, y0, y1, n=1200):
    """Area of a region by counting grid points: a check that uses no formula."""
    dx, dy = (x1 - x0) / n, (y1 - y0) / n
    return dx * dy * sum(1 for i in range(n) for j in range(n) if inside(x0 + (i + .5) * dx, y0 + (j + .5) * dy))


def near(v):
    return {"tol": 0.004 * v}


disc = lambda a, b, r: (lambda x, y: (x - a) ** 2 + (y - b) ** 2 < r * r)
swirl = area(lambda x, y: (y > 0 and disc(0, 0, 4)(x, y) and not disc(-2, 0, 2)(x, y)) or (y <= 0 and disc(2, 0, 2)(x, y)), -4, 4, -2, 4)
arb = area(lambda x, y: disc(0, 0, 5)(x, y) and not disc(-3, 0, 2)(x, y) and not disc(2, 0, 3)(x, y), -5, 5, 0, 5)
lun = area(lambda x, y: not disc(4, 3, 5)(x, y) and ((x < 0 and disc(0, 3, 3)(x, y)) or (y < 0 and disc(4, 0, 4)(x, y))), -3, 8, -4, 6)
ast = area(lambda x, y: all((x - a) ** 2 + (y - b) ** 2 > 25 for a in (0, 10) for b in (0, 10)), 0, 10, 0, 10)
semi = area(lambda x, y: disc(0, 0, 6)(x, y) and not disc(0, 3, 3)(x, y), -6, 6, 0, 6) / (18 * pi)


def solve(f, a, b):
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
    return a


BOOKLETS = [{
 "id": "13", "file": "booklets/13-circles.js", "pdf": "", "name": "Circles", "keys": ["x2", "sqrt", "frac", "pi", "br"],
 "sections": [
  {"id": "parts", "tab": "Parts of circles", "title": "Circles, sectors and rings",
   "note": {"text": "There is no calculator, so leave $\\pi$ in your answers.",
            "laws": ["C=2\\pi r", "A=\\pi r^2", "{\\text{sector}}=\\dfrac{\\theta}{360}\\times\\pi r^2", "{\\text{sector}}=\\tfrac12\\times r\\times\\text{arc length}"],
            "after": "The last rule finds a sector's area without its angle. A ring is the big circle minus the small circle: $\\pi R^2-\\pi r^2$."},
   "examples": [{"q": "A sector has radius 5 and arc length 6. Find its area.",
     "rows": [["\\tfrac12\\times r\\times\\text{arc}", "no angle needed"], ["\\tfrac12\\times5\\times6=15", "the $\\pi$ has gone"]]}],
   "qs": [
    parts("Find, in terms of $\\pi$,", "Check whether you have been given the radius or the diameter.",
          num("a", "the area of a circle of radius 3", "9pi", "9\\pi", pi * 9, **EX), num("b", "the circumference of a circle of diameter 7", "7pi", "7\\pi", 2 * pi * 3.5, **EX),
          num("c", "the area of a semicircle of radius 4", "8pi", "8\\pi", pi * 16 / 2, **EX),
          num("d", "the perimeter of a quarter circle of radius 2", "4+pi", "4+\\pi", 2 + 2 + 2 * pi * 2 / 4, hint="A quarter circle has two straight edges as well as the curved one.", **EX)),
    parts("Use $\\text{area}=\\tfrac12\\times r\\times\\text{arc length}$.", "Write the rule, then put in what you know.",
          num("a", "A sector has radius 8 and arc length 5. Find its area.", 20, "20", 5 / (16 * pi) * 64 * pi),
          num("b", "A sector has radius 6 and area 27. Find its arc length.", 9, "9", 27 / (36 * pi) * 12 * pi),
          num("c", "A sector has radius 8 and perimeter 30. Find its area.", 56, "56", (30 - 16) / (16 * pi) * 64 * pi, hint="The perimeter is two radii and the arc. Find the arc first.")),
    parts("A ring is the region between two circles with the same centre. Their radii are 3 and 5.", "Area of ring = big circle − small circle.",
          num("a", "Find the area of the ring.", "16pi", "16\\pi", area(lambda x, y: 9 < x * x + y * y < 25, -5, 5, -5, 5), web=PI, **EX, **near(50)),
          num("b", "What fraction of the big circle is the ring?", "16/25", "\\tfrac{16}{25}", 1 - (3 / 5) ** 2),
          num("c", "Another circle has the same area as the ring. Find its radius.", 4, "4", sqrt(25 - 9))),
    one("A wheel has radius 30 cm. It rolls 12π metres along the ground without slipping. How many full turns does it make?", 20, "20",
        "One full turn moves the wheel forward by one circumference. Use the same units for both.", 1200 * pi / (2 * pi * 30)),
   ]},
  {"id": "touching", "tab": "Touching circles", "title": "Touching circles: join the centres",
   "note": {"text": "<b>First step:</b> join the centres, and mark the radii. "
            "When two circles touch, the line joining their centres goes through the point where they touch. "
            "Touching from outside: distance between centres $=R+r$. "
            "One inside the other: distance between centres $=R-r$. "
            "A radius drawn to a tangent meets it at 90°."},
   "examples": [{"q": "Circles of radius 9 and 4 touch each other and sit on a straight line. How far apart are the points where they touch the line?" + fig("ex_line", "Two touching circles on a line with a right-angled triangle drawn between their centres", 290),
     "rows": [["9+4=13", "distance between the centres"], ["9-4=5", "difference in the heights of the centres"], ["\\sqrt{13^2-5^2}=\\sqrt{144}=12", "Pythagoras"]]}],
   "qs": [
    {**parts("Three circles each touch the other two, as shown. Their centres are joined to make a triangle.", "Each side of the triangle is made from two radii.",
          num("a", "The radii are 2, 3 and 4. Find the perimeter of the triangle.", 18, "18", 5 + 7 + 6),
          num("b", "The circles are changed so that the triangle has sides 7, 8 and 9. Find the radius of the smallest circle.", 3, "3", solve(lambda r: (7 - r) + (8 - r) - 9, 0, 7), hint="Add the three sides. How many times has each radius been counted?")), "fig": fig("three_circles", "Three circles touching each other with their centres joined by dashed lines", 220)},
    {**parts("Four circles of radius 3 fit exactly inside a square. A small shaded circle touches all four.", "Join the centres of the four circles. What shape do you get?",
          num("a", "Find the side length of the square.", 12, "12", 4 * 3),
          num("b", "Find the distance between the centres of two circles in opposite corners.", "6sqrt(2)", "6\\sqrt2", sqrt(36 + 36), web="Give an exact answer.", hint="The centres make a square of side 6. You want its diagonal.", **EX),
          num("c", "Find the radius of the shaded circle.", "3sqrt(2)-3", "3\\sqrt2-3", solve(lambda r: 3 + r - sqrt(18), 0, 5), web="Give an exact answer.", hint="The diagonal is made of radius 3, the small circle's diameter, and radius 3.", **EX)), "fig": fig("four_pack", "Four equal circles in a square with a small shaded circle in the middle", 200)},
    {**parts("The small circle passes through $O$, the centre of the big circle, and touches the big circle. The big circle has radius 8.", "The line from $O$ to the touching point is a diameter of the small circle.",
          num("a", "Find the radius of the small circle.", 4, "4", 8 / 2), num("b", "What fraction of the big circle is shaded?", "3/4", "\\tfrac34", (64 - 16) / 64)), "fig": fig("inside_centre", "A small white circle inside a large shaded circle, touching it at the top and passing through its centre O", 200)},
    parts("Two circles touch each other and sit on a straight line, as in the worked example. How far apart are the points where they touch the line when the radii are", "Draw the right-angled triangle. Hypotenuse = sum of the radii. One side = difference of the radii.",
          num("a", "16 and 9", 24, "24", 2 * sqrt(16 * 9)), num("b", "8 and 2?", 8, "8", 2 * sqrt(8 * 2))),
   ]},
  {"id": "shaded", "tab": "Shaded regions", "title": "Shaded regions",
   "note": {"text": "You usually can't find the area directly, so look for one of these. "
            "<b>Whole minus parts:</b> take the unshaded pieces away. "
            "<b>Move a piece:</b> cut a piece off and fit it in somewhere else. "
            "<b>Overlap:</b> two shapes that cover a region overlap by (sum of the shapes) − (the region)."},
   "examples": [{"q": "Two quarter circles of radius 4 are drawn inside a square of side 4. Find the shaded area." + fig("lens", "A square with two quarter circles from opposite corners; their overlap is shaded", 190),
     "rows": [["\\tfrac14\\pi\\times4^2=4\\pi", "each quarter circle"], ["4\\pi+4\\pi-16=8\\pi-16", "together they cover the square, and count the overlap twice"]]}],
   "qs": [
    {**parts("A quarter circle is drawn at each corner of a square of side 10. The quarter circles touch each other.", "What do four quarter circles make when you put them together?",
          num("a", "Find the shaded area.", "100-25pi", "100-25\\pi", ast, web=PI, tol=0.1, **EX), num("b", "Find the perimeter of the shaded region.", "10pi", "10\\pi", 4 * (2 * pi * 5 / 4), web=PI, **EX)), "fig": fig("astroid", "A square with a white quarter circle at each corner and the middle region shaded", 200)},
    {**parts("The shape is made from three semicircles. The large one has radius 4 and the other two have radius 2.", "The part sticking out below is the same size as the part cut out.",
          num("a", "Find the shaded area.", "8pi", "8\\pi", swirl, web=PI, tol=0.1, **EX), num("b", "Find the perimeter of the shaded shape.", "8pi", "8\\pi", pi * 4 + pi * 2 + pi * 2, web=PI, hint="The edge is made of three curved pieces. The dashed line is not part of it.", **EX)), "fig": fig("swirl", "A large semicircle with a small semicircle cut out on the left and one added below on the right", 260)},
    {**parts("Semicircles with diameters 4 and 6 are cut out of a semicircle with diameter 10.", "Work with radii: 2, 3 and 5.",
          num("a", "Find the shaded area.", "6pi", "6\\pi", arb, web=PI, tol=0.1, **EX), num("b", "Find the perimeter of the shaded region.", "10pi", "10\\pi", pi * 5 + pi * 2 + pi * 3, web=PI, **EX)), "fig": fig("arbelos", "A large semicircle with two smaller semicircles cut out along its diameter", 290)},
    {**parts("A semicircle is drawn on each side of a right-angled triangle. The largest one passes through the right angle.", "Shaded = two small semicircles + triangle − large semicircle.",
          num("a", "Find the length of the hypotenuse.", 10, "10", sqrt(36 + 64)), num("b", "Find the total shaded area.", 24, "24", lun, tol=0.15)), "fig": fig("lunes", "A right-angled triangle with sides 6 and 8 and two shaded crescents on those sides", 230)},
   ]},
  {"id": "right-angles", "tab": "Right angles", "title": "Right angles in circles",
   "note": {"text": "Most hard circle questions turn into Pythagoras. <b>Look for the right-angled triangle</b> first. "
            "The line from the centre to the middle of a chord meets the chord at 90°. "
            "The angle in a semicircle is 90°. "
            "Draw the radius to any important point on the circle. "
            "If you don't know the radius, call it $r$ and write an equation."},
   "examples": [{"q": "A chord of length 16 is drawn in a circle. The greatest distance from the chord to the shorter arc is 4. Find the radius." + fig("sagitta", "A circle with a chord; a right-angled triangle has sides 8, r minus 4 and r", 210),
     "rows": [["8^2+(r-4)^2=r^2", "half the chord is 8"], ["64+r^2-8r+16=r^2", "expand; the $r^2$ terms cancel"], ["8r=80,\\quad r=10", "solve"]]}],
   "qs": [
    parts("", "Draw the radius to the end of the chord, and use half the chord.",
          num("a", "A chord of length 30 is drawn in a circle of radius 17. How far is the chord from the centre?", 8, "8", sqrt(17 ** 2 - 15 ** 2)),
          num("b", "A chord of length 16 is 6 from the centre of a circle. Find the radius.", 10, "10", sqrt(64 + 36))),
    {**parts("Two circles have the same centre. A chord of the large circle just touches the small circle. The chord has length 14.", "Call the radii $R$ and $r$. Draw the right-angled triangle from the centre to the end of the chord.",
          num("a", "The radii are $R$ and $r$. Find the value of $R^2-r^2$.", 49, "49", 7 ** 2), num("b", "Find the shaded area.", "49pi", "49\\pi", pi * ((sqrt(49 + 3 ** 2)) ** 2 - 3 ** 2), web=PI, hint="The shaded area is $\\pi R^2-\\pi r^2$. You don't need $R$ or $r$.", **EX)), "fig": fig("tangent_chord", "A shaded ring with a chord of length 14 touching the inner circle", 200)},
    parts("A rectangle measuring 10 by 24 is drawn inside a circle. All four corners are on the circle.", "The diagonal of the rectangle goes through the centre.",
          num("a", "Find the radius of the circle.", 13, "13", sqrt(100 + 576) / 2), num("b", "Find the area inside the circle but outside the rectangle.", "169pi-240", "169\\pi-240", area(lambda x, y: x * x + y * y < 169 and not (abs(x) < 12 and abs(y) < 5), -13, 13, -13, 13), web=PI, tol=1, **EX)),
    {**parts("A square of side 4 stands on the diameter of a semicircle. Its top two corners are on the curve.", "Join the centre to a top corner of the square. The centre is half-way along the bottom of the square.",
          num("a", "Find the radius of the semicircle.", "2sqrt(5)", "2\\sqrt5", sqrt(4 + 16), web="Give an exact answer.", **EX), num("b", "Find the area of the semicircle.", "10pi", "10\\pi", pi * 20 / 2, web=PI, **EX)), "fig": fig("semi_square", "A shaded square of side 4 inside a semicircle", 270)},
   ]},
  {"id": "challenge-style", "tab": "Challenge style", "title": "Challenge style questions",
   "note": {"text": "No calculator. Choose one answer. "
            "In the real paper, a wrong answer to Questions 16–20 loses 1 mark and to Questions 21–25 loses 2 marks. "
            "Diagrams are not always to scale, so don't measure them."},
   "examples": [],
   "qs": [
    mcq("1–15", "Four equal circles have the same total area as one circle of radius 6. What is the radius of each of the four circles?",
        ["1.5", "2", "3", "4", "9"], "C", "\\text{C}\\quad 3", "The areas are shared by four, not the radii.", sqrt(36 / 4), 3),
    mcq("1–15", "A running track has two straight sides joined by two semicircles. Amara runs along the inside edge. Ben runs 1 metre further out all the way round. How much further does Ben run in one lap?",
        ["2 m", "π m", "4 m", "2π m", "it depends on the size of the track"], "D", "\\text{D}\\quad 2\\pi\\text{ m}", "The straight parts are the same for both. Compare the two circles, using $r$ and $r+1$.", 2 * pi * 31 - 2 * pi * 30, 2 * pi),
    {**mcq("16–20", "A circle of radius 2 rolls once around the outside of a square of side 5, always touching it. How far does the centre of the circle travel?",
        ["20", "20 + 2π", "28", "20 + 4π", "36"], "D", "\\text{D}\\quad 20+4\\pi", "What path does the centre follow as the circle goes round a corner?", 4 * 5 + 4 * (2 * pi * 2 / 4), 20 + 4 * pi), "fig": fig("roller", "A circle resting on top of a shaded square", 200)},
    {**mcq("16–20", "A circle touches the curved edge of a semicircle and touches the diameter at its midpoint. What fraction of the semicircle is shaded?",
        ["1/4", "1/3", "1/2", "2/3", "3/4"], "C", "\\text{C}\\quad\\tfrac12", "Choose an easy radius for the semicircle, such as 2. What is the radius of the circle?", round(semi, 2), 0.5), "fig": fig("semi_circle_in", "A white circle inside a shaded semicircle", 260)},
    {**mcq("21–25", "A circle touches all three edges of a quarter circle of radius 1 + √2. What is the area of the shaded circle?",
        ["π/2", "2", "π", "√2π", "2π"], "C", "\\text{C}\\quad\\pi", "Join the corner of the quarter circle to the centre of the small circle, and carry on to the curve. What are the two lengths?", pi * solve(lambda r: r * sqrt(2) + r - 1 - sqrt(2), 0, 3) ** 2, pi), "fig": fig("quarter_in", "A shaded circle touching all three edges of a quarter circle", 200)},
    {**mcq("21–25", "Two semicircles of diameter 4 stand side by side inside a semicircle of diameter 8. The shaded circle touches all three. What is the radius of the shaded circle?",
        ["1", "5/4", "4/3", "√2", "3/2"], "C", "\\text{C}\\quad\\tfrac43", "Call the radius $r$. Join the centre of the shaded circle to the centre of a small semicircle and to the centre of the big one, and use Pythagoras.", solve(lambda r: 4 + (4 - r) ** 2 - (2 + r) ** 2, 0, 3), 4 / 3), "fig": fig("three_semi", "A large semicircle containing two smaller semicircles and a shaded circle above them", 330)},
   ]},
 ]}]
