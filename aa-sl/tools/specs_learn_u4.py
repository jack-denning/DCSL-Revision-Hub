r"""Learn, Unit 4: Statistics and probability (SoW Unit 4: SL 4.1-4.6, 4.10, 4.11)."""
import sys, pathlib
from math import sqrt
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from svgfig import Fig
from learn_dsl import *
from specs_topics_12_16 import boxplot
from specs_topics_4_7 import hermite_js

STATS1 = ("On the TI-Nspire CX: enter the data in a Lists &amp; Spreadsheet page, then <b>menu → Statistics → Stat Calculations → One-Variable Statistics</b>. "
          "x̄ is the mean and σx is the standard deviation. For a table, choose the frequency column as the frequency list.")
STATS2 = ("On the TI-Nspire CX: enter x and y in two lists, then <b>menu → Statistics → Stat Calculations → Linear Regression (mx+b)</b>. It gives the gradient, the intercept and r.")


def lin(xs, ys):
    """Gradient, intercept and r for y on x."""
    n = len(xs); mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys)); sxx = sum((x - mx) ** 2 for x in xs); syy = sum((y - my) ** 2 for y in ys)
    return sxy / sxx, my - sxy / sxx * mx, sxy / sqrt(sxx * syy)


def ms(vals, fr=None):
    fr = fr or [1] * len(vals); n = sum(fr); m = sum(v * f for v, f in zip(vals, fr)) / n
    return m, sqrt(sum(f * (v - m) ** 2 for v, f in zip(vals, fr)) / n)


def tab(*rows):
    return '<table class="dtab">' + ''.join('<tr>' + f'<th>{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</table>'


def hist(edges, fr, xl):
    w = edges[1] - edges[0]; top = max(fr) + 2
    f = Fig(0, len(fr), 0, top, 52, yscale=200 / top)
    for y in range(0, top + 1, 2):
        f.line((0, y), (len(fr), y), w=.5, col='#c9d1db'); f.text((0, y), str(y), anchor='end', size=12, dx=-6, dy=4)
    for i, v in enumerate(fr): f.poly([(i, 0), (i + 1, 0), (i + 1, v), (i, v)])
    for i, e in enumerate(edges): f.text((i, 0), str(e), size=12, dy=18)
    f.text((len(fr) / 2, 0), xl, size=13, dy=36); f.text((0, top), 'frequency', size=13, dy=-10)
    return f.svg()


def venn(a, b, c, d, A='A', B='B'):
    f = Fig(0, 7, 0, 4.2, 44)
    f.poly([(0, 0), (7, 0), (7, 4.2), (0, 4.2)]); f.circle((2.7, 2), 1.45); f.circle((4.3, 2), 1.45)
    for p, t in (((1.95, 2), a), ((3.5, 2), b), ((5.05, 2), c), ((.45, .4), d)): f.text(p, str(t))
    f.text((1.3, 3.4), f'*{A}*'); f.text((5.7, 3.4), f'*{B}*'); f.text((.3, 3.85), '*U*')
    return f.svg()


def tree(l1, l2, n1, n2):
    """Two-stage tree. l1 = (p, q) first labels; l2 = ((..),(..)) second labels; n1, n2 outcome names."""
    f = Fig(0, 7, -2.6, 2.6, 42)
    for s, p, n, l in ((1, l1[0], n1[0], l2[0]), (-1, l1[1], n1[1], l2[1])):
        f.line((0, 0), (2.4, 1.4 * s)); f.side((0, 0), (2.4, 1.4 * s), p, out=-s, dist=12); f.text((2.85, 1.4 * s), n)
        for t, pp, nn in ((1, l[0], n2[0]), (-1, l[1], n2[1])):
            e = (5.8, 1.4 * s + .75 * t); f.line((3.3, 1.4 * s), e); f.side((3.3, 1.4 * s), e, pp, out=-t, dist=11); f.text(e, nn, anchor='start', dx=6)
    return f.svg()


CFA = hermite_js([(0, 0), (10, 8), (20, 30), (30, 70), (40, 90), (50, 100)], [0.5, 1.4, 3.3, 3.0, 1.4, 0.6])
CFB = hermite_js([(0, 0), (1, 6), (2, 24), (3, 54), (4, 72), (5, 80)], [3, 11, 26, 25, 12, 5])
CARX, CARY = [1, 2, 4, 5, 7, 8], [24, 21, 17, 15, 10, 9]
SX, SY = [2, 4, 5, 7, 8, 10], [15, 13, 12, 8, 9, 4]
BX, BY = [1, 2, 3, 5, 6, 8], [93, 84, 78, 60, 55, 38]
HX, HY = [152, 158, 163, 167, 172, 180], [150, 159, 161, 168, 170, 183]
WX, WY = [3, 5, 6, 8, 9, 11], [14, 19, 20, 26, 27, 33]
TX, TY = [12, 15, 18, 20, 23, 26], [41, 38, 30, 29, 22, 17]
LX, LY = [10, 14, 17, 21, 25, 30], [22, 31, 33, 44, 50, 59]
ca, cb, cr = lin(CARX, CARY); sr = lin(SX, SY)[2]; ba, bb, _ = lin(BX, BY); ha, hb, hr = lin(HX, HY); wa, wb, _ = lin(WY, WX); tr = lin(TX, TY)[2]; la, lb, _ = lin(LY, LX)
GM, GS = ms([15, 25, 35, 45], [5, 14, 11, 10]); FM, FS = ms([1, 2, 3, 4, 5], [4, 7, 10, 6, 3])
METHODS = ['Simple random', 'Systematic', 'Stratified', 'Quota', 'Convenience']
apx = {'approx': True}
FR = "Type fractions like 5/36."

UNIT = dict(id='U4', num=4, name='Statistics', area='stat', keys=['frac', 'br', 'sqrt', 'x2', 'le', 'ge'], lessons=[

lesson('sampling', 'Sampling', 'Data and sampling', 'SL 4.1',
  r"Discrete data can only take separate values, and is often counted. Continuous data can take any value in a range, and is measured. The population is everyone or everything you are interested in. A sample is the part that you collect data from. <b>Simple random:</b> everyone has an equal chance, for example with a random number generator.<br><b>Systematic:</b> take every 10th name from a list.<br><b>Stratified:</b> split the population into groups, and choose from each at random in proportion to its size.<br><b>Quota:</b> decide how many you need from each group, then ask anyone who fits.<br><b>Convenience:</b> ask whoever is easiest to reach.<br>A sample is biased if some people are more likely to be chosen than others.",
  ex("A school has 140 students in Year 10, 110 in Year 11 and 50 in Year 12. A stratified sample of 30 is taken. How many are from each year?",
     ("How big is the population?", r"140+110+50=300", ""), ("What fraction is being sampled?", r"\frac{30}{300}=\frac1{10}", ""),
     ("Take this fraction of each group.", r"14,\quad11,\quad5", ""), ("Check the total.", r"14+11+5=30", "")),
  ask(False, "A club has 96 swimmers, 64 runners and 40 cyclists. A stratified sample of 25 is taken.", "",
     N("Find the size of the population.", "200"), N("What fraction of the population is in the sample?", "1/8", r"\tfrac18", hint=r"$\dfrac{25}{200}$."),
     F("How many of each are in the sample?", [r"\text{swimmers }", ("12",), r"\ \text{runners }", ("8",), r"\ \text{cyclists }", ("5",)], r"12,\ 8,\ 5", hint=r"Find $\tfrac18$ of each group.", why=r"Check: $12+8+5=25$."), web=FR),
  [ask(False, "Discrete or continuous?", "Is it counted in separate values, or measured?", *[C(q, ["Discrete", "Continuous"], a) for q, a in (("the number of messages you send in a day", 0), ("the height of a tree", 1), ("the time taken to finish a race", 1), ("the number of people in a lift", 0))]),
   ask(False, "Name the sampling method.", "Look for a list with regular gaps, groups in proportion, or people who are easy to reach.",
     C("A teacher asks the students sitting in the front row.", METHODS, 4), C("Every 15th item on a production line is tested.", METHODS, 1), C("Each ticket is numbered, and a computer picks 40 of the numbers at random.", METHODS, 0), C("A researcher stops people in the street until she has asked 20 adults and 20 children.", METHODS, 3, hint="She has a target for each group, but the people aren't chosen at random.")),
   ask(False, "A systematic sample of 40 is taken from a numbered list of 600 items. The first item chosen is number 7.", "Divide the population by the sample size to find the gap.",
     N("What is the gap between the items chosen?", "15"), N("What is the number of the third item chosen?", "37", w=[W("52", "The first item is number 7, so you only add the gap twice.")])),
   ask(False, "A company wants to know how people travel to work. It asks 50 people at a bus stop at 8 a.m.", "Who would never be asked?", S("Explain why the sample is likely to be biased.", "People who drive, cycle or walk to work are unlikely to be at a bus stop. So the sample would make bus travel look more common than it is."))],
  before=['B10'], later=[('12', 'sampling')]),

lesson('boxplots', 'Quartiles and box plots', 'Quartiles, outliers and box plots', 'SL 4.1, 4.2',
  r"Put the data in order. The median is the middle value, $Q_1$ is the median of the lower half and $Q_3$ is the median of the upper half. The interquartile range (IQR) measures the spread of the middle 50%. An outlier is more than $1.5\times\text{IQR}$ below $Q_1$ or above $Q_3$. Each of the four parts of a box plot holds about 25% of the data. Mark an outlier with a cross, and end the whisker at the last value that isn't an outlier. If a box plot is symmetrical, the data may come from a normal distribution.",
  ex(r"Find any outliers in $5$, $8$, $9$, $11$, $12$, $13$, $15$, $16$, $28$.",
     ("Find the median.", r"12", "The data is in order, and there are 9 values, so it's the 5th."),
     ("Find the median of each half.", r"Q_1=\frac{8+9}2=8.5,\quad Q_3=\frac{15+16}2=15.5", "Leave out the median itself."),
     ("Find the IQR.", r"15.5-8.5=7", ""),
     ("Work out the two boundaries.", r"8.5-1.5\times7=-2,\quad15.5+1.5\times7=26", ""),
     ("Is any value outside them?", r"28>26\quad\text{so 28 is an outlier}", "")),
  ask(False, r"Here is a set of data: $2$, $14$, $15$, $17$, $18$, $19$, $20$, $22$, $23$, $25$, $27$.", "",
     N("Find the median.", "19", hint="There are 11 values, so it's the 6th."),
     F(r"Find $Q_1$ and $Q_3$.", [r"Q_1=", ("15",), r"\quad Q_3=", ("23",)], r"Q_1=15,\ Q_3=23", hint="There are 5 values on each side of the median. Find the middle one of each five."),
     N("Find the IQR.", "8"), F("Find the lower and upper boundaries for outliers.", [r"\text{lower }", ("3",), r"\quad\text{upper }", ("35",)], r"3\text{ and }35", hint=r"$15-1.5\times8$ and $23+1.5\times8$."),
     C("Which values are outliers?", ["2 only", "27 only", "2 and 27", "None"], 0, why="2 is below 3, and 27 is not above 35.")),
  [ask(False, r"A set of data has $Q_1=31$ and $Q_3=43$.", r"Find the IQR first, then $1.5\times$ IQR.",
     F("Find the lower and upper boundaries for outliers.", [r"\text{lower }", ("13",), r"\quad\text{upper }", ("61",)], r"13\text{ and }61"), C("Is 60 an outlier?", ["Yes", "No"], 1)),
   ask(False, "The box plot shows the ages of the members of a club.", "The line in the box is the median. The ends of the box are the quartiles.",
     N("Write down the median.", "26"), N("Find the IQR.", "10", hint="Right end of the box − left end of the box."), N("Find the range.", "26"), N("About what percentage of the members are over 30?", "25", r"25\%"), fig=boxplot([('', 12, 20, 26, 30, 38, [])], 10, 40, 5)),
   ask(False, "The box plots show the times, in minutes, that two groups took to finish a puzzle.", "Compare an average (the median) and a spread (the IQR or the range), and say what each one means.",
     C("Which group's data might come from a normal distribution?", ["Group P", "Group Q"], 0, hint="Look for symmetry."), S("Make two comparisons between the groups.", "The median for P (20 minutes) is lower than for Q (26 minutes), so group P was quicker on average. The IQR for P (8 minutes) is smaller than for Q (14 minutes), so the times for P were more consistent."), fig=boxplot([('P', 10, 16, 20, 24, 30, []), ('Q', 9, 14, 26, 28, 34, [])], 5, 35, 5))],
  laws=[r"\text{IQR}=Q_3-Q_1", r"Q_1-1.5\times\text{IQR}", r"Q_3+1.5\times\text{IQR}"], before=['B10'], later=[('12', 'boxplots')]),

lesson('cumfreq', 'Histograms and cumulative frequency', 'Histograms and cumulative frequency', 'SL 4.2',
  r"In a histogram with equal class widths, the height of each bar is the frequency, and there are no gaps between the bars. Cumulative frequency is a running total. Plot it at the <b>end</b> of each class, then draw a smooth curve. To find the median, go across from half of the total and read down. Use a quarter for $Q_1$, three quarters for $Q_3$ and 90% for the 90th percentile.",
  ex("The graph shows the waiting times of 100 patients, in minutes. Estimate the median and the interquartile range.",
     ("What is half of the total?", r"\tfrac12\times100=50", "Go across from 50 to the curve, then down."), ("Read off the median.", r"\approx25\text{ minutes}", ""),
     ("Go across from a quarter and three quarters of the total.", r"Q_1\approx18,\quad Q_3\approx32", "These are at 25 and 75."), ("Subtract.", r"\text{IQR}\approx32-18=14\text{ minutes}", ""), graph='cfa'),
  ask(False, "The graph shows the masses of 80 parcels, in kg.", "",
     N("Which cumulative frequency gives the median?", "40", hint="Half of 80."), N("Estimate the median, in kg.", "2.5", r"\approx2.5", within=.15, hint="Go across from 40 to the curve, then down."),
     N("Estimate the 90th percentile, in kg.", "4", r"\approx4", within=.15, hint="90% of 80 is 72."), N("How many parcels are heavier than 4 kg?", "8", within=1, hint="Read up from 4. That tells you how many are 4 kg or less.", w=[W("72", "That's how many are 4 kg or less. Subtract it from 80.")]), graph='cfb'),
  [ask(False, "The table shows the times, $t$ minutes, that 50 students spent on a task." + tab(['$t$', '0–5', '5–10', '10–15', '15–20', '20–25'], ['Frequency', 4, 11, 19, 12, 4]), "Keep a running total. The last value should be 50.",
     F("Complete the cumulative frequencies.", [("4",), r",", ("15",), r",", ("34",), r",", ("46",), r",", ("50",)], "4,\\ 15,\\ 34,\\ 46,\\ 50"), C("Which class contains the median?", ["5–10", "10–15", "15–20"], 1, hint="Look for where the running total passes 25."), N("What percentage of the students took 15 minutes or less?", "68", r"68\%")),
   ask(False, "The histogram shows the scores of some students in a quiz.", "The height of each bar is the number of students in that class.",
     N("How many students are there altogether?", "36"), C("What is the modal class?", ["10–20", "20–30", "30–40"], 1, hint="The class with the highest bar."), N("What fraction of the students scored 30 or more?", "7/18", r"\tfrac{14}{36}=\tfrac7{18}", chk=14 / 36), fig=hist([0, 10, 20, 30, 40, 50], [3, 7, 12, 9, 5], 'score'))],
  graphs={'cfa': {'x': [0, 52], 'y': [0, 104], 'step': 10, 'ystep': 25, 'fns': [{'f': CFA, 'dom': [0, 50], 'label': 'text:cumulative frequency against time (minutes)'}]}, 'cfb': {'x': [0, 5.2], 'y': [0, 84], 'step': 1, 'ystep': 10, 'fns': [{'f': CFB, 'dom': [0, 5], 'label': 'text:cumulative frequency against mass (kg)'}]}},
  before=['B10'], later=[('12', 'cumulative')]),

lesson('averages', 'Averages', 'Mean, median and mode', 'SL 4.3',
  r"The mean is the total divided by how many there are. The median is the middle value when the data is in order, and the mode is the most common value. For a table, multiply each value by its frequency before you add. For grouped data, use the middle of each class: this gives an estimate, because you don't know the exact values.",
  ex("Estimate the mean of this data: 0–4 (frequency 6), 4–8 (frequency 9), 8–12 (frequency 5).",
     ("Find the middle of each class.", r"2,\quad6,\quad10", ""), ("Multiply each one by its frequency, and add.", r"2\times6+6\times9+10\times5=116", ""),
     ("Divide by the total frequency, not by the number of classes.", r"\frac{116}{20}=5.8", "")),
  ask(False, "The table shows the ages of 40 people." + tab(['Age', '10–20', '20–30', '30–40', '40–50'], ['Frequency', 5, 14, 11, 10]), "",
     N("What is the middle of the first class?", "15"), N(r"Find the total of (middle × frequency).", "1260", hint=r"$15\times5+25\times14+35\times11+45\times10$."),
     N("Estimate the mean.", "31.5", hint="Divide by 40.", w=[W("315", "Divide by the number of people, not the number of classes.")]), C("What is the modal class?", ["10–20", "20–30", "30–40", "40–50"], 1)),
  [ask(False, r"For the data $4,\ 6,\ 6,\ 9,\ 11,\ 12$, find", "There is an even number of values, so the median is halfway between the middle two.", N("the mean", "8", chk=48 / 6), N("the median", "7.5"), N("the mode", "6")),
   ask(False, "The table shows the goals scored by a team in 25 matches." + tab(['Goals', 0, 1, 2, 3, 4], ['Frequency', 5, 8, 6, 4, 2]), "Multiply each number of goals by its frequency.", N("Find the mean.", "1.6", chk=40 / 25), N("Find the median.", "1", hint="Find the 13th match when they are in order.")),
   ask(False, "Eight numbers have a mean of 15. When a ninth number is included, the mean is 16.", "Work with totals: total = mean × how many.", N("Find the ninth number.", "24", chk=9 * 16 - 8 * 15)),
   ask(False, "This table has a mean of 2.5." + tab(['Value', 1, 2, 3, 4], ['Frequency', 3, '$k$', 5, 2]), r"Write the total and the number of values in terms of $k$.", N(r"Find $k$.", "2", "k=2", hint=r"$\dfrac{26+2k}{10+k}=2.5$."))],
  laws=[r"\bar x=\dfrac{\sum f_ix_i}{n}"], after=r"Here $n$ is the total frequency.", before=['B10'], later=[('13', 'averages')]),

lesson('spread', 'Standard deviation', 'Standard deviation and variance', 'SL 4.3',
  r"The standard deviation $\sigma$ measures how far the data is from the mean, on average. A small value means the data is consistent. The variance is the standard deviation squared, $\sigma^2$. In an exam you find these with your GDC. Use σx, not sx. " + STATS1,
  ex(r"See what your GDC does: find the variance and standard deviation of $3,\ 7,\ 8,\ 8,\ 10,\ 12$.",
     ("Find the mean.", r"\bar x=\frac{48}6=8", ""), ("How far is each value from the mean?", r"-5,\ -1,\ 0,\ 0,\ 2,\ 4", ""),
     ("Square these, then find their mean. This is the variance.", r"\frac{25+1+0+0+4+16}6=\frac{46}6\approx7.67", "Squaring stops the negatives and positives cancelling out."),
     ("Take the square root.", r"\sigma\approx2.77", "Now check this on your GDC.")),
  ask(True, "Two machines fill 500 ml bottles. Here are the volumes, in ml, of five bottles from each." + tab(['Machine A', 498, 501, 500, 502, 499], ['Machine B', 490, 505, 511, 497, 497]), "",
     N("Find the mean for each machine. They are the same.", "500"), N("Find the standard deviation for machine A.", ms([498, 501, 500, 502, 499])[1], hint="Enter the data in a list and read σx.", w=[W("2", "That's the variance. Take the square root."), W(repr(sqrt(2.5)), "That's sx. Use σx.")]),
     N("Find the standard deviation for machine B.", ms([490, 505, 511, 497, 497])[1]), C("Which machine is more consistent?", ["Machine A", "Machine B"], 0, why="A smaller standard deviation means the volumes are closer together.")),
  [ask(True, r"For the data $21,\ 25,\ 19,\ 30,\ 28,\ 27$, find", "Use One-Variable Statistics. The variance is σx squared.", N("the mean", "25"), N("the standard deviation", sqrt(15)), N("the variance", "15", chk=90 / 6)),
   ask(True, "Find the mean and standard deviation of this data." + tab(['$x$', 1, 2, 3, 4, 5], ['Frequency', 4, 7, 10, 6, 3]), "Enter the frequencies in a second list, and choose it as the frequency list.", N("Mean", FM), N("Standard deviation", FS)),
   ask(True, "The table shows the ages of 40 people." + tab(['Age', '10–20', '20–30', '30–40', '40–50'], ['Frequency', 5, 14, 11, 10]), "Use the middle of each class as the values.", N("Estimate the standard deviation.", GS)),
   ask(False, "A set of data has a variance of 20.25.", "The standard deviation is the square root of the variance.", N("Find its standard deviation.", "4.5"))],
  before=['B10'], later=[('13', 'averages')]),

lesson('changes', 'Changing the data', 'The effect of changing the data', 'SL 4.3',
  r"If you <b>add</b> the same number to every value, the mean goes up by that number but the spread stays the same, because the whole set just slides along. If you <b>multiply</b> every value by the same positive number, the mean and the standard deviation are both multiplied by it. The variance is multiplied by its square.",
  ex("Exam scores have a mean of 62 and a standard deviation of 8. Every score is multiplied by 1.1, then 2 marks are added. Find the new mean, standard deviation and variance.",
     ("What happens to the mean?", r"62\times1.1+2=70.2", "The mean changes in the same way as every score."), ("What happens to the standard deviation?", r"8\times1.1=8.8", "Adding 2 makes no difference to the spread."),
     ("Square this to get the variance.", r"8.8^2=77.44", "")),
  ask(False, r"The temperatures in a city have a mean of $20^\circ$C and a standard deviation of $5^\circ$C. To change to $^\circ$F, multiply by 1.8 and then add 32.", "",
     N("Find the mean in °F.", "68", chk=20 * 1.8 + 32), N("Find the standard deviation in °F.", "9", hint="Does adding 32 change the spread?", w=[W("41", "Adding the same number to every value doesn't change the spread.")]), N("Find the variance in °F.", "81", hint="Square the new standard deviation.")),
  [ask(False, "A set of data has a mean of 34 and a standard deviation of 6. Find the new mean and standard deviation when every value is", "Adding or subtracting only changes the mean. Multiplying or dividing changes both.",
     F("reduced by 10", [r"\bar x=", ("24",), r"\quad\sigma=", ("6",)], r"24,\ 6"), F("halved", [r"\bar x=", ("17",), r"\quad\sigma=", ("3",)], r"17,\ 3")),
   ask(False, "A set of data has a variance of 9. Every value is multiplied by 4.", "Go through the standard deviation, or multiply the variance by the square.", N("Find the new variance.", "144", w=[W("36", "The variance is multiplied by $4^2$, not by 4.")], chk=(3 * 4) ** 2)),
   ask(False, r"Test scores have a mean of 12 and a standard deviation of 4. Each score $x$ is changed to $ax+b$, where $a>0$. The new mean is 50 and the new standard deviation is 10.", r"The standard deviation only depends on $a$, so start there.", N(r"Find $a$.", "2.5", "a=2.5"), N(r"Find $b$.", "20", "b=20", chk=50 - 30))],
  before=['B10'], later=[('13', 'changes')]),

lesson('correlation', 'Correlation', 'Scatter diagrams and correlation', 'SL 4.4',
  r"Pearson's correlation coefficient, $r$, measures how close the points are to a straight line. It is always between −1 and 1. The sign tells you the direction: positive means that both go up together, and negative means that one goes down as the other goes up. Close to 1 or −1 is strong, and close to 0 is weak. A line of best fit passes through the mean point $(\bar x,\ \bar y)$. Correlation does not prove that one thing causes the other. " + STATS2,
  ex("The table shows the number of weeks that six people trained, and how many minutes each then took to run 2 km. Find $r$ and describe the correlation." + tab(['Weeks', *SX], ['Time', *SY]),
     ("Enter the two lists and run a linear regression.", rf"r\approx{sf(sr)}", ""), ("Is it positive or negative? What does that mean here?", r"\text{negative}", "People who trained for longer had shorter times."), ("Is it strong or weak?", r"\text{strong, because }r\text{ is close to }-1", "")),
  ask(True, "The table shows the age of six cars, $x$ years, and their value, $y$ thousand dollars." + tab(['$x$', *CARX], ['$y$', *CARY]), "",
     PT("Find the mean point.", "(4.5, 16)", hint="Find the mean of each row."), N("Find $r$.", cr, hint=STATS2), C("Describe the correlation.", ["Strong positive", "Weak positive", "Weak negative", "Strong negative"], 3),
     C("What does this tell you?", ["Older cars tend to be worth less", "Older cars tend to be worth more", "Age and value are not linked"], 0)),
  [ask(False, "Describe the correlation for each value of $r$.", "The sign gives the direction. The distance from 0 gives the strength.", *[C(f'$r={v}$', ["Strong positive", "Weak or none", "Strong negative"], a) for v, a in (('-0.96', 2), ('0.08', 1), ('0.91', 0))]),
   ask(True, "The table shows the temperature, in °C, and the number of hot drinks sold on six days." + tab(['Temperature', *TX], ['Drinks', *TY]), "Enter the two lists and run a linear regression.", N("Find $r$.", tr), PT("Find the mean point that a line of best fit should pass through.", "(19, 29.5)")),
   ask(False, "In one town, ice cream sales and the number of people who get sunburnt have a correlation of $r=0.9$.", "Could something else make both go up?", C("Does eating ice cream cause sunburn?", ["Yes, because r is close to 1", "Not necessarily: hot weather could cause both"], 1))],
  before=['B7'], later=[('13', 'regression')]),

lesson('regression', 'Regression: y on x', 'The regression line of y on x', 'SL 4.4',
  r"The regression line of $y$ on $x$ is the best line for predicting $y$ when you know $x$. Your GDC gives $a$ and $b$ in $y=ax+b$. $a$ tells you how much $y$ changes when $x$ goes up by 1. $b$ is the value of $y$ when $x=0$, which doesn't always make sense in real life. A prediction is reliable if the correlation is strong and the value of $x$ is inside the range of the data. Going outside that range is called extrapolation, and it isn't reliable. " + STATS2,
  ex(r"A regression line is $y=0.45x+3.2$, where $x$ is the distance of a taxi ride in km and $y$ is the cost in dollars. The data covers rides of 2 km to 15 km, and $r=0.95$. Estimate the cost of a 10 km ride, and comment on it.",
     ("Put the distance into the equation.", r"y=0.45(10)+3.2=7.7", "So about \\$7.70."), (r"What does the 0.45 mean?", r"\text{each extra km adds about \$0.45}", ""), ("Is the estimate reliable?", r"2<10<15\text{ and }r\text{ is close to }1", "Yes: it is inside the range of the data, and the correlation is strong.")),
  ask(True, "The table shows the percentage of charge left in a phone, $y$, after $x$ hours of use." + tab(['$x$', *BX], ['$y$', *BY]), "",
     F(r"Find the regression line of $y$ on $x$.", ["y=", (ba, apx), "x+", (bb, apx)], rf"y={sf(ba)}x+{sf(bb)}", hint=STATS2), N("Estimate the charge left after 4 hours.", 4 * ba + bb, hint="Put $x=4$ into your equation. Use unrounded values."),
     C("What does the gradient tell you?", ["The phone starts with this much charge", "The phone loses about this much charge each hour", "The phone lasts for this many hours"], 1),
     C("Could you use the line to estimate the charge after 15 hours?", ["Yes, the correlation is strong", "No, 15 is outside the range of the data"], 1, why="The line would even give a negative charge.")),
  [ask(False, r"The regression line of $y$ on $x$ for a set of data is $y=-2.4x+31$. The mean of $x$ is 5.", r"The line passes through $(\bar x,\ \bar y)$.", N(r"Find the mean of $y$.", "19", chk=31 - 12), N(r"Estimate $y$ when $x=8$.", "11.8", chk=31 - 19.2)),
   ask(True, "The table shows the height, $x$ cm, and arm span, $y$ cm, of six people." + tab(['$x$', *HX], ['$y$', *HY]), "Use the regression line of $y$ on $x$, with unrounded values.",
     F(r"Find the regression line of $y$ on $x$.", ["y=", (ha, apx), "x+(", (hb, apx), ")"], rf"y={sf(ha)}x{sf(hb)}", hint="The constant is negative."), N("Estimate the arm span of someone who is 170 cm tall.", 170 * ha + hb), C("Is this estimate reliable?", ["Yes", "No"], 0, hint="Check the value of $r$, and whether 170 is inside the range of the data.")),
   ask(False, r"The regression line $y=1.5x+b$ is for data with $\bar x=6$ and $\bar y=20$.", "Put the mean point into the equation.", N("Find $b$.", "11", "b=11"))],
  laws=[r"y=ax+b"], before=['B7'], later=[('13', 'regression')]),

lesson('x-on-y', 'Regression: x on y', 'The regression line of x on y', 'SL 4.10',
  r"To predict $x$ when you know $y$, don't rearrange the line of $y$ on $x$. Find a new line, $x$ on $y$, by swapping the two lists on your GDC. Ask yourself: 'which one am I predicting?' That variable goes first. Both lines pass through the mean point $(\bar x,\ \bar y)$.",
  ex("The table shows hours of sunshine, $x$, and the temperature, $y$ °C, on six days. Estimate the hours of sunshine on a day when it is 24 °C." + tab(['$x$', *WX], ['$y$', *WY]),
     ("Which variable are you predicting?", r"x\quad\text{so use }x\text{ on }y", ""), ("Swap the lists: put $y$ as the X List.", rf"x\approx{sf(wa)}y{sf(wb)}", ""), ("Put in the temperature.", rf"x\approx{sf(wa * 24 + wb)}\text{{ hours}}", "")),
  ask(True, "The table shows the number of pages in six books, $x$ (in tens), and the time taken to read each one, $y$ minutes." + tab(['$x$', *LX], ['$y$', *LY]), "You want to estimate the length of a book that takes 40 minutes to read.",
     C("Which line should you use?", ["y on x", "x on y"], 1, hint="You know the time, $y$. You are predicting $x$."),
     F("Find this line.", ["x=", (la, apx), "y+(", (lb, apx), ")"], rf"x={sf(la)}y{'+' if lb > 0 else ''}{sf(lb)}", hint="Swap the lists: put $y$ as the X List."), N("Estimate $x$ when $y=40$.", la * 40 + lb, hint="Use unrounded values.")),
  [ask(False, "A shop records the price, $x$, and the number sold, $y$, for different items. Which regression line should it use to predict", "The variable you are predicting goes first.", C("the number sold, when it knows the price?", ["y on x", "x on y"], 0), C("the price, when it knows the number sold?", ["y on x", "x on y"], 1)),
   ask(False, r"For a set of data, the line of $y$ on $x$ is $y=0.5x+10$, and the line of $x$ on $y$ is $x=1.5y-5$.", "Both lines pass through the mean point, so solve the equations together.", PT(r"Find the mean point $(\bar x,\ \bar y)$.", "(40, 30)", hint=r"Put $x=1.5y-5$ into the first equation."), N(r"Estimate $x$ when $y=28$.", "37", w=[W("36", r"You rearranged $y$ on $x$. Use the line of $x$ on $y$.")], chk=42 - 5))],
  laws=[r"x=cy+d"], before=['B7'], later=[('13', 'regression')]),

lesson('prob-basics', 'Probability basics', 'Outcomes and expected numbers', 'SL 4.5',
  r"$U$ is the sample space: the set of all possible outcomes. If they are all equally likely, $P(A)$ is the number of outcomes in $A$ divided by the total number of outcomes. $A'$ means 'not $A$'. Relative frequency is an estimate of a probability from an experiment: the number of times it happened divided by the number of trials. To find an expected number, multiply the number of trials by the probability.",
  ex("Two fair four-sided dice, each numbered 1 to 4, are rolled 80 times. How many times would you expect a total of 6?",
     ("How many equally likely outcomes are there for one roll of both dice?", r"4\times4=16", ""), ("Which of them have a total of 6?", r"(2,4),\ (3,3),\ (4,2)", "(2, 4) and (4, 2) are different outcomes."), ("Write down the probability.", r"\frac3{16}", ""), ("Multiply by the number of rolls.", r"80\times\frac3{16}=15", "")),
  ask(False, "One spinner has the numbers 1 to 3. Another has the numbers 1 to 5. Both are spun, and the two numbers are multiplied.", "",
     N("How many outcomes are there?", "15"), N("In how many of them is the product odd?", "6", hint="Both numbers must be odd: 1 or 3 on the first, and 1, 3 or 5 on the second."),
     N("Find the probability that the product is even.", "3/5", r"\tfrac35", hint=r"Use 'not odd': $1-\tfrac6{15}$.", w=[W("2/5", "That's the probability that it is odd.")]), N("How many even products would you expect in 200 spins?", "120"), web=FR),
  [ask(False, "A letter is chosen at random from the word PROBABILITY.", "There are 11 letters. Count repeated letters each time they appear.", N("Find the probability that it is B.", "2/11", r"\tfrac2{11}"), N("Find the probability that it is a vowel (A, E, I, O or U).", "4/11", r"\tfrac4{11}"), N("Find the probability that it is not I.", "9/11", r"\tfrac9{11}"), web=FR),
   ask(True, "A drawing pin is dropped 250 times. It lands point up 145 times.", "Relative frequency = times it happened ÷ number of trials.", N("Estimate the probability that it lands point up.", "0.58", chk=145 / 250), N("How many times would you expect it to land point up in 600 drops?", "348", chk=600 * .58)),
   ask(False, "Two fair six-sided dice are rolled. Find the probability that", "Draw a 6 by 6 table and count.", N("the scores differ by exactly 1", "5/18", r"\tfrac{10}{36}=\tfrac5{18}", chk=10 / 36), N("the product of the scores is 12", "1/9", r"\tfrac4{36}=\tfrac19", chk=4 / 36), web=FR)],
  laws=[r"P(A)=\dfrac{n(A)}{n(U)}", r"P(A')=1-P(A)", r"\text{expected number}=n\times P(A)"], before=['B10'], later=[('14', 'samplespace')]),

lesson('venn', 'Venn diagrams', 'Venn diagrams and combined events', 'SL 4.6',
  r"$A\cap B$ means $A$ <b>and</b> $B$: the overlap. $A\cup B$ means $A$ <b>or</b> $B$ or both. When you add $P(A)$ and $P(B)$ you count the overlap twice, so you subtract it once. Mutually exclusive events can't happen together, so $P(A\cap B)=0$. When you fill in a Venn diagram, start in the middle.",
  ex("In a class of 30 students, 17 play the guitar, 12 play the piano and 6 play neither. Find the probability that a student chosen at random plays exactly one of them.",
     ("How many play at least one?", r"30-6=24", ""), ("How many play both?", r"17+12-24=5", "These 5 were counted twice."), ("How many play only one?", r"(17-5)+(12-5)=12+7=19", ""), ("Write down the probability.", r"\frac{19}{30}", "")),
  ask(False, r"$P(A)=0.55$, $P(B)=0.35$ and $P(A\cup B)=0.7$.", "",
     N(r"Find $P(A\cap B)$.", "0.2", hint=r"$0.7=0.55+0.35-P(A\cap B)$."), N(r"Find the probability that only $A$ happens.", "0.35", hint="Take the overlap away from $P(A)$.", why=r"This is $P(A\cap B')$."), N(r"Find the probability that neither happens.", "0.3", hint=r"$1-P(A\cup B)$.", why=r"This is $P(A'\cap B')$.")),
  [ask(False, "The Venn diagram shows the number of outcomes in each region. One outcome is chosen at random. Find", "Add the regions that you need, then divide by the total of 30.",
     N(r"$P(A)$", "13/30", r"\tfrac{13}{30}", w=[W("9/30", "Include the overlap too.")]), N(r"$P(A\cap B)$", "2/15", r"\tfrac4{30}=\tfrac2{15}"), N(r"$P(A\cup B)$", "5/6", r"\tfrac{25}{30}=\tfrac56"), N(r"$P(A'\cap B)$", "2/5", r"\tfrac{12}{30}=\tfrac25", hint="In $B$ but not in $A$."), fig=venn(9, 4, 12, 5), web=FR),
   ask(False, r"$A$ and $B$ are mutually exclusive, with $P(A)=0.25$ and $P(B)=0.6$.", "They can't both happen.", N(r"Write down $P(A\cap B)$.", "0"), N(r"Find $P(A\cup B)$.", "0.85")),
   ask(False, r"$P(A)=0.5$, $P(A\cup B)=0.9$ and $P(B)=3P(A\cap B)$.", r"Let $P(A\cap B)=x$.", N(r"Find $P(A\cap B)$.", "0.2", hint=r"$0.9=0.5+3x-x$."))],
  laws=[r"P(A\cup B)=P(A)+P(B)-P(A\cap B)"], before=['B5', 'B10'], later=[('14', 'combined')]),

lesson('trees', 'Tree diagrams', 'Tree diagrams', 'SL 4.6',
  r"Each set of branches adds up to 1. Multiply <b>along</b> the branches for 'and'. Add the results from different paths for 'or'. Without replacement, the second set of probabilities changes, because there is one fewer to choose from. For 'at least one', it is usually quicker to work out $1-P(\text{none})$.",
  ex("A box has 5 milk chocolates and 4 dark chocolates. Two are taken at random and eaten. Find the probability of getting one of each.",
     ("If the first is milk, what is the probability that the second is dark?", r"\frac48", "Only 8 are left, and 4 of them are dark."), ("Multiply along this path.", r"P(\text{milk, dark})=\frac59\times\frac48=\frac{20}{72}", ""),
     ("Which other path gives one of each?", r"P(\text{dark, milk})=\frac49\times\frac58=\frac{20}{72}", ""), ("Add the two paths.", r"\frac{40}{72}=\frac59", ""), fig=tree(('5/9', '4/9'), (('4/8', '4/8'), ('5/8', '3/8')), ('milk', 'dark'), ('milk', 'dark'))),
  ask(True, "The probability that the first traffic light is red is 0.4. If it is red, the probability that the second is red is 0.6. If it isn't, the probability that the second is red is 0.3.", "",
     N("Find the probability that both are red.", "0.24", hint=r"$0.4\times0.6$."), N("Find the probability that only the second is red.", "0.18", hint=r"The first isn't red: $0.6\times0.3$."), N("Find the probability that the second is red.", "0.42", hint="Add the two paths that end in red."),
     N("Find the probability that exactly one is red.", "0.34", hint=r"Red then not red, or not red then red: $0.4\times0.4+0.18$.", chk=.16 + .18), fig=tree(('0.4', '0.6'), (('0.6', '0.4'), ('0.3', '0.7')), ('red', 'not'), ('red', 'not'))),
  [ask(False, "A bag has 7 green and 3 yellow beads. A bead is taken, its colour is noted, and it is put back. Then a second bead is taken.", "The bead is put back, so the probabilities stay the same.", N("Find the probability that both are yellow.", "0.09", w=[W("1/15", "The first bead is put back.")]), N("Find the probability that the colours are different.", "0.42", chk=2 * .7 * .3)),
   ask(False, "Four of the 12 pens in a box are red. Two pens are taken at random without replacement.", "After the first pen, there are only 11 left.", N("Find the probability that neither is red.", "14/33", r"\tfrac{14}{33}", chk=8 / 12 * 7 / 11), N("Find the probability that at least one is red.", "19/33", r"\tfrac{19}{33}", chk=1 - 14 / 33), web=FR),
   ask(True, "Maya scores with each penalty with probability 0.7. She takes three penalties, and they don't affect each other.", "For 'at least one', use 1 − P(none).", N("Find the probability that she scores all three.", "0.343"), N("Find the probability that she scores at least one.", "0.973", chk=1 - .027))],
  before=['B2', 'B10'], later=[('14', 'conditional')]),

lesson('conditional', 'Conditional probability', 'Conditional probability', 'SL 4.6, 4.11',
  r"$P(A\mid B)$ means the probability of $A$ <b>given that</b> $B$ has happened. You already know that $B$ happened, so only look at $B$: it becomes the new total. The order matters: $P(A\mid B)$ and $P(B\mid A)$ are usually different.",
  ex("The table shows how 80 students get to school. A student is chosen at random. Given that the student walks, find the probability that they are in Year 13." + tab(['', 'Walk', 'Bus'], ['Year 12', 18, 22], ['Year 13', 24, 16]),
     ("What do you know has happened?", r"\text{the student walks}", "So ignore the bus column."), ("How many students walk?", r"18+24=42", "This is the new total."), ("How many of these are in Year 13?", r"P(\text{Year 13}\mid\text{walks})=\frac{24}{42}=\frac47", "")),
  ask(True, "Machine A makes 60% of a factory's parts, and 3% of its parts are faulty. Machine B makes the other 40%, and 5% of its parts are faulty.", "",
     N("Find the probability that a part is from machine A and is faulty.", "0.018", hint=r"$0.6\times0.03$."), N("Find the probability that a part is faulty.", "0.038", hint=r"Add the path through B: $0.4\times0.05$."),
     N("A part is faulty. Find the probability that it is from machine B.", .02 / .038, r"\dfrac{0.02}{0.038}\approx0.526", hint=r"$\dfrac{P(\text{B and faulty})}{P(\text{faulty})}$.", w=[W("0.05", "That's P(faulty | B). Here you know that the part is faulty.")], why="B makes fewer of the parts, but more than half of the faulty ones.")),
  [ask(False, r"$P(A)=0.3$, $P(B)=0.45$ and $P(A\cap B)=0.18$.", "Divide the overlap by the event that you know has happened.", N(r"Find $P(A\mid B)$.", "0.4", chk=.18 / .45), N(r"Find $P(B\mid A)$.", "0.6", chk=.18 / .3)),
   ask(False, "Of 40 people, 21 read the news ($N$), 14 listen to podcasts ($P$) and 8 do both.", "Draw a Venn diagram. The event after the line is the new total.", N(r"Find $P(P\mid N)$.", "8/21", r"\tfrac8{21}"), N(r"Find $P(N\mid P)$.", "4/7", r"\tfrac8{14}=\tfrac47"), N(r"Find $P(N\mid P')$.", "1/2", r"\tfrac{13}{26}=\tfrac12", hint=r"26 people don't listen to podcasts. How many of them read the news?"), web=FR),
   ask(False, r"$P(A\mid B)=0.25$, $P(B)=0.6$ and $P(A\cup B)=0.8$.", r"Find $P(A\cap B)$ first.", N(r"Find $P(A\cap B)$.", "0.15", chk=.25 * .6), N(r"Find $P(A)$.", "0.35", chk=.8 - .6 + .15)),
   ask(False, "Two fair six-sided dice are rolled. The first shows a 6.", "Only six outcomes are possible now.", N("Find the probability that the total is more than 9.", "1/2", r"\tfrac12"), web=FR)],
  laws=[r"P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}"], before=['B10'], later=[('14', 'conditional')]),

lesson('independence', 'Independent events', 'Independent events', 'SL 4.11',
  r"Two events are independent if one happening doesn't change the probability of the other. To test this, work out $P(A)\times P(B)$ and compare it with $P(A\cap B)$. They are independent only if the two are equal. Don't mix this up with mutually exclusive: events that can't happen together do affect each other.",
  ex(r"$P(A)=0.45$, $P(B)=0.4$ and $P(A\cup B)=0.67$. Are $A$ and $B$ independent?",
     (r"Find $P(A\cap B)$.", r"0.45+0.4-0.67=0.18", ""), (r"Work out $P(A)\times P(B)$.", r"0.45\times0.4=0.18", ""), ("Compare them, and write a conclusion.", r"P(A\cap B)=P(A)\times P(B)", "They are equal, so $A$ and $B$ are independent.")),
  ask(False, r"$A$ and $B$ are independent. $P(A)=0.3$, $P(A\cup B)=0.72$ and $P(B)=p$.", "",
     E(r"Write $P(A\cap B)$ in terms of $p$.", "0.3p", "0.3p", vars=['p'], hint="The events are independent, so multiply."), N(r"Find $p$.", "0.6", "p=0.6", hint=r"$0.72=0.3+p-0.3p$.", why=r"$0.42=0.7p$."), N(r"Find $P(A'\cap B')$.", "0.28", hint=r"$1-P(A\cup B)$.", why=r"This is also $0.7\times0.4$, because $A'$ and $B'$ are independent too.")),
  [ask(False, r"$P(A)=0.6$, $P(B)=0.25$ and $P(A\cap B)=0.2$.", r"Compare $P(A\cap B)$ with $P(A)\times P(B)$.", N(r"Find $P(A)\times P(B)$.", "0.15"), C("Are $A$ and $B$ independent?", ["Yes", "No"], 1)),
   ask(False, "Of 60 students, 15 play tennis, 20 play chess and 5 play both.", "Turn the numbers into probabilities first.", C("Are playing tennis and playing chess independent?", ["Yes", "No"], 0, hint=r"Compare $\tfrac5{60}$ with $\tfrac{15}{60}\times\tfrac{20}{60}$.")),
   ask(False, r"$A$ and $B$ are independent, with $P(A)=0.8$ and $P(B)=0.35$.", "Multiply to find the overlap.", N(r"Find $P(A\cap B)$.", "0.28"), N(r"Find $P(A\cup B)$.", "0.87", chk=.8 + .35 - .28), N(r"Write down $P(A\mid B)$.", "0.8", hint="Does knowing about $B$ change the probability of $A$?")),
   ask(False, r"$A$ and $B$ are mutually exclusive, and neither has a probability of 0.", r"What is $P(A\cap B)$? What would it need to be?", C("Can they be independent?", ["Yes", "No"], 1, why=r"$P(A\cap B)=0$, but $P(A)\times P(B)$ is more than 0."))],
  laws=[r"P(A\cap B)=P(A)\times P(B)", r"P(A\mid B)=P(A)"], before=['B10'], later=[('14', 'combined'), ('14', 'conditional')]),
],
check=[
 ('sampling', ask(False, "A company has 72 drivers and 48 office staff. A stratified sample of 20 is taken.", "Find the fraction sampled first.", N("How many drivers are in the sample?", "12", chk=72 / 6))),
 ('boxplots', ask(False, r"A set of data has $Q_1=18$ and $Q_3=26$.", r"Find $Q_3+1.5\times$ IQR.", N("What is the largest value that is not an outlier, if the values are whole numbers?", "38", chk=26 + 12))),
 ('cumfreq', ask(False, "A cumulative frequency graph shows 140 values.", "Three quarters of the total.", N("Which cumulative frequency gives the upper quartile?", "105"))),
 ('averages', ask(False, "Estimate the mean of this data." + tab(['$x$', '0–10', '10–20', '20–30'], ['Frequency', 6, 10, 4]), "Use the middle of each class.", N("", "14", chk=(30 + 150 + 100) / 20))),
 ('spread', ask(True, r"Find the standard deviation of $6,\ 9,\ 9,\ 13,\ 14,\ 21$.", "Use σx.", N("", ms([6, 9, 9, 13, 14, 21])[1]))),
 ('changes', ask(False, "The prices in a shop have a mean of 40 dollars and a standard deviation of 6 dollars. In a sale, every price is halved, and then a further 3 dollars is taken off.", "Taking 3 dollars off every price doesn't change the spread.", N("Find the new mean, in dollars.", "17"), N("Find the new variance.", "9"))),
 ('correlation', ask(False, r"Which value of $r$ shows the strongest correlation?", "Look at the distance from 0, not the sign.", C("", ["0.62", "−0.88", "0.79"], 1))),
 ('regression', ask(False, r"The regression line of $y$ on $x$ is $y=4x-3$. The mean of $y$ is 29.", "The line passes through the mean point.", N(r"Find the mean of $x$.", "8"))),
 ('x-on-y', ask(False, r"You want to estimate $x$ when $y=12$. The line of $y$ on $x$ is $y=2x+1$, and the line of $x$ on $y$ is $x=0.4y+0.5$.", "Which variable are you predicting?", N("Find the best estimate.", "5.3", w=[W("5.5", r"That uses $y$ on $x$. You are predicting $x$.")]))),
 ('prob-basics', ask(False, "A number from 1 to 20 is chosen at random, and this is done 60 times.", "Count the multiples of 6 first.", N("How many multiples of 6 would you expect?", "9", chk=60 * 3 / 20))),
 ('venn', ask(False, r"$P(A)=0.65$, $P(B)=0.3$ and $P(A\cap B)=0.1$.", "Use the formula for the union.", N(r"Find $P(A\cup B)$.", "0.85"))),
 ('trees', ask(False, "A drawer has 6 black socks and 4 white socks. Two are taken at random without replacement.", "Add the two paths.", N("Find the probability that they match.", "7/15", r"\tfrac7{15}", chk=(30 + 12) / 90), web=FR)),
 ('conditional', ask(False, r"$P(A\cap B)=0.12$ and $P(A)=0.48$.", "Divide by the event that you know has happened.", N(r"Find $P(B\mid A)$.", "0.25", chk=.25))),
 ('independence', ask(False, r"$A$ and $B$ are independent, with $P(A)=0.2$ and $P(A\cap B)=0.14$.", r"$P(A)\times P(B)=P(A\cap B)$.", N(r"Find $P(B)$.", "0.7"))),
 ('U3#cosine-rule', ask(True, r"From Unit 3: a triangle has sides of 10 cm and 7 cm with an angle of $48^\circ$ between them.", "You know two sides and the angle between them.", N("Find the third side, in cm.", 6**0 * sqrt(149 - 140 * 0.6691306063588582)))),
 ('U2#composite', ask(False, r"From Unit 2: $f(x)=x^2-1$ and $g(x)=x+4$.", "The function nearest to $x$ goes first.", N(r"Find $(f\circ g)(-1)$.", "8"))),
])
