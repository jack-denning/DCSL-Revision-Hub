r"""0580 Extended booklets 22-24 (Geometry and mensuration), from the department's revision PDFs."""
from math import pi, sqrt, degrees, atan, asin
from common import choice, img

DEG = "Type the angle without the ° sign."
PI = "Type π as pi, e.g. 60 + 4.5pi."
EX = {"exact": True}


def reason(opts, a):
    return {"l": "", "q": "Reason:", **choice(opts, a)}


R_SEMI = "Angle in a semicircle"
R_TAN = "Tangent ⊥ radius"
R_CENTRE = "Angle at the centre is twice the angle at the circumference"
R_SAME = "Angles in the same segment"
R_CYCLIC = "Opposite angles of a cyclic quadrilateral"
R_ALT = "Alternate segment theorem"
R4 = [R_SEMI, R_CENTRE, R_SAME, R_ALT]

BOOKLETS = [
# ================================================================ 22
{
 "id": "22", "file": "booklets/22-circle-theorems.js", "pdf": "pdfs/0580-22-circle-theorems.pdf", "name": "Circle theorems",
 "keys": ["x2", "sqrt", "frac", "br"],
 "sections": [
  {"id": "angles", "tab": "Angles in circles", "title": "Angles in circles",
   "note": {"text": "Angle in a semicircle $=90^\\circ$. Tangent ⊥ radius. Angle at the centre $=2\\times$ angle at the circumference. Angles in the same segment are equal. "
                    "Opposite angles of a cyclic quadrilateral sum to $180^\\circ$. Alternate segment theorem: the angle between a tangent and a chord equals the angle in the alternate segment."},
   "examples": [{"q": "$O$ is the centre and angle $AOB=140^\\circ$. $C$ is on the major arc. Find angle $ACB$.",
     "rows": [["ACB=\\tfrac12\\times140=70^\\circ", "the angle at the centre is twice the angle at the circumference"]]}],
   "qs": [
    {"stem": "$AB$ is a diameter and $C$ lies on the circle. Angle $CAB=35^\\circ$.", "calc": False, "fig": img('22-q1', 'Circle with diameter AB and C on the circle; angle CAB = 35°', 180),
     "hint": "The angle in a semicircle is $90^\\circ$. Then use the angles in triangle $ABC$.",
     "parts": [
      {"l": "", "q": "Find angle $ACB$.", "t": "num", "a": "90", "show": "90^\\circ", "web": DEG},
      reason(R4, 0),
      {"l": "", "q": "Find angle $ABC$.", "t": "num", "a": "55", "show": "55^\\circ"}]},
    {"stem": "$O$ is the centre and $PT$ is a tangent at $T$. Angle $TOP=62^\\circ$.", "calc": False, "fig": img('22-q2', 'Circle centre O with tangent PT at T; angle TOP = 62°', 200),
     "hint": "Angle $OTP=90^\\circ$ because the tangent is perpendicular to the radius.",
     "parts": [
      {"l": "", "q": "Find angle $OPT$.", "t": "num", "a": "28", "show": "28^\\circ\\ (\\text{tangent}\\perp\\text{radius, so angle }OTP=90^\\circ)", "web": DEG},
      reason([R_TAN, R_SEMI, R_ALT, R_SAME], 0)]},
    {"stem": "$O$ is the centre. Angle $AOB=130^\\circ$.", "calc": False, "fig": img('22-q3', 'Circle centre O; angle AOB = 130°, C on the circle', 170),
     "hint": "The angle at the centre is twice the angle at the circumference.",
     "parts": [
      {"l": "", "q": "Find angle $ACB$.", "t": "num", "a": "65", "show": "65^\\circ", "web": DEG},
      reason(R4, 1)]},
    {"stem": "$A$, $B$, $C$ and $D$ lie on the circle. Angle $ADB=48^\\circ$.", "calc": False, "fig": img('22-q4', 'Circle with A, B, C, D; angle ADB = 48°', 170),
     "hint": "Angles $ADB$ and $ACB$ both stand on the chord $AB$.",
     "parts": [
      {"l": "", "q": "Find angle $ACB$.", "t": "num", "a": "48", "show": "48^\\circ", "web": DEG},
      reason(R4, 2)]},
    {"stem": "$ABCD$ is a cyclic quadrilateral. Angle $DAB=75^\\circ$ and angle $ABC=110^\\circ$.", "calc": False, "fig": img('22-q5', 'Cyclic quadrilateral ABCD', 170),
     "hint": "Opposite angles add up to $180^\\circ$: $BCD$ is opposite $DAB$, and $CDA$ is opposite $ABC$.",
     "parts": [{"l": "", "q": "Find angles $BCD$ and $CDA$.", "t": "fill", "pieces": [{"tex": "BCD="}, {"s": 0}, {"tex": "^\\circ\\qquad CDA="}, {"s": 1}, {"tex": "^\\circ"}],
                "slots": [{"a": "105"}, {"a": "70"}], "show": "BCD=105^\\circ,\\ CDA=70^\\circ"}]},
    {"stem": "$TA$ is a tangent to the circle at $A$. Angle $TAB=58^\\circ$.", "calc": False, "fig": img('22-q6', 'Circle with tangent TA; angle TAB = 58°, C on the circle', 200),
     "hint": "The angle between the tangent and the chord $AB$ equals the angle in the alternate segment.",
     "parts": [
      {"l": "", "q": "Find angle $ACB$.", "t": "num", "a": "58", "show": "58^\\circ", "web": DEG},
      reason(R4, 3)]}]},
  {"id": "chords", "tab": "Chords and tangents", "title": "Chords and tangents",
   "note": {"text": "The perpendicular bisector of a chord passes through the centre. Equal chords are equidistant from the centre. Tangents from an external point are equal in length."},
   "examples": [{"q": "A chord of length 24 cm is 5 cm from the centre. Find the radius.",
     "rows": [["\\text{half the chord}=12", "the perpendicular from the centre bisects the chord"], ["r=\\sqrt{12^2+5^2}=13\\text{ cm}", "Pythagoras"]]}],
   "qs": [
    {"stem": "$PA$ and $PB$ are tangents from $P$ to the circle with centre $O$. Angle $APB=50^\\circ$.", "calc": False, "fig": img('22-q7', 'Two tangents PA and PB to a circle centre O; angle APB = 50°', 220),
     "hint": "$PA=PB$, so triangle $PAB$ is isosceles. In quadrilateral $OAPB$, angles $OAP$ and $OBP$ are $90^\\circ$.",
     "parts": [{"l": "", "q": "Find angle $PAB$ and angle $AOB$.", "t": "fill", "pieces": [{"tex": "PAB="}, {"s": 0}, {"tex": "^\\circ\\qquad AOB="}, {"s": 1}, {"tex": "^\\circ"}],
                "slots": [{"a": "65"}, {"a": "130"}], "show": "PAB=65^\\circ\\ (PA=PB);\\ AOB=130^\\circ"}]},
    {"stem": None, "calc": False, "hint": "The perpendicular from $O$ cuts $AB$ in half, making a right-angled triangle with sides 8 and 10.",
     "parts": [{"l": "", "q": "A circle has centre $O$ and radius 10 cm. A chord $AB$ has length 16 cm. Find the perpendicular distance from $O$ to $AB$, in cm.", "t": "num", "a": "6", "show": "\\sqrt{10^2-8^2}=6\\text{ cm}"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "$A$, $B$ and $C$ lie on the circle with centre $O$. $TA$ is a tangent at $A$, and angle $TAB=54^\\circ$. Find, giving reasons,", "calc": False,
     "fig": img('22-q9', 'Circle centre O with tangent TA at A; angle TAB = 54°', 200), "web": DEG,
     "hint": "(a) Alternate segment theorem. (b) The angle at the centre is twice $ACB$. (c) Triangle $OAB$ is isosceles because $OA=OB$.",
     "parts": [
      {"l": "a", "q": "angle $ACB$", "t": "num", "a": "54", "show": "54^\\circ\\ (\\text{alternate segment})", "marks": 2},
      {"l": "b", "q": "angle $AOB$", "t": "num", "a": "108", "show": "108^\\circ\\ (\\text{angle at the centre})", "marks": 2},
      {"l": "c", "q": "angle $OAB$", "t": "num", "a": "36", "show": "36^\\circ\\ (\\text{triangle }OAB\\text{ is isosceles})", "marks": 2}]},
    {"stem": "$ABCD$ is a cyclic quadrilateral with $AB=AD$. Angle $BCD=110^\\circ$.", "calc": False, "fig": img('22-q10', 'Cyclic quadrilateral ABCD with AB = AD', 160),
     "hint": "$BAD$ is opposite $BCD$. Then triangle $ABD$ is isosceles.",
     "parts": [{"l": "", "q": "Find angle $BAD$ and angle $ABD$, giving reasons.", "t": "fill", "pieces": [{"tex": "BAD="}, {"s": 0}, {"tex": "^\\circ\\qquad ABD="}, {"s": 1}, {"tex": "^\\circ"}],
                "slots": [{"a": "70"}, {"a": "55"}], "show": "BAD=70^\\circ\\ (\\text{cyclic quadrilateral});\\ ABD=55^\\circ\\ (\\text{isosceles triangle})", "marks": 4}]},
    {"stem": "$PA$ and $PB$ are tangents from $P$ to a circle with centre $O$ and radius 5 cm. $OP=13$ cm.", "calc": True,
     "hint": "Angle $OAP=90^\\circ$. Use Pythagoras for $PA$, and $\\sin(APO)=\\tfrac5{13}$; angle $APB$ is twice angle $APO$.",
     "parts": [
      {"l": "a", "q": "Find the length of $PA$, in cm.", "t": "num", "a": "12", "show": "12\\text{ cm}", "marks": 2},
      {"l": "b", "q": "Find angle $APB$.", "t": "num", "a": "45.2", "show": "45.2^\\circ", "marks": 2, "chk": 2 * degrees(asin(5 / 13)), "tol": 0.05, "web": DEG},
      {"l": "c", "q": "Find the area of the quadrilateral $OAPB$, in cm².", "t": "num", "a": "60", "show": "60\\text{ cm}^2", "marks": 2, "chk": 2 * 0.5 * 5 * 12}]}]}]},
# ================================================================ 23
{
 "id": "23", "file": "booklets/23-area-perimeter-and-circles.js", "pdf": "pdfs/0580-23-area-perimeter-and-circles.pdf", "name": "Area, perimeter and circles",
 "keys": ["x2", "sqrt", "frac", "pi", "br"],
 "sections": [
  {"id": "units", "tab": "Units", "title": "Units",
   "note": {"text": "1 m² = 10 000 cm², 1 cm² = 100 mm², 1 cm³ = 1 ml, 1000 cm³ = 1 litre, 1 m³ = 1000 litres. For areas, square the length conversion; for volumes, cube it."},
   "examples": [{"q": "Convert 3.2 m² to cm².",
     "rows": [["1\\text{ m}=100\\text{ cm, so }1\\text{ m}^2=100^2=10\\,000\\text{ cm}^2", ""], ["3.2\\times10\\,000=32\\,000\\text{ cm}^2", ""]]}],
   "qs": [
    {"stem": "Convert", "calc": False, "web": "Type the number only.", "hint": "Lengths: 1 km = 1000 m, 1 cm = 10 mm. Areas: square the factor. 1000 cm³ = 1 litre and 1 m³ = 1000 litres.",
     "parts": [
      {"l": "a", "q": "3.5 km to m", "t": "num", "a": "3500", "show": "3500\\text{ m}"},
      {"l": "b", "q": "450 mm to cm", "t": "num", "a": "45", "show": "45\\text{ cm}"},
      {"l": "c", "q": "2.4 m² to cm²", "t": "num", "a": "24000", "show": "24\\,000\\text{ cm}^2"},
      {"l": "d", "q": "6500 cm³ to litres", "t": "num", "a": "6.5", "show": "6.5\\text{ litres}"},
      {"l": "e", "q": "0.8 m³ to litres", "t": "num", "a": "800", "show": "800\\text{ litres}"},
      {"l": "f", "q": "35 000 mm² to cm²", "t": "num", "a": "350", "show": "350\\text{ cm}^2"}]}]},
  {"id": "area", "tab": "Area and perimeter", "title": "Area and perimeter",
   "note": {"text": "Parallelogram $=bh$. Trapezium $=\\tfrac12(a+b)h$. Triangle $=\\tfrac12bh$ (the only one of these given in the List of formulas). The height is always perpendicular to the base."},
   "examples": [{"q": "A trapezium has parallel sides 5 cm and 9 cm, 6 cm apart. Find its area.",
     "rows": [["\\tfrac12(5+9)\\times6=42\\text{ cm}^2", "average of the parallel sides × the distance between them"]]}],
   "qs": [
    {"stem": "Find the area of", "calc": False, "hint": "Use the formulas in the key ideas box. For (d), the perimeter gives the width: $2\\times9+2w=30$.",
     "parts": [
      {"l": "a", "q": "a triangle with base 12 cm and height 7 cm", "t": "num", "a": "42", "show": "42\\text{ cm}^2"},
      {"l": "b", "q": "a parallelogram with base 9 cm and height 5 cm", "t": "num", "a": "45", "show": "45\\text{ cm}^2"},
      {"l": "c", "q": "a trapezium with parallel sides 6 cm and 10 cm, 4 cm apart", "t": "num", "a": "32", "show": "32\\text{ cm}^2"},
      {"l": "d", "q": "a rectangle with perimeter 30 cm and length 9 cm", "t": "num", "a": "54", "show": "54\\text{ cm}^2"}]}]},
  {"id": "circles", "tab": "Circles and sectors", "title": "Circles, arcs and sectors",
   "note": {"text": "$C=2\\pi r$ and $A=\\pi r^2$ (given). Arc length $=\\dfrac{\\theta}{360}\\times2\\pi r$ and sector area $=\\dfrac{\\theta}{360}\\times\\pi r^2$ (not given). "
                    "The perimeter of a sector is the arc plus two radii."},
   "examples": [{"q": "A sector has radius 6 cm and angle 120°. Find its arc length and area, in terms of $\\pi$.",
     "rows": [["\\text{arc}=\\tfrac{120}{360}\\times2\\pi\\times6=4\\pi\\text{ cm}", "$\\tfrac{120}{360}=\\tfrac13$"], ["\\text{area}=\\tfrac13\\times\\pi\\times36=12\\pi\\text{ cm}^2", ""]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "Circumference $2\\pi r$; area $\\pi r^2$. Halve a diameter to get the radius. For (d), $2\\pi r=50$.",
     "parts": [
      {"l": "a", "q": "Find the circumference of a circle of radius 7 cm.", "t": "num", "a": "44.0", "show": "44.0\\text{ cm}", "chk": 2 * pi * 7, "tol": 0.05},
      {"l": "b", "q": "Find the area of a circle of diameter 10 cm.", "t": "num", "a": "78.5", "show": "78.5\\text{ cm}^2", "chk": pi * 25, "tol": 0.05},
      {"l": "c", "q": "Find the area of a circle of radius 6 cm, in terms of $\\pi$.", "t": "num", "a": "36pi", **EX, "show": "36\\pi\\text{ cm}^2", "web": PI},
      {"l": "d", "q": "A circle has circumference 50 cm. Find its radius.", "t": "num", "a": "7.96", "show": "7.96\\text{ cm}", "chk": 50 / (2 * pi), "tol": 0.005}]},
    {"stem": None, "calc": True, "hint": "Arc $=\\tfrac{\\theta}{360}\\times2\\pi r$; area $=\\tfrac{\\theta}{360}\\times\\pi r^2$. The perimeter adds two radii to the arc.",
     "parts": [
      {"l": "a", "q": "A sector has radius 9 cm and angle 40°. Find its arc length and area, in terms of $\\pi$.", "t": "fill", "pieces": [{"tex": "\\text{arc}="}, {"s": 0}, {"tex": "\\text{ cm}\\qquad\\text{area}="}, {"s": 1}, {"tex": "\\text{ cm}^2"}],
       "slots": [{"a": "2pi"}, {"a": "9pi"}], "show": "2\\pi\\text{ cm};\\ 9\\pi\\text{ cm}^2", "web": PI},
      {"l": "b", "q": "A sector has radius 12 cm and angle 150°. Find its perimeter.", "t": "num", "a": "55.4", "show": "24+10\\pi=55.4\\text{ cm}", "chk": 24 + 10 * pi, "tol": 0.05},
      {"l": "c", "q": "A sector of radius 8 cm has area 30 cm². Find its angle.", "t": "num", "a": "53.7", "show": "53.7^\\circ", "chk": 30 * 360 / (64 * pi), "tol": 0.05, "web": DEG},
      {"l": "d", "q": "Find the area of a major sector of radius 5 cm with angle 300°.", "t": "num", "a": "65.4", "show": "\\tfrac{125\\pi}{6}=65.4\\text{ cm}^2", "chk": 125 * pi / 6, "tol": 0.05}]}]},
  {"id": "compound", "tab": "Compound shapes", "title": "Compound shapes",
   "note": {"text": "Split the shape into parts you know. For the perimeter, include only the outside edges."},
   "examples": [{"q": "A shape is a square of side 4 cm with a semicircle on one side. Find its perimeter in terms of $\\pi$.",
     "rows": [["3\\times4=12\\text{ cm}", "three outside edges of the square"], ["\\tfrac12\\times\\pi\\times4=2\\pi\\text{ cm}", "half the circumference of a circle with diameter 4"], ["12+2\\pi\\text{ cm}", ""]]}],
   "qs": [
    {"stem": "The shape is a rectangle 10 cm by 6 cm with a semicircle on one of the shorter sides. Find, in terms of $\\pi$,", "calc": False, "fig": img('23-q5', 'Rectangle 10 cm by 6 cm with a semicircle on the 6 cm side', 260),
     "hint": "The semicircle has radius 3 cm. Its curved edge is half of $2\\pi\\times3$. The perimeter does not include the dashed line.", "web": PI,
     "parts": [
      {"l": "a", "q": "its area", "t": "num", "a": "60+4.5pi", **EX, "show": "60+4.5\\pi\\text{ cm}^2"},
      {"l": "b", "q": "its perimeter", "t": "num", "a": "26+3pi", **EX, "show": "26+3\\pi\\text{ cm}"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "A running track has two straight sections, each 100 m long, joined by two semicircles of diameter 64 m.", "calc": True,
     "hint": "The two semicircles make a full circle of diameter 64 m (radius 32 m).",
     "parts": [
      {"l": "a", "q": "Find the length of the track, in m.", "t": "num", "a": "401", "show": "200+64\\pi=401\\text{ m}", "marks": 2, "chk": 200 + 64 * pi, "tol": 0.5},
      {"l": "b", "q": "Find the area enclosed by the track, in m².", "t": "num", "a": "9620", "show": "6400+1024\\pi=9620\\text{ m}^2", "marks": 2, "chk": 6400 + 1024 * pi, "tol": 5}]},
    {"stem": "A sector has angle 72° and arc length $4\\pi$ cm.", "calc": False, "hint": "$\\tfrac{72}{360}=\\tfrac15$, so $\\tfrac15\\times2\\pi r=4\\pi$.",
     "parts": [
      {"l": "a", "q": "Find the radius, in cm.", "t": "num", "a": "10", "show": "r=10\\text{ cm}", "marks": 2},
      {"l": "b", "q": "Find the area of the sector in terms of $\\pi$.", "t": "num", "a": "20pi", **EX, "show": "20\\pi\\text{ cm}^2", "marks": 2, "web": PI}]},
    {"stem": None, "calc": True, "hint": "$\\pi r^2=200$, so $r=\\sqrt{\\tfrac{200}{\\pi}}$. Keep the full value, then find $2\\pi r$.",
     "parts": [{"l": "", "q": "A circle has area 200 cm². Find its circumference, in cm.", "t": "num", "a": "50.1", "show": "r=7.98\\text{ cm};\\ C=50.1\\text{ cm}", "marks": 3, "chk": 2 * pi * sqrt(200 / pi), "tol": 0.05}]},
    {"stem": "The diagram shows a square of side 8 cm. A quarter circle of radius 8 cm is drawn with its centre at one corner. Find, in terms of $\\pi$,", "calc": False,
     "fig": img('23-q9', 'Square of side 8 cm with a quarter circle; the corner outside the arc is shaded', 160), "web": PI,
     "hint": "Shaded area = square − quarter circle. The perimeter is two sides of the square plus the quarter arc.",
     "parts": [
      {"l": "a", "q": "the shaded area,", "t": "num", "a": "64-16pi", **EX, "show": "64-16\\pi\\text{ cm}^2", "marks": 2},
      {"l": "b", "q": "the perimeter of the shaded region.", "t": "num", "a": "16+4pi", **EX, "show": "16+4\\pi\\text{ cm}", "marks": 2}]}]}]},
# ================================================================ 24
{
 "id": "24", "file": "booklets/24-surface-area-and-volume.js", "pdf": "pdfs/0580-24-surface-area-and-volume.pdf", "name": "Surface area and volume",
 "keys": ["x2", "pow", "sqrt", "frac", "pi", "br"],
 "sections": [
  {"id": "prisms", "tab": "Prisms and cylinders", "title": "Prisms and cylinders",
   "note": {"text": "Prism: $V=Al$, where $A$ is the area of the cross-section. Cylinder: $V=\\pi r^2h$ and curved surface area $=2\\pi rh$ (given). Remember to add the ends for the total surface area."},
   "examples": [{"q": "A cylinder has radius 3 cm and height 5 cm. Find its total surface area in terms of $\\pi$.",
     "rows": [["\\text{curved}=2\\pi\\times3\\times5=30\\pi", ""], ["\\text{ends}=2\\times\\pi\\times3^2=18\\pi", "two circles"], ["\\text{total}=48\\pi\\text{ cm}^2", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Volume $=5\\times4\\times3$. Surface area: three pairs of rectangles.",
     "parts": [{"l": "", "q": "A cuboid measures 5 cm by 4 cm by 3 cm. Find its volume and its surface area.", "t": "fill",
                "pieces": [{"tex": "V="}, {"s": 0}, {"tex": "\\text{ cm}^3\\qquad\\text{SA}="}, {"s": 1}, {"tex": "\\text{ cm}^2"}], "slots": [{"a": "60"}, {"a": "94"}], "show": "60\\text{ cm}^3;\\ 94\\text{ cm}^2"}]},
    {"stem": None, "calc": False, "hint": "Area of the triangle $=\\tfrac12\\times6\\times4$, then multiply by the length.",
     "parts": [{"l": "", "q": "A prism has a triangular cross-section with base 6 cm and height 4 cm. The prism is 10 cm long. Find its volume, in cm³.", "t": "num", "a": "120", "show": "120\\text{ cm}^3"}]},
    {"stem": "A cylinder has radius 4 cm and height 10 cm. Find, in terms of $\\pi$ and to 3 significant figures,", "calc": True, "hint": "$V=\\pi\\times16\\times10$. Total surface area = curved surface + two circular ends.",
     "parts": [
      {"l": "a", "q": "its volume", "t": "fill", "pieces": [{"s": 0}, {"tex": "\\text{ cm}^3="}, {"s": 1}, {"tex": "\\text{ cm}^3"}], "slots": [{"a": "160pi"}, {"a": "503", "approx": True}], "show": "160\\pi=503\\text{ cm}^3", "web": PI},
      {"l": "b", "q": "its total surface area", "t": "fill", "pieces": [{"s": 0}, {"tex": "\\text{ cm}^2="}, {"s": 1}, {"tex": "\\text{ cm}^2"}], "slots": [{"a": "112pi"}, {"a": "352", "approx": True}], "show": "112\\pi=352\\text{ cm}^2"}]}]},
  {"id": "cones", "tab": "Pyramids, cones, spheres", "title": "Pyramids, cones and spheres",
   "note": {"text": "Pyramid $V=\\tfrac13Ah$. Cone $V=\\tfrac13\\pi r^2h$, curved area $\\pi rl$. Sphere $V=\\tfrac43\\pi r^3$, area $4\\pi r^2$ (all given). "
                    "The slant height $l$ of a cone comes from Pythagoras: $l^2=r^2+h^2$."},
   "examples": [{"q": "A cone has radius 5 cm and height 12 cm. Find its curved surface area in terms of $\\pi$.",
     "rows": [["l=\\sqrt{5^2+12^2}=13", "slant height first"], ["\\pi rl=\\pi\\times5\\times13=65\\pi\\text{ cm}^2", ""]]}],
   "qs": [
    {"stem": "A cone has radius 6 cm and height 8 cm.", "calc": True, "hint": "$l=\\sqrt{6^2+8^2}$. Total surface area = curved surface + the circular base.",
     "parts": [
      {"l": "a", "q": "Find the slant height, in cm.", "t": "num", "a": "10", "show": "10\\text{ cm}"},
      {"l": "b", "q": "Find the volume, in cm³.", "t": "num", "a": "96pi", "show": "96\\pi=302\\text{ cm}^3", "web": "Type it in terms of π (96pi) or to 3 s.f."},
      {"l": "c", "q": "Find the total surface area, in cm².", "t": "num", "a": "96pi", "show": "96\\pi=302\\text{ cm}^2"}]},
    {"stem": None, "calc": True, "hint": "Sphere: $V=\\tfrac43\\pi r^3$, $A=4\\pi r^2$. A solid hemisphere has a curved half ($2\\pi r^2$) and a flat circle ($\\pi r^2$).",
     "parts": [
      {"l": "a", "q": "Find the volume and surface area of a sphere of radius 3 cm.", "t": "fill", "pieces": [{"tex": "V="}, {"s": 0}, {"tex": "\\text{ cm}^3\\qquad A="}, {"s": 1}, {"tex": "\\text{ cm}^2"}],
       "slots": [{"a": "36pi", "approx": True}, {"a": "36pi", "approx": True}], "show": "36\\pi=113\\text{ cm}^3;\\ 36\\pi=113\\text{ cm}^2"},
      {"l": "b", "q": "Find the total surface area of a solid hemisphere of radius 3 cm.", "t": "num", "a": "27pi", "show": "27\\pi=84.8\\text{ cm}^2"},
      {"l": "c", "q": "Find the volume of a pyramid with a square base of side 6 cm and height 10 cm.", "t": "num", "a": "120", "show": "120\\text{ cm}^3"}]},
    {"stem": None, "calc": True, "hint": "Substitute into the volume formula, then rearrange. For (b), divide by $\\tfrac43\\pi$ and take the cube root.",
     "parts": [
      {"l": "a", "q": "A cylinder has volume 1000 cm³ and radius 5 cm. Find its height.", "t": "num", "a": "12.7", "show": "12.7\\text{ cm}", "chk": 1000 / (25 * pi), "tol": 0.05},
      {"l": "b", "q": "A sphere has volume 500 cm³. Find its radius.", "t": "num", "a": "4.92", "show": "4.92\\text{ cm}", "chk": (375 / pi) ** (1 / 3), "tol": 0.005},
      {"l": "c", "q": "A cone has volume $12\\pi$ cm³ and radius 3 cm. Find its height.", "t": "num", "a": "4", "show": "4\\text{ cm}"}]}]},
  {"id": "compound", "tab": "Compound solids", "title": "Compound solids and frustums",
   "note": {"text": "A frustum is a large cone with a small similar cone removed. Use similar triangles to find the missing height. For a compound solid, add the volumes; for its surface area, include only the outside surfaces."},
   "examples": [{"q": "A cone of height 10 cm and radius 4 cm has its top 5 cm cut off. Find the radius of the cut.",
     "rows": [["\\dfrac{r}{4}=\\dfrac{5}{10}", "the small cone is similar to the large cone"], ["r=2\\text{ cm}", ""]]}],
   "qs": [
    {"stem": "A solid is made from a cylinder of radius 3 cm and height 8 cm with a hemisphere of radius 3 cm on top.", "calc": True,
     "hint": "Volume: $\\pi\\times9\\times8+\\tfrac23\\pi\\times27$. Surface: base circle + curved cylinder + curved hemisphere ($2\\pi r^2$).",
     "parts": [{"l": "", "q": "Find its volume and total surface area.", "t": "fill", "pieces": [{"tex": "V="}, {"s": 0}, {"tex": "\\text{ cm}^3\\qquad A="}, {"s": 1}, {"tex": "\\text{ cm}^2"}],
                "slots": [{"a": "90pi", "approx": True}, {"a": "75pi", "approx": True}], "show": "90\\pi=283\\text{ cm}^3;\\ 75\\pi=236\\text{ cm}^2", "web": "Type each in terms of π (e.g. 90pi) or to 3 s.f."}]},
    {"stem": "A cone has base radius 6 cm and height 12 cm. The top is cut off parallel to the base, 6 cm above it, leaving a frustum with top radius 3 cm.", "calc": True,
     "hint": "Volume of the frustum = large cone − small cone: $\\tfrac13\\pi(36\\times12-9\\times6)$.",
     "parts": [{"l": "", "q": "Find the volume of the frustum, in cm³.", "t": "num", "a": "126pi", "show": "\\tfrac13\\pi(36\\times12-9\\times6)=126\\pi=396\\text{ cm}^3"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "A cylindrical water tank has radius 40 cm and height 1.2 m.", "calc": True, "hint": "Work in cm: height 120 cm. 1000 cm³ = 1 litre.",
     "parts": [
      {"l": "a", "q": "Find the capacity of the tank in litres.", "t": "num", "a": "603", "show": "603\\text{ litres}", "marks": 3, "chk": pi * 1600 * 120 / 1000, "tol": 0.5},
      {"l": "b", "q": "Water flows in at 8 litres per minute. Find the time to fill the empty tank, to the nearest minute.", "t": "num", "a": "75", "show": "75\\text{ minutes}", "marks": 2}]},
    {"stem": None, "calc": True, "hint": "Sphere: $\\tfrac43\\pi\\times216=288\\pi$. Each cone: $\\tfrac13\\pi\\times4\\times3=4\\pi$.",
     "parts": [{"l": "", "q": "A metal sphere of radius 6 cm is melted down and made into cones of radius 2 cm and height 3 cm. How many cones can be made?", "t": "num", "a": "72", "show": "288\\pi\\div4\\pi=72", "marks": 3}]},
    {"stem": "A cone has radius 5 cm and slant height 13 cm.", "calc": True, "hint": "$h=\\sqrt{13^2-5^2}$. Total surface area $=\\pi rl+\\pi r^2$.",
     "parts": [
      {"l": "a", "q": "Find the height, in cm.", "t": "num", "a": "12", "show": "12\\text{ cm}", "marks": 2},
      {"l": "b", "q": "Find the volume, in cm³.", "t": "num", "a": "100pi", "show": "100\\pi=314\\text{ cm}^3", "marks": 2},
      {"l": "c", "q": "Find the total surface area, in cm².", "t": "num", "a": "90pi", "show": "90\\pi=283\\text{ cm}^2", "marks": 2}]},
    {"stem": None, "calc": True, "hint": "Extend the bucket to a full cone. By similar triangles, the full cone has height 60 cm and the removed cone 40 cm.",
     "parts": [{"l": "", "q": "A bucket is a frustum with top radius 15 cm, base radius 10 cm and height 20 cm. Find its capacity in litres.", "t": "num", "a": "9.95",
                "show": "\\tfrac13\\pi(225\\times60-100\\times40)=9950\\text{ cm}^3=9.95\\text{ litres}", "marks": 5, "chk": pi / 3 * (225 * 60 - 100 * 40) / 1000, "tol": 0.005}]}]}]},
]
