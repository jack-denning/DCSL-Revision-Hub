r"""0580 Extended booklets 27-28, from the department's revision PDFs."""
from math import sqrt, atan, degrees as D
from common import choice, img

DEG = "Type the angle without the ° sign."
PT = "Type coordinates like (-2, 3)."
PTS = "Type the vertices like (2, 1), (4, 1), (4, 3)."
TYPES = ["Translation", "Reflection", "Rotation", "Enlargement"]


def num(a, show, chk, tol=0.05, **k):
    return {"t": "num", "a": a, "show": show, "chk": chk, "tol": tol, **k}


def kind(i, label="Which transformation?"):
    return {"l": "", "q": label, **choice(TYPES, i)}


def vector(a, b):
    return {"l": "", "q": "Write down the column vector.", "t": "fill",
            "pieces": [{"tex": "\\begin{pmatrix}"}, {"s": 0}, {"tex": "\\\\"}, {"s": 1}, {"tex": "\\end{pmatrix}"}],
            "slots": [{"a": str(a)}, {"a": str(b)}], "show": f"\\begin{{pmatrix}}{a}\\\\{b}\\end{{pmatrix}}"}


def mirror(eq, show):
    return {"l": "", "q": "Write down the equation of the mirror line.", "t": "line", "a": eq, "show": show, "web": "Type it like y = 0 or x = 2."}


def rotation(angle, direction, cx, cy):
    return [{"l": "", "q": "Angle and direction:", **choice(["90° clockwise", "90° anticlockwise", "180°"], ["90 c", "90 a", "180"].index(f"{angle} {direction}".strip()),
                                                               f"{angle}^\\circ\\text{{ {'clockwise' if direction == 'c' else 'anticlockwise' if direction == 'a' else ''}}}")},
            {"l": "", "q": "Centre of rotation:", "t": "point", "a": f"({cx}, {cy})", "show": f"({cx},\\ {cy})", "web": PT}]


def enlargement(k, cx, cy, kshow=None):
    return {"l": "", "q": "Scale factor and centre:", "t": "fill",
            "pieces": [{"tex": "\\text{scale factor }"}, {"s": 0}, {"tex": "\\qquad\\text{centre }("}, {"s": 1}, {"tex": ","}, {"s": 2}, {"tex": ")"}],
            "slots": [{"a": str(k)}, {"a": str(cx)}, {"a": str(cy)}], "show": f"\\text{{scale factor }}{kshow or k},\\ \\text{{centre }}({cx},\\ {cy})"}


BOOKLETS = [
# ================================================================ 27
{
 "id": "27", "file": "booklets/27-pythagoras-and-trigonometry-in-3d.js", "pdf": "pdfs/0580-27-pythagoras-and-trigonometry-in-3d.pdf", "name": "Pythagoras and trigonometry in 3D",
 "keys": ["x2", "sqrt", "frac", "br"],
 "sections": [
  {"id": "lengths", "tab": "Lengths in 3D", "title": "Lengths in 3D",
   "note": {"text": "Find a right-angled triangle that contains the length you need. The diagonal of a cuboid is $\\sqrt{a^2+b^2+c^2}$."},
   "examples": [{"q": "A cuboid measures 2 cm by 3 cm by 6 cm. Find the length of its diagonal.",
     "rows": [["\\sqrt{2^2+3^2+6^2}=\\sqrt{49}", "Pythagoras in three dimensions"], ["=7\\text{ cm}", ""]]}],
   "qs": [
    {"stem": "The diagram shows a cuboid $ABCDEFGH$ with $AB=8$ cm, $BC=6$ cm and $CG=5$ cm. Find", "calc": True, "fig": img('27-q1', 'Cuboid ABCDEFGH with diagonal AG', 230),
     "hint": "$AC$ is on the base: $\\sqrt{8^2+6^2}$. Triangle $ACG$ has a right angle at $C$, so $AG=\\sqrt{AC^2+CG^2}$ and $\\tan(GAC)=\\tfrac{CG}{AC}$.",
     "parts": [
      {"l": "a", "q": "$AC$, in cm", "t": "num", "a": "10", "show": "10\\text{ cm}"},
      {"l": "b", "q": "$AG$, in cm", **num("11.2", "\\sqrt{125}=11.2\\text{ cm}", sqrt(125))},
      {"l": "c", "q": "the angle between $AG$ and the base $ABCD$", **num("26.6", "\\tan^{-1}\\tfrac5{10}=26.6^\\circ", D(atan(0.5))), "web": DEG}]},
    {"stem": None, "calc": True, "hint": "$\\sqrt{4^2+3^2+12^2}$.",
     "parts": [{"l": "", "q": "A cuboid measures 4 cm by 3 cm by 12 cm. Find the length of its longest diagonal, in cm.", "t": "num", "a": "13", "show": "13\\text{ cm}"}]}]},
  {"id": "angles", "tab": "Lines and planes", "title": "Angles between lines and planes",
   "note": {"text": "Drop a perpendicular from the top of the line to the plane. The angle is between the line and its projection on the plane. Draw the right-angled triangle on its own before you calculate."},
   "examples": [{"q": "A pole 4 m tall stands at a corner of a field. A point $P$ on the ground is 9 m from the foot of the pole. Find the angle between the line from $P$ to the top and the ground.",
     "rows": [["\\tan\\theta=\\dfrac49", "opposite = height, adjacent = distance along the ground"], ["\\theta=24.0^\\circ", ""]]}],
   "qs": [
    {"stem": "$VABCD$ is a pyramid with a square base of side 10 cm. $V$ is directly above the centre $M$ of the base, and $VM=12$ cm. Find", "calc": True,
     "fig": img('27-q3', 'Square-based pyramid VABCD with V above the centre M', 220),
     "hint": "$AM$ is half of $AC$. Triangle $VMA$ has a right angle at $M$. For (d), use the midpoint of $AB$: it is 5 cm from $M$.",
     "parts": [
      {"l": "a", "q": "$AC$, in cm", **num("14.1", "14.1\\text{ cm}", sqrt(200))},
      {"l": "b", "q": "$VA$, in cm", **num("13.9", "\\sqrt{144+50}=13.9\\text{ cm}", sqrt(194))},
      {"l": "c", "q": "the angle between $VA$ and the base", **num("59.5", "\\tan^{-1}\\tfrac{12}{\\sqrt{50}}=59.5^\\circ", D(atan(12 / sqrt(50)))), "web": DEG},
      {"l": "d", "q": "the angle between the face $VAB$ and the base", **num("67.4", "\\tan^{-1}\\tfrac{12}5=67.4^\\circ", D(atan(12 / 5))), "web": DEG}]},
    {"stem": "A cube has edges of length 6 cm.", "calc": True, "hint": "The diagonal of the base is $6\\sqrt2$. Then the cube's diagonal makes a right-angled triangle with it and a vertical edge.",
     "parts": [
      {"l": "a", "q": "Find the exact length of a diagonal of the cube.", "t": "num", "a": "6sqrt(3)", "exact": True, "show": "6\\sqrt3\\text{ cm}", "web": "Type a root like 6sqrt3."},
      {"l": "b", "q": "Find the angle between a diagonal of the cube and its base.", **num("35.3", "\\tan^{-1}\\tfrac{6}{6\\sqrt2}=35.3^\\circ", D(atan(1 / sqrt(2)))), "web": DEG}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "The diagram shows a wedge. $ABCD$ is a horizontal rectangle with $AB=12$ cm and $BC=5$ cm. $CDEF$ is a vertical rectangle with $CF=4$ cm.", "calc": True,
     "fig": img('27-q5', 'Wedge with horizontal base ABCD and vertical face CDEF', 230), "hint": "$AC=\\sqrt{12^2+5^2}=13$. Triangle $ACF$ has a right angle at $C$.",
     "parts": [
      {"l": "a", "q": "Find $AF$, in cm.", **num("13.6", "AC=13;\\ AF=\\sqrt{185}=13.6\\text{ cm}", sqrt(185)), "marks": 3},
      {"l": "b", "q": "Find the angle between $AF$ and the base $ABCD$.", **num("17.1", "\\tan^{-1}\\tfrac4{13}=17.1^\\circ", D(atan(4 / 13))), "marks": 3, "web": DEG}]},
    {"stem": "A vertical pole $PQ$ stands with its foot $P$ on horizontal ground. $PQ=15$ m. Point $A$ is 20 m due south of $P$, and point $B$ is 30 m due east of $P$.", "calc": True,
     "hint": "(a) $\\tan=\\tfrac{15}{20}$. (b) Angle $APB=90^\\circ$. (c) $M$ is 15 m east and 10 m south of $P$, so $PM=\\sqrt{15^2+10^2}$.",
     "parts": [
      {"l": "a", "q": "Find the angle of elevation of $Q$ from $A$.", **num("36.9", "36.9^\\circ", D(atan(15 / 20))), "marks": 2, "web": DEG},
      {"l": "b", "q": "Find the distance $AB$, in m.", **num("36.1", "36.1\\text{ m}", sqrt(1300)), "marks": 2},
      {"l": "c", "q": "$M$ is the midpoint of $AB$. Find the angle of elevation of $Q$ from $M$.", **num("39.8", "PM=\\sqrt{325}=18.0\\text{ m};\\ 39.8^\\circ", D(atan(15 / sqrt(325)))), "marks": 3, "web": DEG}]},
    {"stem": "A room is a cuboid 5 m long, 4 m wide and 3 m high. A string runs from one corner of the floor to the opposite corner of the ceiling.", "calc": True,
     "hint": "The floor diagonal is $\\sqrt{5^2+4^2}=\\sqrt{41}$. The string is the hypotenuse with the 3 m height.",
     "parts": [
      {"l": "a", "q": "Find the length of the string, in m.", **num("7.07", "\\sqrt{50}=7.07\\text{ m}", sqrt(50), 0.005), "marks": 3},
      {"l": "b", "q": "Find the angle between the string and the floor.", **num("25.1", "\\tan^{-1}\\tfrac3{\\sqrt{41}}=25.1^\\circ", D(atan(3 / sqrt(41)))), "marks": 2, "web": DEG}]}]}]},
# ================================================================ 28
{
 "id": "28", "file": "booklets/28-transformations.js", "pdf": "pdfs/0580-28-transformations.pdf", "name": "Transformations",
 "keys": ["frac", "br"],
 "sections": [
  {"id": "describing", "tab": "Describing", "title": "Describing transformations",
   "note": {"text": "Reflection: give the mirror line. Rotation: give the centre, angle and direction. Enlargement: give the centre and scale factor. Translation: give the column vector. "
                    "A single transformation means one of these only."},
   "examples": [{"q": "Triangle $P$ has a vertex at $(1, 2)$. Its image $Q$ has the matching vertex at $(4, -1)$ and is the same way round. Describe the transformation.",
     "rows": [["4-1=3,\\quad -1-2=-3", "same size and orientation: a translation"], ["\\text{translation by }\\begin{pmatrix}3\\\\-3\\end{pmatrix}", ""]]}],
   "qs": [
    {"stem": "Describe fully the single transformation that maps triangle $A$ onto", "calc": False, "fig": img('28-q1', 'Grid with triangles A, B, C, D and E', 340),
     "hint": "Same size and same way round: translation. Flipped: reflection. Turned: rotation. Different size: enlargement. Match a vertex of $A$ with the same vertex of the image.",
     "parts": [
      {"l": "a", "q": "triangle $B$", **choice(TYPES, 0)},
      {**vector(-5, 2), "l": "a"},
      {"l": "b", "q": "triangle $C$", **choice(TYPES, 1)},
      {**mirror("y=0", "\\text{the }x\\text{-axis }(y=0)"), "l": "b"},
      {"l": "c", "q": "triangle $D$", **choice(TYPES, 2)},
      *[{**p, "l": "c"} for p in rotation(90, "a", 0, 0)],
      {"l": "d", "q": "triangle $E$", **choice(TYPES, 3)},
      {**enlargement(2, 0, 0), "l": "d"}]}]},
  {"id": "images", "tab": "Images", "title": "Images of points and shapes",
   "note": {"text": "Reflection in $y=x$: $(a, b)\\to(b, a)$. Rotation 90° clockwise about $O$: $(a, b)\\to(b, -a)$. Rotation 180° about $O$: $(a, b)\\to(-a, -b)$. "
                    "Enlargement, scale factor $k$, centre $O$: $(a, b)\\to(ka, kb)$. For another centre, work with the position relative to the centre."},
   "examples": [{"q": "Find the image of $(5, 1)$ after an enlargement with scale factor 2, centre $(3, 0)$.",
     "rows": [["(5,1)-(3,0)=(2,\\ 1)", "position relative to the centre"], ["2\\times(2,\\ 1)=(4,\\ 2)", "multiply by the scale factor"], ["(3,0)+(4,2)=(7,\\ 2)", "add the centre back on"]]}],
   "qs": [
    {"stem": "Find the image of the point $(3, -2)$ after", "calc": False, "web": PT, "hint": "Use the rules in the box. For a centre other than $(0, 0)$, work relative to the centre, then add it back.",
     "parts": [
      {"l": "a", "q": "reflection in $y=x$", "t": "point", "a": "(-2, 3)", "show": "(-2,\\ 3)"},
      {"l": "b", "q": "rotation 90° clockwise about $(0, 0)$", "t": "point", "a": "(-2, -3)", "show": "(-2,\\ -3)"},
      {"l": "c", "q": "rotation 180° about $(1, 1)$", "t": "point", "a": "(-1, 4)", "show": "(-1,\\ 4)"},
      {"l": "d", "q": "enlargement, scale factor $-2$, centre $(0, 0)$", "t": "point", "a": "(-6, 4)", "show": "(-6,\\ 4)"},
      {"l": "e", "q": "translation by $\\begin{pmatrix}-4\\\\5\\end{pmatrix}$", "t": "point", "a": "(-1, 3)", "show": "(-1,\\ 3)"},
      {"l": "f", "q": "reflection in the line $x=1$", "t": "point", "a": "(-1, -2)", "show": "(-1,\\ -2)"}]},
    {"stem": None, "calc": False, "web": PTS, "hint": "(a) Multiply each coordinate by $\\tfrac12$. (b) Find each vertex relative to $(1, 0)$, multiply by $-1$, then add $(1, 0)$ back.",
     "parts": [
      {"l": "a", "q": "Triangle $P$ has vertices $(4, 2)$, $(8, 2)$ and $(8, 6)$. Find the vertices of its image after an enlargement with scale factor $\\tfrac12$, centre $(0, 0)$.", "t": "points", "a": ["(2, 1)", "(4, 1)", "(4, 3)"],
       "show": "(2,\\ 1),\\ (4,\\ 1),\\ (4,\\ 3)"},
      {"l": "b", "q": "Triangle $Q$ has vertices $(2, 1)$, $(4, 1)$ and $(4, 2)$. Find the vertices of its image after an enlargement with scale factor $-1$, centre $(1, 0)$.", "t": "points", "a": ["(0, -1)", "(-2, -1)", "(-2, -2)"],
       "show": "(0,\\ -1),\\ (-2,\\ -1),\\ (-2,\\ -2)"}]},
    {"stem": "A shape is reflected in the $y$-axis, and the image is then reflected in the $x$-axis.", "calc": False, "hint": "Follow a point: $(2, 1)\\to(-2, 1)\\to(-2, -1)$.",
     "parts": [{"l": "", "q": "Describe the single transformation that is equivalent to these two reflections.",
                **choice(["Reflection in y = x", "Rotation 90° clockwise about (0, 0)", "Rotation 180° about (0, 0)", "Translation"], 2, "\\text{rotation }180^\\circ\\text{ about }(0,\\ 0)")}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": None, "calc": False, "fig": img('28-q5', 'Grid with triangles T, U and V', 280),
     "hint": "(a) $U$ is smaller and upside down on the other side of the origin: a negative scale factor. (b) Try a quarter turn: which point stays fixed? (c) Swap the coordinates of each vertex of $T$.",
     "parts": [
      {"l": "a", "q": "Describe fully the single transformation that maps triangle $T$ onto triangle $U$.", **choice(TYPES, 3), "marks": 3},
      {**enlargement("-1/2", 0, 0, "-\\tfrac12"), "l": "a"},
      {"l": "b", "q": "Describe fully the single transformation that maps triangle $T$ onto triangle $V$.", **choice(TYPES, 2), "marks": 3},
      *[{**p, "l": "b"} for p in rotation(90, "c", 1, 0)],
      {"l": "c", "q": "Draw the image of triangle $T$ after a reflection in the line $y=x$, and write down its vertices.", "t": "points", "a": ["(2, 2)", "(2, 6)", "(4, 6)"],
       "show": "(2,\\ 2),\\ (2,\\ 6),\\ (4,\\ 6)", "marks": 2, "web": PTS}]},
    {"stem": "$M$ is a reflection in the line $y=-x$. $R$ is a rotation of 90° anticlockwise about $(0, 0)$. The point $P$ is $(2, 5)$.", "calc": False,
     "hint": "Reflection in $y=-x$: $(a, b)\\to(-b, -a)$. Rotation 90° anticlockwise: $(a, b)\\to(-b, a)$.",
     "parts": [
      {"l": "a", "q": "Find the image of $P$ under $M$.", "t": "point", "a": "(-5, -2)", "show": "(-5,\\ -2)", "marks": 1, "web": PT},
      {"l": "b", "q": "Find the image of $P$ under $M$ followed by $R$.", "t": "point", "a": "(2, -5)", "show": "(2,\\ -5)", "marks": 1},
      {"l": "c", "q": "Describe the single transformation equivalent to $M$ followed by $R$.",
       **choice(["Reflection in the x-axis", "Reflection in the y-axis", "Rotation 180° about (0, 0)", "Reflection in y = x"], 0, "\\text{reflection in the }x\\text{-axis}"), "marks": 2}]}]}]},
]
