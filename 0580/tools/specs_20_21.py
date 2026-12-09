r"""0580 Extended booklets 20-21 (Geometry), from the department's revision PDFs."""
from common import choice, img, ratio

DEG = "Type the angle without the ° sign."

BOOKLETS = [
# ================================================================ 20
{
 "id": "20", "file": "booklets/20-similarity.js", "pdf": "pdfs/0580-20-similarity.pdf", "name": "Similarity",
 "keys": ["x2", "pow", "sqrt", "frac", "br"],
 "sections": [
  {"id": "similar", "tab": "Similar shapes", "title": "Similar shapes",
   "note": {"text": "Similar shapes have equal angles and corresponding lengths in the same ratio. Find the scale factor $k=\\dfrac{\\text{new length}}{\\text{old length}}$. "
                    "To show two triangles are similar, show that their angles are equal, giving a reason for each (common angle, alternate angles, vertically opposite angles)."},
   "examples": [{"q": "Triangles $ABC$ and $DEF$ are similar with $AB=4$ cm and $DE=10$ cm. $BC=6$ cm. Find $EF$.",
     "rows": [["k=\\dfrac{10}{4}=2.5", "corresponding sides $DE$ and $AB$"], ["EF=6\\times2.5=15\\text{ cm}", ""]]}],
   "qs": [
    {"stem": "Triangles $ABC$ and $PQR$ are similar. $AB=6$ cm, $BC=8$ cm, $AC=9$ cm and $PQ=9$ cm, where $PQ$ corresponds to $AB$.", "calc": False,
     "hint": "The scale factor is $\\tfrac96=1.5$. Multiply the other sides of $ABC$ by it.",
     "parts": [{"l": "", "q": "Find $QR$ and $PR$.", "t": "fill", "pieces": [{"tex": "QR="}, {"s": 0}, {"tex": "\\text{ cm}\\qquad PR="}, {"s": 1}, {"tex": "\\text{ cm}"}],
                "slots": [{"a": "12"}, {"a": "13.5"}], "show": "k=1.5;\\ QR=12\\text{ cm},\\ PR=13.5\\text{ cm}"}]},
    {"stem": "In the diagram, $DE$ is parallel to $BC$. $AD=4$ cm, $DB=6$ cm, $DE=5$ cm and $AE=3$ cm.", "calc": False, "fig": img('20-q2', 'Triangle ABC with DE parallel to BC', 200),
     "hint": "Triangles $ADE$ and $ABC$ are similar. $AB=4+6=10$, so $k=\\tfrac{10}4$.",
     "parts": [
      {"l": "a", "q": "Find $BC$, in cm.", "t": "num", "a": "12.5", "show": "k=\\tfrac{10}4;\\ BC=12.5\\text{ cm}"},
      {"l": "b", "q": "Find $EC$, in cm.", "t": "num", "a": "4.5", "show": "AC=7.5,\\text{ so }EC=4.5\\text{ cm}", "hint": "$AC=3\\times2.5=7.5$, then subtract $AE$."}]},
    {"stem": "In triangle $ABC$, $X$ lies on $AB$ and $Y$ lies on $AC$, with angle $AXY$ = angle $ACB$.", "calc": False, "fig": img('20-q3', 'Triangle ABC with X on AB and Y on AC', 220),
     "hint": "$AX$ corresponds to $AC$ and $AY$ corresponds to $AB$, so $\\dfrac{AY}{AB}=\\dfrac{AX}{AC}$.",
     "parts": [
      {"l": "a", "q": "Explain why triangles $AXY$ and $ACB$ are similar.", "t": "self", "show": "Angle $A$ is common, and angle $AXY$ = angle $ACB$, so the third angles are equal too: all three angles are equal."},
      {"l": "b", "q": "$AX=4$ cm, $AC=10$ cm and $AB=12$ cm. Find $AY$, in cm.", "t": "num", "a": "4.8", "show": "\\dfrac{AY}{AB}=\\dfrac{AX}{AC};\\ AY=4.8\\text{ cm}"}]}]},
  {"id": "areavolume", "tab": "Area and volume", "title": "Area and volume",
   "note": {"text": "If the length scale factor is $k$, the area scale factor is $k^2$ and the volume scale factor is $k^3$. "
                    "To go back from areas or volumes to lengths, take the square root or the cube root."},
   "examples": [{"q": "Two similar jugs have heights 10 cm and 15 cm. The small one holds 400 ml. How much does the large one hold?",
     "rows": [["k=\\dfrac{15}{10}=1.5", "length scale factor"], ["k^3=3.375", "volume scale factor"], ["400\\times3.375=1350\\text{ ml}", ""]]}],
   "qs": [
    {"stem": "Two similar cylinders have heights 6 cm and 9 cm.", "calc": False, "hint": "$k=\\tfrac96=1.5$. Areas: $k^2=2.25$. Volumes: $k^3=3.375$.",
     "parts": [
      {"l": "a", "q": "Find the ratio of their surface areas.", **ratio(4, 9)},
      {"l": "b", "q": "The smaller cylinder has volume 80 cm³. Find the volume of the larger cylinder, in cm³.", "t": "num", "a": "270", "show": "270\\text{ cm}^3"}]},
    {"stem": None, "calc": False, "hint": "The area scale factor is $\\tfrac{45}{20}=\\tfrac94$, so the length scale factor is $\\sqrt{\\tfrac94}=\\tfrac32$.",
     "parts": [{"l": "", "q": "Two similar shapes have areas 20 cm² and 45 cm². A length on the smaller shape is 4 cm. Find the corresponding length on the larger shape, in cm.", "t": "num", "a": "6", "show": "6\\text{ cm}"}]},
    {"stem": "Two similar bottles have volumes 250 ml and 2000 ml.", "calc": False, "hint": "The volume scale factor is 8, so the length scale factor is $\\sqrt[3]8=2$ and the area scale factor is 4.",
     "parts": [
      {"l": "a", "q": "The smaller bottle is 12 cm tall. Find the height of the larger bottle, in cm.", "t": "num", "a": "24", "show": "24\\text{ cm}"},
      {"l": "b", "q": "The label on the smaller bottle has area 30 cm². Find the area of the label on the larger bottle, in cm².", "t": "num", "a": "120", "show": "120\\text{ cm}^2"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "Two solid cones are similar. Their heights are 8 cm and 12 cm. The smaller cone has volume 96 cm³ and curved surface area 60 cm².", "calc": True,
     "hint": "$k=1.5$, $k^2=2.25$, $k^3=3.375$. Mass goes with volume.",
     "parts": [
      {"l": "a", "q": "Find the volume of the larger cone, in cm³.", "t": "num", "a": "324", "show": "324\\text{ cm}^3", "marks": 2, "chk": 96 * 1.5 ** 3},
      {"l": "b", "q": "Find the curved surface area of the larger cone, in cm².", "t": "num", "a": "135", "show": "135\\text{ cm}^2", "marks": 2, "chk": 60 * 1.5 ** 2},
      {"l": "c", "q": "The larger cone has mass 1.62 kg. The cones are made of the same material. Find the mass of the smaller cone, in kg.", "t": "num", "a": "0.48", "show": "0.48\\text{ kg}", "marks": 2, "chk": 1.62 / 1.5 ** 3}]},
    {"stem": "The lines $AE$ and $BD$ meet at $C$. $AB$ is parallel to $DE$. $AB=6$ cm, $DE=9$ cm, $AC=4$ cm and $CD=7.5$ cm.", "calc": False, "fig": img('20-q8', 'Two triangles ABC and EDC meeting at C, with AB parallel to DE', 180),
     "hint": "$DE$ corresponds to $AB$, so $k=\\tfrac96=1.5$. $CE$ corresponds to $AC$, and $CD$ corresponds to $BC$.",
     "parts": [
      {"l": "a", "q": "Explain why triangles $ABC$ and $EDC$ are similar.", "t": "self", "marks": 2,
       "show": "The vertically opposite angles at $C$ are equal, and the alternate angles $BAC=DEC$ (and $ABC=EDC$) are equal, so all three angles are equal."},
      {"l": "b", "q": "Find $CE$, in cm.", "t": "num", "a": "6", "show": "6\\text{ cm}", "marks": 2},
      {"l": "c", "q": "Find $BC$, in cm.", "t": "num", "a": "5", "show": "5\\text{ cm}", "marks": 2}]},
    {"stem": "A model car is made to a scale of $1:40$.", "calc": True, "hint": "Lengths × 40, areas × $40^2=1600$, volumes × $40^3=64\\,000$. 1 litre = 1000 cm³ and 1 m² = 10 000 cm².",
     "parts": [
      {"l": "a", "q": "The real car is 4.2 m long. Find the length of the model in centimetres.", "t": "num", "a": "10.5", "show": "10.5\\text{ cm}", "marks": 1},
      {"l": "b", "q": "The windscreen of the model has area 9 cm². Find the area of the real windscreen in m².", "t": "num", "a": "1.44", "show": "14\\,400\\text{ cm}^2=1.44\\text{ m}^2", "marks": 3, "chk": 9 * 1600 / 10000},
      {"l": "c", "q": "The real fuel tank holds 50 litres. Find the capacity of the model’s fuel tank in cm³.", "t": "num", "a": "0.781", "show": "0.781\\text{ cm}^3", "marks": 2, "chk": 50000 / 64000, "tol": 0.0005}]}]}]},
# ================================================================ 21
{
 "id": "21", "file": "booklets/21-angles-and-polygons.js", "pdf": "pdfs/0580-21-angles-and-polygons.pdf", "name": "Angles and polygons",
 "keys": ["frac", "br"],
 "sections": [
  {"id": "facts", "tab": "Angle facts", "title": "Angle facts",
   "note": {"text": "Angles at a point sum to 360°; on a straight line to 180°; in a triangle to 180°; in a quadrilateral to 360°. Vertically opposite angles are equal. Always give a reason."},
   "examples": [{"q": "Angles $x^\\circ$, $3x^\\circ$ and $40^\\circ$ form a triangle. Find $x$.",
     "rows": [["x+3x+40=180", "angles in a triangle"], ["4x=140,\\quad x=35", ""]]}],
   "qs": [
    {"stem": "Find $x$.", "calc": False, "hint": "Write an equation using the right angle fact (straight line 180°, point 360°, triangle 180°, quadrilateral 360°), then solve.",
     "parts": [
      {"l": "a", "q": "Angles $x^\\circ$, $2x^\\circ$ and $3x^\\circ$ lie on a straight line.", "t": "num", "a": "30", "show": "30"},
      {"l": "b", "q": "Angles $110^\\circ$, $2x^\\circ$ and $(x+40)^\\circ$ meet at a point.", "t": "num", "a": "70", "show": "70"},
      {"l": "c", "q": "A triangle has angles $x^\\circ$, $(x+20)^\\circ$ and $2x^\\circ$.", "t": "num", "a": "40", "show": "40"},
      {"l": "d", "q": "A quadrilateral has angles $80^\\circ$, $100^\\circ$, $x^\\circ$ and $2x^\\circ$.", "t": "num", "a": "60", "show": "60"}]},
    {"stem": None, "calc": False, "web": "Type the angles without the ° sign, separated by commas.", "hint": "The two base angles of an isosceles triangle are equal, and all three angles add up to 180°.",
     "parts": [
      {"l": "a", "q": "An isosceles triangle has an angle of 40° between its two equal sides. Find the other angles.", "t": "list", "noX": True, "a": ["70", "70"], "show": "70^\\circ,\\ 70^\\circ"},
      {"l": "b", "q": "An isosceles triangle has two base angles of 40°. Find the third angle.", "t": "num", "a": "100", "show": "100^\\circ"}]}]},
  {"id": "parallel", "tab": "Parallel lines", "title": "Parallel lines",
   "note": {"text": "Corresponding angles are equal. Alternate angles are equal. Co-interior angles add up to 180°."},
   "examples": [{"q": "Two parallel lines are crossed by a line. One angle is $72^\\circ$. What is the co-interior angle to it?",
     "rows": [["180-72=108^\\circ", "co-interior angles add up to 180°"]]}],
   "qs": [
    {"stem": "The two horizontal lines are parallel. Find $a$, $b$ and $c$, giving a reason for each.", "calc": False, "fig": img('21-q3', 'Two parallel lines crossed by a line, with 65° at the top and angles a, b, c at the bottom', 240),
     "hint": "$a$ is in the same position as the 65° angle. $b$ is next to $a$ on a straight line. $c$ is opposite $a$.",
     "parts": [
      {"l": "", "q": "$a=$", "t": "num", "a": "65", "show": "65^\\circ", "web": DEG},
      {"l": "", "q": "Reason for $a$:", **choice(["Corresponding angles", "Alternate angles", "Co-interior angles", "Angles on a straight line"], 0)},
      {"l": "", "q": "$b=$", "t": "num", "a": "115", "show": "115^\\circ"},
      {"l": "", "q": "Reason for $b$:", **choice(["Vertically opposite angles", "Angles on a straight line", "Alternate angles", "Angles at a point"], 1)},
      {"l": "", "q": "$c=$", "t": "num", "a": "65", "show": "65^\\circ"},
      {"l": "", "q": "Reason for $c$:", **choice(["Co-interior angles", "Angles on a straight line", "Vertically opposite to a", "Corresponding angles"], 2, "\\text{vertically opposite to }a")}]}]},
  {"id": "polygons", "tab": "Polygons", "title": "Polygons",
   "note": {"text": "Sum of interior angles of an $n$-sided polygon $=(n-2)\\times180^\\circ$. Exterior angles sum to 360°. For a regular polygon, each exterior angle $=\\dfrac{360^\\circ}{n}$, and interior + exterior $=180^\\circ$."},
   "examples": [{"q": "Find each interior angle of a regular octagon.",
     "rows": [["\\text{exterior}=\\dfrac{360}8=45^\\circ", ""], ["\\text{interior}=180-45=135^\\circ", "interior and exterior make a straight line"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Use the exterior angle: it is $360\\div n$, and the interior angle is $180°$ minus it.",
     "parts": [
      {"l": "a", "q": "Find the sum of the interior angles of a hexagon.", "t": "num", "a": "720", "show": "720^\\circ"},
      {"l": "b", "q": "Find each interior angle of a regular decagon.", "t": "num", "a": "144", "show": "144^\\circ"},
      {"l": "c", "q": "Each exterior angle of a regular polygon is 24°. How many sides does it have?", "t": "num", "a": "15", "show": "15"},
      {"l": "d", "q": "Each interior angle of a regular polygon is 160°. How many sides does it have?", "t": "num", "a": "18", "show": "18"},
      {"l": "e", "q": "Can a regular polygon have an interior angle of 130°? Explain.", **choice(["Yes", "No"], 1, "\\text{no; exterior angle }50^\\circ\\text{ and }360\\div50\\text{ is not a whole number}")}]},
    {"stem": None, "calc": False, "hint": "The angles of a pentagon add up to $(5-2)\\times180=540°$.",
     "parts": [{"l": "", "q": "A pentagon has angles $x^\\circ$, $2x^\\circ$, $100^\\circ$, $120^\\circ$ and $110^\\circ$. Find $x$.", "t": "num", "a": "70", "show": "3x+330=540,\\ x=70"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "$ABCDEF$ is a regular hexagon.", "calc": False, "web": DEG, "hint": "Each interior angle is 120°. Triangle $ABC$ is isosceles ($AB=BC$).",
     "parts": [
      {"l": "a", "q": "Find angle $ABC$.", "t": "num", "a": "120", "show": "120^\\circ", "marks": 1},
      {"l": "b", "q": "Find angle $BAC$.", "t": "num", "a": "30", "show": "30^\\circ\\text{ (triangle }ABC\\text{ is isosceles)}", "marks": 2},
      {"l": "c", "q": "Find angle $FAC$.", "t": "num", "a": "90", "show": "90^\\circ", "marks": 1}]},
    {"stem": "$PQ$ is parallel to $RS$. Angle $QPT=40°$ and angle $SRT=30°$.", "calc": False, "fig": img('21-q7', 'Parallel lines PQ and RS with T between them on the right', 200),
     "hint": "Draw a line through $T$ parallel to $PQ$. Alternate angles split angle $PTR$ into 40° and 30°.",
     "parts": [{"l": "", "q": "Find angle $PTR$, giving reasons.", "t": "num", "a": "70", "show": "70^\\circ:\\ \\text{alternate angles give }40^\\circ+30^\\circ", "marks": 3, "web": DEG}]},
    {"stem": None, "calc": False, "hint": "Interior + exterior = 180°, so $5e+e=180$.",
     "parts": [{"l": "", "q": "Each interior angle of a regular polygon is 5 times each exterior angle. Find the number of sides.", "t": "num", "a": "12", "show": "e+5e=180,\\ e=30^\\circ;\\ 12\\text{ sides}", "marks": 3}]},
    {"stem": "The angles of an isosceles triangle are $(2x+10)^\\circ$, $(2x+10)^\\circ$ and $(x+15)^\\circ$.", "calc": False, "hint": "They add up to 180°: $5x+35=180$.",
     "parts": [{"l": "", "q": "Find the size of each angle.", "t": "list", "noX": True, "a": ["68", "68", "44"], "show": "x=29;\\ 68^\\circ,\\ 68^\\circ,\\ 44^\\circ", "marks": 3,
                "web": "Type all three angles, separated by commas."}]}]}]},
]
