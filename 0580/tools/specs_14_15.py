r"""0580 Extended booklets 14-15 (Graphs), from the department's revision PDFs.

Graphs given in a question are copied from the PDF (img). Questions that ask students to draw a graph use
the plot-and-check board ('graph' parts), as on the other hubs.
"""
from math import sqrt, log
from common import choice, img, clock, COMPSQ, COMPSQ_MSG, LIST

CSQ = {"form": {"re": COMPSQ, "msg": COMPSQ_MSG}}


def read(*vals, w=0.15, labels=None):
    """Values read from a graph: one box each, right within w."""
    pieces = []
    for i, v in enumerate(vals):
        if i:
            pieces.append({"tex": ",\\quad "})
        if labels:
            pieces.append({"tex": labels[i]})
        pieces.append({"s": i})
    return {"t": "fill", "pieces": pieces, "slots": [{"a": str(v), "within": w} for v in vals]}


def table(xs, ys, w=0.006):
    """Fill in a table of values: shown on the page as an x row over a row of y boxes (grid);
    the pieces are the same answer written in a line, for the PDF and as a fallback."""
    pieces = []
    for i, (x, y) in enumerate(zip(xs, ys)):
        pieces += [{"tex": ("\\quad " if i else "") + f"x={x}:\\ y="}, {"s": i}]
    return {"t": "fill", "pieces": pieces, "slots": [{"a": str(y), "within": w} for y in ys],
            "grid": {"head": ["$x$"] + [f"${x}$" for x in xs], "label": "$y$"},
            "show": ",\\ ".join(str(y) for y in ys)}


BOOKLETS = [
# ================================================================ 14
{
 "id": "14", "file": "booklets/14-graphs-in-practical-situations.js", "pdf": "pdfs/0580-14-graphs-in-practical-situations.pdf", "name": "Graphs in practical situations",
 "keys": ["x2", "frac", "br"],
 "graphs": {
  "q6a": {"x": [9, 13.5], "y": [0, 35], "step": 0.5, "ystep": 5, "snap": [0.5, 5],
          "fns": [{"f": "x<=11?15*(x-9):x<=11.5?30:30-20*(x-11.5)", "dom": [9, 13], "label": "text:distance from home (km) against time (hours: 9 means 09 00)"}],
          "pts": [[9, 0, "(09 00, 0)"], [11, 30, "(11 00, 30)"], [11.5, 30, "(11 30, 30)"], [13, 0, "(13 00, 0)"]], "keys": "the start, the lake, the end of the rest and home"},
 },
 "sections": [
  {"id": "distance", "tab": "Distance–time", "title": "Distance–time graphs",
   "note": {"text": "Gradient = speed. A horizontal section means the object is stationary. Average speed = total distance ÷ total time, including stops."},
   "examples": [{"q": "A walker goes 6 km in 1 hour 30 minutes. What is the gradient of that part of the graph?",
     "rows": [["\\text{gradient}=\\dfrac{6}{1.5}=4", "distance ÷ time"], ["\\text{speed}=4\\text{ km/h}", ""]]}],
   "qs": [
    {"stem": "The graph shows Mia’s journey from home and back.", "calc": False, "fig": img('14-q1', 'Distance–time graph from 08 00 to 12 00', 420),
     "hint": "Read the distances at the corners of the graph. Speed = distance ÷ time for each straight section.",
     "parts": [
      {"l": "a", "q": "Find her speed for the first hour, in km/h.", "t": "num", "a": "20", "show": "20\\text{ km/h}"},
      {"l": "b", "q": "How long did she stop for the first time, in minutes?", "t": "num", "a": "30", "show": "30\\text{ min}"},
      {"l": "c", "q": "Find her speed between 09 30 and 10 30, in km/h.", "t": "num", "a": "30", "show": "30\\text{ km/h}"},
      {"l": "d", "q": "Find her speed on the journey home, in km/h.", "t": "num", "a": "50", "show": "50\\text{ km/h}"},
      {"l": "e", "q": "Find the total distance travelled, in km.", "t": "num", "a": "100", "show": "100\\text{ km}"},
      {"l": "f", "q": "Find her average speed for the whole journey, including stops, in km/h.", "t": "num", "a": "25", "show": "25\\text{ km/h}", "hint": "100 km in 4 hours."}]}]},
  {"id": "speed", "tab": "Speed–time", "title": "Speed–time graphs",
   "note": {"text": "Gradient = acceleration (a negative gradient is a deceleration). Area under the graph = distance travelled. Split the area into triangles, rectangles or trapezia."},
   "examples": [{"q": "A cyclist speeds up from 0 to 8 m/s in 4 s, then rides at 8 m/s for 10 s. Find the acceleration and the distance.",
     "rows": [["a=\\dfrac{8}{4}=2\\text{ m/s}^2", "gradient"], ["\\text{distance}=\\tfrac12\\times4\\times8+10\\times8=16+80=96\\text{ m}", "area: triangle + rectangle"]]}],
   "qs": [
    {"stem": "The graph shows a car’s journey.", "calc": False, "fig": img('14-q2', 'Speed–time graph: up to 20 m/s at 10 s, steady to 40 s, down to 0 at 50 s', 300),
     "hint": "Acceleration is the gradient. The distance is the area of the trapezium under the graph.",
     "parts": [
      {"l": "a", "q": "Find the acceleration in the first 10 seconds, in m/s².", "t": "num", "a": "2", "show": "2\\text{ m/s}^2"},
      {"l": "b", "q": "Find the deceleration, in m/s².", "t": "num", "a": "2", "show": "2\\text{ m/s}^2"},
      {"l": "c", "q": "Find the total distance travelled, in m.", "t": "num", "a": "800", "show": "800\\text{ m}"},
      {"l": "d", "q": "Find the average speed for the journey, in m/s.", "t": "num", "a": "16", "show": "16\\text{ m/s}"}]},
    {"stem": "A car starts from rest and accelerates uniformly to 15 m/s in 6 seconds. It travels at this speed for $T$ seconds, then decelerates uniformly to rest in 4 seconds. The total distance is 600 m.", "calc": False,
     "hint": "Area under the graph: $\\tfrac12\\times6\\times15+15T+\\tfrac12\\times4\\times15=600$.",
     "parts": [
      {"l": "a", "q": "Sketch the speed–time graph.", "t": "self", "show": "Straight line from $(0, 0)$ up to $(6, 15)$, horizontal at 15 m/s for $T$ seconds, then straight down to 0 over the last 4 seconds."},
      {"l": "b", "q": "Find $T$.", "t": "num", "a": "35", "show": "45+15T+30=600,\\ T=35"}]}]},
  {"id": "gradient", "tab": "Gradient of a curve", "title": "Gradient of a curve",
   "note": {"text": "Draw a tangent at the point, then find its gradient using two points far apart on the tangent. On a distance–time graph the gradient of the tangent is the speed at that moment."},
   "examples": [{"q": "A tangent to a curve passes through $(1, 2)$ and $(5, 14)$. Find its gradient.",
     "rows": [["\\dfrac{14-2}{5-1}=\\dfrac{12}{4}=3", "change in $y$ ÷ change in $x$"]]}],
   "qs": [
    {"stem": "The graph shows the distance, $d$ m, travelled by a ball rolling down a slope after $t$ seconds.", "calc": False, "fig": img('14-q4', 'Curve of d against t from 0 to 8 seconds', 260),
     "hint": "Lay a ruler along the curve at $t=4$ so it just touches. Read two points far apart on your ruler, e.g. at $t=2$ and $t=6$.",
     "parts": [
      {"l": "a", "q": "By drawing a tangent, estimate the speed of the ball when $t=4$, in m/s.", "t": "num", "a": "4", "within": 0.8, "show": "\\text{about }4\\text{ m/s}"},
      {"l": "b", "q": "Is the ball speeding up or slowing down? Explain.", **choice(["Speeding up: the gradient increases", "Slowing down: the gradient decreases", "Constant speed: the gradient stays the same"], 0, "\\text{speeding up; the gradient increases}")}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "A train accelerates uniformly from rest to $V$ m/s in 20 seconds. It travels at $V$ m/s for 60 seconds, then decelerates uniformly to rest in 40 seconds. The total distance is 2.7 km.", "calc": False,
     "hint": "Area: $\\tfrac12\\times20V+60V+\\tfrac12\\times40V=2700$ (in metres).",
     "parts": [
      {"l": "a", "q": "Find $V$.", "t": "num", "a": "30", "show": "10V+60V+20V=2700,\\ V=30", "marks": 3},
      {"l": "b", "q": "Find the acceleration, in m/s².", "t": "num", "a": "1.5", "show": "1.5\\text{ m/s}^2", "marks": 1},
      {"l": "c", "q": "Find the deceleration, in m/s².", "t": "num", "a": "0.75", "show": "0.75\\text{ m/s}^2", "marks": 1},
      {"l": "d", "q": "Find the average speed for the journey, in m/s.", "t": "num", "a": "22.5", "show": "22.5\\text{ m/s}", "marks": 2}]},
    {"stem": "Amir leaves home at 09 00 and cycles at 15 km/h to a lake 30 km away. He rests for 30 minutes, then cycles home at 20 km/h.", "calc": False,
     "hint": "30 km at 15 km/h takes 2 hours. 30 km at 20 km/h takes 1.5 hours.",
     "parts": [
      {"l": "a", "q": "Draw a distance–time graph of his journey (time across, where 9 means 09 00).", "t": "graph", "g": "q6a", "marks": 3,
       "show": "(09\\,00,\\ 0)\\text{ to }(11\\,00,\\ 30),\\ \\text{flat to }11\\,30,\\ \\text{then to }(13\\,00,\\ 0)"},
      {"l": "b", "q": "At what time does he arrive home?", **clock(13, 0), "marks": 2},
      {"l": "c", "q": "Find his average speed for the whole trip, including the rest, in km/h.", "t": "num", "a": "15", "show": "15\\text{ km/h}", "marks": 2}]},
    {"stem": "A particle accelerates uniformly from 4 m/s to 16 m/s in 8 seconds. It then decelerates uniformly to rest in a further 12 seconds.", "calc": False,
     "hint": "(b) A trapezium (4 to 16 over 8 s) plus a triangle (16 to 0 over 12 s). (c) The speed falls by $\\tfrac{16}{12}$ m/s each second.",
     "parts": [
      {"l": "a", "q": "Find the acceleration, in m/s².", "t": "num", "a": "1.5", "show": "1.5\\text{ m/s}^2", "marks": 2},
      {"l": "b", "q": "Find the total distance travelled, in m.", "t": "num", "a": "176", "show": "80+96=176\\text{ m}", "marks": 3},
      {"l": "c", "q": "Find the time, from the start, when the speed is 10 m/s during the deceleration.", "t": "num", "a": "12.5", "show": "12.5\\text{ s}", "marks": 2}]}]}]},
# ================================================================ 15
{
 "id": "15", "file": "booklets/15-graphs-of-functions.js", "pdf": "pdfs/0580-15-graphs-of-functions.pdf", "name": "Graphs of functions",
 "keys": ["x2", "pow", "sqrt", "frac", "br"],
 "graphs": {
  "q1b": {"x": [-2.5, 4.5], "y": [-5, 6], "step": 1, "fns": [{"f": "x*x-2*x-3", "dom": [-2, 4], "label": "y = x² − 2x − 3"}],
          "pts": [[-1, 0, "(−1, 0)"], [3, 0, "(3, 0)"], [0, -3, "(0, −3)"], [1, -4, "(1, −4)"]]},
  "q2b": {"x": [-2.5, 2.5], "y": [-2, 4], "step": 0.5, "ystep": 1, "snap": [0.5, 0.5], "fns": [{"f": "x*x*x-3*x+1", "dom": [-2, 2], "label": "y = x³ − 3x + 1"}],
          "pts": [[-1, 3, "(−1, 3)"], [1, -1, "(1, −1)"], [0, 1, "(0, 1)"]], "keys": "the turning points and where it meets the y-axis"},
  "q3b": {"x": [0, 4.5], "y": [0, 10], "step": 0.5, "ystep": 1, "snap": [0.5, 0.5], "fns": [{"f": "2*x+3/x", "dom": [0.4, 4.5], "label": "y = 2x + 3/x"}],
          "pts": [[1, 5, "(1, 5)"], [1.5, 5, "(1.5, 5)"], [3, 7, "(3, 7)"]], "keys": "the points from your table"},
  "q4a": {"x": [-5, 3], "y": [-5, 6], "step": 1, "fns": [{"f": "(x-1)*(x+3)", "label": "y = (x − 1)(x + 3)"}],
          "pts": [[1, 0, "(1, 0)"], [-3, 0, "(−3, 0)"], [0, -3, "(0, −3)"], [-1, -4, "(−1, −4)"]]},
  "q4b": {"x": [-4, 4], "y": [-5, 6], "step": 1, "fns": [{"f": "4-x*x", "label": "y = 4 − x²"}],
          "pts": [[-2, 0, "(−2, 0)"], [2, 0, "(2, 0)"], [0, 4, "(0, 4)"]]},
  "q4c": {"x": [-3, 3], "y": [-6, 8], "step": 1, "fns": [{"f": "x*x*x+1", "label": "y = x³ + 1"}],
          "pts": [[0, 1, "(0, 1)"], [-1, 0, "(−1, 0)"]], "keys": "where it meets the axes"},
  "q4d": {"x": [-5, 5], "y": [-4, 6], "step": 1, "fns": [{"f": "2/x+1", "label": "y = 2/x + 1"}], "lines": [{"x": 0}, {"y": 1}],
          "pts": [[-2, 0, "(−2, 0)"]], "keys": "where it meets the x-axis (the asymptotes are x = 0 and y = 1)"},
  "q4e": {"x": [-4, 4], "y": [-1, 9], "step": 1, "fns": [{"f": "Math.pow(2,x)", "label": "y = 2ˣ"}], "lines": [{"y": 0}],
          "pts": [[0, 1, "(0, 1)"]], "keys": "where it meets the y-axis"},
  "q4f": {"x": [-3, 3], "y": [-6, 6], "step": 1, "fns": [{"f": "x*x*x-4*x", "label": "y = x³ − 4x"}],
          "pts": [[-2, 0, "(−2, 0)"], [0, 0, "(0, 0)"], [2, 0, "(2, 0)"]], "keys": "where it meets the axes"},
  "q5b": {"x": [-1, 7], "y": [-5, 7], "step": 1, "fns": [{"f": "x*x-6*x+5", "label": "y = x² − 6x + 5"}],
          "pts": [[3, -4, "(3, −4)"], [1, 0, "(1, 0)"], [5, 0, "(5, 0)"], [0, 5, "(0, 5)"]]},
  "q7c": {"x": [0, 10], "y": [0, 3500], "step": 1, "ystep": 500, "snap": [1, 250], "fns": [{"f": "2000*Math.pow(1.05,x)", "dom": [0, 10], "label": "text:V = 2000 × 1.05ᵗ"}],
          "pts": [[0, 2000, "(0, 2000)"], [10, 3257.79, "(10, 3258)"]], "keys": "the values when t = 0 and t = 10"},
  "q8b": {"x": [0, 4.5], "y": [-6, 8], "step": 0.5, "ystep": 1, "snap": [0.5, 0.5], "fns": [{"f": "x*x/2-3/x", "dom": [0.45, 4.5], "label": "text:y = x²/2 − 3/x"}],
          "pts": [[1, -2.5, "(1, −2.5)"], [2, 0.5, "(2, 0.5)"], [3, 3.5, "(3, 3.5)"], [4, 7.25, "(4, 7.25)"]], "keys": "the points from your table"},
  "q9a": {"x": [-3, 7], "y": [-10, 8], "step": 1, "ystep": 2, "snap": [0.5, 1], "fns": [{"f": "(x-2)*(x-2)-9", "label": "y = (x − 2)² − 9"}],
          "pts": [[2, -9, "(2, −9)"], [-1, 0, "(−1, 0)"], [5, 0, "(5, 0)"], [0, -5, "(0, −5)"]]},
  "q10": {"x": [-5, 5], "y": [-7, 4], "step": 1, "fns": [{"f": "3/x-2", "label": "y = 3/x − 2"}], "lines": [{"x": 0}, {"y": -2}],
          "pts": [[1.5, 0, "(1.5, 0)"]], "keys": "where it meets the x-axis (the asymptotes are x = 0 and y = −2)"},
 },
 "sections": [
  {"id": "tables", "tab": "Tables and solutions", "title": "Tables of values and graphical solutions",
   "note": {"text": "Solutions of $f(x)=0$ are where the curve crosses the $x$-axis. To solve $f(x)=g(x)$, draw $y=g(x)$ on the same grid and read the $x$-coordinates of the intersections."},
   "examples": [{"q": "The graph of $y=x^2-4$ is drawn. Which line should you draw to solve $x^2-x-6=0$?",
     "rows": [["x^2-x-6=0\\;\\Rightarrow\\;x^2-4=x+2", "rearrange so one side is the curve"], ["\\text{draw }y=x+2", "read the $x$-values where it crosses the curve"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Substitute each $x$ into $x^2-2x-3$. Take care with negatives: $(-1)^2=1$.",
     "parts": [
      {"l": "a", "q": "Complete the table for $y=x^2-2x-3$: find $y$ when $x=-1$, $1$ and $3$.", **table([-1, 1, 3], [0, -4, 0])},
      {"l": "b", "q": "Draw the graph of $y=x^2-2x-3$ for $-2\\leqslant x\\leqslant4$.", "t": "graph", "g": "q1b", "show": "\\text{roots }-1,\\ 3;\\ (0,-3);\\ \\min(1,-4)"},
      {"l": "c", "q": "Use your graph to solve $x^2-2x-3=0$.", "t": "list", "a": ["-1", "3"], "show": "x=-1,\\ 3", "web": LIST},
      {"l": "d", "q": "Write down the equation of the line of symmetry.", "t": "line", "a": "x=1", "show": "x=1"},
      {"l": "e", "q": "By drawing a suitable straight line, solve $x^2-2x-3=x-1$.", **read(-0.56, 3.56, labels=["x=", "x="]), "show": "\\text{draw }y=x-1;\\ x\\approx-0.6,\\ 3.6"}]},
    {"stem": None, "calc": True, "hint": "Use your calculator's table, or substitute each value. Give values to 2 decimal places.",
     "parts": [
      {"l": "a", "q": "Complete a table of values for $y=x^3-3x+1$ for $x=-2, -1.5, -1, \\dots, 2$.",
       **table([-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2], ["-1", "2.13", "3", "2.38", "1", "-0.38", "-1", "-0.13", "3"])},
      {"l": "b", "q": "Draw the graph.", "t": "graph", "g": "q2b", "show": "\\max(-1,\\ 3),\\ \\min(1,\\ -1),\\ (0,\\ 1)"},
      {"l": "b", "q": "Use your graph to solve $x^3-3x+1=0$.", **read(-1.88, 0.35, 1.53, w=0.12, labels=["x=", "x=", "x="]), "show": "x\\approx-1.9,\\ 0.35,\\ 1.5"}]},
    {"stem": None, "calc": True, "hint": "Substitute each $x$ into $2x+\\tfrac3x$. The minimum is the lowest point of the curve.",
     "parts": [
      {"l": "a", "q": "Complete a table of values for $y=2x+\\dfrac3x$ for $x=0.5, 1, 1.5, 2, 2.5, 3, 4$.", **table([0.5, 1, 1.5, 2, 2.5, 3, 4], ["7", "5", "5", "5.5", "6.2", "7", "8.75"])},
      {"l": "b", "q": "Draw the graph.", "t": "graph", "g": "q3b", "show": "\\text{through }(0.5,7),\\ (1,5),\\ (1.5,5),\\ (2,5.5),\\ (3,7),\\ (4,8.75)"},
      {"l": "b", "q": "Estimate the minimum value of $y$ for $x>0$.", "t": "num", "a": "4.9", "within": 0.15, "show": "\\text{about }4.9"}]}]},
  {"id": "sketching", "tab": "Sketching curves", "title": "Sketching curves",
   "note": {"text": "Show intercepts with the axes, turning points and asymptotes. $y=\\dfrac mx+n$ has asymptotes $x=0$ and $y=n$. $y=a^x$ passes through $(0, 1)$ with asymptote $y=0$. "
                    "A positive $x^2$ term gives a ∪ shape; a negative one gives a ∩ shape. A positive $x^3$ term rises from bottom left to top right."},
   "examples": [{"q": "Find the key features of $y=(x+1)(x-5)$.",
     "rows": [["\\text{roots }x=-1,\\ 5", "each bracket $=0$"], ["y\\text{-intercept}=(1)(-5)=-5", "put $x=0$"], ["\\text{turning point at }x=2:\\ (2,\\ -9)", "halfway between the roots"]]}],
   "qs": [
    {"stem": "Sketch each graph, showing its key features.", "calc": False, "hint": "Find where each curve meets the axes (put $x=0$, then $y=0$). Look for turning points and asymptotes.",
     "parts": [
      {"l": "a", "q": "$y=(x-1)(x+3)$", "t": "graph", "g": "q4a", "show": "\\text{roots }1,\\ -3;\\ y\\text{-int }-3;\\ \\min(-1,-4)"},
      {"l": "b", "q": "$y=4-x^2$", "t": "graph", "g": "q4b", "show": "\\text{roots }\\pm2;\\ \\max(0,\\ 4)"},
      {"l": "c", "q": "$y=x^3+1$", "t": "graph", "g": "q4c", "show": "\\text{through }(0,1)\\text{ and }(-1,0)"},
      {"l": "d", "q": "$y=\\dfrac2x+1$", "t": "graph", "g": "q4d", "show": "\\text{asymptotes }x=0,\\ y=1;\\ \\text{crosses at }(-2,0)"},
      {"l": "e", "q": "$y=2^x$", "t": "graph", "g": "q4e", "show": "\\text{through }(0,1);\\ \\text{asymptote }y=0"},
      {"l": "f", "q": "$y=x^3-4x$", "t": "graph", "g": "q4f", "show": "\\text{roots }-2,\\ 0,\\ 2"}]},
    {"stem": None, "calc": False, "hint": "Half of $-6$ is $-3$: $(x-3)^2=x^2-6x+9$. The turning point is $(3, -4)$.",
     "parts": [
      {"l": "a", "q": "Write $x^2-6x+5$ in the form $(x-a)^2-b$.", "t": "expr", "a": "(x-3)^2-4", **CSQ, "show": "(x-3)^2-4"},
      {"l": "b", "q": "Hence sketch $y=x^2-6x+5$, showing the turning point and the intercepts.", "t": "graph", "g": "q5b", "show": "\\min(3,-4);\\ \\text{roots }1,\\ 5;\\ y\\text{-int }5"}]},
    {"stem": "Match each graph to its equation: $y=x^3+2$, $y=3-x^2$, $y=2^x$, $y=\\dfrac1x$.", "calc": False, "fig": img('15-q6', 'Four small graphs labelled Graph 1 to Graph 4', 420),
     "hint": "Look for asymptotes ($\\tfrac1x$ has two, $2^x$ has one), a ∩ shape ($3-x^2$), and a curve that flattens then rises ($x^3+2$).",
     "parts": [
      {"l": "", "q": "Graph 1", **choice(["y = x³ + 2", "y = 3 − x²", "y = 2ˣ", "y = 1/x"], 3, "y=\\tfrac1x")},
      {"l": "", "q": "Graph 2", **choice(["y = x³ + 2", "y = 3 − x²", "y = 2ˣ", "y = 1/x"], 2, "y=2^x")},
      {"l": "", "q": "Graph 3", **choice(["y = x³ + 2", "y = 3 − x²", "y = 2ˣ", "y = 1/x"], 1, "y=3-x^2")},
      {"l": "", "q": "Graph 4", **choice(["y = x³ + 2", "y = 3 − x²", "y = 2ˣ", "y = 1/x"], 0, "y=x^3+2")}]}]},
  {"id": "exponential", "tab": "Exponential graphs", "title": "Exponential graphs",
   "note": {"text": "Growth: $y=a\\times b^x$ with $b>1$. Decay: $0<b<1$. The value at $x=0$ is $a$."},
   "examples": [{"q": "A population is $P=500\\times0.8^t$. Is this growth or decay, and what is $P$ when $t=0$?",
     "rows": [["0<0.8<1", "so it is decay (a 20% fall each time)"], ["P=500\\times0.8^0=500", "anything to the power 0 is 1"]]}],
   "qs": [
    {"stem": "An investment is worth $V=2000\\times1.05^t$ dollars after $t$ years.", "calc": True, "hint": "Substitute $t=0$ and $t=10$. For (c), find where the curve reaches 3000.",
     "parts": [
      {"l": "a", "q": "Write down the value of $V$ when $t=0$.", "t": "num", "a": "2000", "show": "2000"},
      {"l": "b", "q": "Find $V$ when $t=10$.", "t": "num", "a": "3257.79", "show": "3257.79", "chk": 2000 * 1.05 ** 10, "tol": 0.005},
      {"l": "c", "q": "Draw the graph of $V$ against $t$ for $0\\leqslant t\\leqslant10$.", "t": "graph", "g": "q7c", "show": "\\text{from }(0,\\ 2000)\\text{ curving up to }(10,\\ 3258)"},
      {"l": "c", "q": "Use your graph to estimate when $V=3000$.", "t": "num", "a": "8.3", "within": 0.4, "show": "\\text{about }8.3\\text{ years}", "chk": log(1.5) / log(1.05), "tol": 0.02}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": None, "calc": True, "hint": "Substitute each $x$ into $\\tfrac{x^2}2-\\tfrac3x$. For (d), draw $y=4-x$ and read where it crosses the curve.",
     "parts": [
      {"l": "a", "q": "Complete the table for $y=\\dfrac{x^2}{2}-\\dfrac3x$: find $y$ when $x=1$, $2$, $3$ and $4$.", **table([1, 2, 3, 4], ["-2.5", "0.5", "3.5", "7.25"]), "marks": 3},
      {"l": "b", "q": "Draw the graph of $y=\\dfrac{x^2}{2}-\\dfrac3x$ for $0.5\\leqslant x\\leqslant4$.", "t": "graph", "g": "q8b", "marks": 4, "show": "\\text{through the points in the table}"},
      {"l": "c", "q": "Use your graph to solve $\\dfrac{x^2}{2}-\\dfrac3x=0$.", "t": "num", "a": "1.82", "within": 0.1, "show": "x\\approx1.8", "marks": 1, "chk": 6 ** (1 / 3), "tol": 0.01},
      {"l": "d", "q": "By drawing a suitable straight line, solve $\\dfrac{x^2}{2}-\\dfrac3x=4-x$.", "t": "num", "a": "2.39", "within": 0.1, "show": "\\text{draw }y=4-x;\\ x\\approx2.4", "marks": 3}]},
    {"stem": None, "calc": False, "hint": "The turning point of $(x-2)^2-9$ is $(2, -9)$. Roots: $(x-2)^2=9$, so $x-2=\\pm3$.",
     "parts": [
      {"l": "a", "q": "Sketch $y=(x-2)^2-9$, showing the turning point and where the curve meets the axes.", "t": "graph", "g": "q9a", "show": "\\min(2,-9);\\ \\text{roots }-1,\\ 5;\\ y\\text{-int }-5", "marks": 4},
      {"l": "b", "q": "Write down the equation of the line of symmetry.", "t": "line", "a": "x=2", "show": "x=2", "marks": 1}]},
    {"stem": None, "calc": False, "hint": "$\\tfrac3x-2$ is $\\tfrac3x$ moved down 2. It meets the $x$-axis when $\\tfrac3x=2$.",
     "parts": [{"l": "", "q": "Sketch $y=\\dfrac3x-2$, showing the asymptotes and the point where the curve meets the $x$-axis.", "t": "graph", "g": "q10", "show": "\\text{asymptotes }x=0,\\ y=-2;\\ (1.5,\\ 0)", "marks": 3}]},
    {"stem": "The curve $y=3\\times2^x-4$ is drawn.", "calc": False, "hint": "(a) Put $x=0$. (b) As $x$ gets very negative, $2^x$ gets close to 0. (c) $3\\times2^x=24$.",
     "parts": [
      {"l": "a", "q": "Find where the curve meets the $y$-axis.", "t": "point", "a": "(0, -1)", "show": "(0,\\ -1)", "marks": 1, "web": "Type it as coordinates, e.g. (0, 5)."},
      {"l": "b", "q": "Write down the equation of the asymptote.", "t": "line", "a": "y=-4", "show": "y=-4", "marks": 1},
      {"l": "c", "q": "Find $x$ when $y=20$.", "t": "num", "a": "3", "show": "2^x=8,\\ x=3", "marks": 2}]}]}]},
]
