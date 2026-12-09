r"""0580 Extended booklets 25-26 (Trigonometry), from the department's revision PDFs."""
from math import sqrt, sin, cos, tan, asin, acos, atan, radians as R, degrees as D
from common import choice

DEG = "Type angles without the ° sign."
LIST_DEG = "Type all the angles, separated by commas, without the ° sign."


def s(x): return sin(R(x))
def c(x): return cos(R(x))
def t(x): return tan(R(x))


def num(a, show, chk, tol=0.05, **k):
    return {"t": "num", "a": a, "show": show, "chk": chk, "tol": tol, **k}


h11 = 20 / (1 / t(28) - 1 / t(41))
AC9 = sqrt(144 + 225 - 360 * c(110))
LS = sqrt(64 + 144 - 192 * c(80))

BOOKLETS = [
# ================================================================ 25
{
 "id": "25", "file": "booklets/25-pythagoras-and-right-angled-trigonometry.js", "pdf": "pdfs/0580-25-pythagoras-and-right-angled-trigonometry.pdf", "name": "Pythagoras and right-angled trigonometry",
 "keys": ["x2", "sqrt", "frac", "br"],
 "sections": [
  {"id": "pythagoras", "tab": "Pythagoras", "title": "Pythagoras’ theorem",
   "note": {"text": "$a^2+b^2=c^2$, where $c$ is the hypotenuse (the longest side, opposite the right angle). To find a shorter side, subtract."},
   "examples": [{"q": "A right-angled triangle has hypotenuse 17 cm and one side 8 cm. Find the third side.",
     "rows": [["x^2=17^2-8^2=289-64=225", "subtract to find a shorter side"], ["x=15\\text{ cm}", ""]]}],
   "qs": [
    {"stem": "Find the missing side.", "calc": True, "hint": "Add the squares to find the hypotenuse; subtract them to find a shorter side. Then square-root.",
     "parts": [
      {"l": "a", "q": "shorter sides 6 cm and 8 cm", **num("10", "10\\text{ cm}", 10)},
      {"l": "b", "q": "hypotenuse 13 cm, one side 5 cm", **num("12", "12\\text{ cm}", 12)},
      {"l": "c", "q": "shorter sides 4.2 cm and 7.5 cm", **num("8.60", "8.60\\text{ cm}", sqrt(4.2 ** 2 + 7.5 ** 2), 0.005)},
      {"l": "d", "q": "hypotenuse 20 cm, one side 11.4 cm", **num("16.4", "16.4\\text{ cm}", sqrt(400 - 11.4 ** 2))}]},
    {"stem": "Is a triangle with these sides right-angled? Show how you decide.", "calc": False, "hint": "Check whether the squares of the two shorter sides add up to the square of the longest side.",
     "parts": [
      {"l": "a", "q": "7, 24, 25", **choice(["Yes", "No"], 0, "\\text{yes: }49+576=625")},
      {"l": "b", "q": "6, 9, 11", **choice(["Yes", "No"], 1, "\\text{no: }36+81=117\\neq121")}]}]},
  {"id": "sohcahtoa", "tab": "Sin, cos and tan", "title": "Sine, cosine and tangent",
   "note": {"text": "$\\sin\\theta=\\dfrac{\\text{opp}}{\\text{hyp}}$, $\\cos\\theta=\\dfrac{\\text{adj}}{\\text{hyp}}$, $\\tan\\theta=\\dfrac{\\text{opp}}{\\text{adj}}$. Give angles to 1 decimal place. "
                    "Use the inverse keys ($\\sin^{-1}$ and so on) to find an angle. Check your calculator is in degrees."},
   "examples": [{"q": "The hypotenuse is 10 cm and the angle is 25°. Find the side adjacent to the angle.",
     "rows": [["\\cos25^\\circ=\\dfrac{x}{10}", "adjacent and hypotenuse: cos"], ["x=10\\cos25^\\circ=9.06\\text{ cm}", ""]]}],
   "qs": [
    {"stem": "In each right-angled triangle, find $x$.", "calc": True, "hint": "Label the sides opp, adj and hyp from the angle. Choose sin, cos or tan, then rearrange. If $x$ is on the bottom, divide.",
     "parts": [
      {"l": "a", "q": "hypotenuse 12 cm, angle 35°, $x$ is opposite the angle", **num("6.88", "6.88\\text{ cm}", 12 * s(35), 0.005)},
      {"l": "b", "q": "adjacent side 8 cm, angle 52°, $x$ is opposite the angle", **num("10.2", "10.2\\text{ cm}", 8 * t(52))},
      {"l": "c", "q": "opposite side 9 cm, angle 40°, $x$ is the hypotenuse", **num("14.0", "14.0\\text{ cm}", 9 / s(40))},
      {"l": "d", "q": "adjacent side 15 cm, angle 28°, $x$ is the hypotenuse", **num("17.0", "17.0\\text{ cm}", 15 / c(28))}]},
    {"stem": "Find the angle $\\theta$.", "calc": True, "web": DEG, "hint": "Pick the ratio that uses the two sides you know, then use the inverse key.",
     "parts": [
      {"l": "a", "q": "opp 5, adj 7", **num("35.5", "35.5^\\circ", D(atan(5 / 7)))},
      {"l": "b", "q": "opp 6, hyp 11", **num("33.1", "33.1^\\circ", D(asin(6 / 11)))},
      {"l": "c", "q": "adj 9, hyp 14", **num("50.0", "50.0^\\circ", D(acos(9 / 14)))}]}]},
  {"id": "exact", "tab": "Exact values", "title": "Exact values",
   "note": {"text": "$\\sin30^\\circ=\\cos60^\\circ=\\tfrac12$, $\\sin60^\\circ=\\cos30^\\circ=\\tfrac{\\sqrt3}2$, $\\sin45^\\circ=\\cos45^\\circ=\\tfrac{\\sqrt2}2$. "
                    "$\\tan30^\\circ=\\tfrac{\\sqrt3}3$, $\\tan45^\\circ=1$, $\\tan60^\\circ=\\sqrt3$."},
   "examples": [{"q": "Find the exact value of $\\cos30^\\circ\\times\\tan60^\\circ$.",
     "rows": [["\\dfrac{\\sqrt3}2\\times\\sqrt3=\\dfrac32", "$\\sqrt3\\times\\sqrt3=3$"]]}],
   "qs": [
    {"stem": "Find the exact value of", "calc": False, "web": "Type roots like sqrt3/2.", "hint": "Replace each trig value with its exact value from the box, then simplify.",
     "parts": [
      {"l": "a", "q": "$\\sin30^\\circ+\\cos60^\\circ$", "t": "num", "a": "1", "show": "1"},
      {"l": "b", "q": "$\\tan45^\\circ\\times\\cos30^\\circ$", "t": "num", "a": "sqrt(3)/2", "exact": True, "show": "\\tfrac{\\sqrt3}2"},
      {"l": "c", "q": "$\\dfrac{\\sin60^\\circ}{\\cos60^\\circ}$", "t": "num", "a": "sqrt(3)", "exact": True, "show": "\\sqrt3"},
      {"l": "d", "q": "$(\\sin45^\\circ)^2$", "t": "num", "a": "1/2", "exact": True, "show": "\\tfrac12"},
      {"l": "e", "q": "$\\tan60^\\circ-\\tan30^\\circ$", "t": "num", "a": "2sqrt(3)/3", "exact": True, "show": "\\tfrac{2\\sqrt3}3"}]},
    {"stem": "A right-angled triangle has hypotenuse 10 cm and an angle of 30°.", "calc": False, "hint": "Opposite $=10\\sin30^\\circ$ and adjacent $=10\\cos30^\\circ$.",
     "parts": [{"l": "", "q": "Find the exact lengths of the other two sides.", "t": "list", "noX": True, "a": ["5", "5sqrt(3)"], "exact": True, "show": "5\\text{ cm and }5\\sqrt3\\text{ cm}",
                "web": "Type both, separated by a comma, e.g. 5, 5sqrt3."}]}]},
  {"id": "problems", "tab": "Problems", "title": "Problems",
   "note": {"text": "Draw a diagram. Angles of elevation and depression are measured from the horizontal. The shortest distance from a point to a line is the perpendicular distance."},
   "examples": [{"q": "From 30 m away, the angle of elevation of the top of a building is 40°. Find its height.",
     "rows": [["\\tan40^\\circ=\\dfrac{h}{30}", "opposite and adjacent"], ["h=30\\tan40^\\circ=25.2\\text{ m}", ""]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "(a) $\\tan32^\\circ=\\tfrac{h}{15}$. (b) The angle of depression equals the angle of elevation from the boat, so $\\tan18^\\circ=\\tfrac{80}{d}$.",
     "parts": [
      {"l": "a", "q": "A tree is 15 m from a point $P$ on level ground. The angle of elevation of the top of the tree from $P$ is 32°. Find the height of the tree, in m.", **num("9.37", "9.37\\text{ m}", 15 * t(32), 0.005)},
      {"l": "b", "q": "From the top of an 80 m cliff, the angle of depression of a boat is 18°. Find the distance of the boat from the foot of the cliff, in m.", **num("246", "246\\text{ m}", 80 / t(18), 0.5)}]},
    {"stem": "A ship sails 12 km on a bearing of 040°.", "calc": True, "hint": "North $=12\\cos40^\\circ$ and east $=12\\sin40^\\circ$.",
     "parts": [{"l": "", "q": "How far north and how far east of its start is it?", "t": "fill", "pieces": [{"s": 0}, {"tex": "\\text{ km north,}\\quad"}, {"s": 1}, {"tex": "\\text{ km east}"}],
                "slots": [{"a": "9.19", "approx": True}, {"a": "7.71", "approx": True}], "show": "9.19\\text{ km north, }7.71\\text{ km east}", "chk": [12 * c(40), 12 * s(40)], "tol": 0.005}]},
    {"stem": "A point $P$ is 8 cm from a point $A$ on a straight line. $AP$ makes an angle of 25° with the line.", "calc": True, "hint": "The shortest distance is the perpendicular: $8\\sin25^\\circ$.",
     "parts": [{"l": "", "q": "Find the shortest distance from $P$ to the line, in cm.", **num("3.38", "3.38\\text{ cm}", 8 * s(25), 0.005)}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "In quadrilateral $ABCD$, angle $ABC=90^\\circ$ and angle $ACD=90^\\circ$. $AB=7$ cm, $BC=24$ cm and angle $CAD=40^\\circ$.", "calc": True,
     "hint": "(a) Pythagoras in triangle $ABC$. (b) In triangle $ACD$, $\\tan40^\\circ=\\tfrac{CD}{AC}$. (c) $\\tan(BAC)=\\tfrac{24}{7}$.",
     "parts": [
      {"l": "a", "q": "Find $AC$, in cm.", "t": "num", "a": "25", "show": "25\\text{ cm}", "marks": 2},
      {"l": "b", "q": "Find $CD$, in cm.", **num("21.0", "21.0\\text{ cm}", 25 * t(40)), "marks": 2},
      {"l": "c", "q": "Find angle $BAC$.", **num("73.7", "73.7^\\circ", D(atan(24 / 7))), "marks": 2, "web": DEG}]},
    {"stem": None, "calc": True, "hint": "Let the height be $h$ and $B$ be $x$ m from the tower: $h=x\\tan41^\\circ=(x+20)\\tan28^\\circ$. Solve for $x$, then find $h$.",
     "parts": [{"l": "", "q": "From point $A$ on level ground, the angle of elevation of the top of a tower is 28°. From point $B$, 20 m closer to the tower, the angle of elevation is 41°. Find the height of the tower, in m.",
                **num("27.4", "27.4\\text{ m}", h11), "marks": 5}]},
    {"stem": "Triangle $ABC$ has a right angle at $B$. $AB=6$ cm and angle $ACB=30^\\circ$.", "calc": False, "hint": "$AB$ is opposite the 30° angle: $\\sin30^\\circ=\\tfrac{6}{AC}$ and $\\tan30^\\circ=\\tfrac{6}{BC}$.",
     "parts": [{"l": "", "q": "Find the exact lengths of $AC$ and $BC$.", "t": "fill", "pieces": [{"tex": "AC="}, {"s": 0}, {"tex": "\\text{ cm}\\qquad BC="}, {"s": 1, "wide": True}, {"tex": "\\text{ cm}"}],
                "slots": [{"a": "12"}, {"a": "6sqrt(3)"}], "show": "AC=12\\text{ cm},\\ BC=6\\sqrt3\\text{ cm}", "marks": 3, "web": "Type a root like 6sqrt3."}]},
    {"stem": "A ship sails 15 km from $P$ on a bearing of 060° to $Q$. It then sails 20 km on a bearing of 150° to $R$.", "calc": True,
     "hint": "(a) The bearing of $P$ from $Q$ is 240°. (b) Pythagoras. (c) Angle $QPR=\\tan^{-1}\\tfrac{20}{15}$, then add 60°.",
     "parts": [
      {"l": "a", "q": "Show that angle $PQR=90^\\circ$.", "t": "self", "show": "The bearing of $P$ from $Q$ is $240^\\circ$, and $240^\\circ-150^\\circ=90^\\circ$.", "marks": 2},
      {"l": "b", "q": "Find the distance $PR$, in km.", "t": "num", "a": "25", "show": "25\\text{ km}", "marks": 2},
      {"l": "c", "q": "Find the bearing of $R$ from $P$.", **num("113.1", "113.1^\\circ", 60 + D(atan(20 / 15))), "marks": 3, "web": DEG}]}]}]},
# ================================================================ 26
{
 "id": "26", "file": "booklets/26-trigonometric-graphs-sine-and-cosine-rules.js", "pdf": "pdfs/0580-26-trigonometric-graphs-sine-and-cosine-rules.pdf", "name": "Trigonometric graphs, sine and cosine rules",
 "keys": ["x2", "sqrt", "frac", "br"],
 "graphs": {
  "sin": {"x": [0, 360], "y": [-1.5, 1.5], "step": 90, "ystep": 0.5, "snap": [45, 0.5], "fns": [{"f": "Math.sin(x*Math.PI/180)", "label": "y = sin x"}],
          "pts": [[0, 0, "(0, 0)"], [90, 1, "(90, 1)"], [180, 0, "(180, 0)"], [270, -1, "(270, −1)"], [360, 0, "(360, 0)"]], "keys": "where it meets the x-axis, the maximum and the minimum"},
  "cos": {"x": [0, 360], "y": [-1.5, 1.5], "step": 90, "ystep": 0.5, "snap": [45, 0.5], "fns": [{"f": "Math.cos(x*Math.PI/180)", "label": "y = cos x"}],
          "pts": [[0, 1, "(0, 1)"], [90, 0, "(90, 0)"], [180, -1, "(180, −1)"], [270, 0, "(270, 0)"], [360, 1, "(360, 1)"]], "keys": "where it meets the x-axis, the maxima and the minimum"},
  "tan": {"x": [0, 360], "y": [-4, 4], "step": 90, "ystep": 1, "snap": [45, 0.5], "fns": [{"f": "Math.tan(x*Math.PI/180)", "label": "y = tan x"}], "lines": [{"x": 90}, {"x": 270}],
          "pts": [[0, 0, "(0, 0)"], [180, 0, "(180, 0)"], [360, 0, "(360, 0)"]], "keys": "where it meets the x-axis (the asymptotes are x = 90 and x = 270)"},
 },
 "sections": [
  {"id": "graphs", "tab": "Graphs and equations", "title": "Graphs and equations",
   "note": {"text": "Use the symmetry of the graphs: $\\sin x=\\sin(180^\\circ-x)$, $\\cos x=\\cos(360^\\circ-x)$, $\\tan x=\\tan(180^\\circ+x)$. "
                    "Your calculator gives one solution; use the symmetry to find the others between 0° and 360°."},
   "examples": [{"q": "Solve $\\cos x=0.5$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.",
     "rows": [["x=\\cos^{-1}0.5=60^\\circ", "calculator"], ["x=360^\\circ-60^\\circ=300^\\circ", "symmetry of the cosine graph"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Learn the shapes: $\\sin$ starts at 0 and peaks at 90°; $\\cos$ starts at 1; $\\tan$ repeats every 180° with asymptotes at 90° and 270°.",
     "parts": [
      {"l": "a", "q": "Sketch $y=\\sin x$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$", "t": "graph", "g": "sin", "show": "\\text{through }(0,0),\\ (90,1),\\ (180,0),\\ (270,-1),\\ (360,0)"},
      {"l": "a", "q": "Sketch $y=\\cos x$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$", "t": "graph", "g": "cos", "show": "\\text{through }(0,1),\\ (90,0),\\ (180,-1),\\ (270,0),\\ (360,1)"},
      {"l": "a", "q": "Sketch $y=\\tan x$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$", "t": "graph", "g": "tan", "show": "\\text{through }(0,0),\\ (180,0),\\ (360,0);\\ \\text{asymptotes }x=90,\\ 270"},
      {"l": "b", "q": "Write down the coordinates of the maximum point of $y=\\sin x$ and the minimum point of $y=\\cos x$.", "t": "fill",
       "pieces": [{"tex": "\\text{max }("}, {"s": 0}, {"tex": ","}, {"s": 1}, {"tex": ")\\qquad\\text{min }("}, {"s": 2}, {"tex": ","}, {"s": 3}, {"tex": ")"}],
       "slots": [{"a": "90"}, {"a": "1"}, {"a": "180"}, {"a": "-1"}], "show": "(90^\\circ,\\ 1);\\ (180^\\circ,\\ -1)"},
      {"l": "c", "q": "Write down the equations of the asymptotes of $y=\\tan x$.", "t": "list", "a": ["90", "270"], "show": "x=90^\\circ,\\ x=270^\\circ", "web": "Type the x-values, separated by a comma."}]},
    {"stem": "Solve for $0^\\circ\\leqslant x\\leqslant360^\\circ$.", "calc": True, "web": LIST_DEG, "hint": "Use the inverse key for the first answer, then the symmetry of the graph for the second. For (d), first make $\\sin x$ the subject.",
     "parts": [
      {"l": "a", "q": "$\\sin x=0.6$", "t": "list", "a": ["36.9", "143.1"], "show": "36.9^\\circ,\\ 143.1^\\circ", "chk": [D(asin(0.6)), 180 - D(asin(0.6))], "tol": 0.05},
      {"l": "b", "q": "$\\cos x=-0.4$", "t": "list", "a": ["113.6", "246.4"], "show": "113.6^\\circ,\\ 246.4^\\circ", "chk": [D(acos(-0.4)), 360 - D(acos(-0.4))], "tol": 0.05},
      {"l": "c", "q": "$\\tan x=2$", "t": "list", "a": ["63.4", "243.4"], "show": "63.4^\\circ,\\ 243.4^\\circ", "chk": [D(atan(2)), 180 + D(atan(2))], "tol": 0.05},
      {"l": "d", "q": "$3\\sin x+1=0$", "t": "list", "a": ["199.5", "340.5"], "show": "199.5^\\circ,\\ 340.5^\\circ", "chk": [180 + D(asin(1 / 3)), 360 - D(asin(1 / 3))], "tol": 0.05}]},
    {"stem": "Solve for $0^\\circ\\leqslant x\\leqslant360^\\circ$.", "calc": False, "web": LIST_DEG, "hint": "Use the exact values: $\\sin60^\\circ=\\tfrac{\\sqrt3}2$, $\\cos60^\\circ=\\tfrac12$, $\\tan45^\\circ=1$. Then find the quadrants where the sign is right.",
     "parts": [
      {"l": "a", "q": "$\\sin x=\\dfrac{\\sqrt3}2$", "t": "list", "a": ["60", "120"], "show": "60^\\circ,\\ 120^\\circ"},
      {"l": "b", "q": "$2\\cos x+1=0$", "t": "list", "a": ["120", "240"], "show": "120^\\circ,\\ 240^\\circ"},
      {"l": "c", "q": "$\\tan x=-1$", "t": "list", "a": ["135", "315"], "show": "135^\\circ,\\ 315^\\circ"}]},
    {"stem": "$\\sin40^\\circ=0.643$, correct to 3 decimal places. Without a calculator, write down", "calc": False, "hint": "$\\sin140^\\circ=\\sin(180^\\circ-40^\\circ)$; $\\sin220^\\circ=-\\sin40^\\circ$; $\\cos50^\\circ=\\sin40^\\circ$.",
     "parts": [
      {"l": "a", "q": "$\\sin140^\\circ$", "t": "num", "a": "0.643", "show": "0.643"},
      {"l": "b", "q": "$\\sin220^\\circ$", "t": "num", "a": "-0.643", "show": "-0.643"},
      {"l": "c", "q": "$\\cos50^\\circ$", "t": "num", "a": "0.643", "show": "0.643"}]}]},
  {"id": "sine", "tab": "Sine rule", "title": "The sine rule",
   "note": {"text": "The sine rule is given:", "laws": ["\\dfrac{a}{\\sin A}=\\dfrac{b}{\\sin B}=\\dfrac{c}{\\sin C}"],
            "after": "Use it when you know a side and its opposite angle. When finding an angle, the obtuse angle $180^\\circ-\\theta$ may also be possible."},
   "examples": [{"q": "In triangle $ABC$, $a=7$ cm, $A=50^\\circ$ and $B=60^\\circ$. Find $b$.",
     "rows": [["\\dfrac{b}{\\sin60^\\circ}=\\dfrac{7}{\\sin50^\\circ}", ""], ["b=\\dfrac{7\\sin60^\\circ}{\\sin50^\\circ}=7.91\\text{ cm}", ""]]}],
   "qs": [
    {"stem": "In triangle $ABC$:", "calc": True, "hint": "Each side goes with its opposite angle. Put the unknown on the top when finding a side.",
     "parts": [
      {"l": "a", "q": "$A=48^\\circ$, $B=67^\\circ$ and $a=9$ cm. Find $b$, in cm.", **num("11.1", "11.1\\text{ cm}", 9 * s(67) / s(48))},
      {"l": "b", "q": "$a=12$ cm, $b=9$ cm and $A=70^\\circ$. Find angle $B$.", **num("44.8", "44.8^\\circ", D(asin(9 * s(70) / 12))), "web": DEG}]},
    {"stem": "In triangle $ABC$, $a=8$ cm, $b=10$ cm and $A=40^\\circ$.", "calc": True, "hint": "$\\sin B=\\tfrac{10\\sin40^\\circ}{8}$. The second value is $180^\\circ$ minus the first.",
     "parts": [{"l": "", "q": "Find the two possible values of angle $B$.", "t": "list", "noX": True, "a": ["53.5", "126.5"], "show": "53.5^\\circ\\text{ or }126.5^\\circ", "web": LIST_DEG,
                "chk": [D(asin(10 * s(40) / 8)), 180 - D(asin(10 * s(40) / 8))], "tol": 0.05}]}]},
  {"id": "cosine", "tab": "Cosine rule and area", "title": "The cosine rule and area",
   "note": {"text": "The cosine rule and the area formula are given:", "laws": ["a^2=b^2+c^2-2bc\\cos A", "\\text{Area}=\\tfrac12ab\\sin C"],
            "after": "Use the cosine rule with two sides and the included angle, or with three sides. The largest angle is opposite the longest side."},
   "examples": [{"q": "A triangle has sides 4, 5 and 6 cm. Find the angle opposite the 6 cm side.",
     "rows": [["\\cos C=\\dfrac{4^2+5^2-6^2}{2\\times4\\times5}=\\dfrac{5}{40}", "rearranged cosine rule"], ["C=82.8^\\circ", ""]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "(a) $a^2=7^2+9^2-2\\times7\\times9\\cos52^\\circ$. (b) The largest angle is opposite 9 cm.",
     "parts": [
      {"l": "a", "q": "In triangle $ABC$, $b=7$ cm, $c=9$ cm and $A=52^\\circ$. Find $a$, in cm.", **num("7.24", "7.24\\text{ cm}", sqrt(49 + 81 - 126 * c(52)), 0.005)},
      {"l": "b", "q": "A triangle has sides 5 cm, 7 cm and 9 cm. Find its largest angle.", **num("95.7", "95.7^\\circ", D(acos((25 + 49 - 81) / 70))), "web": DEG}]},
    {"stem": None, "calc": True, "hint": "Area $=\\tfrac12ab\\sin C$. For (b), $30=\\tfrac12\\times9\\times10\\sin\\theta$.",
     "parts": [
      {"l": "a", "q": "Find the area of a triangle with sides 8 cm and 11 cm and an included angle of 35°.", **num("25.2", "25.2\\text{ cm}^2", 0.5 * 8 * 11 * s(35))},
      {"l": "b", "q": "A triangle has area 30 cm² and two sides of 9 cm and 10 cm. Find the acute angle between these sides.", **num("41.8", "41.8^\\circ", D(asin(60 / 90))), "web": DEG}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "In triangle $ABC$, $AB=12$ cm, $BC=15$ cm and angle $ABC=110^\\circ$.", "calc": True, "hint": "(a) Cosine rule. (b) Sine rule with your full value of $AC$. (c) $\\tfrac12\\times12\\times15\\sin110^\\circ$.",
     "parts": [
      {"l": "a", "q": "Find $AC$, in cm.", **num("22.2", "22.2\\text{ cm}", AC9), "marks": 3},
      {"l": "b", "q": "Find angle $BAC$.", **num("39.4", "39.4^\\circ", D(asin(15 * s(110) / AC9))), "marks": 3, "web": DEG},
      {"l": "c", "q": "Find the area of the triangle, in cm².", **num("84.6", "84.6\\text{ cm}^2", 0.5 * 12 * 15 * s(110)), "marks": 2}]},
    {"stem": "A lighthouse $L$ is 8 km from a port $P$ on a bearing of 050°. A ship $S$ is 12 km from $P$ on a bearing of 130°.", "calc": True,
     "hint": "Angle $LPS=130^\\circ-50^\\circ=80^\\circ$. Use the cosine rule, then the sine rule.",
     "parts": [
      {"l": "a", "q": "Find the distance $LS$, in km.", **num("13.2", "\\text{angle }LPS=80^\\circ;\\ 13.2\\text{ km}", LS), "marks": 3},
      {"l": "b", "q": "Find angle $PSL$.", **num("36.6", "36.6^\\circ", D(asin(8 * s(80) / LS))), "marks": 2, "web": DEG}]},
    {"stem": None, "calc": False, "hint": "(a) $\\sin x=-\\tfrac{\\sqrt3}2$: sine is negative between 180° and 360°. (b) Two solutions in each 360°.",
     "parts": [
      {"l": "a", "q": "Solve $2\\sin x=-\\sqrt3$ for $0^\\circ\\leqslant x\\leqslant360^\\circ$.", "t": "list", "a": ["240", "300"], "show": "240^\\circ,\\ 300^\\circ", "marks": 2, "web": LIST_DEG},
      {"l": "b", "q": "State the number of solutions of $\\sin x=0.4$ for $0^\\circ\\leqslant x\\leqslant720^\\circ$.", "t": "num", "a": "4", "show": "4", "marks": 1}]},
    {"stem": "A triangle has sides 6 cm, 8 cm and 11 cm.", "calc": True, "hint": "The largest angle is opposite the 11 cm side. Then area $=\\tfrac12\\times6\\times8\\sin C$.",
     "parts": [
      {"l": "a", "q": "Find the largest angle.", **num("102.6", "102.6^\\circ", D(acos((36 + 64 - 121) / 96))), "marks": 3, "web": DEG},
      {"l": "b", "q": "Find the area of the triangle, in cm².", **num("23.4", "23.4\\text{ cm}^2", 0.5 * 6 * 8 * sin(acos((36 + 64 - 121) / 96))), "marks": 2}]}]}]},
]
