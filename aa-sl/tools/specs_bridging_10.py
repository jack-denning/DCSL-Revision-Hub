r"""IB bridging booklet B10 (Data, probability and rates), from the department's bridging PDF.
Same format as specs_bridging.py. The worked examples come from the PDF.
"""

LIST = "Type all the answers, separated by commas."
FRAC = "Give exact answers as fractions, e.g. 5/36."

BOOKLETS = [
# ================================================================ B10
{
 "id": "B10", "file": "booklets/B10-data-probability-rates.js", "pdf": "pdfs/IB-Bridging-B10-data-probability-and-rates.pdf", "name": "Data, probability and rates",
 "keys": ["x2", "frac", "br"],
 "sections": [
  {"id": "averages", "tab": "Averages", "title": "Averages and spread",
   "note": {"text": "Mean $\\bar x=\\dfrac{\\sum fx}{n}$ (formula booklet). The median is the middle value: the $\\tfrac{n+1}{2}$th value when the data are in order. The mode is the most common value. Range = largest − smallest. "
                    "For grouped data, use the mid-interval values to estimate the mean."},
   "examples": [{"q": "Find the mean and median of: $x$ = 0, 1, 2, 3, 4 with frequencies 3, 7, 6, 3, 1.",
     "rows": [["n=20,\\quad \\sum fx=0+7+12+9+4=32", ""],
              ["\\bar x=\\tfrac{32}{20}=1.6", ""],
              ["\\text{median}=1.5", "halfway between the 10th value (1) and the 11th (2)"]]}],
   "qs": [
    {"stem": "For the data 3, 7, 7, 8, 10, 12, 15, find", "calc": False, "hint": "The data are already in order. There are 7 values, so the median is the 4th.",
     "parts": [
      {"l": "", "q": "the mean", "t": "num", "a": "62/7", "show": "8.86"},
      {"l": "", "q": "the median", "t": "num", "a": "8", "show": "8"},
      {"l": "", "q": "the mode", "t": "num", "a": "7", "show": "7"},
      {"l": "", "q": "the range", "t": "num", "a": "12", "show": "12"}]},
    {"stem": "The times, $t$ minutes, that 20 students took to finish a task are shown.", "calc": False,
     "web": "<table class=\"dtab\"><tr><th>t</th><td>0 &lt; t ⩽ 10</td><td>10 &lt; t ⩽ 20</td><td>20 &lt; t ⩽ 30</td><td>30 &lt; t ⩽ 40</td></tr>"
            "<tr><th>f</th><td>4</td><td>9</td><td>5</td><td>2</td></tr></table>",
     "hint": "The modal class has the highest frequency. For the mean, use mid-interval values 5, 15, 25, 35.",
     "parts": [
      {"l": "a", "q": "Write down the modal class.", "t": "choice", "opts": ["0 < t ⩽ 10", "10 < t ⩽ 20", "20 < t ⩽ 30", "30 < t ⩽ 40"], "a": 1, "show": "10<t\\leqslant20"},
      {"l": "b", "q": "Estimate the mean.", "t": "num", "a": "17.5", "show": "\\tfrac{350}{20}=17.5\\text{ minutes}"}]},
    {"stem": "The mean of five numbers is 12. Four of the numbers are 10, 15, 9 and 14.", "calc": False, "hint": "The total of the five is $5\\times12=60$. With six numbers and mean 13 the total is 78.",
     "parts": [
      {"l": "a", "q": "Find the fifth number.", "t": "num", "a": "12", "show": "12"},
      {"l": "b", "q": "A sixth number is added and the mean becomes 13. Find the sixth number.", "t": "num", "a": "18", "show": "78-60=18"}]}]},
  {"id": "probability", "tab": "Probability", "title": "Probability",
   "note": {"text": "For equally likely outcomes, $P(A)=\\dfrac{n(A)}{n(U)}$ (formula booklet). $P(A')=1-P(A)$. Expected number of occurrences $=np$. For two dice, list all 36 outcomes in a sample space diagram."},
   "examples": [{"q": "Two fair dice are rolled. Find the probability that the total is 10.",
     "rows": [["(4,6),\\ (5,5),\\ (6,4)", "3 of the 36 outcomes"],
              ["P=\\tfrac{3}{36}=\\tfrac{1}{12}", ""]]}],
   "qs": [
    {"stem": "A bag holds 5 red, 3 blue and 2 green counters. One counter is taken at random.", "calc": False, "hint": "There are 10 counters. Expected number $=np$.",
     "parts": [
      {"l": "a", "q": "Find $P(\\text{blue})$.", "t": "num", "a": "0.3", "show": "0.3"},
      {"l": "a", "q": "Find $P(\\text{not green})$.", "t": "num", "a": "0.8", "show": "0.8"},
      {"l": "b", "q": "The counter is replaced, and this is done 50 times. Find the expected number of red counters.", "t": "num", "a": "25", "show": "25"}]},
    {"stem": "Two fair dice are rolled. Find the probability that", "calc": False,
     "hint": "Draw the 6 by 6 grid. A product is odd only when both dice are odd ($3\\times3=9$ outcomes).", "web": FRAC,
     "parts": [
      {"l": "a", "q": "the total is 8", "t": "num", "a": "5/36", "show": "\\tfrac{5}{36}"},
      {"l": "b", "q": "at least one six is rolled", "t": "num", "a": "11/36", "show": "\\tfrac{11}{36}"},
      {"l": "c", "q": "the product is even", "t": "num", "a": "3/4", "show": "\\tfrac{27}{36}=\\tfrac34"}]}]},
  {"id": "venn", "tab": "Venn and tree diagrams", "title": "Venn diagrams and tree diagrams",
   "note": {"text": "$P(A\\cup B)=P(A)+P(B)-P(A\\cap B)$ (formula booklet). On a tree diagram, multiply along the branches and add the results for different routes. Without replacement, the second set of probabilities changes."},
   "examples": [{"q": "A bag has 4 red and 6 blue balls. Two are taken without replacement. Find $P(\\text{both red})$ and $P(\\text{one of each})$.",
     "rows": [["P(\\text{both red})=\\tfrac{4}{10}\\times\\tfrac39=\\tfrac{2}{15}", ""],
              ["P(\\text{one of each})=\\tfrac{4}{10}\\times\\tfrac69+\\tfrac{6}{10}\\times\\tfrac49=\\tfrac{8}{15}", "two routes: red then blue, blue then red"]]}],
   "qs": [
    {"stem": "$P(A)=0.5$, $P(B)=0.4$ and $P(A\\cap B)=0.15$. Find", "calc": False, "hint": "Draw a Venn diagram: $A$ only 0.35, both 0.15, $B$ only 0.25, outside 0.25.",
     "parts": [
      {"l": "a", "q": "$P(A\\cup B)$", "t": "num", "a": "0.75", "show": "0.75"},
      {"l": "b", "q": "$P\\bigl((A\\cup B)'\\bigr)$", "t": "num", "a": "0.25", "show": "0.25"},
      {"l": "c", "q": "$P(A\\cap B')$", "t": "num", "a": "0.35", "show": "0.35"}]},
    {"stem": "Repeat the worked example, but with the first ball replaced before the second is taken.", "calc": False, "hint": "With replacement, the second ball has the same probabilities as the first: $\\tfrac{4}{10}$ red, $\\tfrac{6}{10}$ blue.",
     "parts": [
      {"l": "", "q": "Find $P(\\text{both red})$.", "t": "num", "a": "0.16", "show": "0.16"},
      {"l": "", "q": "Find $P(\\text{different colours})$.", "t": "num", "a": "0.48", "show": "0.48"}]},
    {"stem": None, "calc": False, "hint": "Two routes to 'late': rain and late ($0.3\\times0.4$), no rain and late ($0.7\\times0.1$).",
     "parts": [{"l": "", "q": "The probability that it rains is 0.3. If it rains, the probability that Sam is late is 0.4; otherwise it is 0.1. Draw a tree diagram and find the probability that Sam is late.",
                "t": "num", "a": "0.19", "show": "0.3\\times0.4+0.7\\times0.1=0.19"}]}]},
  {"id": "ratio", "tab": "Ratio and percentages", "title": "Ratio, percentages and proportion",
   "note": {"text": "Multiplier for a 12% increase: 1.12; for a 15% decrease: 0.85. For a reverse percentage, divide by the multiplier. "
                    "$y\\propto x^2$ means $y=kx^2$; $y\\propto\\dfrac1x$ means $y=\\dfrac kx$. Find $k$ from the given values first."},
   "examples": [{"q": "After a 15% discount, a price is \\$68. Find the original price.",
     "rows": [["68\\div0.85=80", "the discounted price is 85% of the original"],
              ["\\text{original price }\\$80", ""]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "(a) There are 9 parts. (c) Change ÷ original × 100. (d) Multiply by 0.8 three times.",
     "parts": [
      {"l": "a", "q": "Share \\$360 in the ratio $2:3:4$.", "t": "list", "noX": True, "a": ["80", "120", "160"], "show": "\\$80,\\ \\$120,\\ \\$160", "web": "Type the three amounts in order, separated by commas."},
      {"l": "b", "q": "Increase 250 by 12%.", "t": "num", "a": "280", "show": "280"},
      {"l": "c", "q": "Find the percentage change from 40 to 46.", "t": "num", "a": "15", "show": "15\\%\\text{ increase}", "web": "Type the number, without the % sign."},
      {"l": "d", "q": "A car worth \\$15 000 loses 20% of its value each year. Find its value after 3 years.", "t": "num", "a": "7680", "show": "\\$7680",
       "wrong": [{"v": "6000", "msg": "The 20% is taken from the new value each year, not from \\$15 000 every time: multiply by $0.8^3$."}]}]},
    {"stem": None, "calc": False, "hint": "Write the equation with $k$, put in the given pair to find $k$, then use it.",
     "parts": [
      {"l": "a", "q": "$y\\propto x^2$, and $y=12$ when $x=2$. Find $y$ when $x=5$.", "t": "num", "a": "75", "show": "y=3x^2;\\ 75"},
      {"l": "b", "q": "$y$ is inversely proportional to $x$, and $y=6$ when $x=4$. Find $y$ when $x=3$.", "t": "num", "a": "8", "show": "y=\\tfrac{24}{x};\\ 8"}]}]},
  {"id": "rates", "tab": "Speed and rates", "title": "Speed and other rates",
   "note": {"text": "Speed $=\\dfrac{\\text{distance}}{\\text{time}}$. Average speed $=\\dfrac{\\text{total distance}}{\\text{total time}}$ (not the mean of the speeds). $1\\text{ m s}^{-1}=3.6\\text{ km h}^{-1}$. "
                    "On a distance–time graph, the gradient is the speed: this is the idea behind differentiation."},
   "examples": [{"q": "A runner covers 10 km in 50 minutes. Find the average speed in km h$^{-1}$ and in m s$^{-1}$.",
     "rows": [["50\\text{ min}=\\tfrac56\\text{ h}", "change minutes to hours"],
              ["10\\div\\tfrac56=12\\text{ km h}^{-1}", ""],
              ["12\\div3.6=3.33\\text{ m s}^{-1}", ""]]}],
   "qs": [
    {"stem": None, "calc": True, "hint": "(a) 1 hour 40 minutes is $1\\tfrac23$ hours. (b) Divide by 3.6. (c) Find the total time first. (d) 1.2 m³ is 1200 litres.",
     "parts": [
      {"l": "a", "q": "A car travels 150 km in 1 hour 40 minutes. Find its average speed in km h$^{-1}$.", "t": "num", "a": "90", "show": "90\\text{ km h}^{-1}"},
      {"l": "b", "q": "Convert 72 km h$^{-1}$ to m s$^{-1}$.", "t": "num", "a": "20", "show": "20\\text{ m s}^{-1}"},
      {"l": "c", "q": "A car travels 30 km at 60 km h$^{-1}$, then 40 km at 80 km h$^{-1}$. Find its average speed.", "t": "num", "a": "70", "show": "70\\text{ km in 1 h};\\ 70\\text{ km h}^{-1}"},
      {"l": "d", "q": "Water flows into a 1.2 m³ tank at 2.5 litres per minute. How long does it take to fill? (1 m³ = 1000 litres)", "t": "num", "a": "480", "show": "480\\text{ minutes (8 hours)}",
       "web": "Give your answer in minutes."}]}]},
  {"id": "exam", "tab": "IB style", "title": "IB-style questions",
   "note": {"text": "Questions 12–14 are Section A (short) and question 15 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 12, "stem": "The mean of this distribution is 2.25.", "calc": False,
     "web": "<table class=\"dtab\"><tr><th>x</th><td>1</td><td>2</td><td>3</td><td>4</td></tr><tr><th>f</th><td>5</td><td>k</td><td>8</td><td>2</td></tr></table>",
     "hint": "$\\dfrac{5+2k+24+8}{15+k}=2.25$. Then list the cumulative frequencies to find the middle value.",
     "parts": [
      {"l": "a", "q": "Find $k$.", "t": "num", "a": "13", "show": "\\tfrac{37+2k}{15+k}=2.25;\\ k=13", "marks": 3},
      {"l": "b", "q": "Find the median.", "t": "num", "a": "2", "show": "2", "marks": 2}]},
    {"stem": "A box contains 3 faulty and 9 working bulbs. Two bulbs are taken at random, without replacement.", "calc": False,
     "hint": "Both faulty: $\\tfrac{3}{12}\\times\\tfrac{2}{11}$. At least one faulty $=1-P(\\text{both working})$.", "web": FRAC,
     "parts": [
      {"l": "a", "q": "Find the probability that both are faulty.", "t": "num", "a": "1/22", "show": "\\tfrac{3}{12}\\times\\tfrac{2}{11}=\\tfrac{1}{22}", "marks": 2},
      {"l": "b", "q": "Find the probability that at least one is faulty.", "t": "num", "a": "5/11", "show": "1-\\tfrac{9}{12}\\times\\tfrac{8}{11}=\\tfrac{5}{11}", "marks": 3}]},
    {"stem": "In a class of 50 students, 28 are in the maths club, 20 are in the science club and 12 are in neither.", "calc": False,
     "hint": "38 students are in at least one club, so $28+20-38=10$ are in both.",
     "parts": [
      {"l": "a", "q": "Draw a Venn diagram showing this information. Fill in the number in each region.", "t": "fill", "marks": 3,
       "pieces": [{"tex": "\\text{maths only }"}, {"s": 0}, {"tex": ",\\ \\text{both }"}, {"s": 1}, {"tex": ",\\ \\text{science only }"}, {"s": 2}, {"tex": ",\\ \\text{neither }"}, {"s": 3}],
       "slots": [{"a": "18"}, {"a": "10"}, {"a": "10"}, {"a": "12"}], "show": "18,\\ 10,\\ 10,\\ 12"},
      {"l": "b", "q": "Find the probability that a student chosen at random is in the maths club but not the science club.", "t": "num", "a": "0.36", "show": "\\tfrac{18}{50}=0.36", "marks": 1},
      {"l": "c", "q": "A student is chosen from the science club. Find the probability that they are also in the maths club.", "t": "num", "a": "0.5", "show": "\\tfrac{10}{20}=0.5", "marks": 2}]},
    {"stem": "A cyclist rides 24 km from $A$ to $B$ at an average speed of 16 km h$^{-1}$, then returns along the same road at 12 km h$^{-1}$.", "calc": True,
     "hint": "Time = distance ÷ speed. Average speed = total distance ÷ total time (48 km in total). For (e), the new speed is $1.25\\times16$.",
     "parts": [
      {"l": "a", "q": "Find the time taken from $A$ to $B$.", "t": "num", "a": "1.5", "show": "1.5\\text{ h}", "marks": 1, "web": "Give your answer in hours."},
      {"l": "b", "q": "Find the total time for the round trip.", "t": "num", "a": "3.5", "show": "3.5\\text{ h}", "marks": 2},
      {"l": "c", "q": "Find the average speed for the whole journey.", "t": "num", "a": "48/3.5", "show": "13.7\\text{ km h}^{-1}", "marks": 2,
       "wrong": [{"v": "14", "msg": "That is the mean of the two speeds. Average speed is total distance ÷ total time."}]},
      {"l": "d", "q": "Write 16 km h$^{-1}$ in m s$^{-1}$.", "t": "num", "a": "16/3.6", "show": "4.44\\text{ m s}^{-1}", "marks": 2},
      {"l": "e", "q": "The next week, she increases her speed from $A$ to $B$ by 25%. Find the percentage decrease in the time taken for this part of the journey.", "t": "num", "a": "20",
       "show": "1.5\\to1.2\\text{ h};\\ 20\\%", "marks": 3, "web": "Type the number, without the % sign.",
       "wrong": [{"v": "25", "msg": "Going 25% faster doesn't cut the time by 25%. Work out the new time: $24\\div20$."}]}]}]}
 ]},
]
