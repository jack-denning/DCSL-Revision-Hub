r"""0580 Extended booklets 31-32 (Statistics), from the department's revision PDFs."""
from common import choice, img


def tbl(head, rows):
    """A data table for a question's web text: head = (label, values), rows = [(label, values), ...]."""
    h = '<tr><th>' + head[0] + '</th>' + ''.join(f'<th>{v}</th>' for v in head[1]) + '</tr>'
    b = ''.join('<tr><th>' + r[0] + '</th>' + ''.join(f'<td>{v}</td>' for v in r[1]) + '</tr>' for r in rows)
    return f'<table class="dtab">{h}{b}</table>'


def fill_row(labels, vals, w=None, table=None):
    """Several answers in one part. With table=(column heading, row label) they are shown on the page as a two-row
    table: the labels across the top and a box under each, like the data table in the question."""
    pieces = []
    for i, l in enumerate(labels):
        pieces += [{"tex": ("\\quad " if i else "") + l + ":\\ "}, {"s": i}]
    d = {"t": "fill", "pieces": pieces, "slots": [dict({"a": str(v)}, **({"within": w} if w else {})) for v in vals],
         "show": ",\\ ".join(str(v) for v in vals)}
    if table:
        d["grid"] = {"head": [table[0]] + [f"${l}$" for l in labels], "label": table[1]}
    return d


CLASSES_T = ["0 < t ⩽ 10", "10 < t ⩽ 20", "20 < t ⩽ 30", "30 < t ⩽ 50"]
CLASSES_H = ["0 < h ⩽ 10", "10 < h ⩽ 20", "20 < h ⩽ 30", "30 < h ⩽ 40", "40 < h ⩽ 50"]
LE = "\\leqslant"

BOOKLETS = [
# ================================================================ 31
{
 "id": "31", "file": "booklets/31-averages-charts-and-scatter-diagrams.js", "pdf": "pdfs/0580-31-averages-charts-and-scatter-diagrams.pdf", "name": "Averages, charts and scatter diagrams",
 "keys": ["frac", "br"],
 "sections": [
  {"id": "averages", "tab": "Averages and spread", "title": "Averages and spread",
   "note": {"text": "For $n$ ordered values: the median is the $\\tfrac{n+1}2$th value; the lower quartile the $\\tfrac{n+1}4$th; the upper quartile the $\\tfrac{3(n+1)}4$th. IQR = UQ − LQ. "
                    "To estimate a mean from grouped data, use the midpoint of each class: $\\dfrac{\\sum fx}{\\sum f}$."},
   "examples": [{"q": "Estimate the mean from the table: $0<x\\leqslant10$: 3, $10<x\\leqslant20$: 7.",
     "rows": [["\\sum fx=3\\times5+7\\times15=120", "midpoints 5 and 15"], ["\\text{mean}\\approx\\dfrac{120}{10}=12", "divide by the total frequency"]]}],
   "qs": [
    {"stem": "For the data $7, 3, 12, 7, 2, 9, 4, 8, 10, 5, 7$ find", "calc": False, "hint": "Put the 11 values in order first. The median is the 6th value, the LQ the 3rd and the UQ the 9th.",
     "parts": [
      {"l": "a", "q": "the mode", "t": "num", "a": "7", "show": "7"},
      {"l": "b", "q": "the median", "t": "num", "a": "7", "show": "7"},
      {"l": "c", "q": "the range", "t": "num", "a": "10", "show": "10"},
      {"l": "d", "q": "the mean", "t": "num", "a": "74/11", "show": "6.73", "chk": 74 / 11, "tol": 1e-9},
      {"l": "e", "q": "the lower quartile", "t": "num", "a": "4", "show": "4"},
      {"l": "f", "q": "the upper quartile", "t": "num", "a": "9", "show": "9"},
      {"l": "g", "q": "the IQR", "t": "num", "a": "5", "show": "5"}]},
    {"stem": "The table shows the number of goals scored in 20 matches.", "calc": False, "web": tbl(("Goals", [0, 1, 2, 3, 4]), [("Frequency", [5, 8, 4, 2, 1])]),
     "hint": "The median is between the 10th and 11th values. Mean $=\\dfrac{\\sum(\\text{goals}\\times\\text{frequency})}{20}$.",
     "parts": [{"l": "", "q": "Find the mode, the median and the mean.", **fill_row(["\\text{mode}", "\\text{median}", "\\text{mean}"], [1, 1, 1.3])}]},
    {"stem": "The table shows the times taken by 40 students to travel to school.", "calc": True,
     "web": tbl(("Time ($t$ min)", ["$0<t\\leqslant10$", "$10<t\\leqslant20$", "$20<t\\leqslant30$", "$30<t\\leqslant50$"]), [("Frequency", [6, 14, 12, 8])]),
     "hint": "Midpoints: 5, 15, 25, 40. Multiply each by its frequency, add, and divide by 40.",
     "parts": [
      {"l": "a", "q": "Write down the modal class.", "t": "choice", "opts": CLASSES_T, "a": 1, "show": f"10<t{LE}20"},
      {"l": "b", "q": "Calculate an estimate of the mean, in minutes.", "t": "num", "a": "21.5", "show": "\\tfrac{860}{40}=21.5\\text{ min}", "chk": (6 * 5 + 14 * 15 + 12 * 25 + 8 * 40) / 40}]},
    {"stem": "Class A has median 62 and IQR 15. Class B has median 58 and IQR 8.", "calc": False, "hint": "Compare an average (the median) and a measure of spread (the IQR), and say what each means in context.",
     "parts": [{"l": "", "q": "Make two comparisons between the classes.", "t": "self",
                "show": "For example: Class A scored higher on average (higher median); Class B was more consistent (smaller IQR)."}]}]},
  {"id": "charts", "tab": "Charts and diagrams", "title": "Charts and diagrams",
   "note": {"text": "Pie chart angle $=\\dfrac{\\text{frequency}}{\\text{total}}\\times360^\\circ$. A stem-and-leaf diagram must be ordered and have a key."},
   "examples": [{"q": "In a survey of 60 people, 25 chose tea. Find the angle for tea on a pie chart.",
     "rows": [["\\dfrac{25}{60}\\times360=150^\\circ", ""]]}],
   "qs": [
    {"stem": "72 students chose their favourite activity: 24 chose sport, 18 chose music and 30 chose art.", "calc": False, "hint": "Each student is $360\\div72=5^\\circ$.",
     "parts": [{"l": "", "q": "Find the angle for each sector of a pie chart.", **fill_row(["\\text{sport}", "\\text{music}", "\\text{art}"], [120, 90, 150], table=("Activity", "Angle (°)")), "show": "\\text{sport }120^\\circ,\\ \\text{music }90^\\circ,\\ \\text{art }150^\\circ"}]},
    {"stem": "The stem-and-leaf diagram shows the scores of 15 players. Find", "calc": False,
     "web": '<table class="dtab"><tr><th>1</th><td style="text-align:left">2 5 7 8</td></tr><tr><th>2</th><td style="text-align:left">0 3 3 8</td></tr><tr><th>3</th><td style="text-align:left">1 4 6 9</td></tr><tr><th>4</th><td style="text-align:left">0 2 5</td></tr></table> Key: 1 | 2 means 12',
     "hint": "With 15 values, the median is the 8th, the LQ the 4th and the UQ the 12th.",
     "parts": [
      {"l": "a", "q": "the median", "t": "num", "a": "28", "show": "28"},
      {"l": "b", "q": "the range", "t": "num", "a": "33", "show": "33"},
      {"l": "c", "q": "the interquartile range", "t": "num", "a": "21", "show": "39-18=21"}]}]},
  {"id": "scatter", "tab": "Scatter diagrams", "title": "Scatter diagrams",
   "note": {"text": "Describe correlation as positive, negative or none. A line of best fit is a single ruled line with roughly equal numbers of points on each side. Only use it within the range of the data."},
   "examples": [{"q": "Points on a scatter diagram go down from left to right, close to a straight line. Describe the correlation.",
     "rows": [["\\text{strong negative correlation}", "as one variable goes up, the other goes down"]]}],
   "qs": [
    {"stem": "State the type of correlation you would expect between", "calc": False, "hint": "Does one go up when the other goes up (positive), go down (negative), or is there no link (none)?",
     "parts": [
      {"l": "a", "q": "height and arm span", **choice(["Positive", "Negative", "None"], 0)},
      {"l": "b", "q": "age of a car and its value", **choice(["Positive", "Negative", "None"], 1)},
      {"l": "c", "q": "shoe size and test score", **choice(["Positive", "Negative", "None"], 2)}]},
    {"stem": "The table shows the hours spent revising and the test scores of 8 students.", "calc": False,
     "web": tbl(("Hours", [2, 4, 5, 6, 8, 9, 10, 12]), [("Score", [35, 42, 50, 48, 61, 64, 70, 78])]),
     "hint": "Plot each pair, then draw one straight line through the middle of the points. Read up from 7 hours.",
     "parts": [
      {"l": "a", "q": "Draw a scatter diagram and describe the correlation.", **choice(["Positive", "Negative", "None"], 0, "\\text{positive correlation}")},
      {"l": "b", "q": "Draw a line of best fit and use it to estimate the score of a student who revised for 7 hours.", "t": "num", "a": "56", "within": 3, "show": "\\text{about }56"},
      {"l": "c", "q": "Explain why it may not be sensible to use your line to estimate the score for 20 hours.",
       **choice(["20 hours is outside the range of the data", "There are only 8 students", "The correlation is negative"], 0, "\\text{20 hours is outside the range of the data}")}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "The heights of 50 plants are shown in the table.", "calc": True,
     "web": tbl(("Height ($h$ cm)", ["$0<h\\leqslant10$", "$10<h\\leqslant20$", "$20<h\\leqslant30$", "$30<h\\leqslant40$", "$40<h\\leqslant50$"]), [("Frequency", [4, 11, 18, 12, 5])]),
     "hint": "The median is the 25.5th value: count up the frequencies. For the mean, use the midpoints 5, 15, 25, 35, 45.",
     "parts": [
      {"l": "a", "q": "Write down the modal class.", "t": "choice", "opts": CLASSES_H, "a": 2, "show": f"20<h{LE}30", "marks": 1},
      {"l": "b", "q": "Write down the class that contains the median.", "t": "choice", "opts": CLASSES_H, "a": 2, "show": f"20<h{LE}30", "marks": 1},
      {"l": "c", "q": "Calculate an estimate of the mean height, in cm.", "t": "num", "a": "25.6", "show": "\\tfrac{1280}{50}=25.6\\text{ cm}", "marks": 4, "chk": 1280 / 50}]},
    {"stem": None, "calc": False, "hint": "Total = mean × number of values. (a) $5\\times12=60$. (b) $6\\times13=78$.",
     "parts": [
      {"l": "a", "q": "The mean of five numbers is 12. Four of the numbers are 8, 15, 11 and 9. Find the fifth number.", "t": "num", "a": "17", "show": "17", "marks": 2},
      {"l": "b", "q": "A sixth number is added and the mean becomes 13. Find the sixth number.", "t": "num", "a": "18", "show": "18", "marks": 2}]},
    {"stem": "In a pie chart showing how 180 people travel to work, the sector for bus has an angle of 84°.", "calc": False, "hint": "Each person is $360\\div180=2^\\circ$.",
     "parts": [
      {"l": "a", "q": "How many people travel by bus?", "t": "num", "a": "42", "show": "42", "marks": 2},
      {"l": "b", "q": "60 people walk. Find the angle for this sector.", "t": "num", "a": "120", "show": "120^\\circ", "marks": 1}]}]}]},
# ================================================================ 32
{
 "id": "32", "file": "booklets/32-cumulative-frequency-and-histograms.js", "pdf": "pdfs/0580-32-cumulative-frequency-and-histograms.pdf", "name": "Cumulative frequency and histograms",
 "keys": ["frac", "br"],
 "sections": [
  {"id": "cumulative", "tab": "Cumulative frequency", "title": "Cumulative frequency",
   "note": {"text": "Add the frequencies as you go. Plot each cumulative frequency at the upper end of its class and join with a smooth curve. Median at $\\tfrac n2$, LQ at $\\tfrac n4$, UQ at $\\tfrac{3n}4$."},
   "examples": [{"q": "A cumulative frequency curve shows 80 values. Where do you read the quartiles?",
     "rows": [["\\text{LQ at }20,\\ \\text{median at }40,\\ \\text{UQ at }60", "go across from these cumulative frequencies, then down"]]}],
   "qs": [
    {"stem": "The masses of 60 apples are shown. Complete the cumulative frequency table.", "calc": False,
     "web": tbl(("Mass ($m$ g)", ["$0<m\\leqslant20$", "$20<m\\leqslant40$", "$40<m\\leqslant60$", "$60<m\\leqslant80$", "$80<m\\leqslant100$"]), [("Frequency", [8, 15, 22, 11, 4])]),
     "hint": "Keep a running total: 8, then $8+15$, and so on. The last one should be 60.",
     "parts": [{"l": "", "q": "", **fill_row(["m\\leqslant20", "m\\leqslant40", "m\\leqslant60", "m\\leqslant80", "m\\leqslant100"], [8, 23, 45, 56, 60], table=("Mass ($m$ g)", "Cumulative frequency"))}]},
    {"stem": "The cumulative frequency diagram shows the data from Question 1. Use it to estimate", "calc": False, "fig": img('32-q2', 'Cumulative frequency curve of apple masses', 320),
     "hint": "Median: go across from 30. Quartiles: from 15 and 45. Heavier than 70 g: read the cumulative frequency at 70 and subtract from 60. 90th percentile: go across from 54.",
     "parts": [
      {"l": "a", "q": "the median, in grams", "t": "num", "a": "46", "within": 2, "show": "\\text{about }46\\text{ g}"},
      {"l": "b", "q": "the lower and upper quartiles", "t": "fill", "pieces": [{"tex": "\\text{LQ}"}, {"s": 0}, {"tex": "\\text{ g}\\qquad\\text{UQ}"}, {"s": 1}, {"tex": "\\text{ g}"}],
       "slots": [{"a": "29", "within": 2}, {"a": "60", "within": 2}], "show": "\\text{about }29\\text{ g and }60\\text{ g}"},
      {"l": "c", "q": "the interquartile range, in grams", "t": "num", "a": "31", "within": 3, "show": "\\text{about }31\\text{ g}"},
      {"l": "d", "q": "the number of apples heavier than 70 g", "t": "num", "a": "10", "within": 3, "show": "\\text{about }10"},
      {"l": "e", "q": "the 90th percentile, in grams", "t": "num", "a": "76", "within": 3, "show": "\\text{about }76\\text{ g}"}]}]},
  {"id": "histograms", "tab": "Histograms", "title": "Histograms",
   "note": {"text": "$\\text{Frequency density}=\\dfrac{\\text{frequency}}{\\text{class width}}$. The area of each bar represents the frequency."},
   "examples": [{"q": "A class $20<x\\leqslant35$ has frequency 45. Find the frequency density.",
     "rows": [["\\text{width}=15", ""], ["\\dfrac{45}{15}=3", ""]]}],
   "qs": [
    {"stem": "Calculate the frequency density for each class.", "calc": False,
     "web": tbl(("Time ($t$ s)", ["$0<t\\leqslant10$", "$10<t\\leqslant15$", "$15<t\\leqslant20$", "$20<t\\leqslant30$", "$30<t\\leqslant50$"]), [("Frequency", [12, 20, 25, 18, 10])]),
     "hint": "Divide each frequency by its class width: 10, 5, 5, 10 and 20.",
     "parts": [{"l": "", "q": "", **fill_row(["0<t\\leqslant10", "10<t\\leqslant15", "15<t\\leqslant20", "20<t\\leqslant30", "30<t\\leqslant50"], [1.2, 4, 5, 1.8, 0.5], table=("Time ($t$ s)", "Frequency density"))}]},
    {"stem": "The histogram shows the ages of the people at an event.", "calc": False, "fig": img('32-q4', 'Histogram of ages with unequal class widths', 320),
     "hint": "Frequency = frequency density × class width. For (c), take half of the 20–30 bar, all of the 30–35 bar and a third of the 35–50 bar.",
     "parts": [
      {"l": "a", "q": "Find the number of people in each class.", **fill_row(["0<a\\leqslant20", "20<a\\leqslant30", "30<a\\leqslant35", "35<a\\leqslant50", "50<a\\leqslant80"], [10, 24, 20, 18, 9], table=("Age ($a$ years)", "Frequency"))},
      {"l": "b", "q": "How many people were at the event?", "t": "num", "a": "81", "show": "81"},
      {"l": "c", "q": "Estimate the number of people aged between 25 and 40.", "t": "num", "a": "38", "show": "12+20+6=38"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "The ages of 120 people are shown.", "calc": True,
     "web": tbl(("Age ($a$ years)", ["$0<a\\leqslant20$", "$20<a\\leqslant30$", "$30<a\\leqslant40$", "$40<a\\leqslant60$", "$60<a\\leqslant80$"]), [("Frequency", [18, 26, 34, 30, 12])]),
     "hint": "(b) Divide by the widths 20, 10, 10, 20, 20. (c) Midpoints 10, 25, 35, 50, 70. (d) Half of the 40–60 class, plus all of 60–80.",
     "parts": [
      {"l": "a", "q": "Complete a cumulative frequency table.", **fill_row(["a\\leqslant20", "a\\leqslant30", "a\\leqslant40", "a\\leqslant60", "a\\leqslant80"], [18, 44, 78, 108, 120], table=("Age ($a$ years)", "Cumulative frequency")), "marks": 2},
      {"l": "b", "q": "Calculate the frequency densities needed to draw a histogram.", **fill_row(["0<a\\leqslant20", "20<a\\leqslant30", "30<a\\leqslant40", "40<a\\leqslant60", "60<a\\leqslant80"], [0.9, 2.6, 3.4, 1.5, 0.6], table=("Age ($a$ years)", "Frequency density")), "marks": 3},
      {"l": "c", "q": "Calculate an estimate of the mean age.", "t": "num", "a": "36.3", "show": "\\tfrac{4360}{120}=36.3\\text{ years}", "marks": 3, "chk": 4360 / 120, "tol": 0.05},
      {"l": "d", "q": "Estimate the number of people aged over 50.", "t": "num", "a": "27", "show": "15+12=27", "marks": 2}]},
    {"stem": "In a histogram, the bar for the class $10<x\\leqslant25$ has a height of 2.4. The class $25<x\\leqslant30$ contains 18 people.", "calc": False,
     "hint": "Frequency = height × width. Height = frequency ÷ width.",
     "parts": [
      {"l": "a", "q": "Find the frequency of the class $10<x\\leqslant25$.", "t": "num", "a": "36", "show": "36", "marks": 1},
      {"l": "b", "q": "Find the height of the bar for the class $25<x\\leqslant30$.", "t": "num", "a": "3.6", "show": "3.6", "marks": 1}]}]}]},
]
