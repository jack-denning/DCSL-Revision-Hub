r"""AA SL topic booklets 12-16 (Statistics and probability), from the department's revision booklets
(same questions and numbering). Same format as the other specs_topics files.

Values read from a graph use 'within' (accepted within that distance of the answer); fill-in slots can
use 'within' or 'approx' (3 s.f. is enough). Box plots are drawn as SVG ('fig' on a question, or inside
a self-marked model answer). Calculator instructions are for the TI-Nspire CX: write "enter", never "type".
"""
from math import sqrt, comb, exp, pi
from specs_topics_4_7 import hermite_js

LIST = "Type all the answers, separated by commas."
FRAC = "Give exact answers as fractions, e.g. 5/36."
STATS1 = ("On the TI-Nspire CX: enter the data in a Lists &amp; Spreadsheet page, then <b>menu → Statistics → Stat Calculations → One-Variable Statistics</b>. "
          "x̄ is the mean, σx the standard deviation (square it for the variance). For a frequency table, put the frequencies in a second list and choose it as the frequency list.")
STATS2 = ("On the TI-Nspire CX: enter x and y in two lists, then <b>menu → Statistics → Stat Calculations → Linear Regression (a+bx)</b>. "
          "It gives a, b and r. For x on y, swap the lists.")
BINOM = ("On the TI-Nspire CX: <b>menu → Probability → Distributions → Binomial Pdf</b> for P(X = k), and <b>Binomial Cdf</b> for P(a ⩽ X ⩽ b), "
         "with n, p and the lower and upper bounds.")
NORM = ("On the TI-Nspire CX: <b>menu → Probability → Distributions → Normal Cdf</b> with lower bound, upper bound, μ and σ (use −9E99 or 9E99 for no bound), "
        "and <b>Inverse Normal</b> with the area to the left, μ and σ.")


def boxplot(rows, lo, hi, step, w=420):
    """An SVG of box plots. rows: [(label, min, q1, med, q3, max, [outliers])], drawn bottom to top in reverse order."""
    pad, axis_y = 40, 24 + 46 * len(rows)
    sx = lambda v: pad + (v - lo) / (hi - lo) * (w - 2 * pad)
    s = f'<svg viewBox="0 0 {w} {axis_y + 30}" role="img" aria-label="Box and whisker diagram"><g fill="none" stroke="currentColor" stroke-width="1.5">'
    for i, (lab, mn, q1, md, q3, mx, outs) in enumerate(rows):
        y = 24 + 46 * i
        s += (f'<path d="M{sx(mn)} {y} H{sx(q1)} M{sx(q3)} {y} H{sx(mx)} M{sx(mn)} {y - 8} V{y + 8} M{sx(mx)} {y - 8} V{y + 8}"/>'
              f'<rect x="{sx(q1)}" y="{y - 13}" width="{sx(q3) - sx(q1)}" height="26" fill="rgba(31,78,121,.12)"/>'
              f'<path d="M{sx(md)} {y - 13} V{y + 13}"/>')
        for o in outs:
            s += f'<path d="M{sx(o) - 5} {y - 5} l10 10 M{sx(o) - 5} {y + 5} l10 -10"/>'
    s += f'<path d="M{sx(lo)} {axis_y} H{sx(hi)}"/>'
    v = lo
    while v <= hi + 1e-9:
        s += f'<path d="M{sx(v)} {axis_y} v5"/>'
        v += step
    s += '</g><g font-size="12" fill="currentColor">'
    for i, row in enumerate(rows):
        s += f'<text x="6" y="{24 + 46 * i + 4}">{row[0]}</text>'
    v = lo
    while v <= hi + 1e-9:
        s += f'<text x="{sx(v)}" y="{axis_y + 19}" text-anchor="middle">{v:g}</text>'
        v += step
    return s + '</g></svg>'


CF8 = hermite_js([(0, 0), (10, 6), (20, 20), (30, 45), (40, 67), (50, 80)], [0.4, 1.0, 1.95, 2.35, 1.75, 1.2])
CF11 = hermite_js([(80, 0), (100, 8), (120, 30), (140, 70), (160, 104), (180, 120)], [0.2, 0.7, 1.6, 1.85, 1.2, 0.6])

BOOKLETS = [
# ================================================================ Topic 12
{
 "id": "12", "file": "booklets/12-sampling-presenting-data.js", "pdf": "pdfs/AA-SL-12-sampling-and-presenting-data.pdf",
 "name": "Sampling and presenting data",
 "keys": ["frac", "br", "ge"],
 "graphs": {
  "q8": {"x": [0, 52], "y": [0, 82], "step": 10, "ystep": 10, "fns": [{"f": CF8, "dom": [0, 50], "label": "text:cumulative frequency against time (s)"}],
         "pts": [[0, 0, ""], [10, 6, ""], [20, 20, ""], [30, 45, ""], [40, 67, ""], [50, 80, ""]]},
  "q11b": {"x": [75, 185], "y": [0, 125], "step": 20, "ystep": 20, "snap": [10, 5], "fns": [{"f": CF11, "dom": [80, 180], "label": "text:cumulative frequency against mass (g)"}],
           "pts": [[80, 0, "(80, 0)"], [100, 8, "(100, 8)"], [120, 30, "(120, 30)"], [140, 70, "(140, 70)"], [160, 104, "(160, 104)"], [180, 120, "(180, 120)"]],
           "keys": "each cumulative frequency at its upper class boundary, starting from (80, 0)"}},
 "sections": [
  {"id": "sampling", "tab": "Data and sampling", "title": "Data and sampling",
   "note": {"text": "Discrete data are counted; continuous data are measured. Simple random: every member equally likely. Systematic: every $k$th member. Stratified: groups sampled in proportion. "
                    "Quota: a fixed number from each group, not random. Convenience: whoever is easiest to reach."},
   "examples": [{"q": "A company has 120 office staff and 80 factory staff. A stratified sample of 25 is taken. How many of each?",
     "rows": [["\\text{office: }\\tfrac{120}{200}\\times25=15", "each group in proportion to its size"],
              ["\\text{factory: }\\tfrac{80}{200}\\times25=10", "check: $15+10=25$"]]}],
   "qs": [
    {"stem": "State whether each variable is discrete or continuous.", "calc": False, "hint": "Is it counted (discrete) or measured (continuous)? Shoe sizes come in fixed steps.",
     "parts": [
      {"l": "a", "q": "goals scored", "t": "choice", "opts": ["Discrete", "Continuous"], "a": 0, "show": "\\text{discrete}"},
      {"l": "b", "q": "time to run 100 m", "t": "choice", "opts": ["Discrete", "Continuous"], "a": 1, "show": "\\text{continuous}"},
      {"l": "c", "q": "shoe size", "t": "choice", "opts": ["Discrete", "Continuous"], "a": 0, "show": "\\text{discrete}"},
      {"l": "d", "q": "mass of a bag", "t": "choice", "opts": ["Discrete", "Continuous"], "a": 1, "show": "\\text{continuous}"}]},
    {"stem": "Name the sampling method used in each case.", "calc": False, "hint": "Use the definitions in the box. Quota and convenience are both non-random.",
     "parts": [
      {"l": "a", "q": "Every 10th name on a school list is chosen.", "t": "choice", "opts": ["Simple random", "Systematic", "Stratified", "Quota", "Convenience"], "a": 1, "show": "\\text{systematic}"},
      {"l": "b", "q": "A random number generator chooses 30 student ID numbers.", "t": "choice", "opts": ["Simple random", "Systematic", "Stratified", "Quota", "Convenience"], "a": 0, "show": "\\text{simple random}"},
      {"l": "c", "q": "Each year group is sampled in proportion to its size.", "t": "choice", "opts": ["Simple random", "Systematic", "Stratified", "Quota", "Convenience"], "a": 2, "show": "\\text{stratified}"},
      {"l": "d", "q": "The first 20 people to enter a shop are asked.", "t": "choice", "opts": ["Simple random", "Systematic", "Stratified", "Quota", "Convenience"], "a": 4, "show": "\\text{convenience}"},
      {"l": "e", "q": "An interviewer must ask 10 men and 10 women, choosing whoever they meet.", "t": "choice", "opts": ["Simple random", "Systematic", "Stratified", "Quota", "Convenience"], "a": 3, "show": "\\text{quota}"}]},
    {"stem": None, "calc": False, "hint": "There are 600 students, so Year 12 gets $\\tfrac{360}{600}\\times40$.",
     "parts": [{"l": "", "q": "A school has 360 students in Year 12 and 240 in Year 13. A stratified sample of 40 students is taken. How many should come from each year?", "t": "fill",
                "pieces": [{"tex": "\\text{Year 12: }"}, {"s": 0}, {"tex": ",\\quad\\text{Year 13: }"}, {"s": 1}], "slots": [{"a": "24"}, {"a": "16"}], "show": "24\\text{ and }16"}]},
    {"stem": None, "calc": False, "hint": "Who goes to a gym? Are they typical of everyone?",
     "parts": [{"l": "", "q": "A survey about how often people exercise is carried out only at a gym. Explain why the results may be biased.", "t": "self",
                "show": "People at a gym probably exercise more than the general population, so the sample is not representative."}]}]},
  {"id": "boxplots", "tab": "Outliers and box plots", "title": "Outliers and box plots",
   "note": {"text": "An outlier is a value more than $1.5\\times$ IQR below $Q_1$ or above $Q_3$. Show an outlier with a cross and end the whisker at the largest (or smallest) value that is not an outlier."},
   "examples": [{"q": "A data set has $Q_1=40$, $Q_3=52$ and maximum 75. Is 75 an outlier?",
     "rows": [["\\text{IQR}=52-40=12", ""],
              ["Q_3+1.5\\times12=52+18=70", "the upper fence"],
              ["75>70\\text{, so 75 is an outlier}", ""]]}],
   "qs": [
    {"stem": "A data set has $Q_1=14$ and $Q_3=22$.", "calc": False, "hint": "IQR $=8$, so $1.5\\times$IQR $=12$. The fences are $14-12$ and $22+12$.",
     "parts": [
      {"l": "", "q": "Find the lower and upper fences.", "t": "fill", "pieces": [{"tex": "\\text{lower}="}, {"s": 0}, {"tex": ",\\quad\\text{upper}="}, {"s": 1}], "slots": [{"a": "2"}, {"a": "34"}], "show": "2\\text{ and }34"},
      {"l": "", "q": "Decide whether the values 1 and 36 are outliers.", "t": "choice", "opts": ["Both are outliers", "Only 1 is an outlier", "Only 36 is an outlier", "Neither is an outlier"], "a": 0,
       "show": "1<2\\text{ and }36>34\\text{: both are outliers}"}]},
    {"stem": "A data set has minimum 3, $Q_1=8$, median 12, $Q_3=15$ and maximum 30. The second-largest value is 21.", "calc": False,
     "hint": "IQR $=7$, so the upper fence is $15+10.5$. The whisker stops at the largest value that is not an outlier.",
     "parts": [
      {"l": "a", "q": "Show that 30 is an outlier.", "t": "self", "show": "IQR $=15-8=7$; $15+1.5\\times7=25.5<30$, so 30 is an outlier."},
      {"l": "b", "q": "Draw a box and whisker diagram for the data. Fill in where each part goes.", "t": "fill",
       "pieces": [{"tex": "\\text{whiskers from }"}, {"s": 0}, {"tex": "\\text{ to }"}, {"s": 1}, {"tex": ",\\ \\text{box from }"}, {"s": 2}, {"tex": "\\text{ to }"}, {"s": 3},
                  {"tex": ",\\ \\text{median }"}, {"s": 4}, {"tex": ",\\ \\text{cross at }"}, {"s": 5}],
       "slots": [{"a": "3"}, {"a": "21"}, {"a": "8"}, {"a": "15"}, {"a": "12"}, {"a": "30"}], "show": "\\text{whiskers }3\\text{ to }21;\\ \\text{box }8\\text{ to }15;\\ \\text{median }12;\\ \\times\\text{ at }30",
       "wrongs": [{"v": [None, "30"], "msg": "30 is an outlier, so the upper whisker stops at the largest value that isn't: 21."}]}]},
    {"stem": "The box plots show the test scores of two classes.", "fig": boxplot([("B", 40, 60, 66, 72, 94, []), ("A", 35, 52, 60, 70, 88, [])], 20, 100, 10), "calc": False,
     "hint": "Compare an average (the medians) and a measure of spread (the IQRs), in context.",
     "parts": [{"l": "", "q": "Make two comparisons between the classes.", "t": "self",
                "show": "Class B has the higher median (66 against 60), so B did better on average. Class A is more spread out (IQR 18 against 12), so B's scores are more consistent."}]}]},
  {"id": "cumulative", "tab": "Cumulative frequency", "title": "Cumulative frequency and histograms",
   "note": {"text": "Plot cumulative frequency at the upper class boundary and join with a smooth curve. Median at $\\tfrac n2$, $Q_1$ at $\\tfrac n4$, $Q_3$ at $\\tfrac{3n}{4}$; the $p$th percentile at $\\tfrac{p}{100}n$. "
                    "Read across from the cumulative frequency, then down to the value."},
   "examples": [{"q": "60 values are shown on a cumulative frequency graph. Where do you read the median, the quartiles and the 80th percentile?",
     "rows": [["\\text{median: }\\tfrac{60}{2}=30", "go across from 30, then down"],
              ["Q_1:\\ 15,\\quad Q_3:\\ 45", "$\\tfrac14$ and $\\tfrac34$ of 60"],
              ["80\\text{th percentile: }0.8\\times60=48", ""]]}],
   "qs": [
    {"stem": "The times taken by 80 students to solve a puzzle are shown in the cumulative frequency graph (time in seconds across, cumulative frequency up).", "graph": "q8", "calc": False,
     "hint": "Median: across from 40. IQR: across from 60 and from 20, then subtract. 90th percentile: across from 72. For (d), read up from 35 s and subtract from 80. For (e), subtract consecutive cumulative frequencies.",
     "parts": [
      {"l": "a", "q": "Estimate the median.", "t": "num", "a": "28", "within": 1.5, "show": "\\approx28\\text{ s}", "web": "Give your answer in seconds."},
      {"l": "b", "q": "Estimate the interquartile range.", "t": "num", "a": "17", "within": 2, "show": "\\approx37-20=17\\text{ s}"},
      {"l": "c", "q": "Estimate the 90th percentile.", "t": "num", "a": "44", "within": 1.5, "show": "\\approx44\\text{ s}"},
      {"l": "d", "q": "Estimate the number of students who took more than 35 seconds.", "t": "num", "a": "24", "within": 3, "show": "\\approx80-56=24"},
      {"l": "e", "q": "Draw a frequency histogram of the data, using classes of width 10 seconds. Find the frequency of each class.", "t": "fill",
       "pieces": [{"tex": "0\\text{–}10:"}, {"s": 0}, {"tex": "\\ \\ 10\\text{–}20:"}, {"s": 1}, {"tex": "\\ \\ 20\\text{–}30:"}, {"s": 2}, {"tex": "\\ \\ 30\\text{–}40:"}, {"s": 3}, {"tex": "\\ \\ 40\\text{–}50:"}, {"s": 4}],
       "slots": [{"a": "6"}, {"a": "14"}, {"a": "25"}, {"a": "22"}, {"a": "13"}], "show": "6,\\ 14,\\ 25,\\ 22,\\ 13"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 9–10 are Section A (short) and question 11 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 9, "stem": "A club has 150 junior members and 90 senior members.", "calc": False, "hint": "There are 240 members: juniors get $\\tfrac{150}{240}\\times32$.",
     "parts": [
      {"l": "a", "q": "A stratified sample of 32 members is taken. Find the number of juniors and seniors in the sample.", "t": "fill", "marks": 2,
       "pieces": [{"tex": "\\text{juniors }"}, {"s": 0}, {"tex": ",\\quad\\text{seniors }"}, {"s": 1}], "slots": [{"a": "20"}, {"a": "12"}], "show": "20\\text{ juniors},\\ 12\\text{ seniors}"},
      {"l": "b", "q": "The secretary instead asks the first 32 members to arrive at a meeting. Name this sampling method.", "t": "choice", "marks": 1,
       "opts": ["Simple random", "Systematic", "Stratified", "Quota", "Convenience"], "a": 4, "show": "\\text{convenience}"},
      {"l": "b", "q": "Give one reason why it may be biased.", "t": "self", "marks": 1, "show": "For example, members who arrive early may be the more committed ones, so they are not typical of all members."}]},
    {"stem": "For a data set, $Q_1=31$, median $=38$, $Q_3=45$, the minimum is 20 and the maximum is 72.", "calc": False,
     "hint": "The upper fence is $Q_3+1.5\\times$IQR. Half of the data lies between the quartiles.",
     "parts": [
      {"l": "a", "q": "Find the interquartile range.", "t": "num", "a": "14", "show": "14", "marks": 1},
      {"l": "b", "q": "Determine whether the maximum is an outlier.", "t": "choice", "opts": ["Yes, it is an outlier", "No, it is not an outlier"], "a": 0, "marks": 2,
       "show": "45+21=66<72\\text{: an outlier}"},
      {"l": "c", "q": "Write down the percentage of the data that lies between 31 and 45.", "t": "num", "a": "50", "show": "50\\%", "marks": 1, "web": "Type the number, without the % sign."}]},
    {"stem": "The masses of 120 apples are shown in the table.", "calc": False,
     "web": "<table class=\"dtab\"><tr><th>Mass (m g)</th><td>80 &lt; m ⩽ 100</td><td>100 &lt; m ⩽ 120</td><td>120 &lt; m ⩽ 140</td><td>140 &lt; m ⩽ 160</td><td>160 &lt; m ⩽ 180</td></tr>"
            "<tr><th>Frequency</th><td>8</td><td>22</td><td>40</td><td>34</td><td>16</td></tr></table>",
     "hint": "Add the frequencies as you go. Plot each at the upper boundary (100, 120, …) and start at (80, 0). Read the median at 60, the quartiles at 30 and 90.",
     "parts": [
      {"l": "a", "q": "Complete a cumulative frequency table.", "t": "fill", "marks": 2,
       "pieces": [{"tex": "m\\leqslant100:"}, {"s": 0}, {"tex": "\\ \\ m\\leqslant120:"}, {"s": 1}, {"tex": "\\ \\ m\\leqslant140:"}, {"s": 2}, {"tex": "\\ \\ m\\leqslant160:"}, {"s": 3}, {"tex": "\\ \\ m\\leqslant180:"}, {"s": 4}],
       "slots": [{"a": "8"}, {"a": "30"}, {"a": "70"}, {"a": "104"}, {"a": "120"}], "show": "8,\\ 30,\\ 70,\\ 104,\\ 120"},
      {"l": "b", "q": "Draw a cumulative frequency graph (mass across, cumulative frequency up)", "t": "graph", "g": "q11b", "marks": 3,
       "show": "(80,0),\\ (100,8),\\ (120,30),\\ (140,70),\\ (160,104),\\ (180,120)"},
      {"l": "c", "q": "Estimate the median and the quartiles.", "t": "fill", "marks": 3,
       "pieces": [{"tex": "\\text{median}\\approx"}, {"s": 0}, {"tex": ",\\quad Q_1\\approx"}, {"s": 1}, {"tex": ",\\quad Q_3\\approx"}, {"s": 2}],
       "slots": [{"a": "135", "within": 3}, {"a": "120", "within": 3}, {"a": "152", "within": 3}], "show": "135\\text{ g};\\ 120\\text{ g};\\ 152\\text{ g}"},
      {"l": "d", "q": "The lightest apple is 82 g and the heaviest is 178 g. Determine whether there are any outliers.", "t": "self", "marks": 3,
       "show": "IQR $\\approx152-120=32$; fences $\\approx120-48=72$ and $152+48=200$. 82 and 178 are inside the fences, so there are no outliers."},
      {"l": "e", "q": "Draw a box and whisker diagram.", "t": "self", "marks": 2,
       "show": "Whiskers from 82 to 178, box from 120 to 152, median at 135:" + boxplot([("", 82, 120, 135, 152, 178, [])], 80, 180, 20)},
      {"l": "f", "q": "Estimate the percentage of apples heavier than 150 g.", "t": "num", "a": "28", "within": 4, "show": "\\approx\\tfrac{33}{120}=28\\%", "marks": 2,
       "web": "Type the number, without the % sign."}]}]}
 ]},
# ================================================================ Topic 13
{
 "id": "13", "file": "booklets/13-averages-spread-regression.js", "pdf": "pdfs/AA-SL-13-averages-spread-correlation-and-regression.pdf",
 "name": "Averages, spread, correlation and regression",
 "keys": ["x2", "sqrt", "frac", "br"],
 "sections": [
  {"id": "averages", "tab": "Averages and spread", "title": "Averages and spread",
   "note": {"text": "Use your GDC's one-variable statistics; the standard deviation is $\\sigma_x$ and the variance is $\\sigma^2$. For grouped data, use mid-interval values.", "after": STATS1},
   "examples": [{"q": "Estimate the mean of: time 0–10 min, 4 people; 10–20 min, 10 people; 20–30 min, 6 people.",
     "rows": [["\\text{mid-interval values }5,\\ 15,\\ 25", ""],
              ["\\bar x=\\dfrac{4(5)+10(15)+6(25)}{20}=\\dfrac{320}{20}=16\\text{ min}", "or One-Variable Statistics with the frequency list"]]}],
   "qs": [
    {"stem": "For the data 12, 15, 9, 18, 15, 21, 14, 16 find", "calc": True,
     "hint": "Put the data in order first: 9, 12, 14, 15, 15, 16, 18, 21. For the IQR, find the median of each half. " + STATS1, "web": "Give answers to 3 s.f. where needed.",
     "parts": [
      {"l": "a", "q": "the mean", "t": "num", "a": "15", "show": "15"},
      {"l": "b", "q": "the median", "t": "num", "a": "15", "show": "15"},
      {"l": "c", "q": "the mode", "t": "num", "a": "15", "show": "15"},
      {"l": "d", "q": "the standard deviation", "t": "num", "a": "3.39116", "show": "3.39", "chk": 3.391165, "tol": 1e-5},
      {"l": "e", "q": "the variance", "t": "num", "a": "11.5", "show": "11.5"},
      {"l": "f", "q": "the IQR", "t": "num", "a": "4", "show": "17-13=4"}]},
    {"stem": "Estimate the mean and the standard deviation of these times.", "calc": True,
     "web": "<table class=\"dtab\"><tr><th>Time (t min)</th><td>0 &lt; t ⩽ 10</td><td>10 &lt; t ⩽ 20</td><td>20 &lt; t ⩽ 30</td><td>30 &lt; t ⩽ 40</td><td>40 &lt; t ⩽ 50</td></tr>"
            "<tr><th>Frequency</th><td>5</td><td>12</td><td>18</td><td>10</td><td>5</td></tr></table>",
     "hint": "Use the mid-interval values 5, 15, 25, 35, 45 with the frequencies. " + STATS1,
     "parts": [
      {"l": "", "q": "Mean", "t": "num", "a": "24.6", "show": "24.6\\text{ min}"},
      {"l": "", "q": "Standard deviation", "t": "num", "a": "11.128342", "show": "11.1\\text{ min}", "chk": 11.128342, "tol": 1e-5}]}]},
  {"id": "changes", "tab": "Effect of changes", "title": "Effect of changes",
   "note": {"text": "Adding $k$ to every value adds $k$ to the mean and does not change the standard deviation. Multiplying every value by $k$ multiplies the mean and the standard deviation by $k$, and the variance by $k^2$."},
   "examples": [{"q": "A data set has mean 8 and standard deviation 2. Every value is multiplied by 5 and then 3 is added. Find the new mean, standard deviation and variance.",
     "rows": [["\\text{mean}=5(8)+3=43", "both changes affect the mean"],
              ["\\text{s.d.}=5(2)=10", "adding 3 doesn't change the spread"],
              ["\\text{variance}=10^2=100", ""]]}],
   "qs": [
    {"stem": "A data set has mean 20 and standard deviation 3. Find the new mean and standard deviation when every value is", "calc": False,
     "hint": "Adding changes only the mean. Multiplying changes both.",
     "parts": [
      {"l": "a", "q": "increased by 5", "t": "fill", "pieces": [{"tex": "\\text{mean }"}, {"s": 0}, {"tex": ",\\quad\\text{s.d. }"}, {"s": 1}], "slots": [{"a": "25"}, {"a": "3"}], "show": "25;\\ 3",
       "wrongs": [{"v": [None, "8"], "msg": "Adding 5 moves every value up by the same amount, so the spread does not change."}]},
      {"l": "b", "q": "doubled", "t": "fill", "pieces": [{"tex": "\\text{mean }"}, {"s": 0}, {"tex": ",\\quad\\text{s.d. }"}, {"s": 1}], "slots": [{"a": "40"}, {"a": "6"}], "show": "40;\\ 6"},
      {"l": "c", "q": "multiplied by 3 then reduced by 4", "t": "fill", "pieces": [{"tex": "\\text{mean }"}, {"s": 0}, {"tex": ",\\quad\\text{s.d. }"}, {"s": 1}], "slots": [{"a": "56"}, {"a": "9"}], "show": "56;\\ 9"}]},
    {"stem": None, "calc": False, "hint": "The total of the 10 numbers is $10\\times12=120$. Take away 30 and share among 9.",
     "parts": [{"l": "", "q": "The mean of 10 numbers is 12. One number, 30, is removed. Find the mean of the remaining numbers.", "t": "num", "a": "10", "show": "\\tfrac{120-30}{9}=10"}]}]},
  {"id": "regression", "tab": "Correlation and regression", "title": "Correlation and regression",
   "note": {"text": "$r$ close to 1 or $-1$ means strong linear correlation. Both regression lines pass through $(\\bar x,\\ \\bar y)$. Use $y$ on $x$ to predict $y$, and $x$ on $y$ to predict $x$. Avoid extrapolation. Correlation does not imply causation.",
            "after": STATS2},
   "examples": [{"q": "The regression line of $y$ on $x$ is $y=1.8x+4$ and $r=0.93$. Estimate $y$ when $x=10$, and comment.",
     "rows": [["y=1.8(10)+4=22", "substitute into the $y$ on $x$ line"],
              ["r=0.93\\text{: strong positive correlation}", "so the estimate is reliable, if $x=10$ is inside the data range"]]}],
   "qs": [
    {"stem": "The table shows hours of revision, $x$, and test scores, $y$, for 8 students.", "calc": True,
     "web": "<table class=\"dtab\"><tr><th>x</th><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>7</td><td>8</td></tr>"
            "<tr><th>y</th><td>52</td><td>55</td><td>61</td><td>60</td><td>68</td><td>72</td><td>75</td><td>80</td></tr></table>",
     "hint": STATS2 + " For (d), do the regression with $y$ as the first list and $x$ as the second.",
     "parts": [
      {"l": "a", "q": "Find Pearson's correlation coefficient.", "t": "num", "a": "0.988465", "show": "r=0.988", "chk": 0.9884653, "tol": 1e-6},
      {"l": "a", "q": "Describe the correlation.", "t": "choice", "opts": ["Strong positive", "Weak positive", "Strong negative", "No correlation"], "a": 0, "show": "\\text{strong positive}"},
      {"l": "b", "q": "Find the equation of the regression line of $y$ on $x$.", "t": "fill", "pieces": [{"tex": "y="}, {"s": 0}, {"tex": "x+"}, {"s": 1}],
       "slots": [{"a": "4.0119", "approx": True}, {"a": "47.3214", "approx": True}], "show": "y=4.01x+47.3"},
      {"l": "c", "q": "Predict the score of a student who revises for 4.5 hours.", "t": "num", "a": "65.375", "show": "65.4"},
      {"l": "d", "q": "Find the regression line of $x$ on $y$.", "t": "fill", "pieces": [{"tex": "x="}, {"s": 0}, {"tex": "y+"}, {"s": 1}],
       "slots": [{"a": "0.243541", "approx": True}, {"a": "-11.4215", "approx": True}], "show": "x=0.244y-11.4", "web": "For a negative constant, type it with its sign, e.g. −2.5."},
      {"l": "d", "q": "Use it to estimate the revision time for a score of 70.", "t": "num", "a": "5.62638", "show": "5.63\\text{ hours}", "chk": 5.626378, "tol": 1e-5,
       "wrong": [{"v": "5.65", "msg": "That uses the $y$ on $x$ line rearranged. To predict $x$, use the regression line of $x$ on $y$.", "sf": True}]},
      {"l": "e", "q": "Explain why it would not be sensible to predict the score for 15 hours of revision.", "t": "self",
       "show": "15 hours is outside the data range (1 to 8 hours): this is extrapolation, so the pattern may not continue."}]},
    {"stem": None, "calc": False, "hint": "The regression line passes through $(\\bar x,\\ \\bar y)$.",
     "parts": [{"l": "", "q": "The regression line of $y$ on $x$ is $y=2.5x+10$, and $\\bar x=8$. Find $\\bar y$.", "t": "num", "a": "30", "show": "\\bar y=30"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 7–8 are Section A (short) and question 9 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 7, "stem": "The ages of 7 children are 4, 7, 7, 9, 11, 12, 13.", "calc": True, "hint": "In 5 years every age goes up by 5: the mean changes, the spread does not. " + STATS1,
     "parts": [
      {"l": "a", "q": "Find the mean and standard deviation.", "t": "fill", "marks": 2, "pieces": [{"tex": "\\text{mean }"}, {"s": 0}, {"tex": ",\\quad\\text{s.d. }"}, {"s": 1}],
       "slots": [{"a": "9"}, {"a": "2.97610", "approx": True}], "show": "9;\\ 2.98"},
      {"l": "b", "q": "In 5 years' time, write down the mean and standard deviation of their ages.", "t": "fill", "marks": 2, "pieces": [{"tex": "\\text{mean }"}, {"s": 0}, {"tex": ",\\quad\\text{s.d. }"}, {"s": 1}],
       "slots": [{"a": "14"}, {"a": "2.97610", "approx": True}], "show": "14;\\ 2.98"}]},
    {"stem": "For a set of bivariate data, $\\bar x=12$, $\\bar y=40$ and the regression line of $y$ on $x$ is $y=ax+16$.", "calc": False,
     "hint": "The line passes through $(12,\\ 40)$.",
     "parts": [
      {"l": "a", "q": "Find $a$.", "t": "num", "a": "2", "show": "40=12a+16;\\ a=2", "marks": 2},
      {"l": "b", "q": "Estimate $y$ when $x=10$.", "t": "num", "a": "36", "show": "36", "marks": 1},
      {"l": "c", "q": "The correlation coefficient is 0.21. Comment on the reliability of your estimate.", "t": "self", "marks": 1, "show": "$r=0.21$ is weak correlation, so the estimate is unreliable."}]},
    {"stem": "The table shows the daily maximum temperature, $t$ °C, and ice cream sales, $s$, at a beach kiosk.", "calc": True,
     "web": "<table class=\"dtab\"><tr><th>t</th><td>18</td><td>21</td><td>24</td><td>26</td><td>29</td><td>31</td><td>33</td><td>35</td></tr>"
            "<tr><th>s</th><td>42</td><td>55</td><td>61</td><td>70</td><td>82</td><td>88</td><td>95</td><td>104</td></tr></table>",
     "hint": STATS2 + " For (e), you are predicting $t$, so use the regression line of $t$ on $s$.",
     "parts": [
      {"l": "a", "q": "Write down the mean temperature and the mean sales.", "t": "fill", "marks": 2,
       "pieces": [{"tex": "\\bar t="}, {"s": 0}, {"tex": ",\\quad\\bar s="}, {"s": 1}], "slots": [{"a": "27.125", "approx": True}, {"a": "74.625", "approx": True}], "show": "27.1\\ ^\\circ\\text{C};\\ 74.6"},
      {"l": "b", "q": "Find the correlation coefficient.", "t": "num", "a": "0.99777", "show": "r=0.998", "marks": 1},
      {"l": "b", "q": "Interpret it.", "t": "choice", "marks": 1, "opts": ["Very strong positive linear correlation", "Weak positive correlation", "Strong negative correlation"], "a": 0,
       "show": "\\text{very strong positive linear correlation}"},
      {"l": "c", "q": "Find the regression line of $s$ on $t$.", "t": "fill", "marks": 2, "pieces": [{"tex": "s="}, {"s": 0}, {"tex": "t+"}, {"s": 1}],
       "slots": [{"a": "3.57418", "approx": True}, {"a": "-22.3246", "approx": True}], "show": "s=3.57t-22.3"},
      {"l": "d", "q": "Estimate the sales on a day with maximum temperature 28 °C.", "t": "num", "a": "77.7524", "show": "77.8\\text{, so about 78}", "marks": 2},
      {"l": "e", "q": "Estimate the temperature on a day with 75 sales.", "t": "num", "a": "27.2295", "show": "t=0.279s+6.34;\\ 27.2\\ ^\\circ\\text{C}", "marks": 3},
      {"l": "f", "q": "The owner says hot weather causes higher sales. Comment on this claim.", "t": "self", "marks": 1,
       "show": "Correlation does not prove causation: other factors (such as more visitors on hot days or at weekends) could explain it."}]}]}
 ]},
# ================================================================ Topic 14
{
 "id": "14", "file": "booklets/14-probability.js", "pdf": "pdfs/AA-SL-14-probability.pdf",
 "name": "Probability",
 "keys": ["frac", "br"],
 "sections": [
  {"id": "samplespace", "tab": "Sample spaces", "title": "Sample spaces and expected numbers",
   "note": {"text": "From the formula booklet:", "laws": ["P(A)=\\dfrac{n(A)}{n(U)}\\qquad P(A')=1-P(A)\\qquad \\text{expected number of occurrences}=np"],
            "after": "For two dice, list all 36 outcomes in a grid."},
   "examples": [{"q": "Two fair dice are thrown. Find the probability that the total is 5, and the expected number of totals of 5 in 180 throws.",
     "rows": [["(1,4),\\ (2,3),\\ (3,2),\\ (4,1)", "4 of the 36 outcomes"],
              ["P=\\tfrac{4}{36}=\\tfrac19", ""],
              ["180\\times\\tfrac19=20", "expected number $=np$"]]}],
   "qs": [
    {"stem": "Two fair dice are thrown. Find the probability that", "calc": False, "hint": "Draw the 6 by 6 grid of totals and count. The prime totals are 2, 3, 5, 7 and 11.", "web": FRAC,
     "parts": [
      {"l": "a", "q": "the total is 8", "t": "num", "a": "5/36", "show": "\\tfrac{5}{36}"},
      {"l": "b", "q": "at least one shows a 6", "t": "num", "a": "11/36", "show": "\\tfrac{11}{36}", "wrong": [{"v": "12/36", "msg": "(6, 6) has been counted twice."}]},
      {"l": "c", "q": "the total is prime", "t": "num", "a": "15/36", "show": "\\tfrac{15}{36}=\\tfrac{5}{12}"}]},
    {"stem": None, "calc": False, "hint": "Expected number $=np=180\\times0.05$.",
     "parts": [{"l": "", "q": "The probability that a student is absent on a given day is 0.05. Find the expected number of days a student is absent in a 180-day school year.", "t": "num", "a": "9", "show": "9\\text{ days}"}]}]},
  {"id": "combined", "tab": "Combined events", "title": "Combined events",
   "note": {"text": "From the formula booklet:", "laws": ["P(A\\cup B)=P(A)+P(B)-P(A\\cap B)"],
            "after": "Mutually exclusive: $P(A\\cap B)=0$. Independent: $P(A\\cap B)=P(A)P(B)$. A Venn diagram helps: fill in the intersection first."},
   "examples": [{"q": "$P(A)=0.6$, $P(B)=0.3$ and $P(A\\cup B)=0.72$. Find $P(A\\cap B)$ and decide whether $A$ and $B$ are independent.",
     "rows": [["0.72=0.6+0.3-P(A\\cap B)\\;\\Rightarrow\\;P(A\\cap B)=0.18", ""],
              ["P(A)P(B)=0.6\\times0.3=0.18", "equal to $P(A\\cap B)$"],
              ["\\text{so }A\\text{ and }B\\text{ are independent}", ""]]}],
   "qs": [
    {"stem": "$P(A)=0.4$, $P(B)=0.5$ and $P(A\\cap B)=0.2$.", "calc": False, "hint": "Draw a Venn diagram: $A$ only 0.2, both 0.2, $B$ only 0.3, neither 0.3.",
     "parts": [
      {"l": "a", "q": "Find $P(A\\cup B)$.", "t": "num", "a": "0.7", "show": "0.7"},
      {"l": "b", "q": "Show that $A$ and $B$ are independent.", "t": "self", "show": "$P(A)P(B)=0.4\\times0.5=0.2=P(A\\cap B)$."},
      {"l": "c", "q": "Find $P(A'\\cap B')$.", "t": "num", "a": "0.3", "show": "0.3"},
      {"l": "d", "q": "Find $P(A\\cap B')$.", "t": "num", "a": "0.2", "show": "0.2"}]},
    {"stem": "$A$ and $B$ are mutually exclusive, with $P(A)=0.3$ and $P(B)=0.45$.", "calc": False, "hint": "Mutually exclusive means $P(A\\cap B)=0$. $A'\\cap B'$ is 'neither'.",
     "parts": [
      {"l": "", "q": "Find $P(A\\cup B)$.", "t": "num", "a": "0.75", "show": "0.75"},
      {"l": "", "q": "Find $P(A'\\cap B')$.", "t": "num", "a": "0.25", "show": "0.25"}]}]},
  {"id": "conditional", "tab": "Conditional", "title": "Conditional probability",
   "note": {"text": "From the formula booklet:", "laws": ["P(A\\mid B)=\\dfrac{P(A\\cap B)}{P(B)}"],
            "after": "$A$ and $B$ are independent if $P(A\\mid B)=P(A)=P(A\\mid B')$. On a tree diagram, multiply along the branches and add the routes you need; without replacement, the second branches change."},
   "examples": [{"q": "A bag has 4 red and 6 blue balls. Two are taken without replacement. Find $P(\\text{both red})$ and $P(\\text{second red})$.",
     "rows": [["P(RR)=\\tfrac{4}{10}\\times\\tfrac39=\\tfrac{2}{15}", "multiply along the branches"],
              ["P(\\text{second red})=\\tfrac{4}{10}\\times\\tfrac39+\\tfrac{6}{10}\\times\\tfrac49=\\tfrac{2}{5}", "add the two routes"]]}],
   "qs": [
    {"stem": "In a group of 50 students, 22 study physics ($P$), 18 study chemistry ($C$) and 7 study both.", "calc": False,
     "hint": "Fill in 'both' first: $P$ only $=22-7$, $C$ only $=18-7$, neither = the rest. $P(P\\mid C)$ uses only the 18 chemistry students.",
     "parts": [
      {"l": "a", "q": "Draw a Venn diagram. Fill in the number in each region.", "t": "fill",
       "pieces": [{"tex": "P\\text{ only }"}, {"s": 0}, {"tex": ",\\ \\text{both }"}, {"s": 1}, {"tex": ",\\ C\\text{ only }"}, {"s": 2}, {"tex": ",\\ \\text{neither }"}, {"s": 3}],
       "slots": [{"a": "15"}, {"a": "7"}, {"a": "11"}, {"a": "17"}], "show": "15,\\ 7,\\ 11,\\ 17"},
      {"l": "b", "q": "Find $P(\\text{neither})$.", "t": "num", "a": "17/50", "show": "\\tfrac{17}{50}"},
      {"l": "c", "q": "Find $P(P\\mid C)$.", "t": "num", "a": "7/18", "show": "\\tfrac{7}{18}", "wrong": [{"v": "7/50", "msg": "That is $P(P\\cap C)$. Given $C$ means you only look at the 18 chemistry students."}]},
      {"l": "d", "q": "Determine whether $P$ and $C$ are independent.", "t": "choice", "opts": ["Independent", "Not independent"], "a": 1,
       "show": "0.44\\times0.36=0.1584\\neq0.14\\text{: not independent}"}]},
    {"stem": "A bag has 5 red and 3 blue counters. Two are taken at random without replacement.", "calc": False,
     "hint": "First branches: $\\tfrac58$ red, $\\tfrac38$ blue. After a red, there are 4 red and 3 blue left. For (d), $P(\\text{first red}\\mid\\text{second red})=\\dfrac{P(RR)}{P(\\text{second red})}$.",
     "web": FRAC,
     "parts": [
      {"l": "a", "q": "Draw a tree diagram. Give the probabilities on the second branches after a red.", "t": "fill",
       "pieces": [{"tex": "P(R\\mid R)="}, {"s": 0}, {"tex": ",\\quad P(B\\mid R)="}, {"s": 1}], "slots": [{"a": "4/7"}, {"a": "3/7"}], "show": "\\tfrac47,\\ \\tfrac37"},
      {"l": "b", "q": "Find $P(\\text{both red})$.", "t": "num", "a": "5/14", "show": "\\tfrac58\\times\\tfrac47=\\tfrac{5}{14}"},
      {"l": "c", "q": "Find $P(\\text{different colours})$.", "t": "num", "a": "15/28", "show": "\\tfrac{15}{28}"},
      {"l": "d", "q": "Find $P(\\text{first red}\\mid\\text{second red})$.", "t": "num", "a": "4/7", "show": "\\tfrac47"}]},
    {"stem": "$P(A)=0.6$, $P(B\\mid A)=0.3$ and $P(B\\mid A')=0.3$.", "calc": False, "hint": "Whether or not $A$ happens, the chance of $B$ is the same.",
     "parts": [
      {"l": "", "q": "Explain why $A$ and $B$ are independent.", "t": "self", "show": "$P(B\\mid A)=P(B\\mid A')$: the probability of $B$ doesn't depend on whether $A$ happens."},
      {"l": "", "q": "Find $P(B)$.", "t": "num", "a": "0.3", "show": "0.3"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "$P(A)=0.5$, $P(B)=0.4$ and $P(A\\cup B)=0.7$.", "calc": False, "hint": "$P(A\\cap B)=0.5+0.4-0.7$. $P(A\\cap B')=0.5-P(A\\cap B)$ and $P(B')=0.6$.",
     "parts": [
      {"l": "a", "q": "Find $P(A\\cap B)$.", "t": "num", "a": "0.2", "show": "0.2", "marks": 2},
      {"l": "b", "q": "Determine whether $A$ and $B$ are independent.", "t": "choice", "opts": ["Independent", "Not independent"], "a": 0, "marks": 2, "show": "0.5\\times0.4=0.2\\text{: independent}"},
      {"l": "c", "q": "Find $P(A\\mid B')$.", "t": "num", "a": "0.5", "show": "\\tfrac{0.3}{0.6}=0.5", "marks": 2}]},
    {"stem": "2% of a population have a disease. A test gives a positive result for 95% of people with the disease and for 8% of people without it.", "calc": True,
     "hint": "Tree: $0.02\\times0.95$ (disease, positive) and $0.98\\times0.08$ (no disease, positive). For (b), divide the first by the total.",
     "parts": [
      {"l": "a", "q": "Find the probability that a randomly chosen person tests positive.", "t": "num", "a": "0.0974", "show": "0.019+0.0784=0.0974", "marks": 3},
      {"l": "b", "q": "A person tests positive. Find the probability that they have the disease.", "t": "num", "a": "0.019/0.0974", "show": "0.195", "marks": 3}]},
    {"stem": "A bag contains $n$ balls, of which 4 are red. Two balls are taken at random without replacement. The probability that both are red is $\\tfrac{2}{15}$.", "calc": False,
     "hint": "$\\dfrac4n\\times\\dfrac{3}{n-1}=\\dfrac{2}{15}$. For (d), $P(\\text{both}\\mid\\text{at least one})=\\dfrac{P(\\text{both})}{P(\\text{at least one})}$.",
     "parts": [
      {"l": "a", "q": "Show that $n^2-n-90=0$.", "t": "self", "marks": 3, "show": "$\\dfrac{4}{n}\\times\\dfrac{3}{n-1}=\\dfrac{2}{15}$, so $180=2n(n-1)$, $n^2-n=90$ and $n^2-n-90=0$."},
      {"l": "b", "q": "Find $n$.", "t": "num", "a": "10", "show": "(n-10)(n+9)=0;\\ n=10", "marks": 2, "wrong": [{"v": "-9", "msg": "$n$ is a number of balls, so it must be positive."}]},
      {"l": "c", "q": "Find the probability that exactly one ball is red.", "t": "num", "a": "8/15", "show": "2\\times\\tfrac{4}{10}\\times\\tfrac69=\\tfrac{8}{15}", "marks": 3},
      {"l": "d", "q": "Given that at least one ball is red, find the probability that both are red.", "t": "num", "a": "1/5", "show": "\\dfrac{2/15}{2/15+8/15}=\\tfrac15", "marks": 3}]}]}
 ]},
# ================================================================ Topic 15
{
 "id": "15", "file": "booklets/15-discrete-binomial.js", "pdf": "pdfs/AA-SL-15-discrete-random-variables-and-the-binomial-distribution.pdf",
 "name": "Discrete random variables and the binomial distribution",
 "keys": ["sqrt", "frac", "br"],
 "sections": [
  {"id": "discrete", "tab": "Discrete", "title": "Discrete random variables",
   "note": {"text": "From the formula booklet:", "laws": ["\\sum P(X=x)=1\\qquad E(X)=\\sum x\\,P(X=x)"], "after": "A game is fair if the expected gain is 0."},
   "examples": [{"q": "$X$ takes the values 1, 2, 3 with probabilities 0.5, 0.3, $k$. Find $k$ and $E(X)$.",
     "rows": [["0.5+0.3+k=1\\;\\Rightarrow\\;k=0.2", "the probabilities add up to 1"],
              ["E(X)=1(0.5)+2(0.3)+3(0.2)=1.7", "multiply each value by its probability and add"]]}],
   "qs": [
    {"stem": "The table shows the distribution of $X$.", "calc": False,
     "web": "<table class=\"dtab\"><tr><th>x</th><td>0</td><td>1</td><td>2</td><td>3</td></tr><tr><th>P(X = x)</th><td>0.1</td><td>0.3</td><td>k</td><td>0.2</td></tr></table>",
     "hint": "The probabilities add up to 1. $P(X\\geqslant2)=P(X=2)+P(X=3)$.",
     "parts": [
      {"l": "a", "q": "Find $k$.", "t": "num", "a": "0.4", "show": "0.4"},
      {"l": "b", "q": "Find $P(X\\geqslant2)$.", "t": "num", "a": "0.6", "show": "0.6"},
      {"l": "c", "q": "Find $E(X)$.", "t": "num", "a": "1.7", "show": "1.7"}]},
    {"stem": "$P(X=x)=kx$ for $x=1,\\ 2,\\ 3,\\ 4$.", "calc": False, "hint": "$k+2k+3k+4k=1$.",
     "parts": [
      {"l": "", "q": "Find $k$.", "t": "num", "a": "1/10", "show": "\\tfrac{1}{10}"},
      {"l": "", "q": "Find $E(X)$.", "t": "num", "a": "3", "show": "3"}]},
    {"stem": "A player pays \\$2 to roll a fair die. They win \\$10 if they roll a six, and nothing otherwise.", "calc": False,
     "hint": "Expected winnings $=10\\times\\tfrac16$. Expected gain = expected winnings − cost. A fair game has expected gain 0.",
     "parts": [
      {"l": "a", "q": "Find the expected gain of the player.", "t": "num", "a": "-1/3", "within": 0.005, "show": "\\tfrac{10}{6}-2=-\\$0.33", "web": "Give the answer in dollars, e.g. −0.25."},
      {"l": "b", "q": "Find the cost to play that would make the game fair.", "t": "num", "a": "5/3", "within": 0.005, "show": "\\$1.67"}]}]},
  {"id": "binomial", "tab": "Binomial", "title": "The binomial distribution",
   "note": {"text": "$X\\sim B(n,\\ p)$: a fixed number $n$ of independent trials, each with two outcomes and constant probability $p$ of success. $E(X)=np$ and $\\text{Var}(X)=np(1-p)$ (formula booklet).",
            "after": BINOM},
   "examples": [{"q": "$X\\sim B(12,\\ 0.25)$. Find $P(X=3)$, $P(X\\geqslant4)$ and $E(X)$.",
     "rows": [["P(X=3)=0.258", "Binomial Pdf: n = 12, p = 0.25, x = 3"],
              ["P(X\\geqslant4)=1-P(X\\leqslant3)=0.351", "or Binomial Cdf from 4 to 12"],
              ["E(X)=12\\times0.25=3", ""]]}],
   "qs": [
    {"stem": "$X\\sim B(10,\\ 0.3)$. Find", "calc": True, "hint": BINOM + " $P(X\\geqslant5)=1-P(X\\leqslant4)$.", "web": "Give answers to 3 s.f.",
     "parts": [
      {"l": "a", "q": "$P(X=4)$", "t": "num", "a": "0.200121", "show": "0.200"},
      {"l": "b", "q": "$P(X\\leqslant2)$", "t": "num", "a": "0.382783", "show": "0.383"},
      {"l": "c", "q": "$P(X\\geqslant5)$", "t": "num", "a": "0.150268", "show": "0.150", "wrong": [{"v": "0.047349", "msg": "That is $1-P(X\\leqslant5)$. $P(X\\geqslant5)=1-P(X\\leqslant4)$.", "sf": True}]},
      {"l": "d", "q": "$E(X)$", "t": "num", "a": "3", "show": "3"},
      {"l": "e", "q": "$\\text{Var}(X)$", "t": "num", "a": "2.1", "show": "2.1"}]},
    {"stem": "A test has 20 multiple-choice questions, each with 4 options. A student guesses every answer.", "calc": True, "hint": "$X\\sim B(20,\\ 0.25)$. " + BINOM,
     "parts": [
      {"l": "a", "q": "Find the probability that they get exactly 5 correct.", "t": "num", "a": "0.202331", "show": "0.202"},
      {"l": "b", "q": "Find the probability that they get at least 8 correct.", "t": "num", "a": "0.101812", "show": "0.102"},
      {"l": "c", "q": "Write down the expected number of correct answers.", "t": "num", "a": "5", "show": "5"}]},
    {"stem": "$X\\sim B(n,\\ 0.2)$ and $E(X)=6$.", "calc": False, "hint": "$0.2n=6$. Then $\\text{Var}(X)=n(0.2)(0.8)$.",
     "parts": [
      {"l": "", "q": "Find $n$.", "t": "num", "a": "30", "show": "30"},
      {"l": "", "q": "Find $\\text{Var}(X)$.", "t": "num", "a": "4.8", "show": "4.8"}]},
    {"stem": None, "calc": True, "hint": "$P(\\text{at least one})=1-0.9^n>0.95$, so $0.9^n<0.05$. Solve with logs or a table on the GDC, then round up.",
     "parts": [{"l": "", "q": "The probability that a seed germinates is 0.1. Find the least number of seeds that must be planted for the probability that at least one germinates to exceed 0.95.",
                "t": "num", "a": "29", "show": "1-0.9^n>0.95;\\ n=29", "wrong": [{"v": "28", "msg": "With 28 seeds, $1-0.9^{28}=0.9477$, just below 0.95."}]}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "The table shows the distribution of $X$. Given that $E(X)=1.5$, find $a$ and $b$.", "calc": False,
     "web": "<table class=\"dtab\"><tr><th>x</th><td>0</td><td>1</td><td>2</td><td>3</td></tr><tr><th>P(X = x)</th><td>0.2</td><td>a</td><td>0.3</td><td>b</td></tr></table>",
     "hint": "Two equations: $0.2+a+0.3+b=1$ and $0(0.2)+1a+2(0.3)+3b=1.5$.",
     "parts": [{"l": "", "q": "", "t": "fill", "pieces": [{"tex": "a="}, {"s": 0}, {"tex": ",\\quad b="}, {"s": 1}], "slots": [{"a": "0.3"}, {"a": "0.2"}],
                "show": "a+b=0.5,\\ a+3b=0.9;\\ a=0.3,\\ b=0.2", "marks": 5}]},
    {"stem": "$X\\sim B(15,\\ 0.4)$.", "calc": True, "hint": "$P(4<X\\leqslant8)=P(5\\leqslant X\\leqslant8)$. The standard deviation is $\\sqrt{np(1-p)}$. " + BINOM,
     "parts": [
      {"l": "a", "q": "Find $P(X=6)$.", "t": "num", "a": "0.206598", "show": "0.207", "marks": 2},
      {"l": "b", "q": "Find $P(4<X\\leqslant8)$.", "t": "num", "a": "0.687675", "show": "0.688", "marks": 2},
      {"l": "c", "q": "Find the standard deviation of $X$.", "t": "num", "a": "sqrt(3.6)", "show": "\\sqrt{3.6}=1.90", "marks": 2,
       "wrong": [{"v": "3.6", "msg": "That is the variance. The standard deviation is its square root."}]}]},
    {"stem": "4% of the light bulbs made in a factory are faulty. Bulbs are packed in boxes of 25.", "calc": True,
     "hint": "$X\\sim B(25,\\ 0.04)$. For (e), the number of rejected boxes is $B(10,\\ p)$, where $p$ is your answer to (d).",
     "parts": [
      {"l": "a", "q": "Find the probability that a box contains no faulty bulbs.", "t": "num", "a": "0.96^25", "show": "0.360", "marks": 2},
      {"l": "b", "q": "Find the probability that a box contains at most 2 faulty bulbs.", "t": "num", "a": "0.923517", "show": "0.924", "marks": 2},
      {"l": "c", "q": "Write down the expected number of faulty bulbs in a box.", "t": "num", "a": "1", "show": "1", "marks": 1},
      {"l": "d", "q": "A box is rejected if it contains more than 2 faulty bulbs. Find the probability that a box is rejected.", "t": "num", "a": "0.0764834", "show": "0.0765", "marks": 2},
      {"l": "e", "q": "10 boxes are checked. Find the probability that exactly one is rejected.", "t": "num", "a": "0.37374", "show": "0.374", "marks": 3}]}]}
 ]},
# ================================================================ Topic 16
{
 "id": "16", "file": "booklets/16-normal-distribution.js", "pdf": "pdfs/AA-SL-16-the-normal-distribution.pdf",
 "name": "The normal distribution",
 "keys": ["frac", "br"],
 "graphs": {
  "q2": {"x": [40, 70], "y": [0, 0.1], "step": 5, "ystep": 0.02, "fns": [{"f": "Math.exp(-((x-55)*(x-55))/(2*36))/(6*Math.sqrt(2*Math.PI))", "label": "X ∼ N(55, σ²)"}], "pts": [[55, 0.0665, "μ = 55"], [60, 0.0470, "60"]]}},
 "sections": [
  {"id": "properties", "tab": "Properties", "title": "Properties of the normal distribution",
   "note": {"text": "$X\\sim N(\\mu,\\ \\sigma^2)$ is symmetrical about $\\mu$ (mean = median = mode). About 68% of values lie within $\\mu\\pm\\sigma$, 95% within $\\mu\\pm2\\sigma$ and 99.7% within $\\mu\\pm3\\sigma$."},
   "examples": [{"q": "$X\\sim N(70,\\ 5^2)$. Estimate $P(X>80)$.",
     "rows": [["80=\\mu+2\\sigma", ""],
              ["P(60<X<80)\\approx0.95", "95% within 2 standard deviations"],
              ["P(X>80)\\approx\\tfrac{1-0.95}{2}=0.025", "the other 5% is split equally between the two tails"]]}],
   "qs": [
    {"stem": "$X\\sim N(50,\\ 4^2)$.", "calc": False, "hint": "$46$ to $54$ is $\\mu\\pm\\sigma$; $42$ to $58$ is $\\mu\\pm2\\sigma$. For (d), halve what is left outside $\\mu\\pm2\\sigma$.",
     "parts": [
      {"l": "a", "q": "State the mean, median and mode of $X$.", "t": "fill", "pieces": [{"tex": "\\text{mean }"}, {"s": 0}, {"tex": ",\\ \\text{median }"}, {"s": 1}, {"tex": ",\\ \\text{mode }"}, {"s": 2}],
       "slots": [{"a": "50"}, {"a": "50"}, {"a": "50"}], "show": "\\text{all }50"},
      {"l": "b", "q": "Estimate $P(46<X<54)$.", "t": "num", "a": "0.68", "show": "0.68"},
      {"l": "c", "q": "Estimate $P(42<X<58)$.", "t": "num", "a": "0.95", "show": "0.95"},
      {"l": "d", "q": "Estimate $P(X>58)$.", "t": "num", "a": "0.025", "show": "0.025"}]},
    {"stem": "$X\\sim N(55,\\ \\sigma^2)$ and $P(X>60)=0.2$.", "graph": "q2", "calc": False, "hint": "Use symmetry: 50 is as far below 55 as 60 is above it, so $P(X<50)=P(X>60)$.",
     "parts": [
      {"l": "a", "q": "Find $P(X<60)$.", "t": "num", "a": "0.8", "show": "0.8"},
      {"l": "b", "q": "Find $P(X<50)$.", "t": "num", "a": "0.2", "show": "0.2"},
      {"l": "c", "q": "Find $P(50<X<60)$.", "t": "num", "a": "0.6", "show": "0.6"}]},
    {"stem": None, "calc": False, "hint": "95% lies within $\\mu\\pm2\\sigma$, so $\\mu$ is halfway and $4\\sigma$ is the width.",
     "parts": [
      {"l": "", "q": "The masses of packets of rice are normally distributed. 95% of packets have a mass between 380 g and 420 g. Estimate the mean.", "t": "num", "a": "400", "show": "\\mu=400\\text{ g}"},
      {"l": "", "q": "Estimate the standard deviation.", "t": "num", "a": "10", "show": "2\\sigma\\approx20;\\ \\sigma\\approx10\\text{ g}"}]}]},
  {"id": "probabilities", "tab": "Probabilities", "title": "Normal probabilities",
   "note": {"text": "Sketch the curve and shade the region first. Give answers to 3 significant figures.", "after": NORM},
   "examples": [{"q": "$X\\sim N(100,\\ 15^2)$. Find $P(X>120)$ and $P(90<X<110)$.",
     "rows": [["P(X>120)=0.0912", "Normal Cdf: lower 120, upper 9E99, μ = 100, σ = 15"],
              ["P(90<X<110)=0.495", "lower 90, upper 110"]]}],
   "qs": [
    {"stem": "$X\\sim N(30,\\ 5^2)$. Find", "calc": True, "hint": NORM, "web": "Give answers to 3 s.f.",
     "parts": [
      {"l": "a", "q": "$P(X<36)$", "t": "num", "a": "0.88493", "show": "0.885"},
      {"l": "b", "q": "$P(X>22)$", "t": "num", "a": "0.945201", "show": "0.945"},
      {"l": "c", "q": "$P(25<X<33)$", "t": "num", "a": "0.567092", "show": "0.567"},
      {"l": "d", "q": "$P(X>41)$", "t": "num", "a": "0.0139034", "show": "0.0139"}]},
    {"stem": "The heights of trees in a forest are normally distributed with mean 12.5 m and standard deviation 1.8 m.", "calc": True,
     "hint": "For (b), expected number $=400\\times$ your answer to (a). " + NORM,
     "parts": [
      {"l": "a", "q": "Find the probability that a tree is taller than 15 m.", "t": "num", "a": "0.0824333", "show": "0.0824"},
      {"l": "b", "q": "The forest has 400 trees. Find the expected number of trees taller than 15 m.", "t": "num", "a": "32.9733", "show": "33.0"},
      {"l": "c", "q": "Find the probability that a tree is between 10 m and 14 m tall.", "t": "num", "a": "0.715238", "show": "0.715"}]}]},
  {"id": "inverse", "tab": "Inverse normal", "title": "Inverse normal",
   "note": {"text": "Use the inverse normal on your GDC with the area to the left. For $P(X>a)=p$, use area $1-p$.", "after": NORM},
   "examples": [{"q": "$X\\sim N(50,\\ 8^2)$. Find $a$ such that $P(X>a)=0.1$.",
     "rows": [["P(X<a)=0.9", "change to the area on the left"],
              ["a=60.3", "Inverse Normal: area 0.9, μ = 50, σ = 8"]]}],
   "qs": [
    {"stem": "$X\\sim N(80,\\ 6^2)$. Find $a$ or $k$ in each case.", "calc": True,
     "hint": "For (b), the area to the left of $a$ is 0.75. For (c), the middle 50% leaves 25% in each tail, so $80+k$ has 0.75 to its left. " + NORM,
     "parts": [
      {"l": "a", "q": "$P(X<a)=0.9$", "t": "num", "a": "87.6893", "show": "87.7"},
      {"l": "b", "q": "$P(X>a)=0.25$", "t": "num", "a": "84.0469", "show": "84.0", "wrong": [{"v": "75.9531", "msg": "That has 0.25 to its left. You need 0.25 to the right, so use area 0.75.", "sf": True}]},
      {"l": "c", "q": "$P(80-k<X<80+k)=0.5$", "t": "num", "a": "4.04694", "show": "4.05"}]},
    {"stem": "Test scores are normally distributed with mean 62 and standard deviation 11.", "calc": True, "hint": "Top 15%: area 0.85 to the left. Lowest 5%: area 0.05. " + NORM,
     "parts": [
      {"l": "a", "q": "The top 15% of students receive a grade 7. Find the minimum score for a grade 7.", "t": "num", "a": "73.4008", "show": "73.4"},
      {"l": "b", "q": "The lowest 5% of students are offered extra support. Find the score below which this happens.", "t": "num", "a": "43.9066", "show": "43.9"}]}]},
  {"id": "standardise", "tab": "Standardisation", "title": "Standardisation",
   "note": {"text": "$Z=\\dfrac{X-\\mu}{\\sigma}$, where $Z\\sim N(0,\\ 1)$. The $z$-value is the number of standard deviations from the mean."},
   "examples": [{"q": "$X\\sim N(20,\\ 4^2)$. Find the $z$-value for $x=26$.",
     "rows": [["z=\\dfrac{26-20}{4}=1.5", "26 is 1.5 standard deviations above the mean"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "$z=\\dfrac{x-\\mu}{\\sigma}$. The larger $z$-value is the better result relative to the group.",
     "parts": [
      {"l": "a", "q": "$X\\sim N(40,\\ 5^2)$. Find the $z$-value for $x=47.5$.", "t": "num", "a": "1.5", "show": "1.5"},
      {"l": "a", "q": "Find the $z$-value for $x=32$.", "t": "num", "a": "-1.6", "show": "-1.6"},
      {"l": "b", "q": "Ana scored 72 in a test with mean 60 and standard deviation 8. Ben scored 65 in a test with mean 50 and standard deviation 12. Who did better relative to their group?", "t": "choice",
       "opts": ["Ana", "Ben", "They did equally well"], "a": 0, "show": "\\text{Ana: }z=1.5\\text{ against Ben's }z=1.25"}]},
    {"stem": "$Z\\sim N(0,\\ 1)$.", "calc": True, "hint": "Use Normal Cdf and Inverse Normal with $\\mu=0$, $\\sigma=1$.",
     "parts": [
      {"l": "a", "q": "Find $P(Z<1.2)$.", "t": "num", "a": "0.88493", "show": "0.885"},
      {"l": "b", "q": "Find $P(Z>-0.5)$.", "t": "num", "a": "0.691462", "show": "0.691"},
      {"l": "c", "q": "Find $P(-1<Z<2)$.", "t": "num", "a": "0.818595", "show": "0.819"},
      {"l": "d", "q": "Find $z$ such that $P(Z<z)=0.95$.", "t": "num", "a": "1.64485", "show": "1.64"}]}]},
  {"id": "unknown", "tab": "Unknown μ or σ", "title": "Unknown mean or standard deviation",
   "note": {"text": "Find the $z$-value with the inverse normal on $N(0,\\ 1)$, then use $z=\\dfrac{x-\\mu}{\\sigma}$. With two unknowns, form two equations and solve them simultaneously."},
   "examples": [{"q": "$X\\sim N(\\mu,\\ 5^2)$ and $P(X<30)=0.9$. Find $\\mu$.",
     "rows": [["z=1.2816", "Inverse Normal: area 0.9, μ = 0, σ = 1"],
              ["\\dfrac{30-\\mu}{5}=1.2816\\;\\Rightarrow\\;\\mu=23.6", ""]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "Find $z$ for the area 0.8, then $\\dfrac{20-\\mu}{4}=z$.",
     "parts": [{"l": "", "q": "$X\\sim N(\\mu,\\ 4^2)$ and $P(X<20)=0.8$. Find $\\mu$.", "t": "num", "a": "16.6335", "show": "\\tfrac{20-\\mu}{4}=0.8416;\\ \\mu=16.6"}]},
    {"stem": None, "calc": True, "hint": "Area to the left of 110 is 0.85. Then $\\dfrac{110-100}{\\sigma}=z$.",
     "parts": [{"l": "", "q": "$X\\sim N(100,\\ \\sigma^2)$ and $P(X>110)=0.15$. Find $\\sigma$.", "t": "num", "a": "9.64847", "show": "\\tfrac{10}{\\sigma}=1.0364;\\ \\sigma=9.65"}]},
    {"stem": None, "calc": True,
     "hint": "$\\mu-1.2816\\sigma=30$ and $\\mu+0.8416\\sigma=50$. Subtract to find $\\sigma$, or use <b>menu → Algebra → Solve System of Linear Equations</b>.",
     "parts": [{"l": "", "q": "$X\\sim N(\\mu,\\ \\sigma^2)$, with $P(X<30)=0.1$ and $P(X>50)=0.2$. Find $\\mu$ and $\\sigma$.", "t": "fill",
                "pieces": [{"tex": "\\mu="}, {"s": 0}, {"tex": ",\\quad\\sigma="}, {"s": 1}], "slots": [{"a": "42.072", "approx": True}, {"a": "9.41986", "approx": True}], "show": "\\mu=42.1,\\ \\sigma=9.42"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 13–15 are Section A (short) and question 16 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 13, "stem": "The weights of bags of flour are normally distributed with mean 1.02 kg and standard deviation 0.015 kg.", "calc": True, "hint": "For (b), the area to the left of $w$ is 0.95. " + NORM,
     "parts": [
      {"l": "a", "q": "Find the probability that a bag weighs less than 1 kg.", "t": "num", "a": "0.0912112", "show": "0.0912", "marks": 2},
      {"l": "b", "q": "The heaviest 5% of bags weigh more than $w$ kg. Find $w$.", "t": "num", "a": "1.04467", "show": "1.04\\text{ kg}", "marks": 3}]},
    {"stem": "$X\\sim N(\\mu,\\ \\sigma^2)$, with $P(X<14)=0.3$ and $P(X<26)=0.7$.", "calc": False,
     "hint": "14 and 26 are the same distance from the mean. $P(X>26\\mid X>20)=\\dfrac{P(X>26)}{P(X>20)}$.",
     "parts": [
      {"l": "a", "q": "Write down the value of $\\mu$.", "t": "num", "a": "20", "show": "20", "marks": 1},
      {"l": "b", "q": "Find $P(14<X<20)$.", "t": "num", "a": "0.2", "show": "0.5-0.3=0.2", "marks": 2},
      {"l": "c", "q": "Find $P(X>26\\mid X>20)$.", "t": "num", "a": "0.6", "show": "\\tfrac{0.3}{0.5}=0.6", "marks": 3}]},
    {"stem": None, "calc": True, "hint": "$\\mu-0.8416\\sigma=15$ and $\\mu+1.2816\\sigma=28$. Subtract to find $\\sigma$.",
     "parts": [{"l": "", "q": "$X\\sim N(\\mu,\\ \\sigma^2)$, with $P(X<15)=0.2$ and $P(X>28)=0.1$. Find $\\mu$ and $\\sigma$.", "t": "fill", "marks": 6,
                "pieces": [{"tex": "\\mu="}, {"s": 0}, {"tex": ",\\quad\\sigma="}, {"s": 1}], "slots": [{"a": "20.1532", "approx": True}, {"a": "6.12291", "approx": True}], "show": "\\mu=20.2,\\ \\sigma=6.12"}]},
    {"stem": "The times taken by runners to complete a 5 km course are normally distributed with mean 24 minutes and standard deviation 3 minutes.", "calc": True,
     "hint": "For (c), the number of runners under 20 minutes is $B(30,\\ p)$, with $p$ from (a). For (d), $P(X<28\\mid X>20)=\\dfrac{P(20<X<28)}{P(X>20)}$. " + NORM,
     "parts": [
      {"l": "a", "q": "Find the probability that a runner takes less than 20 minutes.", "t": "num", "a": "0.0912112", "show": "0.0912", "marks": 2},
      {"l": "b", "q": "Find the probability that a runner takes between 20 and 28 minutes.", "t": "num", "a": "0.817578", "show": "0.818", "marks": 2},
      {"l": "c", "q": "30 runners are chosen at random. Find the probability that exactly 5 of them take less than 20 minutes.", "t": "num", "a": "0.0823471", "show": "Y\\sim B(30,\\ 0.0912);\\ 0.0823", "marks": 3},
      {"l": "d", "q": "A runner takes more than 20 minutes. Find the probability that they take less than 28 minutes.", "t": "num", "a": "0.899634", "show": "\\tfrac{0.818}{0.909}=0.900", "marks": 3},
      {"l": "e", "q": "The fastest 10% of runners receive a medal. Find the maximum time for a medal.", "t": "num", "a": "20.1553", "show": "20.2\\text{ minutes}", "marks": 2}]}]}
 ]},
]
