r"""AA SL topic booklets 8-11 (Geometry and trigonometry), from the department's revision booklets
(same questions and numbering). Same format as specs_topics.py and specs_topics_4_7.py.

Angles in degrees are typed as numbers (a ° sign is ignored). Answers in radians use pi.
Trig graphs use 'xticks' to label the x-axis in multiples of π, and 'snap' to snap points to them.
A question's 'fig' is an SVG diagram shown under its stem.
Calculator instructions are for the TI-Nspire CX (non-CAS): write "enter", never "type".
"""
from math import sqrt, pi, sin, cos, tan, atan, asin, acos, degrees, radians, gcd

LIST = "Type all the answers, separated by commas."
PTS = "Type each point like (3, 4), separated by commas."
DEG = "Give your answer in degrees, to 3 s.f."
PI_LIST = "Type answers like pi/6, 5pi/6, separated by commas."
SIMPLE = "Right value. Now simplify it to a single term."

MODE = ("On the TI-Nspire CX, check the angle mode first: <b>on → Settings → Document Settings → Angle</b> (Degree for these questions). "
        "The <b>trig</b> key gives sin, cos, tan and their inverses.")
RMODE = "On the TI-Nspire CX, set the angle mode to Radian: <b>on → Settings → Document Settings → Angle</b>."
INTERSECT = "On the TI-Nspire CX: graph both sides in a Graphs page and use <b>menu → Analyze Graph → Intersection</b>."

PI_LAB = {1: "π", 2: "2π", 3: "3π", 4: "4π", 5: "5π", 6: "6π", 7: "7π", 8: "8π", 9: "9π", 10: "10π", 11: "11π"}


def pi_ticks(den, upto, start=1):
    """x-axis ticks at multiples of π/den, labelled like 2π/3."""
    out = []
    for k in range(start, upto + 1):
        g = gcd(k, den); n, d = k // g, den // g
        lab = PI_LAB[n] if n in PI_LAB else f"{n}π"
        out.append([k * pi / den, lab if d == 1 else f"{lab}/{d}"])
    return out


def fill(labels, answers, show):
    """Fill-in boxes, e.g. fill(['a', 'b'], ['3', '2'], 'a=3,\\ b=2') gives a = □, b = □."""
    pieces = []
    for i, lab in enumerate(labels):
        pieces.append({"tex": (",\\quad " if i else "") + lab})
        pieces.append({"s": i})
    return {"t": "fill", "pieces": pieces, "slots": [{"a": a} for a in answers], "show": show}


def xyz(a, b, c):
    """A 3D point (□, □, □)."""
    return {"t": "fill", "pieces": [{"tex": "("}, {"s": 0}, {"tex": ",\\ "}, {"s": 1}, {"tex": ",\\ "}, {"s": 2}, {"tex": ")"}],
            "slots": [{"a": a}, {"a": b}, {"a": c}], "show": f"({a},\\ {b},\\ {c})"}


CUBOID = ('<svg viewBox="0 0 330 230" role="img" aria-label="Cuboid ABCDEFGH">'
          '<g fill="none" stroke="currentColor" stroke-width="1.6">'
          '<path d="M40 190 H220 V90 H40 Z"/><path d="M40 90 L100 40 H280 L220 90 M220 190 L280 140 V40"/>'
          '<path d="M40 190 L100 140 H280 M100 140 V40" stroke-dasharray="5 4" stroke-width="1.2"/>'
          '<path d="M40 190 L280 40" stroke="#1f4e79" stroke-width="2.2"/></g>'
          '<g font-size="14"><text x="24" y="205">A</text><text x="222" y="207">B</text><text x="286" y="146">C</text><text x="102" y="156">D</text>'
          '<text x="24" y="90">E</text><text x="224" y="104">F</text><text x="286" y="38">G</text><text x="88" y="34">H</text>'
          '<text x="122" y="208">8 cm</text><text x="256" y="182">6 cm</text><text x="288" y="96">5 cm</text></g></svg>')

BOOKLETS = [
# ================================================================ Topic 8
{
 "id": "8", "file": "booklets/08-3d-geometry-trigonometry.js", "pdf": "pdfs/AA-SL-08-3d-geometry-and-right-angled-trigonometry.pdf",
 "name": "3D geometry and right-angled trigonometry",
 "keys": ["x2", "pow", "sqrt", "frac", "pi", "br", "pm"],
 "sections": [
  {"id": "distance", "tab": "Distance in 3D", "title": "Distance and midpoint in 3D",
   "note": {"text": "From the formula booklet:", "laws": ["d=\\sqrt{(x_1-x_2)^2+(y_1-y_2)^2+(z_1-z_2)^2}\\qquad \\text{midpoint }\\left(\\dfrac{x_1+x_2}{2},\\ \\dfrac{y_1+y_2}{2},\\ \\dfrac{z_1+z_2}{2}\\right)"]},
   "examples": [{"q": "$P$ is $(3,\\ -1,\\ 4)$ and $Q$ is $(-1,\\ 1,\\ 0)$. Find $PQ$ and the midpoint of $PQ$.",
     "rows": [["PQ=\\sqrt{4^2+(-2)^2+4^2}=\\sqrt{36}=6", "subtract each pair of coordinates, square and add"],
              ["\\left(\\tfrac{3+(-1)}{2},\\ \\tfrac{-1+1}{2},\\ \\tfrac{4+0}{2}\\right)=(1,\\ 0,\\ 2)", "average each coordinate"]]}],
   "qs": [
    {"stem": "$A$ is $(1,\\ -2,\\ 3)$ and $B$ is $(5,\\ 2,\\ 1)$.", "calc": False, "hint": "The differences are 4, 4 and $-2$. For the midpoint, average each coordinate.",
     "parts": [
      {"l": "", "q": "Find the distance $AB$.", "t": "num", "a": "6", "show": "6", "chk": sqrt(16 + 16 + 4)},
      {"l": "", "q": "Find the midpoint of $AB$.", **xyz("3", "0", "2")}]},
    {"stem": None, "calc": False, "hint": "$AB^2=(k-2)^2+4^2+4^2=36$, so $(k-2)^2=4$.",
     "parts": [{"l": "", "q": "$A$ is $(2,\\ 0,\\ -1)$ and $B$ is $(k,\\ 4,\\ 3)$. Given that $AB=6$, find the possible values of $k$.", "t": "list", "a": ["0", "4"],
                "show": "(k-2)^2=4;\\ k=0\\text{ or }4", "web": LIST}]}]},
  {"id": "volume", "tab": "Volume and area", "title": "Volume and surface area",
   "note": {"text": "Cone: $V=\\tfrac13\\pi r^2h$, curved area $\\pi rl$. Sphere: $V=\\tfrac43\\pi r^3$, $A=4\\pi r^2$. Pyramid: $V=\\tfrac13Ah$ (formula booklet). "
                    "A hemisphere's total surface area is $3\\pi r^2$. For a cone, the slant height is $l=\\sqrt{r^2+h^2}$."},
   "examples": [{"q": "A cone has radius 6 cm and height 8 cm. Find its volume and its total surface area.",
     "rows": [["V=\\tfrac13\\pi(6^2)(8)=96\\pi=302\\text{ cm}^3", ""],
              ["l=\\sqrt{6^2+8^2}=10", "slant height"],
              ["A=\\pi(6^2)+\\pi(6)(10)=96\\pi=302\\text{ cm}^2", "base + curved surface"]]}],
   "qs": [
    {"stem": "Find the volume and the total surface area of", "calc": True,
     "hint": "Use the formulas in the box. For the cone, find $l$ first. For the pyramid, each triangular face has height $\\sqrt{10^2+4^2}$.",
     "web": "Give answers to 3 s.f.",
     "parts": [
      {"l": "a", "q": "a cone with radius 5 cm and height 12 cm: volume", "t": "num", "a": "100pi", "show": "314\\text{ cm}^3", "chk": 314.159, "tol": 1e-3},
      {"l": "a", "q": "total surface area", "t": "num", "a": "90pi", "show": "283\\text{ cm}^2", "chk": 282.743, "tol": 1e-3},
      {"l": "b", "q": "a sphere with radius 4 cm: volume", "t": "num", "a": "256pi/3", "show": "268\\text{ cm}^3", "chk": 268.083, "tol": 1e-3},
      {"l": "b", "q": "surface area", "t": "num", "a": "64pi", "show": "201\\text{ cm}^2", "chk": 201.062, "tol": 1e-3},
      {"l": "c", "q": "a solid hemisphere with radius 6 cm: volume", "t": "num", "a": "144pi", "show": "452\\text{ cm}^3", "chk": 452.389, "tol": 1e-3},
      {"l": "c", "q": "total surface area", "t": "num", "a": "108pi", "show": "339\\text{ cm}^2", "chk": 339.292, "tol": 1e-3,
       "wrong": [{"v": "72pi", "msg": "That is only the curved surface. A solid hemisphere also has a flat circle: $2\\pi r^2+\\pi r^2$.", "sf": True}]},
      {"l": "d", "q": "a right pyramid with a square base of side 8 cm and height 10 cm: volume", "t": "num", "a": "640/3", "show": "213\\text{ cm}^3", "chk": 213.333, "tol": 1e-3},
      {"l": "d", "q": "total surface area", "t": "num", "a": "64+16sqrt(116)", "show": "236\\text{ cm}^2", "chk": 236.325, "tol": 1e-3}]},
    {"stem": "A solid is made of a cylinder of radius 3 cm and height 10 cm, with a cone of radius 3 cm and height 4 cm on top.", "calc": True,
     "hint": "Add the two volumes. The surface is the base circle, the curved side of the cylinder and the curved surface of the cone ($l=5$); the circle where they join is inside.",
     "parts": [
      {"l": "", "q": "Find its volume.", "t": "num", "a": "102pi", "show": "102\\pi=320\\text{ cm}^3", "chk": 320.442, "tol": 1e-3},
      {"l": "", "q": "Find its total surface area.", "t": "num", "a": "84pi", "show": "84\\pi=264\\text{ cm}^2", "chk": 263.894, "tol": 1e-3}]}]},
  {"id": "angles3d", "tab": "Angles in 3D", "title": "Angles in 3D",
   "note": {"text": "The angle between a line and a plane is the angle between the line and its projection onto the plane. Find a right-angled triangle that contains the angle.",
            "after": MODE},
   "examples": [{"q": "A cuboid has a base 4 cm by 3 cm and height 12 cm. Find the angle between the longest diagonal and the base.",
     "rows": [["\\text{base diagonal}=\\sqrt{4^2+3^2}=5", "the projection of the diagonal onto the base"],
              ["\\tan\\theta=\\dfrac{12}{5}", "the right-angled triangle has the height and the base diagonal"],
              ["\\theta=67.4^\\circ", ""]]}],
   "qs": [
    {"stem": "The cuboid $ABCDEFGH$ has $AB=8$ cm, $BC=6$ cm and $CG=5$ cm.", "fig": CUBOID, "calc": True,
     "hint": "First find $AC=\\sqrt{8^2+6^2}=10$. Then triangle $ACG$ has a right angle at $C$.",
     "parts": [
      {"l": "a", "q": "Find $AG$.", "t": "num", "a": "sqrt(125)", "show": "11.2\\text{ cm}"},
      {"l": "b", "q": "Find the angle between $AG$ and the base $ABCD$.", "t": "num", "a": "26.5651", "show": "\\tan\\theta=\\tfrac{5}{10};\\ 26.6^\\circ", "chk": degrees(atan(0.5)), "tol": 1e-3, "web": DEG}]},
    {"stem": None, "calc": True,
     "hint": "(a) The triangle has the height 12 and the radius 5. (b) The projection of $OB$ onto the $xy$-plane is $(4,\\ 3,\\ 0)$, of length 5; the height is 6.",
     "web": DEG,
     "parts": [
      {"l": "a", "q": "A cone has radius 5 cm and height 12 cm. Find the angle between a slant edge and the base.", "t": "num", "a": "67.3801", "show": "\\tan\\theta=\\tfrac{12}{5};\\ 67.4^\\circ", "chk": degrees(atan(2.4)), "tol": 1e-3},
      {"l": "b", "q": "$O$ is $(0,\\ 0,\\ 0)$ and $B$ is $(4,\\ 3,\\ 6)$. Find the angle between $OB$ and the $xy$-plane.", "t": "num", "a": "50.1944", "show": "\\tan\\theta=\\tfrac65;\\ 50.2^\\circ", "chk": degrees(atan(1.2)), "tol": 1e-3}]}]},
  {"id": "righttri", "tab": "Right-angled problems", "title": "Right-angled triangle problems",
   "note": {"text": "Draw a labelled diagram from the words. Angles of elevation and depression are measured from the horizontal. Bearings are measured clockwise from north and written with three figures.",
            "after": MODE},
   "examples": [{"q": "From a point 50 m from the foot of a building, the angle of elevation of the top is 32°. Find the height of the building.",
     "rows": [["\\tan32^\\circ=\\dfrac{h}{50}", "opposite and adjacent"],
              ["h=50\\tan32^\\circ=31.2\\text{ m}", ""]]}],
   "qs": [
    {"stem": None, "calc": True,
     "hint": "The angle of depression from the top equals the angle of elevation from the car. Find each distance from the foot of the tower with $\\dfrac{60}{\\tan\\theta}$, then subtract.",
     "parts": [{"l": "", "q": "From the top of a 60 m tower, the angle of depression of a car is 25°. A minute later the angle of depression is 40°. The car is driving straight towards the tower. How far has it travelled?",
                "t": "num", "a": "57.1652", "show": "128.7-71.5=57.2\\text{ m}", "chk": 60 / tan(radians(25)) - 60 / tan(radians(40)), "tol": 1e-3}]},
    {"stem": "A ship sails 8 km due north and then 5 km due east.", "calc": True,
     "hint": "Pythagoras for the distance. The bearing is the angle clockwise from north: $\\tan\\theta=\\tfrac58$.",
     "parts": [
      {"l": "", "q": "Find its distance from the start.", "t": "num", "a": "sqrt(89)", "show": "9.43\\text{ km}"},
      {"l": "", "q": "Find the bearing of its final position from the start.", "t": "num", "a": "32.0054", "show": "032^\\circ", "chk": degrees(atan(5 / 8)), "tol": 1e-3, "web": "Give the bearing in degrees."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 9–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": "A right cone has volume 300 cm³ and height 9 cm.", "calc": True,
     "hint": "$\\tfrac13\\pi r^2(9)=300$, so $r^2=\\dfrac{100}{\\pi}$. Then $l=\\sqrt{r^2+81}$ and the curved area is $\\pi rl$.",
     "parts": [
      {"l": "a", "q": "Find the radius.", "t": "num", "a": "sqrt(100/pi)", "show": "5.64\\text{ cm}", "marks": 2},
      {"l": "b", "q": "Find the curved surface area.", "t": "num", "a": "188.273", "show": "l=10.6;\\ 188\\text{ cm}^2", "marks": 3, "chk": 188.2735, "tol": 1e-3,
       "hint": "Use the unrounded radius from (a)."}]},
    {"stem": "$A$ is $(1,\\ 2,\\ 0)$, $B$ is $(5,\\ -1,\\ 0)$ and $C$ is $(5,\\ -1,\\ 6)$.", "calc": True,
     "hint": "$C$ is directly above $B$, so triangle $ABC$ has a right angle at $B$. The angle between $AC$ and the $xy$-plane is angle $CAB$.",
     "parts": [
      {"l": "a", "q": "Find $AB$.", "t": "num", "a": "5", "show": "5", "marks": 1},
      {"l": "a", "q": "Find $AC$.", "t": "num", "a": "sqrt(61)", "show": "\\sqrt{61}=7.81", "marks": 2},
      {"l": "b", "q": "Find the angle between $AC$ and the $xy$-plane.", "t": "num", "a": "50.1944", "show": "\\tan\\theta=\\tfrac65;\\ 50.2^\\circ", "marks": 2, "web": DEG}]},
    {"stem": "A grain silo is a cylinder of radius 4 m and height 10 m with a hemisphere of radius 4 m on top.", "calc": True,
     "hint": "Volume: cylinder + half a sphere. Outside surface: the curved side of the cylinder ($2\\pi rh$) + the curved hemisphere ($2\\pi r^2$). For (d), the ladder's foot is 3 m from the wall and its top is 10 m up.",
     "parts": [
      {"l": "a", "q": "Find the volume of the silo.", "t": "num", "a": "608pi/3", "show": "\\tfrac{608\\pi}{3}=637\\text{ m}^3", "marks": 3, "chk": 636.696, "tol": 1e-3},
      {"l": "b", "q": "Find the outside surface area, not including the base.", "t": "num", "a": "112pi", "show": "112\\pi=352\\text{ m}^2", "marks": 3, "chk": 351.858, "tol": 1e-3},
      {"l": "c", "q": "One litre of paint covers 12 m². Paint is sold in 5-litre tins. Find the number of tins needed to paint the silo.", "t": "num", "a": "6", "show": "29.3\\text{ litres, so 6 tins}", "marks": 2,
       "wrong": [{"v": "5", "msg": "5 tins hold only 25 litres, but you need 29.3 litres. Round up."}]},
      {"l": "d", "q": "A ladder stands on horizontal ground 3 m from the silo and reaches the top of the cylindrical part. Find the length of the ladder.", "t": "num", "a": "sqrt(109)", "show": "10.4\\text{ m}", "marks": 2},
      {"l": "d", "q": "Find the angle the ladder makes with the ground.", "t": "num", "a": "73.3008", "show": "\\tan\\theta=\\tfrac{10}{3};\\ 73.3^\\circ", "marks": 1, "chk": degrees(atan(10 / 3)), "tol": 1e-3}]}]}
 ]},
# ================================================================ Topic 9
{
 "id": "9", "file": "booklets/09-sine-cosine-rules-radians.js", "pdf": "pdfs/AA-SL-09-sine-and-cosine-rules-radians-arcs-and-sectors.pdf",
 "name": "Sine and cosine rules, radians, arcs and sectors",
 "keys": ["x2", "pow", "sqrt", "frac", "pi", "br", "pm"],
 "sections": [
  {"id": "sinerule", "tab": "Sine rule", "title": "The sine rule",
   "note": {"text": "From the formula booklet:", "laws": ["\\dfrac{a}{\\sin A}=\\dfrac{b}{\\sin B}=\\dfrac{c}{\\sin C}"],
            "after": "When finding an angle, check whether $180^\\circ-\\theta$ is also possible: this is the ambiguous case. It works only if the angles still add up to less than $180^\\circ$. " + MODE},
   "examples": [{"q": "In triangle $ABC$, $a=7$ cm, $b=10$ cm and $A=40^\\circ$. Find the two possible values of angle $B$.",
     "rows": [["\\sin B=\\dfrac{10\\sin40^\\circ}{7}=0.918", "the sine rule, with the angles on top"],
              ["B=66.7^\\circ\\ \\text{ or }\\ 180^\\circ-66.7^\\circ=113.3^\\circ", "both work, since $40^\\circ+113.3^\\circ<180^\\circ$"]]}],
   "qs": [
    {"stem": "In triangle $ABC$, $A=40^\\circ$, $B=75^\\circ$ and $a=8$ cm.", "calc": True, "hint": "$C=180^\\circ-40^\\circ-75^\\circ=65^\\circ$. Then $b=\\dfrac{8\\sin75^\\circ}{\\sin40^\\circ}$.",
     "parts": [
      {"l": "", "q": "Find $b$.", "t": "num", "a": "12.0217", "show": "12.0\\text{ cm}", "chk": 8 * sin(radians(75)) / sin(radians(40)), "tol": 1e-3},
      {"l": "", "q": "Find $c$.", "t": "num", "a": "11.2797", "show": "11.3\\text{ cm}", "chk": 8 * sin(radians(65)) / sin(radians(40)), "tol": 1e-3}]},
    {"stem": None, "calc": True, "hint": "$\\sin B=\\dfrac{7\\sin80^\\circ}{9}$. Here $180^\\circ-B$ is too big, because $A=80^\\circ$ already.",
     "parts": [{"l": "", "q": "In triangle $ABC$, $a=9$ cm, $b=7$ cm and $A=80^\\circ$. Find angle $B$.", "t": "num", "a": "49.9926", "show": "50.0^\\circ", "chk": degrees(asin(7 * sin(radians(80)) / 9)), "tol": 1e-3, "web": DEG}]},
    {"stem": None, "calc": True, "hint": "$\\sin B=\\dfrac{8\\sin35^\\circ}{6}$ gives one angle; the other is $180^\\circ$ minus it. Both fit with $A=35^\\circ$.",
     "parts": [{"l": "", "q": "In triangle $ABC$, $a=6$ cm, $b=8$ cm and $A=35^\\circ$. Find the two possible values of angle $B$.", "t": "list", "a": ["49.8864", "130.114"],
                "show": "49.9^\\circ\\text{ or }130.1^\\circ", "web": LIST, "chk": [degrees(asin(8 * sin(radians(35)) / 6)), 180 - degrees(asin(8 * sin(radians(35)) / 6))], "tol": 1e-3}]}]},
  {"id": "cosinerule", "tab": "Cosine rule and area", "title": "The cosine rule and area",
   "note": {"text": "From the formula booklet:", "laws": ["c^2=a^2+b^2-2ab\\cos C\\qquad \\cos C=\\dfrac{a^2+b^2-c^2}{2ab}\\qquad \\text{area}=\\tfrac12ab\\sin C"],
            "after": "Use the cosine rule when you know two sides and the angle between them, or all three sides. The largest angle is opposite the longest side."},
   "examples": [{"q": "A triangle has sides 5 cm, 6 cm and 8 cm. Find its largest angle and its area.",
     "rows": [["\\cos C=\\dfrac{5^2+6^2-8^2}{2(5)(6)}=-0.05", "the largest angle is opposite 8"],
              ["C=92.9^\\circ", ""],
              ["\\text{area}=\\tfrac12(5)(6)\\sin92.9^\\circ=15.0\\text{ cm}^2", ""]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "(a) Two sides and the angle between them: $a^2=8^2+11^2-2(8)(11)\\cos50^\\circ$. (b) The largest angle is opposite 12.",
     "parts": [
      {"l": "a", "q": "In triangle $ABC$, $b=8$ cm, $c=11$ cm and $A=50^\\circ$. Find $a$.", "t": "num", "a": "8.47758", "show": "8.48\\text{ cm}", "chk": sqrt(64 + 121 - 176 * cos(radians(50))), "tol": 1e-4},
      {"l": "b", "q": "A triangle has sides 7 cm, 9 cm and 12 cm. Find its largest angle.", "t": "num", "a": "96.3794", "show": "\\cos\\theta=-\\tfrac19;\\ 96.4^\\circ", "chk": degrees(acos(-14 / 126)), "tol": 1e-3, "web": DEG}]},
    {"stem": None, "calc": False, "hint": "Area $=\\tfrac12(6)(9)\\sin120^\\circ$, and $\\sin120^\\circ=\\dfrac{\\sqrt3}{2}$.",
     "parts": [{"l": "", "q": "A triangle has sides 6 cm and 9 cm with an included angle of $120^\\circ$. Find its exact area.", "t": "num", "a": "27sqrt(3)/2", "exact": True,
                "show": "\\dfrac{27\\sqrt3}{2}\\text{ cm}^2", "web": "Type it like 5√3/2."}]},
    {"stem": None, "calc": True, "hint": "$\\tfrac12(10)(12)\\sin\\theta=40$, so $\\sin\\theta=\\tfrac23$. The angle could be acute or obtuse.",
     "parts": [{"l": "", "q": "A triangle has area 40 cm² and two sides of 10 cm and 12 cm. Find the two possible values of the angle between these sides.", "t": "list", "a": ["41.8103", "138.19"],
                "show": "41.8^\\circ\\text{ or }138.2^\\circ", "web": LIST, "chk": [degrees(asin(2 / 3)), 180 - degrees(asin(2 / 3))], "tol": 1e-3}]}]},
  {"id": "radians", "tab": "Radians", "title": "Radians, arcs and sectors",
   "note": {"text": "$\\pi$ radians $=180^\\circ$. Arc length $l=r\\theta$; sector area $A=\\tfrac12r^2\\theta$, with $\\theta$ in radians (formula booklet). "
                    "A segment is a sector minus the triangle: $\\tfrac12r^2\\theta-\\tfrac12r^2\\sin\\theta$."},
   "examples": [{"q": "A sector has radius 5 cm and angle $\\tfrac{2\\pi}{5}$. Find its arc length, perimeter and area.",
     "rows": [["l=5\\times\\tfrac{2\\pi}{5}=2\\pi\\text{ cm}", ""],
              ["\\text{perimeter}=5+5+2\\pi=10+2\\pi\\text{ cm}", "two radii and the arc"],
              ["A=\\tfrac12(25)\\left(\\tfrac{2\\pi}{5}\\right)=5\\pi\\text{ cm}^2", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Degrees to radians: multiply by $\\dfrac{\\pi}{180}$. Radians to degrees: multiply by $\\dfrac{180}{\\pi}$.",
     "web": "Type radians like 5pi/6 or 5π/6.",
     "parts": [
      {"l": "a", "q": "Convert $150^\\circ$ to radians.", "t": "num", "a": "5pi/6", "exact": True, "show": "\\tfrac{5\\pi}{6}"},
      {"l": "a", "q": "Convert $225^\\circ$ to radians.", "t": "num", "a": "5pi/4", "exact": True, "show": "\\tfrac{5\\pi}{4}"},
      {"l": "b", "q": "Convert $\\tfrac{2\\pi}{5}$ to degrees.", "t": "num", "a": "72", "show": "72^\\circ"},
      {"l": "b", "q": "Convert $\\tfrac{7\\pi}{6}$ to degrees.", "t": "num", "a": "210", "show": "210^\\circ"}]},
    {"stem": "Find the arc length and the area of a sector with", "calc": False, "hint": "$l=r\\theta$ and $A=\\tfrac12r^2\\theta$.",
     "parts": [
      {"l": "a", "q": "$r=6$, $\\theta=\\tfrac{\\pi}{3}$: arc length", "t": "num", "a": "2pi", "exact": True, "show": "2\\pi"},
      {"l": "a", "q": "area", "t": "num", "a": "6pi", "exact": True, "show": "6\\pi"},
      {"l": "b", "q": "$r=10$, $\\theta=1.2$: arc length", "t": "num", "a": "12", "show": "12"},
      {"l": "b", "q": "area", "t": "num", "a": "60", "show": "60"}]},
    {"stem": None, "calc": False, "hint": "(a) Perimeter $=6+6+6\\theta=20$. (b) $\\tfrac12r^2\\left(\\tfrac{2\\pi}{3}\\right)=12\\pi$.",
     "parts": [
      {"l": "a", "q": "A sector of radius 6 cm has perimeter 20 cm. Find the angle.", "t": "num", "a": "4/3", "show": "\\theta=\\tfrac43", "web": "Give the angle in radians."},
      {"l": "a", "q": "Find the area.", "t": "num", "a": "24", "show": "24\\text{ cm}^2"},
      {"l": "b", "q": "A sector has area $12\\pi$ cm² and angle $\\tfrac{2\\pi}{3}$. Find the radius.", "t": "num", "a": "6", "show": "6\\text{ cm}"}]},
    {"stem": None, "calc": True, "hint": "Segment = sector − triangle $=\\tfrac12(8^2)(1.2)-\\tfrac12(8^2)\\sin1.2$. " + RMODE,
     "parts": [{"l": "", "q": "A circle has radius 8 cm. A chord subtends an angle of 1.2 radians at the centre. Find the area of the minor segment.", "t": "num", "a": "32(1.2-sin(1.2))",
                "show": "32(1.2-\\sin1.2)=8.57\\text{ cm}^2", "chk": 8.57475, "tol": 1e-4,
                "wrong": [{"v": "32(1.2-sin(1.2*pi/180))", "msg": "Your calculator is in degree mode. Switch to radians: 1.2 here is in radians.", "sf": True}]}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 11–12 are Section A (short) and question 13 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 11, "stem": "Triangle $PQR$ has $PQ=5$ cm, $PR=7$ cm and angle $QPR=60^\\circ$.", "calc": False, "hint": "$\\cos60^\\circ=\\tfrac12$ and $\\sin60^\\circ=\\tfrac{\\sqrt3}{2}$.",
     "parts": [
      {"l": "a", "q": "Find the exact length of $QR$.", "t": "num", "a": "sqrt(39)", "exact": True, "show": "QR^2=25+49-35=39;\\ \\sqrt{39}\\text{ cm}", "marks": 3},
      {"l": "b", "q": "Find the exact area of the triangle.", "t": "num", "a": "35sqrt(3)/4", "exact": True, "show": "\\dfrac{35\\sqrt3}{4}\\text{ cm}^2", "marks": 2}]},
    {"stem": "Sector $OAB$ has radius 10 cm and angle $AOB=1.4$ radians.", "calc": True,
     "hint": "For (b), use the cosine rule, or split the isosceles triangle in half: $AB=2\\times10\\sin0.7$. " + RMODE,
     "parts": [
      {"l": "a", "q": "Find the arc length $AB$.", "t": "num", "a": "14", "show": "14\\text{ cm}", "marks": 1},
      {"l": "b", "q": "Find the length of the chord $AB$.", "t": "num", "a": "20sin(0.7)", "show": "12.9\\text{ cm}", "marks": 2},
      {"l": "c", "q": "Find the area of the region between the chord and the arc.", "t": "num", "a": "50(1.4-sin(1.4))", "show": "50(1.4-\\sin1.4)=20.7\\text{ cm}^2", "marks": 3}]},
    {"stem": "A surveyor measures a triangular field $PQR$. $PQ=120$ m, angle $QPR=48^\\circ$ and angle $PQR=62^\\circ$.", "calc": True,
     "hint": "Angle $R=70^\\circ$. For (c), in triangle $PQS$: $\\dfrac{\\sin\\angle PSQ}{120}=\\dfrac{\\sin48^\\circ}{100}$. For (d), find $PS$ for each angle and compare it with $PR$.",
     "parts": [
      {"l": "a", "q": "Find $PR$.", "t": "num", "a": "112.754", "show": "112.8\\text{ m}", "marks": 3, "chk": 120 * sin(radians(62)) / sin(radians(70)), "tol": 1e-3},
      {"l": "b", "q": "Find the area of the field.", "t": "num", "a": "5027.53", "show": "5030\\text{ m}^2", "marks": 2, "chk": 0.5 * 120 * 112.75358 * sin(radians(48)), "tol": 0.01},
      {"l": "c", "q": "A post $S$ is placed on the side $PR$ so that $QS=100$ m. Find the two possible values of angle $PSQ$.", "t": "list", "a": ["63.097", "116.903"],
       "show": "63.1^\\circ\\text{ or }116.9^\\circ", "marks": 3, "web": LIST, "chk": [degrees(asin(1.2 * sin(radians(48)))), 180 - degrees(asin(1.2 * sin(radians(48))))], "tol": 1e-3},
      {"l": "d", "q": "Explain why only one of these positions lies on $PR$.", "t": "self", "marks": 2,
       "show": "With angle $PSQ=63.1^\\circ$, $PS=125.5$ m, which is longer than $PR=112.8$ m, so that point is beyond $R$."},
      {"l": "d", "q": "Find $PS$.", "t": "num", "a": "35.0475", "show": "35.0\\text{ m}", "marks": 2, "chk": 100 * sin(radians(180 - 48 - 116.90301)) / sin(radians(48)), "tol": 1e-3,
       "wrong": [{"v": "125.544", "msg": "That position is beyond $R$, because $PR$ is only 112.8 m. Use the other angle, $116.9^\\circ$.", "sf": True}]}]}]}
 ]},
# ================================================================ Topic 10
{
 "id": "10", "file": "booklets/10-unit-circle-identities.js", "pdf": "pdfs/AA-SL-10-unit-circle-exact-values-and-identities.pdf",
 "name": "Unit circle, exact values and identities",
 "keys": ["x2", "pow", "sqrt", "frac", "pi", "br", "pm"],
 "sections": [
  {"id": "unitcircle", "tab": "Unit circle", "title": "The unit circle and exact values",
   "note": {"text": "A point on the unit circle at angle $\\theta$ is $(\\cos\\theta,\\ \\sin\\theta)$, and $\\tan\\theta=\\dfrac{\\sin\\theta}{\\cos\\theta}$. "
                    "Use symmetry: $\\sin(\\pi-\\theta)=\\sin\\theta$, $\\cos(-\\theta)=\\cos\\theta$, $\\sin(\\pi+\\theta)=-\\sin\\theta$.",
            "laws": ["\\sin\\tfrac{\\pi}{6}=\\tfrac12\\qquad \\sin\\tfrac{\\pi}{4}=\\tfrac{\\sqrt2}{2}\\qquad \\sin\\tfrac{\\pi}{3}=\\tfrac{\\sqrt3}{2}\\qquad \\cos\\tfrac{\\pi}{6}=\\tfrac{\\sqrt3}{2}\\qquad \\cos\\tfrac{\\pi}{3}=\\tfrac12\\qquad \\tan\\tfrac{\\pi}{4}=1"]},
   "examples": [{"q": "Find the exact value of $\\cos\\dfrac{4\\pi}{3}$ and of $\\tan\\dfrac{5\\pi}{6}$.",
     "rows": [["\\tfrac{4\\pi}{3}=\\pi+\\tfrac{\\pi}{3}:\\ \\cos\\tfrac{4\\pi}{3}=-\\cos\\tfrac{\\pi}{3}=-\\tfrac12", "third quadrant: cos is negative"],
              ["\\tfrac{5\\pi}{6}=\\pi-\\tfrac{\\pi}{6}:\\ \\tan\\tfrac{5\\pi}{6}=-\\tan\\tfrac{\\pi}{6}=-\\tfrac{\\sqrt3}{3}", "second quadrant: tan is negative"]]}],
   "qs": [
    {"stem": "Find the exact value of", "calc": False, "hint": "Find the reference angle ($\\tfrac{\\pi}{6}$, $\\tfrac{\\pi}{4}$ or $\\tfrac{\\pi}{3}$), then use the quadrant to decide the sign.",
     "web": "Type roots like √3/2 or sqrt(3)/2.",
     "parts": [
      {"l": "a", "q": "$\\sin\\dfrac{3\\pi}{4}$", "t": "num", "a": "sqrt(2)/2", "exact": True, "show": "\\tfrac{\\sqrt2}{2}", "chk": sin(3 * pi / 4)},
      {"l": "b", "q": "$\\cos\\dfrac{5\\pi}{6}$", "t": "num", "a": "-sqrt(3)/2", "exact": True, "show": "-\\tfrac{\\sqrt3}{2}", "chk": cos(5 * pi / 6)},
      {"l": "c", "q": "$\\tan\\dfrac{4\\pi}{3}$", "t": "num", "a": "sqrt(3)", "exact": True, "show": "\\sqrt3", "chk": tan(4 * pi / 3), "tol": 1e-9},
      {"l": "d", "q": "$\\sin\\left(-\\dfrac{\\pi}{6}\\right)$", "t": "num", "a": "-1/2", "show": "-\\tfrac12", "chk": sin(-pi / 6)},
      {"l": "e", "q": "$\\cos\\dfrac{7\\pi}{4}$", "t": "num", "a": "sqrt(2)/2", "exact": True, "show": "\\tfrac{\\sqrt2}{2}", "chk": cos(7 * pi / 4)},
      {"l": "f", "q": "$\\tan\\dfrac{3\\pi}{4}$", "t": "num", "a": "-1", "show": "-1", "chk": tan(3 * pi / 4), "tol": 1e-9}]},
    {"stem": None, "calc": False, "hint": "The point is $(\\cos\\theta,\\ \\sin\\theta)$. A line through the origin at angle $\\theta$ has gradient $\\tan\\theta$.",
     "parts": [
      {"l": "a", "q": "Write down the coordinates of the point on the unit circle at angle $\\dfrac{2\\pi}{3}$.", "t": "point", "a": "(-1/2, sqrt(3)/2)", "show": "\\left(-\\tfrac12,\\ \\tfrac{\\sqrt3}{2}\\right)"},
      {"l": "b", "q": "Find the equation of the line through the origin that makes an angle of $\\dfrac{\\pi}{3}$ with the positive $x$-axis.", "t": "eqn", "a": "y=sqrt(3)x", "show": "y=\\sqrt3x",
       "web": "Type it like y = x√2."}]},
    {"stem": "$\\sin\\theta=k$, where $0<\\theta<\\dfrac{\\pi}{2}$. Write in terms of $k$", "calc": False,
     "hint": "Use the symmetries in the box. For (d), $\\cos^2\\theta=1-\\sin^2\\theta$, and $\\cos\\theta>0$ for an acute angle. For (e), $\\tan(-\\theta)=-\\tan\\theta=-\\dfrac{\\sin\\theta}{\\cos\\theta}$.",
     "parts": [
      {"l": "a", "q": "$\\sin(\\pi-\\theta)$", "t": "expr", "a": "k", "vars": ["k"], "dom": [0.1, 0.9], "show": "k"},
      {"l": "b", "q": "$\\sin(\\pi+\\theta)$", "t": "expr", "a": "-k", "vars": ["k"], "dom": [0.1, 0.9], "show": "-k"},
      {"l": "c", "q": "$\\cos\\left(\\dfrac{\\pi}{2}-\\theta\\right)$", "t": "expr", "a": "k", "vars": ["k"], "dom": [0.1, 0.9], "show": "k"},
      {"l": "d", "q": "$\\cos\\theta$", "t": "expr", "a": "sqrt(1-k^2)", "vars": ["k"], "dom": [0.1, 0.9], "show": "\\sqrt{1-k^2}"},
      {"l": "e", "q": "$\\tan(-\\theta)$", "t": "expr", "a": "-k/sqrt(1-k^2)", "vars": ["k"], "dom": [0.1, 0.9], "show": "-\\dfrac{k}{\\sqrt{1-k^2}}"}]}]},
  {"id": "identities", "tab": "Identities", "title": "Identities",
   "note": {"text": "From the formula booklet:", "laws": ["\\cos^2\\theta+\\sin^2\\theta=1\\qquad \\sin2\\theta=2\\sin\\theta\\cos\\theta\\qquad \\cos2\\theta=\\cos^2\\theta-\\sin^2\\theta=2\\cos^2\\theta-1=1-2\\sin^2\\theta"],
            "after": "Use the quadrant to decide each sign."},
   "examples": [{"q": "$\\cos\\theta=-\\tfrac45$ and $\\theta$ is obtuse. Find the exact values of $\\sin\\theta$, $\\sin2\\theta$ and $\\cos2\\theta$.",
     "rows": [["\\sin\\theta=\\sqrt{1-\\tfrac{16}{25}}=\\tfrac35", "positive, because $\\theta$ is in the second quadrant"],
              ["\\sin2\\theta=2\\left(\\tfrac35\\right)\\left(-\\tfrac45\\right)=-\\tfrac{24}{25}", ""],
              ["\\cos2\\theta=2\\left(\\tfrac{16}{25}\\right)-1=\\tfrac{7}{25}", ""]]}],
   "qs": [
    {"stem": "$\\sin\\theta=\\tfrac35$ and $\\theta$ is obtuse. Find the exact value of", "calc": False,
     "hint": "$\\cos\\theta=\\pm\\sqrt{1-\\tfrac{9}{25}}$; it is negative because $\\theta$ is obtuse. Then use the double angle identities.",
     "parts": [
      {"l": "a", "q": "$\\cos\\theta$", "t": "num", "a": "-4/5", "show": "-\\tfrac45", "wrong": [{"v": "4/5", "msg": "Check the sign: $\\theta$ is obtuse, so $\\cos\\theta<0$."}]},
      {"l": "b", "q": "$\\tan\\theta$", "t": "num", "a": "-3/4", "show": "-\\tfrac34"},
      {"l": "c", "q": "$\\sin2\\theta$", "t": "num", "a": "-24/25", "show": "-\\tfrac{24}{25}"},
      {"l": "d", "q": "$\\cos2\\theta$", "t": "num", "a": "7/25", "show": "\\tfrac{7}{25}"}]},
    {"stem": "$\\cos x=\\tfrac34$ and $x$ is acute. Find the exact value of", "calc": False, "hint": "$\\sin x=\\sqrt{1-\\tfrac{9}{16}}=\\dfrac{\\sqrt7}{4}$.",
     "parts": [
      {"l": "", "q": "$\\sin x$", "t": "num", "a": "sqrt(7)/4", "exact": True, "show": "\\tfrac{\\sqrt7}{4}"},
      {"l": "", "q": "$\\sin2x$", "t": "num", "a": "3sqrt(7)/8", "exact": True, "show": "\\tfrac{3\\sqrt7}{8}"},
      {"l": "", "q": "$\\cos2x$", "t": "num", "a": "1/8", "show": "\\tfrac18"}]},
    {"stem": "$\\tan\\theta=2$ and $\\pi<\\theta<\\dfrac{3\\pi}{2}$. Find the exact value of", "calc": False,
     "hint": "Draw a right-angled triangle with opposite 2 and adjacent 1: the hypotenuse is $\\sqrt5$. In the third quadrant, sin and cos are both negative.",
     "parts": [
      {"l": "", "q": "$\\sin\\theta$", "t": "num", "a": "-2/sqrt(5)", "exact": True, "show": "-\\tfrac{2}{\\sqrt5}"},
      {"l": "", "q": "$\\cos\\theta$", "t": "num", "a": "-1/sqrt(5)", "exact": True, "show": "-\\tfrac{1}{\\sqrt5}"},
      {"l": "", "q": "$\\sin2\\theta$", "t": "num", "a": "4/5", "show": "\\tfrac45"},
      {"l": "", "q": "$\\cos2\\theta$", "t": "num", "a": "-3/5", "show": "-\\tfrac35"}]},
    {"stem": "Simplify", "calc": False,
     "hint": "(a) $1-\\cos^2x=\\sin^2x$. (b) $1+\\cos2x=2\\cos^2x$. (c) Factorise as a difference of two squares. (d) $2\\sin x\\cos x=\\sin2x$.",
     "web": "Type answers like sin(x), tan x or 3cos(2x).",
     "parts": [
      {"l": "a", "q": "$\\dfrac{1-\\cos^2x}{\\sin x}$", "t": "expr", "a": "sin(x)", "show": "\\sin x", "dom": [0.2, 1.4], "form": {"re": r"^sin\(?x\)?$", "msg": SIMPLE}},
      {"l": "b", "q": "$\\dfrac{\\sin2x}{1+\\cos2x}$", "t": "expr", "a": "tan(x)", "show": "\\tan x", "dom": [0.2, 1.4], "form": {"re": r"^tan\(?x\)?$", "msg": SIMPLE}},
      {"l": "c", "q": "$\\cos^4x-\\sin^4x$", "t": "expr", "a": "cos(2x)", "show": "\\cos2x", "form": {"re": r"^cos\(?2x\)?$", "msg": SIMPLE}},
      {"l": "d", "q": "$4\\sin x\\cos x$", "t": "expr", "a": "2sin(2x)", "show": "2\\sin2x", "form": {"re": r"^2\*?sin\(?2x\)?$", "msg": SIMPLE}}]},
    {"stem": None, "calc": False, "hint": "Expand the bracket, then use $\\sin^2x+\\cos^2x=1$ and $2\\sin x\\cos x=\\sin2x$.",
     "parts": [{"l": "", "q": "Show that $(\\sin x+\\cos x)^2\\equiv1+\\sin2x$.", "t": "self",
                "show": "LHS $=\\sin^2x+2\\sin x\\cos x+\\cos^2x=1+\\sin2x=$ RHS."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 9–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": "$\\sin\\theta=-\\tfrac{5}{13}$ and $\\pi<\\theta<\\dfrac{3\\pi}{2}$. Find the exact value of", "calc": False,
     "hint": "In the third quadrant cos is negative and tan is positive. $\\cos\\theta=-\\sqrt{1-\\tfrac{25}{169}}$.",
     "parts": [
      {"l": "a", "q": "$\\cos\\theta$", "t": "num", "a": "-12/13", "show": "-\\tfrac{12}{13}", "marks": 2},
      {"l": "b", "q": "$\\tan\\theta$", "t": "num", "a": "5/12", "show": "\\tfrac{5}{12}", "marks": 1},
      {"l": "c", "q": "$\\sin2\\theta$", "t": "num", "a": "120/169", "show": "\\tfrac{120}{169}", "marks": 2},
      {"l": "d", "q": "$\\cos2\\theta$", "t": "num", "a": "119/169", "show": "\\tfrac{119}{169}", "marks": 2}]},
    {"stem": None, "calc": False, "hint": "For (b), put $x=\\tfrac{\\pi}{12}$ into (a): $2x=\\tfrac{\\pi}{6}$. For (c), take the square root; the sign comes from comparing $\\cos\\tfrac{\\pi}{12}$ and $\\sin\\tfrac{\\pi}{12}$.",
     "parts": [
      {"l": "a", "q": "Show that $(\\cos x-\\sin x)^2\\equiv1-\\sin2x$.", "t": "self", "marks": 2, "show": "LHS $=\\cos^2x-2\\sin x\\cos x+\\sin^2x=1-\\sin2x=$ RHS."},
      {"l": "b", "q": "Hence find the exact value of $\\left(\\cos\\dfrac{\\pi}{12}-\\sin\\dfrac{\\pi}{12}\\right)^2$.", "t": "num", "a": "1/2", "show": "1-\\sin\\tfrac{\\pi}{6}=\\tfrac12", "marks": 2},
      {"l": "c", "q": "Hence find the exact value of $\\cos\\dfrac{\\pi}{12}-\\sin\\dfrac{\\pi}{12}$, justifying your answer.", "t": "num", "a": "sqrt(2)/2", "exact": True,
       "show": "\\tfrac{\\sqrt2}{2}\\text{; positive, because }\\cos\\tfrac{\\pi}{12}>\\sin\\tfrac{\\pi}{12}", "marks": 2,
       "wrong": [{"v": "-sqrt(2)/2", "msg": "Check the sign: for a small acute angle, $\\cos x>\\sin x$, so the difference is positive."}]}]},
    {"stem": "$\\theta$ is acute and $\\cos\\theta=\\tfrac13$.", "calc": False,
     "hint": "$\\sin\\theta=\\sqrt{1-\\tfrac19}=\\dfrac{2\\sqrt2}{3}$. $\\tan(\\pi-\\theta)=-\\tan\\theta$ and $\\sin(\\pi+\\theta)=-\\sin\\theta$.",
     "parts": [
      {"l": "a", "q": "Find the exact value of $\\sin\\theta$.", "t": "num", "a": "2sqrt(2)/3", "exact": True, "show": "\\tfrac{2\\sqrt2}{3}", "marks": 2},
      {"l": "b", "q": "Find the exact value of $\\sin2\\theta$.", "t": "num", "a": "4sqrt(2)/9", "exact": True, "show": "\\tfrac{4\\sqrt2}{9}", "marks": 2},
      {"l": "c", "q": "Find the exact value of $\\cos2\\theta$.", "t": "num", "a": "-7/9", "show": "-\\tfrac79", "marks": 2},
      {"l": "d", "q": "Is $2\\theta$ acute or obtuse?", "t": "choice", "opts": ["Acute", "Obtuse"], "a": 1, "marks": 1,
       "show": "\\text{obtuse, as }\\cos2\\theta<0\\text{ and }\\sin2\\theta>0"},
      {"l": "e", "q": "Find the exact value of $\\tan(\\pi-\\theta)$.", "t": "num", "a": "-2sqrt(2)", "exact": True, "show": "-2\\sqrt2", "marks": 2},
      {"l": "f", "q": "Find the exact value of $\\sin(\\pi+\\theta)$.", "t": "num", "a": "-2sqrt(2)/3", "exact": True, "show": "-\\tfrac{2\\sqrt2}{3}", "marks": 1}]}]}
 ]},
# ================================================================ Topic 11
{
 "id": "11", "file": "booklets/11-trig-functions-equations.js", "pdf": "pdfs/AA-SL-11-trigonometric-functions-and-equations.pdf",
 "name": "Trigonometric functions and equations",
 "keys": ["x2", "pow", "sqrt", "frac", "pi", "br", "ge", "pm"],
 "graphs": {
  "ex1": {"x": [-0.2, 2 * pi + 0.2], "y": [-1.5, 4.5], "step": 1, "xticks": pi_ticks(2, 4), "fns": [{"f": "3*Math.sin(x-Math.PI/4)+1", "dom": [0, 2 * pi], "label": "y = 3 sin(x − π/4) + 1"}],
          "pts": [[3 * pi / 4, 4, "max (3π/4, 4)"], [7 * pi / 4, -2, "min (7π/4, −2)"]]},
  "q3": {"x": [-0.3, 2 * pi + 0.3], "y": [-2.5, 2.5], "step": 1, "xticks": pi_ticks(3, 6), "snap": [pi / 6, 0.5], "snapLabel": "π/6",
         "fns": [{"f": "2*Math.cos(x-Math.PI/3)", "dom": [0, 2 * pi], "label": "y = 2 cos(x − π/3)"}],
         "pts": [[pi / 3, 2, "(π/3, 2)"], [4 * pi / 3, -2, "(4π/3, −2)"], [0, 1, "(0, 1)"], [5 * pi / 6, 0, "(5π/6, 0)"], [11 * pi / 6, 0, "(11π/6, 0)"]],
         "keys": "the maximum and minimum points and the intercepts"},
  "q4": {"x": [-0.2, pi + 0.15], "y": [-1.5, 5.5], "step": 1, "xticks": pi_ticks(4, 4), "fns": [{"f": "3*Math.sin(2*x)+2", "dom": [0, pi], "label": "y = a sin(bx) + d"}], "pts": []}},
 "sections": [
  {"id": "amplitude", "tab": "Amplitude and period", "title": "Amplitude, period and transformations",
   "note": {"text": "For $y=a\\sin\\bigl(b(x+c)\\bigr)+d$ (or cos): amplitude $|a|$, period $\\dfrac{2\\pi}{b}$, principal axis $y=d$, horizontal translation $-c$. $\\tan bx$ has period $\\dfrac{\\pi}{b}$. Radians unless told otherwise."},
   "examples": [{"q": "$y=3\\sin\\left(x-\\tfrac{\\pi}{4}\\right)+1$ for $0\\leqslant x\\leqslant2\\pi$. State the amplitude, period and principal axis, and find the maximum and minimum points.",
     "rows": [["\\text{amplitude }3,\\ \\text{period }2\\pi,\\ y=1", "$a=3$, $b=1$, $d=1$"],
              ["\\max:\\ x-\\tfrac{\\pi}{4}=\\tfrac{\\pi}{2}\\Rightarrow\\left(\\tfrac{3\\pi}{4},\\ 4\\right)", "$\\sin$ is largest at $\\tfrac{\\pi}{2}$; $y=3+1$"],
              ["\\min:\\ x-\\tfrac{\\pi}{4}=\\tfrac{3\\pi}{2}\\Rightarrow\\left(\\tfrac{7\\pi}{4},\\ -2\\right)", "$y=-3+1$"]], "graph": "ex1"}],
   "qs": [
    {"stem": "State the amplitude, the period and the equation of the principal axis.", "calc": False,
     "hint": "Amplitude $|a|$, period $\\dfrac{2\\pi}{b}$ (or $\\dfrac{\\pi}{b}$ for tan), principal axis $y=d$. In (b), $b=\\tfrac13$; in (c), $b=\\tfrac{\\pi}{6}$.",
     "web": "Type π as pi or π.",
     "parts": [
      {"l": "a", "q": "$y=3\\sin2x$", **fill(["\\text{amplitude }", "\\text{period }", "y="], ["3", "pi", "0"], "3,\\ \\pi,\\ y=0")},
      {"l": "b", "q": "$y=-2\\cos\\dfrac x3+1$", **fill(["\\text{amplitude }", "\\text{period }", "y="], ["2", "6pi", "1"], "2,\\ 6\\pi,\\ y=1")},
      {"l": "c", "q": "$y=5\\sin\\left(\\dfrac{\\pi x}{6}\\right)-4$", **fill(["\\text{amplitude }", "\\text{period }", "y="], ["5", "12", "-4"], "5,\\ 12,\\ y=-4")},
      {"l": "d", "q": "$y=\\tan2x$ (period only)", "t": "num", "a": "pi/2", "exact": True, "show": "\\tfrac{\\pi}{2}"}]},
    {"stem": None, "calc": False, "hint": "Work from the inside out: the 3 is a horizontal stretch, $-\\tfrac{\\pi}{4}$ a translation right, the 2 a vertical stretch, $+1$ a translation up.",
     "parts": [{"l": "", "q": "Describe a sequence of transformations that maps the graph of $y=\\sin x$ onto the graph of $y=2\\sin\\left(3\\left(x-\\dfrac{\\pi}{4}\\right)\\right)+1$.", "t": "self",
                "show": "Horizontal stretch, scale factor $\\tfrac13$; translation $\\begin{pmatrix}\\pi/4\\\\0\\end{pmatrix}$; vertical stretch, scale factor 2; translation $\\begin{pmatrix}0\\\\1\\end{pmatrix}$."}]},
    {"stem": "$y=2\\cos\\left(x-\\dfrac{\\pi}{3}\\right)$ for $0\\leqslant x\\leqslant2\\pi$.", "calc": False,
     "hint": "It is $y=2\\cos x$ moved $\\tfrac{\\pi}{3}$ right. The maximum is where $x-\\tfrac{\\pi}{3}=0$; the zeros are where $x-\\tfrac{\\pi}{3}=\\tfrac{\\pi}{2}$ or $\\tfrac{3\\pi}{2}$. At $x=0$, $y=2\\cos\\left(-\\tfrac{\\pi}{3}\\right)=1$.",
     "parts": [
      {"l": "", "q": "Sketch the graph, including the maximum and minimum points and the intercepts with the axes,", "t": "graph", "g": "q3",
       "show": "\\max\\left(\\tfrac{\\pi}{3},2\\right),\\ \\min\\left(\\tfrac{4\\pi}{3},-2\\right);\\ (0,1);\\ \\text{zeros }\\tfrac{5\\pi}{6},\\ \\tfrac{11\\pi}{6}"},
      {"l": "", "q": "Write down the coordinates of the maximum and minimum points.", "t": "points", "a": ["(pi/3, 2)", "(4pi/3, -2)"], "exact": True,
       "show": "\\left(\\tfrac{\\pi}{3},\\ 2\\right),\\ \\left(\\tfrac{4\\pi}{3},\\ -2\\right)", "web": "Type points like (pi/6, 3)."},
      {"l": "", "q": "Write down the zeros.", "t": "list", "a": ["5pi/6", "11pi/6"], "exact": True, "show": "\\tfrac{5\\pi}{6},\\ \\tfrac{11\\pi}{6}", "web": PI_LIST}]},
    {"stem": "The graph of $y=a\\sin(bx)+d$ is shown for $0\\leqslant x\\leqslant\\pi$. Find $a$, $b$ and $d$.", "graph": "q4", "calc": False,
     "hint": "The maximum is 5 and the minimum is $-1$: $d$ is halfway, $a$ is half the difference. One full cycle takes $\\pi$, so $\\dfrac{2\\pi}{b}=\\pi$.",
     "parts": [{"l": "", "q": "", **fill(["a=", "b=", "d="], ["3", "2", "2"], "a=3,\\ b=2,\\ d=2")}]},
    {"stem": None, "calc": False,
     "hint": "$d$ is halfway between 9 and 1, $a$ is half the difference. Max to the next min is half a period, so the period is 8 and $b=\\dfrac{2\\pi}{8}$. A cos graph starts at a maximum, so $c$ is the $x$-coordinate of the maximum.",
     "parts": [{"l": "", "q": "The graph of $y=a\\cos\\bigl(b(x-c)\\bigr)+d$, where $a,\\ b>0$, has a maximum point at $(2,\\ 9)$. The next minimum point is at $(6,\\ 1)$. Find $a$, $b$, $c$ and $d$.",
                **fill(["a=", "b=", "c=", "d="], ["4", "pi/4", "2", "5"], "a=4,\\ b=\\tfrac{\\pi}{4},\\ c=2,\\ d=5"), "web": "Type π as pi."}]}]},
  {"id": "modelling", "tab": "Modelling", "title": "Modelling",
   "note": {"text": "$d=\\dfrac{\\max+\\min}{2}$, $a=\\dfrac{\\max-\\min}{2}$, $b=\\dfrac{2\\pi}{\\text{period}}$. Use a known maximum, minimum or starting value to find $c$.",
            "after": RMODE + " " + INTERSECT},
   "examples": [{"q": "The height of a tide is $h(t)=2\\sin\\left(\\dfrac{\\pi t}{6}\\right)+4$ metres, $t$ hours after midnight. Find the first time the height is 5 m.",
     "rows": [["\\sin\\left(\\tfrac{\\pi t}{6}\\right)=\\tfrac12", "$2\\sin(\\dots)=1$"],
              ["\\tfrac{\\pi t}{6}=\\tfrac{\\pi}{6}\\Rightarrow t=1", "the first solution"],
              ["01\\,00", "or graph $y=h(t)$ and $y=5$ and use Intersection"]]}],
   "qs": [
    {"stem": "The depth of water in a harbour is $h(t)=3.2\\sin\\left(\\dfrac{\\pi t}{6}\\right)+5$ metres, $t$ hours after midnight.", "calc": True,
     "hint": "Max and min are $5\\pm3.2$. The period is $\\dfrac{2\\pi}{\\pi/6}$. For (d), graph $y=h(t)$ and $y=6$ for $0\\leqslant t\\leqslant12$ and use Intersection.",
     "parts": [
      {"l": "a", "q": "Find the maximum and minimum depths.", **fill(["\\max=", "\\min="], ["8.2", "1.8"], "8.2\\text{ m},\\ 1.8\\text{ m}")},
      {"l": "b", "q": "Find the period.", "t": "num", "a": "12", "show": "12\\text{ hours}"},
      {"l": "c", "q": "Find the depth at 02 00.", "t": "num", "a": "3.2sin(pi/3)+5", "show": "7.77\\text{ m}"},
      {"l": "d", "q": "Find the times in the first 12 hours when the depth is 6 m.", "t": "list", "a": ["0.606999", "5.393"], "show": "t=0.607,\\ 5.39\\ (00\\,36\\text{ and }05\\,24)",
       "web": "Give the values of $t$ in hours, to 3 s.f.", "chk": [0.606999, 5.393001], "tol": 1e-5}]},
    {"stem": "A Ferris wheel has diameter 40 m and its centre is 22 m above the ground. It makes one revolution every 10 minutes. A seat starts at the lowest point. The height of the seat after $t$ minutes is $h(t)=22-20\\cos\\left(\\dfrac{\\pi t}{5}\\right)$.", "calc": True,
     "hint": "For (c), graph $y=h(t)$ and $y=30$ for $0\\leqslant t\\leqslant10$, find the two intersections and subtract.",
     "parts": [
      {"l": "a", "q": "Show that the seat starts 2 m above the ground.", "t": "self", "show": "$h(0)=22-20\\cos0=22-20=2$ m."},
      {"l": "b", "q": "Find the height of the seat after 3 minutes.", "t": "num", "a": "22-20cos(3pi/5)", "show": "28.2\\text{ m}"},
      {"l": "c", "q": "Find how long the seat is more than 30 m above the ground in one revolution.", "t": "num", "a": "3.6901", "show": "3.69\\text{ minutes}", "chk": 3.690101, "tol": 1e-4, "web": "Give your answer in minutes."}]}]},
  {"id": "analytic", "tab": "Equations", "title": "Solving equations analytically",
   "note": {"text": "Change the interval first, e.g. for $\\cos2x$ with $0\\leqslant x\\leqslant2\\pi$, solve for $0\\leqslant2x\\leqslant4\\pi$. Use the unit circle or a graph to find every solution. "
                    "Use identities to get a quadratic in one function. Don't divide by $\\sin x$ or $\\cos x$: factorise instead."},
   "examples": [{"q": "Solve $2\\sin2x=\\sqrt3$ for $0\\leqslant x\\leqslant2\\pi$.",
     "rows": [["\\sin2x=\\tfrac{\\sqrt3}{2},\\quad 0\\leqslant2x\\leqslant4\\pi", "change the interval"],
              ["2x=\\tfrac{\\pi}{3},\\ \\tfrac{2\\pi}{3},\\ \\tfrac{7\\pi}{3},\\ \\tfrac{8\\pi}{3}", "two solutions in each turn of the circle"],
              ["x=\\tfrac{\\pi}{6},\\ \\tfrac{\\pi}{3},\\ \\tfrac{7\\pi}{6},\\ \\tfrac{4\\pi}{3}", "halve"]]},
    {"q": "Solve $2\\cos^2x-\\cos x-1=0$ for $0\\leqslant x\\leqslant2\\pi$.",
     "rows": [["(2\\cos x+1)(\\cos x-1)=0", "a quadratic in $\\cos x$"],
              ["\\cos x=-\\tfrac12:\\ x=\\tfrac{2\\pi}{3},\\ \\tfrac{4\\pi}{3}", ""],
              ["\\cos x=1:\\ x=0,\\ 2\\pi", "both ends of the interval count"]]}],
   "qs": [
    {"stem": "Solve for $0\\leqslant x\\leqslant2\\pi$.", "calc": False, "hint": "Get the trig function on its own, find the reference angle, then use the signs in each quadrant. For (d), solve for $0\\leqslant2x\\leqslant4\\pi$ first.",
     "web": PI_LIST,
     "parts": [
      {"l": "a", "q": "$2\\sin x=1$", "t": "list", "a": ["pi/6", "5pi/6"], "exact": True, "show": "\\tfrac{\\pi}{6},\\ \\tfrac{5\\pi}{6}"},
      {"l": "b", "q": "$\\sqrt2\\cos x+1=0$", "t": "list", "a": ["3pi/4", "5pi/4"], "exact": True, "show": "\\tfrac{3\\pi}{4},\\ \\tfrac{5\\pi}{4}"},
      {"l": "c", "q": "$\\sqrt3\\tan x=1$", "t": "list", "a": ["pi/6", "7pi/6"], "exact": True, "show": "\\tfrac{\\pi}{6},\\ \\tfrac{7\\pi}{6}"},
      {"l": "d", "q": "$2\\cos2x=1$", "t": "list", "a": ["pi/6", "5pi/6", "7pi/6", "11pi/6"], "exact": True, "show": "\\tfrac{\\pi}{6},\\ \\tfrac{5\\pi}{6},\\ \\tfrac{7\\pi}{6},\\ \\tfrac{11\\pi}{6}"}]},
    {"stem": None, "calc": False, "hint": "Let $u=x+\\tfrac{\\pi}{3}$, so $-\\tfrac{2\\pi}{3}\\leqslant u\\leqslant\\tfrac{4\\pi}{3}$. Solve $\\sin u=\\tfrac12$ there, then subtract $\\tfrac{\\pi}{3}$.",
     "parts": [{"l": "", "q": "Solve $\\sin\\left(x+\\dfrac{\\pi}{3}\\right)=\\dfrac12$ for $-\\pi\\leqslant x\\leqslant\\pi$.", "t": "list", "a": ["-pi/6", "pi/2"], "exact": True,
                "show": "-\\tfrac{\\pi}{6},\\ \\tfrac{\\pi}{2}", "web": PI_LIST}]},
    {"stem": "Solve for $0\\leqslant x\\leqslant2\\pi$.", "calc": False,
     "hint": "Make a quadratic in one function: (b) $\\cos^2x=1-\\sin^2x$; (c) $\\cos2x=1-2\\sin^2x$; (d) $\\sin2x=2\\sin x\\cos x$, then factorise (don't divide by $\\sin x$).",
     "web": PI_LIST,
     "parts": [
      {"l": "a", "q": "$2\\sin^2x-\\sin x-1=0$", "t": "list", "a": ["pi/2", "7pi/6", "11pi/6"], "exact": True, "show": "\\tfrac{\\pi}{2},\\ \\tfrac{7\\pi}{6},\\ \\tfrac{11\\pi}{6}"},
      {"l": "b", "q": "$2\\cos^2x+3\\sin x=3$", "t": "list", "a": ["pi/6", "pi/2", "5pi/6"], "exact": True, "show": "\\tfrac{\\pi}{6},\\ \\tfrac{\\pi}{2},\\ \\tfrac{5\\pi}{6}"},
      {"l": "c", "q": "$\\cos2x=\\sin x$", "t": "list", "a": ["pi/6", "5pi/6", "3pi/2"], "exact": True, "show": "\\tfrac{\\pi}{6},\\ \\tfrac{5\\pi}{6},\\ \\tfrac{3\\pi}{2}"},
      {"l": "d", "q": "$\\sin2x=\\sin x$", "t": "list", "a": ["0", "pi/3", "pi", "5pi/3", "2pi"], "exact": True, "show": "0,\\ \\tfrac{\\pi}{3},\\ \\pi,\\ \\tfrac{5\\pi}{3},\\ 2\\pi",
       "hint": "$\\sin x(2\\cos x-1)=0$. $\\sin x=0$ gives three solutions in $[0,\\ 2\\pi]$."}]}]},
  {"id": "technology", "tab": "With technology", "title": "Solving equations with technology",
   "note": {"text": "Graph both sides and find the $x$-coordinates of the intersections. Check that the window covers the whole interval.", "after": RMODE + " " + INTERSECT},
   "examples": [{"q": "Solve $\\cos x=0.3x$ for $0\\leqslant x\\leqslant2\\pi$.",
     "rows": [["y=\\cos x,\\quad y=0.3x", "graph both, with the window $0\\leqslant x\\leqslant6.3$"],
              ["x=1.18", "<b>menu → Analyze Graph → Intersection</b>; there is only one"]]}],
   "qs": [
    {"stem": "Solve for $0\\leqslant x\\leqslant2\\pi$.", "calc": True, "hint": "Both graphs pass through the origin, so $x=0$ is a solution too. " + INTERSECT, "web": LIST,
     "parts": [
      {"l": "a", "q": "$3\\sin x=x$", "t": "list", "a": ["0", "2.27886"], "show": "0,\\ 2.28", "chk": [0, 2.278863], "tol": 1e-5},
      {"l": "b", "q": "$\\sin2x=0.4x$", "t": "list", "a": ["0", "1.29787"], "show": "0,\\ 1.30", "chk": [0, 1.297870], "tol": 1e-5}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 12–13 are Section A (short) and questions 14–15 are Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 12, "stem": "$f(x)=4\\sin2x-1$.", "calc": False, "hint": "$\\sin2x$ goes from $-1$ to 1. For (c), $\\sin2x=\\tfrac12$ with $0\\leqslant2x\\leqslant2\\pi$.",
     "parts": [
      {"l": "a", "q": "Find the range of $f$.", "t": "ineq", "a": "-5<=y<=3", "show": "-5\\leqslant f(x)\\leqslant3", "marks": 2},
      {"l": "b", "q": "Write down the period of $f$.", "t": "num", "a": "pi", "exact": True, "show": "\\pi", "marks": 1},
      {"l": "c", "q": "Solve $f(x)=1$ for $0\\leqslant x\\leqslant\\pi$.", "t": "list", "a": ["pi/12", "5pi/12"], "exact": True, "show": "\\tfrac{\\pi}{12},\\ \\tfrac{5\\pi}{12}", "marks": 3, "web": PI_LIST}]},
    {"stem": None, "calc": False, "hint": "$\\cos2x=2\\cos^2x-1$ gives $2\\cos^2x+5\\cos x+2=0$. Factorise; $\\cos x=-2$ is impossible.",
     "parts": [{"l": "", "q": "Solve $\\cos2x+5\\cos x+3=0$ for $0\\leqslant x\\leqslant2\\pi$.", "t": "list", "a": ["2pi/3", "4pi/3"], "exact": True,
                "show": "\\cos x=-\\tfrac12;\\ \\tfrac{2\\pi}{3},\\ \\tfrac{4\\pi}{3}", "marks": 6, "web": PI_LIST}]},
    {"stem": "The temperature, $T$ °C, in a city $t$ hours after midnight is modelled by $T(t)=a\\sin\\bigl(b(t-c)\\bigr)+d$, where $a,\\ b>0$ and $0\\leqslant c<24$. The maximum temperature is 28 °C at 14 00 and the minimum is 16 °C at 02 00.", "calc": True,
     "hint": "The period is 24 hours. A sine graph crosses its principal axis going up a quarter-period before the maximum: $c=14-6$. For (e), graph $T$ and $y=25$ and subtract the times.",
     "parts": [
      {"l": "a", "q": "Find $a$ and $d$.", **fill(["a=", "d="], ["6", "22"], "a=6,\\ d=22"), "marks": 2},
      {"l": "b", "q": "Find $b$.", "t": "num", "a": "pi/12", "exact": True, "show": "\\tfrac{\\pi}{12}", "marks": 2},
      {"l": "c", "q": "Find $c$.", "t": "num", "a": "8", "show": "8", "marks": 2},
      {"l": "d", "q": "Find the temperature at 09 00.", "t": "num", "a": "6sin(pi/12)+22", "show": "23.6\\ ^\\circ\\text{C}", "marks": 2},
      {"l": "e", "q": "Find the length of time each day for which the temperature is above 25 °C.", "t": "num", "a": "8", "show": "t=10\\text{ to }18;\\ 8\\text{ hours}", "marks": 4}]},
    {"stem": None, "calc": False, "hint": "$\\sin2x=2\\sin x\\cos x$, then take out $\\cos x$. For (c), put each $x$ into $y=\\cos x$.",
     "parts": [
      {"l": "a", "q": "Show that $\\sin2x-\\cos x=0$ can be written as $\\cos x(2\\sin x-1)=0$.", "t": "self", "marks": 2, "show": "$\\sin2x-\\cos x=2\\sin x\\cos x-\\cos x=\\cos x(2\\sin x-1)$."},
      {"l": "b", "q": "Hence solve $\\sin2x-\\cos x=0$ for $0\\leqslant x\\leqslant2\\pi$.", "t": "list", "a": ["pi/6", "pi/2", "5pi/6", "3pi/2"], "exact": True,
       "show": "\\tfrac{\\pi}{6},\\ \\tfrac{\\pi}{2},\\ \\tfrac{5\\pi}{6},\\ \\tfrac{3\\pi}{2}", "marks": 4, "web": PI_LIST},
      {"l": "c", "q": "Hence find the coordinates of the points where the graphs of $y=\\sin2x$ and $y=\\cos x$ meet for $0\\leqslant x\\leqslant2\\pi$.", "t": "points",
       "a": ["(pi/6, sqrt(3)/2)", "(pi/2, 0)", "(5pi/6, -sqrt(3)/2)", "(3pi/2, 0)"], "exact": True,
       "show": "\\left(\\tfrac{\\pi}{6},\\tfrac{\\sqrt3}{2}\\right),\\ \\left(\\tfrac{\\pi}{2},0\\right),\\ \\left(\\tfrac{5\\pi}{6},-\\tfrac{\\sqrt3}{2}\\right),\\ \\left(\\tfrac{3\\pi}{2},0\\right)", "marks": 3,
       "web": "Type points like (pi/6, √3/2)."}]}]}
 ]},
]
