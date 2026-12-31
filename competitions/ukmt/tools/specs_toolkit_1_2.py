from math import cos, pi, radians, sin, sqrt
from common import EX, auto, challenge, fig, num, one, parts, pic, poly_area as A, section

rng = lambda *a: range(*a)
first = next
O8 = [(cos(pi * (2 * k + 1) / 8), sin(pi * (2 * k + 1) / 8)) for k in range(8)]


def ang(p, v, q):
    """Angle pvq in degrees, from coordinates."""
    from math import atan2, degrees
    d = abs(degrees(atan2(p[1] - v[1], p[0] - v[0]) - atan2(q[1] - v[1], q[0] - v[0]))) % 360
    return min(d, 360 - d)


T1 = {"id": "T1", "file": "booklets/T1-name-the-unknown.js", "pdf": "", "name": "Name the unknown", "keys": ["x2", "sqrt", "frac", "br"], "sections": [
  section("one-letter", "Use a letter", "Turn the words into an equation",
    "<b>When to use it:</b> the question describes a number, an age or a price without telling you what it is. "
    "Choose a letter and say what it stands for. "
    "Translate one sentence at a time. "
    "At the end, check what the question asked for: it may not be your letter.",
    ("Three quarters of a number is 10 more than half of it. Find the number.", [("\\tfrac34n=\\tfrac12n+10", "call the number $n$"), ("\\tfrac14n=10", "take away $\\tfrac12n$"), ("n=40", "")]),
    parts("Find the number.", "Write the sentence as an equation in $n$.",
          num("a", "Adding 8 to the number gives the same answer as multiplying it by 3.", 4, "4", first(n for n in rng(1, 99) if n + 8 == 3 * n)),
          num("b", "Twice the number is 15 more than a third of the number.", 9, "9", first(n for n in rng(3, 99, 3) if 2 * n == n // 3 + 15)),
          num("c", "Half of the number and a third of the number add up to 35.", 42, "42", first(n for n in rng(6, 99, 6) if n // 2 + n // 3 == 35))),
    parts("Priya is 4 times as old as her brother. In 6 years' time she will be twice as old as he is then.", "Call the brother's age now $b$. How old will each of them be in 6 years?",
          num("a", "How old is her brother now?", 3, "4b+6=2(b+6)\\text{, so }b=3", first(b for b in rng(1, 99) if 4 * b + 6 == 2 * (b + 6))), num("b", "How old is Priya now?", 12, "12", 4 * 3)),
    parts("Ed has £30 more than Fay.", "Call Fay's money $f$. Then Ed has $f+30$.",
          num("a", "How many pounds must Ed give Fay so that they have the same amount?", 15, "\\pounds15", first(x for x in rng(99) if 100 + 30 - x == 100 + x), hint="When Ed gives £1, the gap between them closes by £2."),
          num("b", "They have £84 altogether. How many pounds does Fay have?", 27, "\\pounds27", first(f for f in rng(99) if 2 * f + 30 == 84))),
    one("A bottle weighs 1100 g when it is full of water and 680 g when it is half full. How many grams does the empty bottle weigh?", 260, "260\\text{ g}",
        "Call the bottle $b$ and half the water $h$. Write two equations.", first(b for b in rng(1100) if (1100 - b) == 2 * (680 - b)))),
  section("best-letter", "Choose a good letter", "Choose the best thing to name",
    "The right choice makes the algebra short. "
    "<b>Numbers in a row:</b> name the middle one, so the rest are $n-1$, $n+1$ and so on. "
    "<b>Ratios:</b> for 3 : 5, use $3x$ and $5x$. "
    "<b>Two-digit numbers:</b> with digits $a$ and $b$, the number is $10a+b$.",
    ("Five odd numbers in a row add up to 115. Find the largest.", [("(n-4)+(n-2)+n+(n+2)+(n+4)=5n", "name the middle one: the rest cancels"), ("5n=115,\\quad n=23", ""), ("23+4=27", "the question asked for the largest")]),
    parts("", "Name the middle number.",
          num("a", "Three whole numbers in a row add up to 72. Find the largest.", 25, "25", first(n + 2 for n in rng(99) if 3 * n + 3 == 72)), num("b", "Five even numbers in a row add up to 130. Find the smallest.", 22, "22", first(n for n in rng(0, 99, 2) if 5 * n + 20 == 130))),
    parts("A bag holds red and blue counters in the ratio 3 : 5. There are 12 more blue than red.", "Use $3x$ and $5x$. What is the difference?",
          num("a", "How many counters are there altogether?", 48, "48", first(8 * x for x in rng(99) if 5 * x - 3 * x == 12)), num("b", "How many red counters must be added to make the numbers of red and blue equal?", 12, "12", 30 - 18)),
    one("A rectangle is 3 times as long as it is wide. Its perimeter is 56 cm. Find its area, in cm².", 147, "7\\times21=147", "Call the width $w$. What is the perimeter in terms of $w$?", first(3 * w * w for w in rng(1, 99) if 8 * w == 56)),
    parts("Use $10a+b$ for a two-digit number.", "The digit sum is $a+b$. The reversed number is $10b+a$.",
          num("a", "How many two-digit numbers are equal to 4 times the sum of their digits?", 4, "12,\\ 24,\\ 36,\\ 48", sum(n == 4 * (n // 10 + n % 10) for n in rng(10, 100))),
          num("b", "The digits of a two-digit number add up to 11. Reversing the digits makes the number 27 larger. Find the number.", 47, "47", first(n for n in rng(10, 100) if n // 10 + n % 10 == 11 and 10 * (n % 10) + n // 10 == n + 27)))),
  section("shapes", "Letters in shapes", "Name an angle or a length",
    "If you can't see how to start, call the most useful angle $x$ and fill in the others. "
    "Equal sides give equal angles, so mark them with the same letter. "
    "Stop when you can write an equation, such as angles in a triangle or Pythagoras.",
    ("Two angles of a triangle are equal. The third is 30° more than each of them. Find the equal angles.", [("x+x+(x+30)=180", "call each equal angle $x$"), ("3x=150", ""), ("x=50^\\circ", "")]),
    parts("Find the largest angle, in degrees.", "Write every angle using $x$, then add them up.",
          num("a", "A triangle has angles $x$, $2x$ and $x+20$.", 80, "2\\times40^\\circ=80^\\circ", max(40, 80, 60) if 40 + 80 + 60 == 180 else 0), num("b", "The angles of a quadrilateral are in the ratio 2 : 3 : 5 : 8.", 160, "8\\times20^\\circ=160^\\circ", 360 * 8 / 18)),
    one("The two shorter sides of a right-angled triangle differ by 7. The longest side is 13. Find the area of the triangle.", 30, "\\tfrac12\\times5\\times12=30", "Call the shorter sides $x$ and $x+7$. Use Pythagoras.", first(x * (x + 7) / 2 for x in rng(1, 13) if x * x + (x + 7) ** 2 == 169)),
    pic(one("In the diagram, $AD=DB=BC$ and $AB=AC$. Find angle $A$, in degrees.", 36, "36^\\circ", "Call angle $A$ $x$. Which other angles are $x$? Which are $2x$?", first(x for x in rng(1, 90) if x + 2 * x + 2 * x == 180)), "iso36", "Isosceles triangle ABC with D on AC; AD, DB and BC are marked equal", 170),
    one("A square and a rectangle have the same perimeter. The rectangle is 4 cm longer and 4 cm narrower than the square. The area of the rectangle is 84 cm². Find the side of the square, in cm.", 10, "s^2-16=84\\text{, so }s=10", "Call the side $s$. The rectangle is $s+4$ by $s-4$.", first(s for s in rng(5, 99) if (s + 4) * (s - 4) == 84))),
  challenge("Before you start each one, ask: what is the best thing to name?",
    auto("1–15", "One third of a number is 4 more than one quarter of the same number. What is the number?", ["12", "24", "36", "48", "60"], "Multiply the equation by 12.", first(n for n in rng(12, 200, 12) if n // 3 == n // 4 + 4)),
    auto("1–15", "A pen costs three times as much as a pencil. Two pens and five pencils cost £4.40. How much does a pen cost?", ["£0.40", "£1.20", "£1.32", "£1.60", "£2.20"], "Swap each pen for three pencils.", 3 * 4.40 / 11),
    auto("16–20", "A tank is $\\tfrac25$ full. When 14 litres of water are added, it is $\\tfrac34$ full. How many litres does the full tank hold?", ["28", "35", "40", "42", "56"], "Call the full amount $V$. What fraction of $V$ is 14 litres?", 14 / (3 / 4 - 2 / 5)),
    auto("16–20", "Ten years ago, Maya was twice as old as her cousin. In ten years' time, their ages will add up to 70. How old is Maya now?", ["30", "32", "35", "38", "40"], "Call the cousin's age ten years ago $c$. What is each age now?", first(m for m in rng(10, 60) for c in [50 - m] if m - 10 == 2 * (c - 10))),
    auto("21–25", "The product of the digits of a two-digit number is added to the sum of its digits. The answer is the number itself. How many two-digit numbers have this property?", ["1", "5", "8", "9", "10"], "Use digits $a$ and $b$: $ab+a+b=10a+b$. What cancels?", sum(n == (n // 10) * (n % 10) + n // 10 + n % 10 for n in rng(10, 100))),
    pic(auto("21–25", "A rectangular piece of paper measures 9 by 3. It is folded so that two opposite corners meet. What is the area of the shape that is made?", ["13.5", "18", "19.5", "21", "22.5"], "Call one part of the long side $x$. Then the other part is $9-x$. Find a right-angled triangle.", A([(0, 0), (1.8, -2.4), (5, 0), (4, 3), (0, 3)])), "fold", "A 9 by 3 rectangle, shown dashed, folded so that two opposite corners meet; the result is a pentagon", 300)),
]}

T2 = {"id": "T2", "file": "booklets/T2-add-a-line.js", "pdf": "", "name": "Add a line or cut up the diagram", "keys": ["x2", "sqrt", "frac", "br"], "sections": [
  section("angles", "Lines for angles", "Extra lines for angle questions",
    "<b>When to use it:</b> the diagram doesn't contain any shape you know how to use. "
    "Draw a line parallel to one that is already there, to make alternate angles. "
    "Extend a line until it meets another, to make a triangle. "
    "Join two points to make a triangle.",
    ("The two horizontal lines are parallel. Find the angle marked ?." + fig("zig_ex", "Two parallel lines joined by a bent line, with angles 35°, ? and 50°", 210), [("\\text{Draw a parallel line through the bend}", "it cuts the angle into two"), ("35^\\circ+50^\\circ=85^\\circ", "both parts are alternate angles")]),
    pic(one("The two horizontal lines are parallel. Find the angle marked ?, in degrees.", 55, "95^\\circ-40^\\circ=55^\\circ", "Draw a parallel line through the bend. How is 95° split?", 95 - 40), "zig_one", "Two parallel lines joined by a bent line, with angles 40°, 95° and ?", 210),
    pic(one("Find the angle marked ?, in degrees.", 95, "30^\\circ+25^\\circ+40^\\circ=95^\\circ", "Extend one of the short sides until it meets the other side of the shape. You now have two triangles.", 360 - (360 - 30 - 25 - 40)), "dart", "A dart shape with angles 30°, 25° and 40° at its points and ? in the dent", 270),
    pic(one("The two horizontal lines are parallel. Find the angle marked ?, in degrees.", 65, "40^\\circ+25^\\circ=65^\\circ", "Draw a parallel line through each bend. Work down from the top.", (70 - 30) + 25), "zig_two", "Two parallel lines joined by a line with two bends; the angles are 30°, 70°, ? and 25°", 220),
    pic(one("Two tangents are drawn to a circle, and radii are drawn to the points where they touch. Find the angle marked ?, in degrees.", 130, "360^\\circ-90^\\circ-90^\\circ-50^\\circ=130^\\circ", "What angle does each radius make with its tangent? You have a quadrilateral.", 180 - 50), "tangents", "A circle with two tangents meeting at 50° and two radii to the touching points", 250)),
  section("cut", "Cut it up", "Cut the shape into pieces you know",
    "Cut a shape into triangles, rectangles or squares. "
    "Try to make <b>identical</b> pieces: then you only need to count. "
    "A regular hexagon cuts into 6 equilateral triangles. "
    "Drop a perpendicular to make right-angled triangles.",
    ("An equilateral triangle has side 6. Find its height.", [("\\text{Draw the height}", "it cuts the base into 3 and 3"), ("h^2=6^2-3^2=27", "Pythagoras"), ("h=3\\sqrt3", "")]),
    pic(parts("The regular hexagon has area 30.", "Join the centre to every corner. Then compare the pieces.",
          num("a", "Find the area of the shaded triangle.", 5, "30\\div6=5", 30 * A([(.5, sqrt(3) / 2), (-.5, sqrt(3) / 2), (-1, 0)]) / (1.5 * sqrt(3))),
          num("b", "Four corners of the hexagon are joined to make a rectangle. Find its area.", 20, "30-5-5=20", 30 * (1 * sqrt(3)) / (1.5 * sqrt(3)), hint="How many corner triangles like the shaded one are left outside the rectangle?")), "hex_corner", "A regular hexagon with the triangle formed by three neighbouring corners shaded", 190),
    pic(one("The shape is drawn on a grid of squares of side 1. Find its area.", 7, "9-4\\times\\tfrac12=7", "Count whole squares, then half squares.", A([(1, 0), (2, 0), (3, 1), (3, 2), (2, 3), (1, 3), (0, 2), (0, 1)])), "oct_grid", "An eight-sided shape on a 3 by 3 grid with the corners cut off", 190),
    pic(one("Find the area of the quadrilateral.", 36, "6+30=36", "Draw the diagonal that finishes the right-angled triangle. How long is it? What is special about the other triangle?", 3 * 4 / 2 + sqrt(15 * 2 * 3 * 10)), "quad_right", "A quadrilateral with sides 3, 4, 12 and 13 and a right angle between the sides 3 and 4", 210),
    pic(one("Find the area of the trapezium.", 132, "\\tfrac12(6+16)\\times12=132", "Drop two perpendiculars from the top corners. What is the base of each right-angled triangle?", A([(0, 0), (16, 0), (11, 12), (5, 12)])), "trap_iso", "A trapezium with parallel sides 6 and 16 and two equal sides of 13", 260)),
  section("lengths", "Lines for lengths", "Draw the line that helps",
    "The most useful extra lines are heights, diagonals and radii. "
    "In an isosceles triangle, the height cuts the base in half. "
    "The two diagonals of a rectangle are equal. "
    "If a point is on a circle, draw the radius to it.",
    ("A triangle has sides 13, 13 and 10. Find its area.", [("\\text{Draw the height to the side of 10}", "it cuts the 10 into 5 and 5"), ("\\sqrt{13^2-5^2}=12", "Pythagoras"), ("\\tfrac12\\times10\\times12=60", "")]),
    one("A triangle has sides 10, 10 and 12. Find its area.", 48, "\\tfrac12\\times12\\times8=48", "Draw the height to the side of 12.", sqrt(16 * 6 * 6 * 4)),
    pic(one("A rectangle is drawn inside a quarter circle of radius 10. Find the length of the dashed diagonal.", 10, "10", "Draw the other diagonal of the rectangle. What else is it?", sqrt(8 ** 2 + 6 ** 2)), "quarter_rect", "A shaded rectangle in a quarter circle of radius 10 with one diagonal dashed", 210),
    one("Two sides of a triangle are 8 and 10. The angle between them is 30°. Find the area of the triangle.", 20, "\\tfrac12\\times10\\times4=20", "Draw the height to the side of 10. It makes half of an equilateral triangle.", 8 * 10 * sin(radians(30)) / 2),
    one("A ladder 5 m long leans against a wall. Its foot is 3 m from the wall. The foot slides 1 m further out. How many metres does the top slide down?", 1, "4-3=1", "Draw the two right-angled triangles, before and after. The ladder stays 5 m long.", sqrt(25 - 9) - sqrt(25 - 16))),
  challenge("Draw a large copy of each diagram and add your own lines to it.",
    pic(auto("1–15", "The cross is made from five identical squares. Its area is 45. What is its perimeter?", ["27", "30", "36", "45", "60"], "What is the area of one square? So what is its side?", 12 * sqrt(45 / 5)), "plus", "A cross made of five equal squares", 180),
    pic(auto("16–20", "$ABCD$ is a square and $ABE$ is an equilateral triangle. What is the size of angle $DEC$?", ["15°", "20°", "25°", "30°", "45°"], "Triangle $ADE$ is isosceles. What is its angle at $A$?", round(ang((0, 0), (2, 4 + 2 * sqrt(3)), (4, 0)), 9)), "sq_tri", "Square ABCD with an equilateral triangle ABE on top; E is joined to C and D", 170),
    pic(auto("16–20", "The diagram shows a five-pointed star. It is not regular. What is the value of $a+b+c+d+e$?", ["90°", "180°", "270°", "360°", "540°"], "Find a triangle in the star. An exterior angle of a triangle is the sum of the two opposite interior angles.", round(sum(ang(P[i - 1], P[i], P[(i + 1) % 5]) for P in [[(0, 4.4), (5.6, 5.4), (1.2, 0), (3.4, 6.8), (6, .8)]] for i in range(5)), 9)), "star5", "An irregular five-pointed star with its angles marked a, b, c, d and e", 210),
    pic(auto("16–20", "Two squares have sides 6 and 4, and stand side by side. What is the area of the shaded triangle?", ["16", "18", "20", "24", "26"], "Draw a diagonal of the small square. What do you notice about it and the longest side of the big half-square?", A([(0, 0), (6, 6), (10, 4)])), "two_squares", "Squares of side 6 and 4 side by side with a shaded triangle joining three corners", 280),
    pic(auto("21–25", "A square is drawn in the corner of a right-angled triangle, as shown. The two shorter sides of the triangle are 6 and 3. What is the side of the square?", ["3/2", "2", "9/4", "5/2", "8/3"], "Join the right-angled corner to the opposite corner of the square. You now have two triangles with the same height.", first(k / 1000 for k in rng(1, 3000) if 6 * k + 3 * k == 18000)), "right_square", "A right-angled triangle with shorter sides 6 and 3 and a shaded square in the right angle", 280),
    pic(auto("21–25", "Four corners of a regular octagon are joined to make the shaded rectangle. What fraction of the octagon is shaded?", ["1/4", "1/3", "2/5", "1/2", "3/5"], "Cut the octagon into 8 triangles from its centre. Which triangles have the same area as parts of the rectangle?", round(A([O8[0], O8[3], O8[4], O8[7]]) / A(O8), 12)), "octagon", "A regular octagon with a shaded rectangle across the middle", 190)),
]}
BOOKLETS = [T1, T2]
