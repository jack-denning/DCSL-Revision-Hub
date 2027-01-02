from itertools import product
from math import acos, atan2, cos, degrees, dist, pi, radians, sin, sqrt
from common import EX, auto, challenge, mcq, num, one, parts, pic, poly_area, section
from figs import SYM

rng, first = range, next


def ang(p, v, q):
    a = (p[0] - v[0], p[1] - v[1]); b = (q[0] - v[0], q[1] - v[1])
    return round(degrees(acos((a[0] * b[0] + a[1] * b[1]) / (dist(p, v) * dist(q, v)))), 7)


def at(r, d):
    return (r * cos(radians(d)), r * sin(radians(d)))


reg = lambda n: [at(1, 360 * i / n) for i in rng(n)]
inner = lambda n: 180 - 360 / n
DEG = "Give your answer in degrees."

T10 = {"id": "10", "file": "booklets/10-angles-and-polygons.js", "pdf": "", "name": "Angles and polygons", "keys": ["frac", "br"], "sections": [
  section("triangles", "Triangles", "Triangles",
    "Mark every pair of equal sides. Each pair gives you two equal angles. "
    "An <b>exterior angle</b> of a triangle is equal to the sum of the two interior angles that it doesn't touch. "
    "Write each angle on the diagram as you find it.",
    ("$AB=AC$. Find angle $ACD$." + pic({}, "ext_iso", "Isosceles triangle ABC with angle A equal to 40 degrees. BC is extended to D.", 250)["fig"], [("(180-40)\\div2=70", "angles $B$ and $C$ are equal"), ("40+70=110^\\circ", "exterior angle")]),
    parts(DEG, "The angles of a triangle add up to 180°.",
          num("a", "The angles of a triangle are in the ratio 2 : 3 : 4. Find the largest angle.", 80, "4\\times20=80", 180 * 4 / 9), num("b", "An isosceles triangle has an angle of 100°. Find one of the other angles.", 40, "40", 80 / 2), num("c", "An isosceles triangle has an angle of 70°. Find the smallest angle that it could have.", 40, "70,70,40", min(40, 55), hint="There are two possible triangles. Try both.")),
    pic(one("$AB=BC=CD$. Find angle $DCE$, in degrees.", 60, "20+40=60", "Start with triangle $ABC$. Then find angle $CBD$.", ang((4 * (1 + 2 * cos(radians(40))) * cos(radians(20)), 4 * (1 + 2 * cos(radians(40))) * sin(radians(20))), (8 * cos(radians(20)), 0), (20, 0))), "iso_chain", "Two lines from A at 20 degrees. B and D are on the top line, C and E on the bottom line. AB, BC and CD are equal.", 420),
    pic(parts("Angle $ACB$ is 90°, and $M$ is the midpoint of $AB$.", "A circle with diameter $AB$ passes through $C$. So $MA=MB=MC$.",
          num("a", "Find angle $ACM$, in degrees.", 35, "35", ang((0, 0), at(8 * cos(radians(35)), 35), (4, 0))), num("b", "Find angle $MCB$, in degrees.", 55, "90-35=55", ang((4, 0), at(8 * cos(radians(35)), 35), (8, 0)))), "median_tri", "Right-angled triangle ABC with angle A equal to 35 degrees. M is the midpoint of the longest side AB.", 320)),
  section("polygons", "Polygons", "Polygons",
    "The exterior angles of any convex polygon add up to 360°. "
    "For a regular polygon, one exterior angle is $360^\\circ\\div n$. "
    "The interior and exterior angles add up to 180°. "
    "Angles around a point add up to 360°.",
    ("Each interior angle of a regular polygon is 156°. How many sides does it have?", [("180-156=24", "exterior angle"), ("360\\div24=15", "15 sides")]),
    parts("These polygons are all regular.", "Work with exterior angles.",
          num("a", "Find the interior angle of a polygon with 9 sides, in degrees.", 140, "180-40=140", inner(9)), num("b", "The exterior angle is 12°. How many sides are there?", 30, "30", 360 / 12), num("c", "The interior angle is 5 times the exterior angle. How many sides are there?", 12, "180\\div6=30,\\quad360\\div30=12", first(n for n in rng(3, 99) if abs(inner(n) - 5 * 360 / n) < 1e-9))),
    pic(parts("A square and a regular pentagon share a side.", "The angles at a point add up to 360°.",
          num("a", "Find the angle marked ?, in degrees.", 162, "360-90-108=162", 360 - 90 - inner(5)), num("b", "The dashed line makes a triangle. Find one of the equal angles of this triangle, in degrees.", 9, "(180-162)\\div2=9", (180 - 162) / 2)), "sq_pent", "A regular pentagon and a square share a side. A dashed line joins a corner of each.", 290),
    one("A square, a regular hexagon and another regular polygon all meet at a point. They fit together with no gaps or overlaps. How many sides does the third polygon have?", 12, "360-90-120=150^\\circ", "What angle is left at the point?", first(n for n in rng(3, 99) if abs(90 + 120 + inner(n) - 360) < 1e-9))),
  section("circles", "Angles in circles", "Angles in circles",
    "All radii are equal, so two radii always make an <b>isosceles triangle</b>. "
    "If the centre isn't joined to a point on the circle, draw that radius. "
    "The corners of a regular polygon lie on a circle, and they split the 360° at the centre equally.",
    ("$AB$ is a diameter and $O$ is the centre. Find angle $BOC$." + pic({}, "circ_ex", "Circle with diameter AB and centre O. C is on the circle and angle OAC is 32 degrees.", 210)["fig"], [("\\angle OCA=32^\\circ", "$OA=OC$"), ("32+32=64^\\circ", "exterior angle of triangle $OAC$")]),
    pic(parts("$O$ is the centre of the circle. " + DEG, "Draw the radius $OB$.",
          num("a", "Find angle $ABC$.", 65, "25+40=65", ang(at(4, 220), at(4, 90), at(4, -10))), num("b", "Find the obtuse angle $AOC$.", 130, "360-130-100=130", ang(at(4, 220), (0, 0), at(4, -10)))), "circ_two", "Circle with centre O. A, B and C are on the circle. Angle OAB is 25 degrees and angle OCB is 40 degrees.", 240),
    parts("$ABCDE$ is a regular pentagon with centre $O$. " + DEG, "Draw it, and join $O$ to every corner.",
          num("a", "Find angle $AOB$.", 72, "72", ang(reg(5)[0], (0, 0), reg(5)[1])), num("b", "Find angle $OAB$.", 54, "54", ang((0, 0), reg(5)[0], reg(5)[1])), num("c", "Find angle $ACB$.", 36, "(180-108)\\div2=36", ang(reg(5)[0], reg(5)[2], reg(5)[1]))),
    parts("Find the smaller angle between the hands of a clock at", "In one hour, the hour hand moves 30°. So it moves 0.5° each minute.",
          num("a", "3:30", 75, "180-105=75", abs(3.5 * 30 - 180)), num("b", "4:20", 10, "130-120=10", abs((4 + 1 / 3) * 30 - 120)))),
  section("algebra", "Use algebra", "Angles and algebra",
    "Call an angle $x$, and write the others using $x$. "
    "Then use a total, such as 180° or 360°. "
    "If you only need a <b>sum</b> of two angles, you may not need to find each one. "
    "Angles that go up in equal steps have a mean in the middle.",
    ("The angles of a quadrilateral go up in equal steps. The smallest is 60°. Find the largest.", [("360\\div4=90", "mean"), ("90-60=30", "the smallest is 30 below the mean"), ("90+30=120^\\circ", "so the largest is 30 above it")]),
    one("The angles of a triangle, in degrees, are $x$, $2x+10$ and $3x-10$. Find $x$.", 30, "6x=180", "Add them up.", first(x for x in rng(180) if x + 2 * x + 10 + 3 * x - 10 == 180)),
    one("The angles of a pentagon are five whole numbers in a row. Find the largest, in degrees.", 110, "540\\div5=108,\\quad108+2=110", "What do the angles of a pentagon add up to?", first(n + 4 for n in rng(200) if 5 * n + 10 == 540)),
    pic(one("$BI$ and $CI$ cut angles $B$ and $C$ in half. Find angle $BIC$, in degrees.", 115, "180-\\tfrac{130}2=115", "You can't find angles $B$ and $C$, but what do they add up to?", 180 - (74 + 56) / 2), "incentre", "Triangle ABC with angle A equal to 50 degrees. Lines from B and C that halve the angles meet at I.", 270)),
  challenge("Sketch the diagram, and mark the equal sides first.",
    auto("1–15", "The smallest angle of a triangle is half the size of the largest. The other angle is 20° more than the smallest. What is the size of the largest angle?", ["40°", "60°", "70°", "80°", "90°"], "Call the smallest angle $x$.", first(2 * x for x in rng(180) if 4 * x + 20 == 180)),
    auto("1–15", "Each interior angle of a regular polygon is more than 150°. What is the smallest number of sides it could have?", ["11", "12", "13", "14", "15"], "Which regular polygon has interior angles of exactly 150°?", first(n for n in rng(3, 99) if 180 * (n - 2) > 150 * n)),
    pic(auto("16–20", "$ABPQ$ is a square inside a regular hexagon with side $AB$. What is the size of angle $AFQ$?", ["60°", "65°", "70°", "75°", "80°"], "Which lengths are equal to $AB$? What is angle $FAQ$?", ang(at(4, 240), at(4, 180), (-2, 4 - 2 * sqrt(3)))), "hex_sq", "A regular hexagon with a square drawn inside it on the bottom side AB. F is the corner of the hexagon next to A. Q is the corner of the square above A.", 250),
    auto("16–20", "What is the largest number of acute angles that a convex polygon can have?", ["2", "3", "4", "5", "6"], "If an interior angle is acute, what can you say about the exterior angle?", max(k for k in rng(10) if k * 90 < 360)),
    auto("21–25", "$A$, $B$, $C$ and $D$ are four corners in a row of a regular polygon. Angle $ACD$ is 120°. How many sides does the polygon have?", ["8", "9", "10", "12", "15"], "Call the exterior angle $x$. Find angle $ACB$ using $x$.", first(n for n in rng(4, 40) if abs(ang(reg(n)[0], reg(n)[2], reg(n)[3]) - 120) < 1e-6)),
    pic(auto("21–25", "$AB=AC$ and $AD=AE$. Angle $BAD$ is 36°. What is the size of angle $EDC$?", ["12°", "15°", "18°", "20°", "24°"], "Call angle $C$ $y$ and angle $EDC$ $x$. Then angle $AED=x+y$. Use the exterior angle $ADC$.", 36 / 2), "iso_in", "Triangle ABC with D on BC and E on AC. Angle BAD is 36 degrees.", 270)),
]}

path = lambda a, b, c: min(sqrt(x * x + (a + b + c - x) ** 2) for x in (a, b, c))
T12 = {"id": "12", "file": "booklets/12-pythagoras-and-lengths.js", "pdf": "", "name": "Pythagoras and lengths", "keys": ["x2", "sqrt", "frac", "br"], "sections": [
  section("pythagoras", "Pythagoras", "Pythagoras' theorem",
    "In a right-angled triangle, $a^2+b^2=c^2$, where $c$ is the longest side. "
    "Learn these: 3, 4, 5 and 5, 12, 13 and 8, 15, 17 and 7, 24, 25. Their multiples work too, such as 6, 8, 10. "
    "If a length isn't known, call it $x$. The $x^2$ terms often cancel.",
    ("The longest side of a right-angled triangle is 2 more than another side. The third side is 8. Find the longest side.", [("x^2+8^2=(x+2)^2", ""), ("64=4x+4", "$x^2$ cancels"), ("x=15\\text{, so the longest side is }17", "")]),
    parts("Two shorter sides of a right-angled triangle are $a$ and $b$. The longest side is $c$.", "Look for a multiple of a triangle you know.",
          num("a", "$a=9$ and $b=12$. Find $c$.", 15, "15", sqrt(81 + 144)), num("b", "$a=24$ and $c=25$. Find $b$.", 7, "7", sqrt(625 - 576)), num("c", "$a=2$ and $b=\\sqrt5$. Find $c$.", 3, "\\sqrt{4+5}=3", sqrt(9), hint="Square both lengths and add. What is $\\left(\\sqrt5\\right)^2$?")),
    pic(parts("Right-angled triangles are joined together. Every outer side is 1, and so is the first short side.", "Find $c^2$ for each triangle, not $c$. What is the pattern?",
          num("a", "Find the longest side of the 3rd triangle.", 2, "\\sqrt4=2", sqrt(1 + 1 + 1 + 1)), num("b", "Which triangle has a longest side of 5? Give its number.", 24, "\\sqrt{25}", first(n for n in rng(99) if n + 1 == 25))), "spiral", "Four right-angled triangles arranged in a spiral, each using the longest side of the one before.", 260),
    one("A bamboo pole 9 m tall snaps. The top part is still attached, and its tip touches the ground 3 m from the bottom of the pole. How many metres above the ground did it snap?", 4, "x^2+9=(9-x)^2", "Call the height $x$. How long is the part that fell over?", first(x for x in rng(9) if x * x + 9 == (9 - x) ** 2))),
  section("special", "Special triangles", "Triangles with 45° and 60°",
    "<b>45°, 45°, 90°:</b> half of a square. The sides are in the ratio $1:1:\\sqrt2$. "
    "<b>30°, 60°, 90°:</b> half of an equilateral triangle. The sides are in the ratio $1:\\sqrt3:2$. "
    "In a diagram with a 45° or 60° angle, add a line that makes one of these triangles.",
    ("In a triangle with angles 30°, 60° and 90°, the shortest side is 4. Find the other sides.", [("2\\times4=8", "longest side"), ("4\\times\\sqrt3=4\\sqrt3", "middle side")]),
    parts("Give exact answers.", "Draw the triangle and use the ratio.",
          num("a", "Find the diagonal of a square of side 5.", "5sqrt(2)", "5\\sqrt2", sqrt(50), **EX), num("b", "The diagonal of a square is 6. Find its side.", "3sqrt(2)", "\\tfrac6{\\sqrt2}=3\\sqrt2", sqrt(18), **EX), num("c", "Find the height of an equilateral triangle of side 8.", "4sqrt(3)", "4\\sqrt3", sqrt(64 - 16), **EX)),
    parts("A regular hexagon has side 4. Give exact answers.", "Cut the hexagon into six equilateral triangles.",
          num("a", "Find the distance between two opposite corners.", 8, "8", 2 * 4), num("b", "Find the distance between two opposite sides.", "4sqrt(3)", "2\\times2\\sqrt3=4\\sqrt3", 2 * sqrt(16 - 4), **EX)),
    pic(parts("Give exact answers.", "Draw the height from $A$ to $BC$.",
          num("a", "Find the height of the triangle, from $A$ to $BC$.", "2sqrt(3)", "2\\sqrt3", 4 * sin(pi / 3), **EX), num("b", "Find $AC$.", "2sqrt(6)", "2\\sqrt3\\times\\sqrt2=2\\sqrt6", 4 * sin(pi / 3) / sin(pi / 4), **EX)), "tri4560", "Triangle ABC with angle B equal to 60 degrees, angle C equal to 45 degrees and AB equal to 4.", 260)),
  section("similar", "Similar triangles", "Similar triangles",
    "Two triangles with the same angles are <b>similar</b>: one is an enlargement of the other. "
    "Look for parallel lines, or for two right-angled triangles that share an angle. "
    "Draw the two triangles separately, the same way round. Then compare matching sides.",
    ("$DE$ is parallel to $BC$. Find $BC$." + pic({}, "para_tri", "Triangle ABC with D on AB and E on AC. AD is 4, DB is 2 and DE is 6.", 270)["fig"], [("AB=4+2=6", "use the whole side, not 2"), ("\\dfrac{BC}{6}=\\dfrac{AB}{AD}=\\dfrac64", "similar triangles"), ("BC=9", "")]),
    one("Theo is 1.5 m tall and his shadow is 2 m long. At the same time, a tree's shadow is 12 m long. How many metres tall is the tree?", 9, "6\\times1.5=9", "How many times longer is the tree's shadow?", 1.5 / 2 * 12),
    pic(parts("Triangle $ABC$ has a right angle at $C$. $CD$ is at right angles to $AB$.", "Triangles $ABC$, $ACD$ and $CBD$ are all similar.",
          num("a", "Find $CD$.", "4.8", "\\tfrac{6\\times8}{10}=4.8", 6 * 8 / dist((6, 0), (0, 8)), hint="Find the area of the triangle in two ways."), num("b", "Find $AD$.", "6.4", "\\tfrac8{10}\\times8=6.4", sqrt(64 - 4.8 ** 2))), "alt_tri", "Right-angled triangle with shorter sides 8 and 6. A line from the right angle C meets AB at D.", 320),
    pic(one("Two vertical poles are 6 m and 3 m tall. A straight wire goes from the top of each pole to the bottom of the other. How many metres above the ground do the wires cross?", 2, "2", "The two triangles between the poles are similar, in the ratio 6 : 3. How far along each wire is the crossing point?", 1 / (1 / 6 + 1 / 3)), "poles", "Two poles, 6 metres and 3 metres tall, with crossing wires.", 260)),
  section("solids", "3D shapes", "3D shapes",
    "Look for a right-angled triangle inside the solid. "
    "In a box measuring $a$ by $b$ by $c$, the longest diagonal is $\\sqrt{a^2+b^2+c^2}$. "
    "For the shortest route over the <b>surface</b>, unfold the faces so they are flat. Then draw a straight line.",
    ("Find the longest diagonal of a box measuring 2 by 3 by 6.", [("2^2+3^2+6^2=49", ""), ("\\sqrt{49}=7", "")]),
    parts("A cube has surface area 54. Give exact answers.", "Find the area of one face first.",
          num("a", "Find its volume.", 27, "3^3=27", (54 / 6) ** 1.5), num("b", "Find the length of the longest diagonal inside it.", "3sqrt(3)", "\\sqrt{27}=3\\sqrt3", sqrt(27), **EX)),
    parts("A 3 by 3 by 3 cube is made from 27 small cubes. Its outside is painted red. Then it is taken apart.", "Think about corners, edges and faces separately.",
          num("a", "How many small cubes have exactly two red faces?", 12, "\\text{one on each edge}", sum(sum(v in (0, 2) for v in c) == 2 for c in product(rng(3), repeat=3))), num("b", "How many have exactly one red face?", 6, "\\text{one on each face}", sum(sum(v in (0, 2) for v in c) == 1 for c in product(rng(3), repeat=3)))),
    one("A box measures 4 by 2 by 1. An ant walks over the outside, from one corner to the opposite corner. Find the length of its shortest route.", 5, "\\sqrt{4^2+(2+1)^2}=5", "Unfold two faces to make one rectangle. There are three ways to do it.", path(4, 2, 1))),
  challenge("Look for a right-angled triangle first. If there isn't one, add a line to make one.",
    auto("1–15", "A field is a rectangle measuring 80 m by 150 m. How many metres shorter is it to walk straight across, from corner to corner, than to walk along two sides?", ["40", "50", "60", "70", "80"], "8, 15 and what make a right-angled triangle?", 230 - sqrt(80 ** 2 + 150 ** 2)),
    auto("1–15", "The edges of a cube have a total length of 60 cm. What is its volume, in cm³?", ["25", "75", "100", "125", "150"], "How many edges does a cube have?", (60 / 12) ** 3),
    auto("16–20", "The shorter sides of a right-angled triangle are 6 and 8. What is the distance from the right angle to the midpoint of the longest side?", ["4", "4.8", "5", "5.5", "6"], "Imagine a circle whose diameter is the longest side.", dist((0, 0), (3, 4))),
    auto("16–20", "An equilateral triangle has area $4\\sqrt3$. What is its perimeter?", ["6", "8", "12", "4√3", "16"], "Call the side $2x$. Find the height and the area using $x$.", 3 * sqrt(4 * sqrt(3) * 4 / sqrt(3))),
    pic(auto("21–25", "A rectangular sheet of paper measures 9 by 3. It is folded so that corner $A$ lies on top of corner $C$. What is the length of the fold?", ["3", "√10", "2√3", "4", "5"], "Each point on the fold is the same distance from $A$ and $C$. Use this to find where the fold meets the bottom edge.", dist((5, 0), (4, 3))), "fold_rect", "A rectangle 9 long and 3 high, with opposite corners A and C. A dashed line shows the fold.", 350),
    pic(auto("21–25", "A cube has side 2. Three of its corners are joined to make the shaded triangle. What is the area of the triangle?", ["2", "2√2", "2√3", "3", "4"], "What is special about the three sides of the triangle?", sqrt(3) / 4 * 8), "cube_tri", "A cube with a shaded triangle. Each side of the triangle is a diagonal of a face.", 220)),
]}

T14 = {"id": "14", "file": "booklets/14-coordinates-and-reflections.js", "pdf": "", "name": "Coordinates and reflections", "keys": ["x2", "sqrt", "frac", "br"], "sections": [
  section("points", "Points", "Points, midpoints and distances",
    "<b>Always draw a sketch.</b> It doesn't have to be accurate. "
    "The midpoint is the mean of the two points. "
    "For a distance, draw a right-angled triangle and use Pythagoras. "
    "For an area, draw a rectangle around the shape and take away the extra pieces.",
    ("Find the midpoint of $(1,2)$ and $(7,10)$, and the distance between them.", [("\\left(\\tfrac{1+7}2,\\tfrac{2+10}2\\right)=(4,6)", "midpoint"), ("\\sqrt{6^2+8^2}=10", "distance")]),
    parts("", "Draw a sketch.",
          num("a", "Find the distance between $(-2,1)$ and $(4,9)$.", 10, "\\sqrt{36+64}=10", dist((-2, 1), (4, 9))), num("b", "$(3,4)$ is the midpoint of $(1,9)$ and $(p,q)$. Find $q$.", -1, "\\tfrac{9+q}2=4", first(q for q in rng(-50, 50) if (9 + q) / 2 == 4))),
    parts("$A(1,1)$, $B(5,2)$, $C(7,6)$ and $D$ are the corners of a parallelogram $ABCD$.", "How do you get from $B$ to $C$? Do the same from $A$.",
          num("a", "Find the $x$-coordinate of $D$.", 3, "D=(3,5)", 1 + 7 - 5), num("b", "Find the $y$-coordinate of $D$.", 5, "5", 1 + 6 - 2)),
    one("Find the area of the triangle with corners $(0,0)$, $(6,2)$ and $(2,5)$.", 13, "30-6-5-6=13", "Draw a 6 by 5 rectangle around it. Take away three right-angled triangles.", poly_area([(0, 0), (6, 2), (2, 5)]))),
  section("lines", "Straight lines", "Straight lines",
    "In $y=mx+c$, $m$ is the gradient and $c$ is where the line crosses the $y$-axis. "
    "To find where a line crosses an axis, put $x=0$ or $y=0$. "
    "Two lines cross where both equations are true. "
    "Three points are on one line if the gradients between them are equal.",
    ("Where do the lines $y=2x+1$ and $x+y=10$ cross?", [("x+(2x+1)=10", "substitute"), ("x=3,\\quad y=7", ""), ("(3,7)", "")]),
    parts("A straight line passes through $(1,2)$ and $(4,11)$.", "How much does $y$ go up when $x$ goes up by 1?",
          num("a", "Find its gradient.", 3, "9\\div3=3", (11 - 2) / 3), num("b", "Find the $y$-coordinate where it crosses the $y$-axis.", -1, "2-3=-1", 2 - 3), num("c", "It passes through $(10,k)$. Find $k$.", 29, "3\\times10-1=29", 11 + 6 * 3)),
    parts("The line $3x+4y=24$ crosses the axes at $P$ and $Q$, and $O$ is the origin.", "Put $x=0$, and then $y=0$.",
          num("a", "Find the area of triangle $OPQ$.", 24, "\\tfrac12\\times8\\times6=24", 24 / 3 * 24 / 4 / 2), num("b", "Find the length of $PQ$.", 10, "10", dist((8, 0), (0, 6)))),
    one("The points $(1,3)$, $(3,7)$ and $(k,19)$ are on one straight line. Find $k$.", 9, "y=2x+1", "Find the gradient from the first two points.", first(k for k in rng(99) if (19 - 3) * 2 == 4 * (k - 1)))),
  section("reflections", "Reflections", "Reflections",
    "The mirror line is halfway between a point and its image. "
    "Reflecting in $y=x$ swaps the coordinates: $(a,b)$ goes to $(b,a)$. "
    "<b>Shortest route that touches a line:</b> reflect one of the points in the line. The route is then as long as the straight line to the image.",
    ("Find the shortest route from $A(0,2)$ to the $x$-axis and then to $B(8,4)$." + pic({}, "reflect_path", "A route from A to the x-axis and then to B, with the reflection of A below the axis.", 330)["fig"], [("A'=(0,-2)", "reflect $A$ in the $x$-axis"), ("A'B=\\sqrt{8^2+6^2}=10", "a straight line is shortest")]),
    parts("The point $(3,5)$ is reflected. Find", "Draw a sketch each time.",
          num("a", "the $y$-coordinate of its image in the $x$-axis", -5, "(3,-5)", -5), num("b", "the $x$-coordinate of its image in the line $y=x$", 5, "(5,3)", 5), num("c", "the $x$-coordinate of its image in the line $x=7$", 11, "(11,5)", 2 * 7 - 3)),
    parts("$P(2,1)$ is reflected in the line $x=5$. The image is then reflected in the line $y=4$.", "The first reflection changes only the $x$-coordinate.",
          num("a", "Find the $x$-coordinate of the final image.", 8, "2\\times5-2=8", 10 - 2), num("b", "Find the $y$-coordinate of the final image.", 7, "2\\times4-1=7", 8 - 1)),
    one("Find the length of the shortest route from $(1,3)$ to the $x$-axis and then to $(6,9)$.", 13, "\\sqrt{5^2+12^2}=13", "Reflect $(1,3)$ in the $x$-axis.", round(min(dist((1, 3), (x / 1000, 0)) + dist((x / 1000, 0), (6, 9)) for x in rng(1000, 6000)), 6), tol=1e-5)),
  section("symmetry", "Rotation and symmetry", "Rotation and symmetry",
    "A turn of 90° anticlockwise about the origin takes $(a,b)$ to $(-b,a)$. "
    "A turn of 180° about a point makes that point the midpoint. "
    "For symmetry questions on a grid, work out which squares must match each other.",
    ("The point $(3,1)$ is turned 90° anticlockwise about the origin. Where does it go?", [("3\\text{ right becomes }3\\text{ up}", ""), ("1\\text{ up becomes }1\\text{ left}", ""), ("(-1,3)", "")]),
    parts("The point $(4,2)$ is rotated. Find the $y$-coordinate of its image after a turn of", "Turn your page, or use the midpoint.",
          num("a", "90° clockwise about the origin", -4, "(2,-4)", -4), num("b", "180° about the point $(3,3)$", 4, "(2,4)", 2 * 3 - 2)),
    parts("How many lines of symmetry does each shape have?", "Imagine folding the shape in half.",
          num("a", "a rectangle that isn't a square", 2, "2", 2), num("b", "a regular hexagon", 6, "6", 6), num("c", "a parallelogram that isn't a rectangle or a rhombus", 0, "0", 0)),
    pic(one("More squares are shaded so that the pattern looks the same after every quarter turn. What is the smallest number of extra squares that must be shaded?", 5, "4+4-3=5", "Where does each shaded square go after 1, 2 and 3 quarter turns?", len({q for x, y in SYM for q in [(x, y), (3 - y, x), (3 - x, 3 - y), (y, 3 - x)]}) - 3), "grid_sym", "A 4 by 4 grid with three shaded squares: the bottom left corner, the square to its right, and the top right corner.", 180)),
  challenge("Draw a sketch, even when the question doesn't have a diagram.",
    mcq("1–15", "Which of these points is closest to the origin?", ["(0, −5)", "(−4, 2)", "(1, 5)", "(3, 3)", "(−3, 4)"], "D", "\\text{D}\\quad\\sqrt{18}", "Compare the squares of the distances.", min(rng(5), key=lambda i: [25, 20, 26, 18, 25][i]), 3),
    auto("1–15", "Two opposite corners of a square are $(1,2)$ and $(7,10)$. What is the area of the square?", ["25", "48", "50", "64", "100"], "Half of the square is a triangle. What are its base and height?", dist((1, 2), (7, 10)) ** 2 / 2),
    auto("16–20", "The lines $y=x+2$ and $y=8-x$ make a triangle with the $x$-axis. What is the area of the triangle?", ["15", "20", "24", "25", "50"], "Find where the lines cross each other, and where each one crosses the $x$-axis.", poly_area([(-2, 0), (8, 0), (3, 5)])),
    auto("16–20", "The point $(a,b)$ is reflected in the line $x=4$. The image is then reflected in the line $y=-1$. The final image is $(3,7)$. What is the value of $a+b$?", ["−10", "−4", "4", "7", "10"], "Work backwards from $(3,7)$.", first(a + b for a in rng(-20, 20) for b in rng(-20, 20) if (8 - a, -2 - b) == (3, 7))),
    auto("21–25", "How many points on the circle $x^2+y^2=25$ have coordinates that are both integers?", ["4", "8", "10", "12", "16"], "Which pairs of squares add up to 25? Don't forget 0 and the negatives.", sum(x * x + y * y == 25 for x in rng(-5, 6) for y in rng(-5, 6))),
    auto("21–25", "What is the length of the shortest route that starts at $(1,2)$, touches the $y$-axis, then touches the $x$-axis, and ends at $(7,4)$?", ["2√10", "8", "4√5", "10", "12"], "Reflect the start in the $y$-axis and the end in the $x$-axis.", dist((-1, 2), (7, -4)))),
]}
BOOKLETS = [T10, T12, T14]
