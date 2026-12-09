r"""0580 Extended booklets 18-19, from the department's revision PDFs."""
from math import sqrt, atan, degrees, acos
from common import choice, img, surd

EQ = "Type it like y = 3x - 1."
PT = "Type coordinates like (4, 7)."


def lm(length, mid, show):
    return {"t": "fill", "pieces": [{"tex": "\\text{length}="}, {"s": 0, "wide": True}, {"tex": "\\qquad\\text{midpoint }("}, {"s": 1}, {"tex": ","}, {"s": 2}, {"tex": ")"}],
            "slots": [{"a": length, "approx": True}, {"a": str(mid[0])}, {"a": str(mid[1])}], "show": show}


def mc(m, c, show):
    return {"t": "fill", "pieces": [{"tex": "\\text{gradient}="}, {"s": 0}, {"tex": "\\qquad y\\text{-intercept}="}, {"s": 1}],
            "slots": [{"a": m}, {"a": c}], "show": show}


def sym(lines, order):
    return {"t": "fill", "pieces": [{"tex": "\\text{lines}="}, {"s": 0}, {"tex": "\\qquad\\text{order}="}, {"s": 1}],
            "slots": [{"a": str(lines)}, {"a": str(order)}], "show": f"{lines},\\ {order}"}


BOOKLETS = [
# ================================================================ 18
{
 "id": "18", "file": "booklets/18-coordinate-geometry.js", "pdf": "pdfs/0580-18-coordinate-geometry.pdf", "name": "Coordinate geometry",
 "keys": ["x2", "sqrt", "frac", "br"],
 "graphs": {
  "q6": {"x": [-1, 5], "y": [-1, 7], "step": 1, "fns": [{"f": "6-1.5*x", "dom": [0, 4], "label": "3x + 2y = 12"}],
         "pts": [[0, 6, "(0, 6)"], [4, 0, "(4, 0)"]], "keys": "where the line meets the axes"},
 },
 "sections": [
  {"id": "gradient", "tab": "Gradient, length, midpoint", "title": "Gradient, length and midpoint",
   "note": {"text": "For points $(x_1, y_1)$ and $(x_2, y_2)$:",
            "laws": ["\\text{gradient}=\\dfrac{y_2-y_1}{x_2-x_1}", "\\text{length}=\\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}", "\\text{midpoint}=\\left(\\dfrac{x_1+x_2}2,\\ \\dfrac{y_1+y_2}2\\right)"]},
   "examples": [{"q": "$A$ is $(2, -1)$ and $B$ is $(8, 7)$. Find the gradient, length and midpoint of $AB$.",
     "rows": [["\\text{gradient}=\\dfrac{7-(-1)}{8-2}=\\dfrac86=\\dfrac43", ""], ["\\text{length}=\\sqrt{6^2+8^2}=\\sqrt{100}=10", ""], ["\\text{midpoint}=\\left(\\tfrac{2+8}2,\\ \\tfrac{-1+7}2\\right)=(5,\\ 3)", ""]]}],
   "qs": [
    {"stem": "Find the gradient of the line through", "calc": False, "web": "Type a fraction like -3/2 if you need one.", "hint": "Change in $y$ ÷ change in $x$. Keep the points in the same order on the top and the bottom.",
     "parts": [
      {"l": "a", "q": "$(1, 2)$ and $(5, 10)$", "t": "num", "a": "2", "show": "2"},
      {"l": "b", "q": "$(-2, 7)$ and $(4, -2)$", "t": "num", "a": "-3/2", "show": "-\\tfrac32"},
      {"l": "c", "q": "$(0, 0)$ and $(6, 2)$", "t": "num", "a": "1/3", "show": "\\tfrac13"}]},
    {"stem": "Find the length and the midpoint of", "calc": False, "hint": "Length: square the differences, add, then square-root. Midpoint: average the $x$s and average the $y$s.",
     "parts": [
      {"l": "a", "q": "$A(1, 3)$, $B(7, 11)$", **lm("10", (4, 7), "10;\\ (4,\\ 7)")},
      {"l": "b", "q": "$P(-2, 5)$, $Q(4, -3)$", **lm("10", (1, 1), "10;\\ (1,\\ 1)")},
      {"l": "c", "q": "$C(0, -1)$, $D(5, 2)$", **lm("sqrt(34)", (2.5, 0.5), "\\sqrt{34};\\ (2.5,\\ 0.5)"), "web": "Type the length as sqrt34 or to 3 s.f."}]}]},
  {"id": "equations", "tab": "Equations of lines", "title": "Equations of lines",
   "note": {"text": "$y=mx+c$: gradient $m$, $y$-intercept $c$. Rearrange $ax+by=c$ into this form to read them off. Through $(x_1, y_1)$ with gradient $m$: $y-y_1=m(x-x_1)$."},
   "examples": [{"q": "Find the equation of the line through $(2, 1)$ and $(4, 9)$.",
     "rows": [["m=\\dfrac{9-1}{4-2}=4", ""], ["y-1=4(x-2)", "use one of the points"], ["y=4x-7", ""]]}],
   "qs": [
    {"stem": "Find the gradient and $y$-intercept of", "calc": False, "hint": "Make $y$ the subject first. Then the number in front of $x$ is the gradient and the number on its own is the intercept.",
     "parts": [
      {"l": "a", "q": "$y=7-4x$", **mc("-4", "7", "-4;\\ 7")},
      {"l": "b", "q": "$5x+4y=8$", **mc("-5/4", "2", "-\\tfrac54;\\ 2")},
      {"l": "c", "q": "$2y=3x+1$", **mc("3/2", "1/2", "\\tfrac32;\\ \\tfrac12")}]},
    {"stem": "Find the equation of the line", "calc": False, "web": EQ, "hint": "Find the gradient first (if it isn't given), then use $y-y_1=m(x-x_1)$ with one of the points.",
     "parts": [
      {"l": "a", "q": "with gradient 3 through $(2, 5)$", "t": "eqn", "a": "y=3x-1", "show": "y=3x-1"},
      {"l": "b", "q": "through $(1, 4)$ and $(3, 10)$", "t": "eqn", "a": "y=3x+1", "show": "y=3x+1"},
      {"l": "c", "q": "through $(-2, 3)$ and $(4, 0)$", "t": "eqn", "a": "x+2y=4", "show": "x+2y=4"},
      {"l": "d", "q": "through $(5, -2)$, parallel to the $x$-axis", "t": "line", "a": "y=-2", "show": "y=-2"}]},
    {"stem": "Find the equation of the line shown.", "calc": False, "fig": img('18-q5', 'Straight line through (0, 2) and (2, −1)', 220),
     "hint": "Read the $y$-intercept, then find the gradient from two points on the line, e.g. $(0, 2)$ and $(2, -1)$.",
     "parts": [{"l": "", "q": "", "t": "eqn", "a": "y=-3x/2+2", "show": "y=-\\tfrac32x+2", "web": "Type it like y = -3/2x + 2."}]},
    {"stem": None, "calc": False, "hint": "Find $y$ when $x=0$ and when $x=4$, then join the points.",
     "parts": [{"l": "", "q": "Complete a table of values and draw the graph of $3x+2y=12$ for $0\\leqslant x\\leqslant4$.", "t": "graph", "g": "q6", "show": "\\text{passes through }(0,\\ 6)\\text{ and }(4,\\ 0)"}]}]},
  {"id": "perpendicular", "tab": "Parallel and perpendicular", "title": "Parallel and perpendicular lines",
   "note": {"text": "Parallel lines have equal gradients. Perpendicular gradients multiply to $-1$: if one gradient is $m$, the other is $-\\dfrac1m$. "
                    "The perpendicular bisector of $AB$ passes through the midpoint of $AB$ and is perpendicular to it."},
   "examples": [{"q": "Find the line perpendicular to $y=3x+2$ through $(6, 1)$.",
     "rows": [["m=-\\tfrac13", "negative reciprocal of 3"], ["y-1=-\\tfrac13(x-6)", ""], ["y=-\\tfrac13x+3", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "A parallel line has the same gradient, 4.",
     "parts": [{"l": "", "q": "Find the equation of the line parallel to $y=4x-1$ that passes through $(2, 5)$.", "t": "eqn", "a": "y=4x-3", "show": "y=4x-3", "web": EQ}]},
    {"stem": None, "calc": False, "web": EQ, "hint": "Turn the gradient upside down and change its sign. For (c), find the midpoint and the gradient of the segment first.",
     "parts": [
      {"l": "a", "q": "Find the gradient of a line perpendicular to $2y=3x+1$.", "t": "num", "a": "-2/3", "show": "-\\tfrac23"},
      {"l": "b", "q": "Find the equation of the line perpendicular to $y=-2x+5$ that passes through $(4, 1)$.", "t": "eqn", "a": "y=x/2-1", "show": "y=\\tfrac12x-1"},
      {"l": "c", "q": "Find the equation of the perpendicular bisector of the line joining $(-4, 1)$ and $(2, 5)$.", "t": "eqn", "a": "3x+2y=3", "show": "3x+2y=3",
       "hint": "The midpoint is $(-1, 3)$ and the segment's gradient is $\\tfrac23$, so the bisector's gradient is $-\\tfrac32$."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "$A$ is $(-1, 2)$, $B$ is $(5, 4)$ and $C$ is $(3, 10)$.", "calc": False, "hint": "Gradient of $BC=\\tfrac{10-4}{3-5}=-3$. The area is $\\tfrac12\\times AB\\times BC$, because the angle at $B$ is a right angle.",
     "parts": [
      {"l": "a", "q": "Find the gradient of $AB$.", "t": "num", "a": "1/3", "show": "\\tfrac13", "marks": 1},
      {"l": "b", "q": "Show that $BC$ is perpendicular to $AB$.", "t": "self", "show": "The gradient of $BC$ is $\\tfrac{10-4}{3-5}=-3$, and $\\tfrac13\\times(-3)=-1$, so they are perpendicular.", "marks": 2},
      {"l": "c", "q": "Find the equation of $BC$.", "t": "eqn", "a": "y=-3x+19", "show": "y=-3x+19", "marks": 2, "web": EQ},
      {"l": "d", "q": "Find the length of $AB$, giving your answer as a surd in its simplest form.", "t": "num", "a": "2sqrt(10)", "exact": True, "form": surd(2, 10), "show": "2\\sqrt{10}", "marks": 2},
      {"l": "e", "q": "Find the area of triangle $ABC$.", "t": "num", "a": "20", "show": "\\tfrac12\\times\\sqrt{40}\\times\\sqrt{40}=20", "marks": 2}]},
    {"stem": "The line $3x+4y=24$ meets the $x$-axis at $P$ and the $y$-axis at $Q$.", "calc": False, "hint": "On the $x$-axis $y=0$; on the $y$-axis $x=0$. The gradient of $PQ$ is $-\\tfrac34$.",
     "parts": [
      {"l": "a", "q": "Find the coordinates of $P$ and $Q$.", "t": "fill", "pieces": [{"tex": "P("}, {"s": 0}, {"tex": ","}, {"s": 1}, {"tex": ")\\qquad Q("}, {"s": 2}, {"tex": ","}, {"s": 3}, {"tex": ")"}],
       "slots": [{"a": "8"}, {"a": "0"}, {"a": "0"}, {"a": "6"}], "show": "P(8,\\ 0),\\ Q(0,\\ 6)", "marks": 2},
      {"l": "b", "q": "Find the length of $PQ$.", "t": "num", "a": "10", "show": "10", "marks": 1},
      {"l": "c", "q": "Find the coordinates of the midpoint of $PQ$.", "t": "point", "a": "(4, 3)", "show": "(4,\\ 3)", "marks": 1, "web": PT},
      {"l": "d", "q": "Find the equation of the perpendicular bisector of $PQ$.", "t": "eqn", "a": "3y=4x-7", "show": "3y=4x-7", "marks": 3, "web": EQ}]},
    {"stem": None, "calc": False, "hint": "Substitute $y=2x-3$ into $x+3y=12$.",
     "parts": [{"l": "", "q": "Find the coordinates of the point where the lines $y=2x-3$ and $x+3y=12$ meet.", "t": "point", "a": "(3, 3)", "show": "(3,\\ 3)", "marks": 3, "web": PT}]}]}]},
# ================================================================ 19
{
 "id": "19", "file": "booklets/19-geometrical-terms-constructions-and-bearings.js", "pdf": "pdfs/0580-19-geometrical-terms-constructions-and-bearings.pdf", "name": "Geometrical terms, constructions and bearings",
 "keys": ["x2", "sqrt", "frac", "br"],
 "sections": [
  {"id": "vocabulary", "tab": "Vocabulary", "title": "Vocabulary",
   "note": {"text": "Learn the names of triangles, quadrilaterals, polygons (up to decagon), solids (including frustum) and parts of a circle. "
                    "Angles: acute (less than 90°), obtuse (between 90° and 180°), reflex (between 180° and 360°)."},
   "examples": [{"q": "What is the difference between a sector and a segment?",
     "rows": [["\\text{sector: between two radii and an arc}", "a slice of pizza"], ["\\text{segment: between a chord and an arc}", "the part cut off by a straight line"]]}],
   "qs": [
    {"stem": "Write down the mathematical name for", "calc": False, "hint": "Think about the definitions in the key ideas box.",
     "parts": [
      {"l": "a", "q": "a quadrilateral with exactly one pair of parallel sides", **choice(["Parallelogram", "Trapezium", "Kite", "Rhombus"], 1)},
      {"l": "b", "q": "a polygon with 10 sides", **choice(["Octagon", "Nonagon", "Decagon", "Dodecagon"], 2)},
      {"l": "c", "q": "an angle between 180° and 360°", **choice(["Obtuse", "Reflex", "Acute", "Straight"], 1)},
      {"l": "d", "q": "a triangle with no equal sides", **choice(["Isosceles", "Equilateral", "Scalene", "Right-angled"], 2)},
      {"l": "e", "q": "the part of a cone left when the top is cut off parallel to the base", **choice(["Prism", "Pyramid", "Frustum", "Cylinder"], 2)},
      {"l": "f", "q": "a straight line that touches a circle at exactly one point", **choice(["Chord", "Tangent", "Radius", "Diameter"], 1)},
      {"l": "g", "q": "the region between a chord and an arc", **choice(["Sector", "Segment", "Semicircle", "Annulus"], 1)},
      {"l": "h", "q": "the region between two radii and an arc", **choice(["Sector", "Segment", "Chord", "Arc"], 0)}]}]},
  {"id": "symmetry", "tab": "Symmetry", "title": "Symmetry",
   "note": {"text": "Order of rotational symmetry: the number of times a shape fits onto itself in one full turn. Solids have planes of symmetry and axes of rotational symmetry."},
   "examples": [{"q": "Find the lines of symmetry and the order of rotational symmetry of an equilateral triangle.",
     "rows": [["3\\text{ lines}", "one through each vertex"], ["\\text{order }3", "it fits onto itself 3 times in a full turn"]]}],
   "qs": [
    {"stem": "Write down the number of lines of symmetry and the order of rotational symmetry of", "calc": False, "hint": "Sketch each shape. Order 1 means it only fits onto itself once in a full turn (no rotational symmetry).",
     "parts": [
      {"l": "a", "q": "a rectangle", **sym(2, 2)},
      {"l": "b", "q": "a rhombus", **sym(2, 2)},
      {"l": "c", "q": "a kite", **sym(1, 1)},
      {"l": "d", "q": "a regular hexagon", **sym(6, 6)},
      {"l": "e", "q": "a parallelogram", **sym(0, 2)},
      {"l": "f", "q": "an isosceles trapezium", **sym(1, 1)}]},
    {"stem": None, "calc": False, "hint": "A plane of symmetry cuts a solid into two mirror-image halves.",
     "parts": [
      {"l": "a", "q": "How many planes of symmetry does a cuboid with no square faces have?", "t": "num", "a": "3", "show": "3"},
      {"l": "b", "q": "How many planes of symmetry does a square-based pyramid have?", "t": "num", "a": "4", "show": "4"},
      {"l": "c", "q": "A prism has a cross-section that is an equilateral triangle. Write down the order of rotational symmetry about the axis through the centres of its ends.", "t": "num", "a": "3", "show": "3"}]}]},
  {"id": "constructions", "tab": "Constructions and nets", "title": "Constructions and nets",
   "note": {"text": "Use a ruler and compasses only, and leave your construction arcs showing. To construct a triangle from three sides, draw one side, then draw arcs from each end with the other two lengths."},
   "examples": [{"q": "How do you construct a triangle with sides 5 cm, 4 cm and 3 cm?",
     "rows": [["\\text{draw }AB=5\\text{ cm}", "the longest side as the base"], ["\\text{arc radius 4 cm from }A,\\ \\text{arc radius 3 cm from }B", "compasses"], ["\\text{join }A\\text{ and }B\\text{ to where the arcs cross}", "leave the arcs showing"]]}],
   "qs": [
    {"stem": "Using a ruler and compasses only, construct triangle $ABC$ with $AB=8$ cm, $BC=6$ cm and $AC=7$ cm.", "calc": False,
     "hint": "Draw $AB$, then arcs of 7 cm from $A$ and 6 cm from $B$. Measure angle $ABC$ with a protractor.",
     "parts": [
      {"l": "", "q": "Construct the triangle.", "t": "self", "show": "$AB=8$ cm with arcs of radius 7 cm from $A$ and 6 cm from $B$, meeting at $C$. The arcs are left showing."},
      {"l": "", "q": "Measure angle $ABC$.", "t": "num", "a": "58", "within": 2, "show": "\\approx58^\\circ", "chk": degrees(acos((64 + 36 - 49) / 96)), "tol": 0.2}]},
    {"stem": None, "calc": False, "hint": "A cuboid has three pairs of equal rectangles: $5\\times3$, $5\\times2$ and $3\\times2$.",
     "parts": [
      {"l": "a", "q": "Sketch a net of a cuboid measuring 5 cm by 3 cm by 2 cm.", "t": "self", "show": "Six rectangles that fold into the cuboid: two $5\\times3$, two $5\\times2$ and two $3\\times2$."},
      {"l": "b", "q": "Use your net to find the surface area of the cuboid, in cm².", "t": "num", "a": "62", "show": "62\\text{ cm}^2", "chk": 2 * (15 + 10 + 6)}]}]},
  {"id": "bearings", "tab": "Scale drawings and bearings", "title": "Scale drawings and bearings",
   "note": {"text": "Bearings are measured clockwise from north and written with three figures, e.g. 065°. The back bearing (the bearing of $A$ from $B$) differs by 180°."},
   "examples": [{"q": "The bearing of $Q$ from $P$ is 230°. Find the bearing of $P$ from $Q$.",
     "rows": [["230-180=050^\\circ", "subtract 180 because 230 is more than 180"]]}],
   "qs": [
    {"stem": "A plan uses a scale of $1:200$.", "calc": False, "hint": "1 cm on the plan is 200 cm = 2 m in real life.",
     "parts": [
      {"l": "a", "q": "A wall is 8.4 m long. Find its length on the plan, in cm.", "t": "num", "a": "4.2", "show": "4.2\\text{ cm}"},
      {"l": "b", "q": "A length on the plan is 6.5 cm. Find the real length, in m.", "t": "num", "a": "13", "show": "13\\text{ m}"}]},
    {"stem": None, "calc": False, "web": "Type the bearing without the ° sign, e.g. 065.", "hint": "Add 180° if the bearing is less than 180°; subtract 180° if it is more.",
     "parts": [
      {"l": "a", "q": "The bearing of $B$ from $A$ is 065°. Find the bearing of $A$ from $B$.", "t": "num", "a": "245", "show": "245^\\circ"},
      {"l": "b", "q": "The bearing of $P$ from $Q$ is 310°. Find the bearing of $Q$ from $P$.", "t": "num", "a": "130", "show": "130^\\circ"},
      {"l": "c", "q": "$B$ is due south of $A$. Write down the bearing of $B$ from $A$.", "t": "num", "a": "180", "show": "180^\\circ"}]},
    {"stem": "A boat sails 5 km due east and then 5 km due south.", "calc": True, "hint": "It is a right-angled isosceles triangle, so the angle is 45° south of east.",
     "parts": [{"l": "", "q": "Find the bearing of its final position from its starting point, and the distance from its start.", "t": "fill",
                "pieces": [{"tex": "\\text{bearing}"}, {"s": 0}, {"tex": "^\\circ\\qquad\\text{distance}"}, {"s": 1}, {"tex": "\\text{ km}"}],
                "slots": [{"a": "135"}, {"a": "7.07", "approx": True}], "show": "135^\\circ;\\ 5\\sqrt2\\approx7.07\\text{ km}", "chk": [135, 5 * sqrt(2)], "tol": 0.005}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "Town $B$ is 40 km from town $A$ on a bearing of 070°. Town $C$ is 30 km from $B$ on a bearing of 160°.", "calc": True,
     "hint": "The bearing of $A$ from $B$ is 250°. Then use Pythagoras for $AC$, and $\\tan^{-1}\\tfrac{30}{40}$ for angle $BAC$.",
     "parts": [
      {"l": "a", "q": "Show that angle $ABC=90°$.", "t": "self", "show": "The bearing of $A$ from $B$ is $070°+180°=250°$, and $250°-160°=90°$.", "marks": 2},
      {"l": "b", "q": "Find the distance $AC$, in km.", "t": "num", "a": "50", "show": "50\\text{ km}", "marks": 2},
      {"l": "c", "q": "Find the bearing of $C$ from $A$.", "t": "num", "a": "106.9", "show": "070^\\circ+36.9^\\circ=106.9^\\circ", "marks": 3, "chk": 70 + degrees(atan(30 / 40)), "tol": 0.05}]},
    {"stem": "A map is drawn to a scale of $1:25\\,000$.", "calc": True, "hint": "1 cm on the map is 25 000 cm = 0.25 km. For areas, 1 cm² on the map is $0.25^2$ km².",
     "parts": [
      {"l": "a", "q": "Two villages are 8.6 cm apart on the map. Find the real distance in kilometres.", "t": "num", "a": "2.15", "show": "2.15\\text{ km}", "marks": 2, "chk": 8.6 * 0.25},
      {"l": "b", "q": "A lake has an area of 12 cm² on the map. Find its real area in km².", "t": "num", "a": "0.75", "show": "0.75\\text{ km}^2", "marks": 3, "chk": 12 * 0.25 ** 2}]},
    {"stem": "A regular polygon has rotational symmetry of order 8.", "calc": False, "hint": "A regular polygon with $n$ sides has order $n$ and $n$ lines of symmetry. Exterior angle $=360°\\div n$.",
     "parts": [
      {"l": "a", "q": "Write down the name of the polygon.", **choice(["Hexagon", "Octagon", "Decagon", "Nonagon"], 1), "marks": 1},
      {"l": "b", "q": "Write down the number of lines of symmetry.", "t": "num", "a": "8", "show": "8", "marks": 1},
      {"l": "c", "q": "Find the size of one exterior angle.", "t": "num", "a": "45", "show": "45^\\circ", "marks": 1}]}]}]},
]
