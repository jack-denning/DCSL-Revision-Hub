from math import sqrt, pi
from common import EX, PI, fig, mcq, num, one, parts

BOOKLETS = [{
 "id": "T6", "file": "booklets/T6-find-the-total.js", "pdf": "", "name": "Find the total without finding each part", "keys": ["x2", "sqrt", "frac", "pi", "br"],
 "sections": [
  {"id": "add", "tab": "Add everything up", "title": "Add everything up, then divide",
   "note": {"text": "<b>When to use it:</b> you are told several overlapping totals, and asked for the whole. "
            "Add all the totals together. "
            "Ask how many times each thing has been counted. "
            "Divide by that number. "
            "You often never need the separate values."},
   "examples": [{"q": "Three parcels are weighed two at a time. The totals are 7 kg, 9 kg and 12 kg. How heavy are all three together?",
     "rows": [["7+9+12=28", "add all the totals"], ["28\\div2=14\\text{ kg}", "each parcel was weighed twice, so 28 counts everything twice"]]}],
   "qs": [
    parts("Three numbers $p$, $q$ and $r$ satisfy $\\;p+q=17,\\;\\; q+r=22,\\;\\; p+r=21$.", "Add the three equations. How many of each letter do you have?",
          num("a", "Find $p+q+r$.", 30, "30", (17 + 22 + 21) / 2), num("b", "Find $r$.", 13, "13", 30 - 17, hint="You know $p+q+r$ and you know $p+q$."),
          num("c", "Find the mean of $p$, $q$ and $r$.", 10, "10", (8 + 9 + 13) / 3)),
    parts("Four sacks are weighed three at a time. The four totals are 150 kg, 156 kg, 162 kg and 168 kg.", "Each sack is left out of only one weighing. So how many weighings is it in?",
          num("a", "Find the total weight of all four sacks, in kg.", 212, "212\\text{ kg}", (150 + 156 + 162 + 168) / 3),
          num("b", "Find the weight of the heaviest sack, in kg.", 62, "62\\text{ kg}", 212 - 150, hint="When the heaviest sack is left out, the total is smallest.")),
    parts("Six teams play in a league. Each team plays every other team once. A win is worth 3 points, a draw is worth 1 point to each team, and a loss is worth 0.",
          "Each team plays 5 matches. Every match involves two teams.",
          num("a", "How many matches are played altogether?", 15, "15", sum(range(6))),
          num("b", "Four of the matches are draws. How many points are given out altogether?", 41, "41", 11 * 3 + 4 * 2, hint="How many points does one draw give out in total? How many does one win?")),
    parts("A solid has 12 faces. Every face is a pentagon, and three faces meet at every corner.", "Count the edges on 12 separate pentagons first. Then ask how many faces share each edge.",
          num("a", "How many edges does the solid have?", 30, "30", 12 * 5 / 2),
          num("b", "How many corners does the solid have?", 20, "20", 30 - 12 + 2, hint="Count the corners on 12 separate pentagons. How many faces share each corner?")),
   ]},
  {"id": "combine", "tab": "Combine equations", "title": "Combine equations to get what you want",
   "note": {"text": "<b>When to use it:</b> the question asks for $x+y$, $xy$ or a total cost, not for each letter. "
            "Look at what you are asked for before you start solving. "
            "Try adding or subtracting the equations to build it directly. "
            "These also help:",
            "laws": ["(x+y)^2=x^2+y^2+2xy", "x^2-y^2=(x+y)(x-y)"]},
   "examples": [{"q": "3 pens and 5 rulers cost £6.10. 5 pens and 3 rulers cost £5.90. Find the cost of one pen and one ruler together.",
     "rows": [["3p+5r=6.10,\\quad 5p+3r=5.90", "write both facts as equations"], ["8p+8r=12.00", "adding gives equal numbers of each"], ["p+r=1.50", "divide by 8: the pair costs £1.50"]]}],
   "qs": [
    parts("$4x+7y=30\\;$ and $\\;7x+4y=36$.", "Add the equations for $x+y$. Subtract them for $x-y$.",
          num("a", "Find $x+y$.", 6, "6", 4 + 2), num("b", "Find $x-y$.", 2, "2", 4 - 2), num("c", "Find $x^2-y^2$.", 12, "12", 4 ** 2 - 2 ** 2, hint="Use $x^2-y^2=(x+y)(x-y)$.")),
    parts("$x+y=9\\;$ and $\\;xy=14$.", "Start with $(x+y)^2=x^2+y^2+2xy$.",
          num("a", "Find $x^2+y^2$.", 53, "53", 49 + 4), num("b", "Find $(x-y)^2$.", 25, "25", (7 - 2) ** 2, hint="$(x-y)^2=x^2+y^2-2xy$."),
          num("c", "Find $\\dfrac1x+\\dfrac1y$.", "9/14", "\\tfrac{9}{14}", 1 / 7 + 1 / 2, hint="Write it as one fraction. What are the top and the bottom?")),
    one("2 apples, 3 pears and 4 plums cost £3.30. 4 apples, 3 pears and 2 plums cost £3.90. Find the cost, in pounds, of one apple, one pear and one plum.",
        "1.20", "\\pounds1.20", "Add the two lines. How many of each fruit do you have now?", (3.30 + 3.90) / 6),
    parts("A rectangle has perimeter 34 cm and diagonal 13 cm.", "Call the sides $x$ and $y$. You know $x+y$, and Pythagoras gives $x^2+y^2$.",
          num("a", "Find the sum of its length and width, in cm.", 17, "17\\text{ cm}", 34 / 2), num("b", "Find its area, in cm².", 60, "60\\text{ cm}^2", 12 * 5)),
   ]},
  {"id": "shapes", "tab": "Totals in shapes", "title": "Totals in shapes",
   "note": {"text": "<b>When to use it:</b> a diagram has angles or lengths you can't find one by one. "
            "The angles in an $n$-sided polygon add up to $180(n-2)$ degrees. "
            "The exterior angles of any convex polygon add up to 360°. "
            "Sectors with the same radius can be joined into one big sector. "
            "Small horizontal lengths can be added up to give the full width."},
   "examples": [{"q": "A sector of radius 2 is drawn inside each corner of a quadrilateral. Find the total shaded area." + fig("quad_sectors", "A quadrilateral with a shaded sector in each corner", 250),
     "rows": [["\\text{angles total }360^\\circ", "we don't know each angle, but we know the total"], ["\\text{the sectors make one full circle}", "they all have radius 2"], ["\\pi\\times2^2=4\\pi", "area of that circle"]]}],
   "qs": [
    {**parts("A sector of radius 2 is drawn inside each corner of a pentagon.", "Join the sectors together. How many full turns do their angles make?",
          num("a", "What do the five angles of the pentagon add up to, in degrees?", 540, "540^\\circ", 180 * 3),
          num("b", "Find the total shaded area.", "6pi", "6\\pi", pi * 4 * 540 / 360, web=PI, **EX)), "fig": fig("pent_sectors", "A pentagon with a shaded sector in each corner", 270)},
    {**one("Every corner of this shape is a right angle. Find its perimeter, in cm.", 38, "38\\text{ cm}",
        "Slide every horizontal step down to the bottom. What do they add up to?", 2 * (12 + 7)), "fig": fig("staircase", "A staircase shape, 12 cm wide and 7 cm high", 300)},
    one("A rectangle 10 cm wide and 9 cm high is cut into six smaller rectangles by one horizontal cut and two vertical cuts, each going right across. Find the total of the perimeters of the six rectangles, in cm.",
        94, "94\\text{ cm}", "Start with the perimeter of the big rectangle. Each cut makes two new edges.", 2 * sum(w + h for w in (2, 3, 5) for h in (4, 5))),
    one("Five of the interior angles of a convex hexagon add up to 605°. Find the sixth angle, in degrees.", 115, "115^\\circ", "What do all six interior angles add up to?", 180 * 4 - 605),
   ]},
  {"id": "challenge-style", "tab": "Challenge style", "title": "Challenge style questions",
   "note": {"text": "No calculator. Choose one answer. "
            "In the real paper, a wrong answer to Questions 16–20 loses 1 mark and to Questions 21–25 loses 2 marks. "
            "Before you start each one, ask: what total am I being asked for?"},
   "examples": [],
   "qs": [
    mcq("1–15", "Four numbers are written in a row. The mean of the first two is 6. The mean of the middle two is 10. The mean of the last two is 5. What is the mean of the first and last numbers?",
        ["1", "2", "5.5", "7", "more information is needed"], "A", "\\text{A}\\quad 1", "Turn each mean into a total. Which totals can you add and subtract to leave just the first and last?", (12 + 10 - 20) / 2, 1),
    mcq("1–15", "Eight teams play in a league. Each team plays every other team twice. How many matches are played?",
        ["28", "49", "56", "64", "112"], "C", "\\text{C}\\quad 56", "How many matches does one team play? Multiply by 8. Then ask what you have counted twice.", sum(range(8)) * 2, 56),
    mcq("16–20", "$x+2y+3z=25\\;$ and $\\;3x+2y+z=31$. What is the value of $x+y+z$?",
        ["12", "14", "16", "28", "more information is needed"], "B", "\\text{B}\\quad 14", "What happens when you add the two equations?", (25 + 31) / 4, 14),
    {**mcq("16–20", "The point $P$ is inside a rectangle and is joined to each corner. The two shaded triangles have areas 7 cm² and 12 cm², as shown. What is the area of the rectangle, in cm²?",
        ["26", "31", "38", "57", "more information is needed"], "C", "\\text{C}\\quad 38", "Both shaded triangles have the same base. What do their heights add up to?", 2 * (7 + 12), 38), "fig": fig("rect_point", "A rectangle with an inside point P joined to the corners; the top triangle is 7 and the bottom triangle is 12", 330)},
    {**mcq("16–20", "The numbers 1, 2, 3, 4, 5 and 6 are placed in the circles, one in each. The three numbers along each side of the triangle add up to 10. What is the sum of the three numbers at the corners?",
        ["6", "9", "10", "12", "15"], "B", "\\text{B}\\quad 9", "Add the totals of all three sides. Which numbers have been counted twice?", 3 * 10 - 21, 9), "fig": fig("magic_tri", "A triangle with a circle at each corner and one in the middle of each side", 240)},
    mcq("21–25", "The twelve edges of a cuboid have a total length of 48 cm. Its surface area is 94 cm². What is the length, in cm, of the line joining two opposite corners through the inside of the cuboid?",
        ["√46", "7", "√50", "8", "√94"], "C", "\\text{C}\\quad\\sqrt{50}", "Call the edges $a$, $b$ and $c$. You know $a+b+c$ and $2(ab+bc+ca)$. What does $(a+b+c)^2$ give you?", sqrt(9 + 16 + 25), sqrt(50)),
   ]},
 ]}]
