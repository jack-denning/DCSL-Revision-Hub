r"""0580 Extended booklets 29-30, from the department's revision PDFs."""
from common import choice, img, venn2

VEC = "Type a column vector as (top, bottom), e.g. (3, -1)."
FR = "Type a fraction like 7/10 or a decimal."
AC = {"vars": ["a", "c"]}
AB = {"vars": ["a", "b"]}


def vec(x, y):
    return {"t": "vec", "a": f"({x}, {y})", "show": f"\\begin{{pmatrix}}{x}\\\\{y}\\end{{pmatrix}}"}


BOOKLETS = [
# ================================================================ 29
{
 "id": "29", "file": "booklets/29-vectors.js", "pdf": "pdfs/0580-29-vectors.pdf", "name": "Vectors",
 "keys": ["x2", "sqrt", "frac", "br", "pm"],
 "sections": [
  {"id": "column", "tab": "Column vectors", "title": "Column vectors and magnitude",
   "note": {"text": "The magnitude of $\\begin{pmatrix}x\\\\y\\end{pmatrix}$ is $\\sqrt{x^2+y^2}$. Parallel vectors are multiples of each other. To add vectors, add the tops and add the bottoms."},
   "examples": [{"q": "$\\mathbf p=\\begin{pmatrix}2\\\\-5\\end{pmatrix}$ and $\\mathbf q=\\begin{pmatrix}4\\\\1\\end{pmatrix}$. Find $3\\mathbf p-\\mathbf q$ and its magnitude.",
     "rows": [["3\\mathbf p-\\mathbf q=\\begin{pmatrix}6-4\\\\-15-1\\end{pmatrix}=\\begin{pmatrix}2\\\\-16\\end{pmatrix}", "each component separately"],
              ["\\sqrt{2^2+16^2}=\\sqrt{260}=16.1", ""]]}],
   "qs": [
    {"stem": "$\\mathbf a=\\begin{pmatrix}3\\\\-1\\end{pmatrix}$ and $\\mathbf b=\\begin{pmatrix}-2\\\\4\\end{pmatrix}$. Find", "calc": False, "web": VEC, "hint": "Work with the tops and the bottoms separately. Magnitude: square the components, add, and square-root.",
     "parts": [
      {"l": "a", "q": "$\\mathbf a+\\mathbf b$", **vec(1, 3)},
      {"l": "b", "q": "$2\\mathbf a-\\mathbf b$", **vec(8, -6)},
      {"l": "c", "q": "$|\\mathbf a|$", "t": "num", "a": "sqrt(10)", "show": "\\sqrt{10}", "web": "Type a root like sqrt10."},
      {"l": "d", "q": "$|2\\mathbf a-\\mathbf b|$", "t": "num", "a": "10", "show": "10"}]},
    {"stem": None, "calc": False, "hint": "Subtract: new point − old point, for each coordinate.", "web": VEC,
     "parts": [{"l": "", "q": "Write down the column vector of the translation that maps $(2, 5)$ onto $(-1, 7)$.", **vec(-3, 2)}]},
    {"stem": "$\\mathbf p=\\begin{pmatrix}k\\\\4\\end{pmatrix}$ and $\\mathbf q=\\begin{pmatrix}6\\\\8\\end{pmatrix}$.", "calc": False, "hint": "(a) $\\mathbf p=\\tfrac12\\mathbf q$ because $4=\\tfrac12\\times8$. (b) $k^2+16=25$.",
     "parts": [
      {"l": "a", "q": "Find $k$ if $\\mathbf p$ is parallel to $\\mathbf q$.", "t": "num", "a": "3", "show": "3"},
      {"l": "b", "q": "Find the possible values of $k$ if $|\\mathbf p|=5$.", "t": "list", "letter": "k", "a": ["3", "-3"], "show": "\\pm3", "web": "Type both values, separated by a comma."}]}]},
  {"id": "position", "tab": "Position vectors", "title": "Position vectors",
   "note": {"text": "The position vector of $A$ is $\\overrightarrow{OA}=\\mathbf a$. $\\overrightarrow{AB}=\\overrightarrow{OB}-\\overrightarrow{OA}=\\mathbf b-\\mathbf a$."},
   "examples": [{"q": "$A$ is $(1, 4)$ and $B$ is $(5, 1)$. Find $\\overrightarrow{AB}$.",
     "rows": [["\\overrightarrow{AB}=\\begin{pmatrix}5\\\\1\\end{pmatrix}-\\begin{pmatrix}1\\\\4\\end{pmatrix}=\\begin{pmatrix}4\\\\-3\\end{pmatrix}", "end − start"]]}],
   "qs": [
    {"stem": "$A$ is the point $(2, 3)$ and $B$ is the point $(8, -5)$. Find", "calc": False, "web": VEC, "hint": "$\\overrightarrow{AB}=\\mathbf b-\\mathbf a$. The midpoint is the average of the two position vectors.",
     "parts": [
      {"l": "a", "q": "$\\overrightarrow{AB}$", **vec(6, -8)},
      {"l": "b", "q": "$|\\overrightarrow{AB}|$", "t": "num", "a": "10", "show": "10"},
      {"l": "c", "q": "the position vector of the midpoint of $AB$", **vec(5, -1)}]}]},
  {"id": "geometry", "tab": "Vector geometry", "title": "Vector geometry",
   "note": {"text": "Write a route through known points. Collinear points: show $\\overrightarrow{AC}=k\\overrightarrow{AB}$ and note the common point $A$."},
   "examples": [{"q": "$OABC$ is a parallelogram with $\\overrightarrow{OA}=\\mathbf a$ and $\\overrightarrow{OC}=\\mathbf c$. Find $\\overrightarrow{CA}$.",
     "rows": [["\\overrightarrow{CA}=\\overrightarrow{CO}+\\overrightarrow{OA}", "a route through $O$"], ["=-\\mathbf c+\\mathbf a=\\mathbf a-\\mathbf c", ""]]}],
   "qs": [
    {"stem": "$OABC$ is a parallelogram with $\\overrightarrow{OA}=\\mathbf a$ and $\\overrightarrow{OC}=\\mathbf c$. $M$ is the midpoint of $AB$. Find, in terms of $\\mathbf a$ and $\\mathbf c$,", "calc": False,
     "fig": img('29-q5', 'Parallelogram OABC with M the midpoint of AB', 240), "web": "Type it like a + 1/2c.",
     "hint": "$\\overrightarrow{AB}=\\overrightarrow{OC}=\\mathbf c$ in a parallelogram. Go along known sides, and use negatives when you go backwards.",
     "parts": [
      {"l": "a", "q": "$\\overrightarrow{OB}$", "t": "expr", "a": "a+c", **AC, "show": "\\mathbf a+\\mathbf c"},
      {"l": "b", "q": "$\\overrightarrow{AC}$", "t": "expr", "a": "c-a", **AC, "show": "\\mathbf c-\\mathbf a"},
      {"l": "c", "q": "$\\overrightarrow{OM}$", "t": "expr", "a": "a+c/2", **AC, "show": "\\mathbf a+\\tfrac12\\mathbf c"},
      {"l": "d", "q": "$\\overrightarrow{MC}$", "t": "expr", "a": "c/2-a", **AC, "show": "\\tfrac12\\mathbf c-\\mathbf a"}]},
    {"stem": "$\\overrightarrow{OA}=\\mathbf a$, $\\overrightarrow{OB}=\\mathbf b$ and $\\overrightarrow{OC}=3\\mathbf b-2\\mathbf a$.", "calc": False, "hint": "Find $\\overrightarrow{AB}=\\mathbf b-\\mathbf a$ and $\\overrightarrow{AC}=\\overrightarrow{OC}-\\mathbf a$. Is one a multiple of the other?",
     "parts": [{"l": "", "q": "Show that $A$, $B$ and $C$ are collinear.", "t": "self",
                "show": "$\\overrightarrow{AC}=3\\mathbf b-3\\mathbf a=3\\overrightarrow{AB}$, so $AC$ is parallel to $AB$, and $A$ is a common point. So $A$, $B$ and $C$ lie on a straight line."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "$\\overrightarrow{OA}=\\mathbf a$ and $\\overrightarrow{OB}=\\mathbf b$. $P$ lies on $AB$ with $AP:PB=1:3$. $Q$ is the midpoint of $OB$.", "calc": False,
     "fig": img('29-q7', 'Triangle OAB with P on AB and Q the midpoint of OB', 190), "web": "Type it like 3/4a + 1/4b.",
     "hint": "$\\overrightarrow{AP}=\\tfrac14\\overrightarrow{AB}$, so $\\overrightarrow{OP}=\\mathbf a+\\tfrac14(\\mathbf b-\\mathbf a)$. $\\overrightarrow{OQ}=\\tfrac12\\mathbf b$.",
     "parts": [
      {"l": "a", "q": "Find $\\overrightarrow{AB}$.", "t": "expr", "a": "b-a", **AB, "show": "\\mathbf b-\\mathbf a", "marks": 1},
      {"l": "b", "q": "Find $\\overrightarrow{OP}$ in simplest form.", "t": "expr", "a": "3a/4+b/4", **AB, "show": "\\tfrac34\\mathbf a+\\tfrac14\\mathbf b", "marks": 2},
      {"l": "c", "q": "Find $\\overrightarrow{PQ}$ in simplest form.", "t": "expr", "a": "b/4-3a/4", **AB, "show": "\\tfrac14\\mathbf b-\\tfrac34\\mathbf a", "marks": 2},
      {"l": "d", "q": "$R$ is the point with $\\overrightarrow{OR}=\\tfrac32\\mathbf a$. Show that $P$, $Q$ and $R$ lie on a straight line.", "t": "self", "marks": 3,
       "show": "$\\overrightarrow{QR}=\\tfrac32\\mathbf a-\\tfrac12\\mathbf b=-2\\overrightarrow{PQ}$, so $QR$ is parallel to $PQ$, and $Q$ is a common point."}]},
    {"stem": "$\\mathbf a=\\begin{pmatrix}5\\\\12\\end{pmatrix}$ and $\\mathbf b=\\begin{pmatrix}-3\\\\4\\end{pmatrix}$.", "calc": False, "hint": "(b) Tops: $5m-3n=11$. Bottoms: $12m+4n=4$. Solve these simultaneously.",
     "parts": [
      {"l": "a", "q": "Find $|\\mathbf a|$.", "t": "num", "a": "13", "show": "13", "marks": 1},
      {"l": "b", "q": "Find $m$ and $n$ such that $m\\mathbf a+n\\mathbf b=\\begin{pmatrix}11\\\\4\\end{pmatrix}$.", "t": "fill", "pieces": [{"tex": "m="}, {"s": 0}, {"tex": "\\quad n="}, {"s": 1}],
       "slots": [{"a": "1"}, {"a": "-2"}], "show": "m=1,\\ n=-2", "marks": 3}]}]}]},
# ================================================================ 30
{
 "id": "30", "file": "booklets/30-probability.js", "pdf": "pdfs/0580-30-probability.pdf", "name": "Probability",
 "keys": ["frac", "br"],
 "sections": [
  {"id": "single", "tab": "Single events", "title": "Single events",
   "note": {"text": "$P(A)=\\dfrac{\\text{number of favourable outcomes}}{\\text{total number of outcomes}}$. $P(A')=1-P(A)$. Probabilities of all the outcomes add up to 1."},
   "examples": [{"q": "A fair dice is rolled. Find the probability of not getting a prime number.",
     "rows": [["P(\\text{prime})=\\tfrac36", "2, 3 and 5"], ["P(\\text{not prime})=1-\\tfrac36=\\tfrac12", ""]]}],
   "qs": [
    {"stem": "A bag contains 5 red, 3 blue and 2 green counters. One counter is taken at random. Find", "calc": False, "web": FR, "hint": "There are 10 counters altogether.",
     "parts": [
      {"l": "a", "q": "$P(\\text{red})$", "t": "num", "a": "1/2", "show": "\\tfrac12"},
      {"l": "b", "q": "$P(\\text{not blue})$", "t": "num", "a": "7/10", "show": "\\tfrac7{10}"},
      {"l": "c", "q": "$P(\\text{yellow})$", "t": "num", "a": "0", "show": "0"}]},
    {"stem": None, "calc": False, "hint": "(b) The four probabilities add up to 1: $0.25+0.15+x+2x=1$.",
     "parts": [
      {"l": "a", "q": "$P(B)=0.35$. Find $P(B')$.", "t": "num", "a": "0.65", "show": "0.65"},
      {"l": "b", "q": "A spinner has four sections. $P(1)=0.25$, $P(2)=0.15$, $P(3)=x$ and $P(4)=2x$. Find $x$.", "t": "num", "a": "0.2", "show": "3x=0.6,\\ x=0.2"}]}]},
  {"id": "frequency", "tab": "Relative frequency", "title": "Relative and expected frequency",
   "note": {"text": "$\\text{Relative frequency}=\\dfrac{\\text{frequency}}{\\text{number of trials}}$. Expected frequency = probability × number of trials. More trials give a more reliable estimate."},
   "examples": [{"q": "A coin lands heads 56 times in 80 throws. Estimate how many heads you would get in 500 throws.",
     "rows": [["\\tfrac{56}{80}=0.7", "relative frequency"], ["0.7\\times500=350", "expected frequency"]]}],
   "qs": [
    {"stem": "A spinner with four equal sections, red, blue, green and yellow, is spun 200 times. It lands on red 46 times.", "calc": False,
     "hint": "Relative frequency $=\\tfrac{46}{200}$. A fair spinner would give red with probability 0.25.",
     "parts": [
      {"l": "a", "q": "Find the relative frequency of red.", "t": "num", "a": "0.23", "show": "0.23"},
      {"l": "b", "q": "How many times would you expect red in 500 spins, using this relative frequency?", "t": "num", "a": "115", "show": "115"},
      {"l": "c", "q": "Is there evidence that the spinner is biased? Explain.",
       **choice(["Yes: 0.23 is not exactly 0.25", "No: 0.23 is close to 0.25, so there is little evidence of bias"], 1, "\\text{0.23 is close to 0.25, so there is little evidence of bias}")}]}]},
  {"id": "combined", "tab": "Combined events", "title": "Combined events",
   "note": {"text": "Use a sample space for two dice. On a tree diagram, multiply along the branches, then add the results for different routes. Without replacement, the second-pick probabilities change."},
   "examples": [{"q": "A bag has 3 red and 2 blue balls. Two are taken without replacement. Find $P(\\text{both red})$.",
     "rows": [["\\tfrac35\\times\\tfrac24", "one red has gone, so 2 red out of 4 are left"], ["=\\tfrac6{20}=\\tfrac3{10}", ""]]}],
   "qs": [
    {"stem": "Two fair dice are thrown. Find the probability that", "calc": False, "web": FR, "hint": "There are 36 equally likely outcomes. Draw the sample space and count.",
     "parts": [
      {"l": "a", "q": "the total is 7", "t": "num", "a": "1/6", "show": "\\tfrac16"},
      {"l": "b", "q": "the total is at least 10", "t": "num", "a": "1/6", "show": "\\tfrac16"},
      {"l": "c", "q": "the product is odd", "t": "num", "a": "1/4", "show": "\\tfrac14"}]},
    {"stem": "In a class of 30 students, 18 like art ($A$), 15 like music ($M$), 7 like both and 4 like neither.", "calc": False, "web": FR, "hint": "Put 7 in the overlap first. $A$ only $=18-7$ and $M$ only $=15-7$.",
     "parts": [
      {"l": "a", "q": "Draw a Venn diagram: find the number in each region.", **venn2(11, 7, 8, 4, 'A', 'M')},
      {"l": "b", "q": "Find $P(A\\cap M)$.", "t": "num", "a": "7/30", "show": "\\tfrac7{30}"},
      {"l": "c", "q": "Find $P(A\\cup M)$.", "t": "num", "a": "13/15", "show": "\\tfrac{13}{15}"},
      {"l": "d", "q": "Find $P(A'\\cap M)$.", "t": "num", "a": "4/15", "show": "\\tfrac4{15}"}]},
    {"stem": "A bag contains 4 red and 6 blue balls. Two balls are taken at random.", "calc": False, "web": FR,
     "hint": "With replacement, the probabilities stay $\\tfrac4{10}$ and $\\tfrac6{10}$. Without replacement, the second pick is out of 9. One of each colour can happen in two orders.",
     "parts": [
      {"l": "a", "q": "With replacement, find the probability that both are red and the probability that one of each colour is taken.", "t": "fill",
       "pieces": [{"tex": "P(\\text{both red})="}, {"s": 0}, {"tex": "\\qquad P(\\text{one of each})="}, {"s": 1}], "slots": [{"a": "4/25"}, {"a": "0.48"}], "show": "\\tfrac4{25};\\ 0.48"},
      {"l": "b", "q": "Without replacement, find the probability that both are red, the probability that at least one is blue, and the probability that both are the same colour.", "t": "fill",
       "pieces": [{"tex": "\\text{both red}"}, {"s": 0}, {"tex": "\\quad\\text{at least one blue}"}, {"s": 1}, {"tex": "\\quad\\text{same colour}"}, {"s": 2}],
       "slots": [{"a": "2/15"}, {"a": "13/15"}, {"a": "7/15"}], "show": "\\tfrac2{15};\\ \\tfrac{13}{15};\\ \\tfrac7{15}"}]}]},
  {"id": "conditional", "tab": "Conditional probability", "title": "Conditional probability",
   "note": {"text": "“Given that” reduces the sample space: use only the row, column or set that you have been told about."},
   "examples": [{"q": "Of 40 students, 25 have a pet; 10 of those with a pet have a dog. A student with a pet is chosen. Find $P(\\text{dog})$.",
     "rows": [["\\tfrac{10}{25}=\\tfrac25", "only count the 25 students with a pet"]]}],
   "qs": [
    {"stem": "The table shows students in two year groups.", "calc": False, "web": "<table class=\"dtab\"><tr><th></th><th>Boys</th><th>Girls</th></tr><tr><th>Year 10</th><td>18</td><td>14</td></tr><tr><th>Year 11</th><td>16</td><td>12</td></tr></table>",
     "hint": "There are 60 students and 26 girls. For (b), use only the girls' column.",
     "parts": [
      {"l": "a", "q": "A student is chosen at random. Find $P(\\text{Year 11})$.", "t": "num", "a": "7/15", "show": "\\tfrac{28}{60}=\\tfrac7{15}", "web": FR},
      {"l": "b", "q": "A girl is chosen at random. Find the probability that she is in Year 11.", "t": "num", "a": "6/13", "show": "\\tfrac{12}{26}=\\tfrac6{13}"}]},
    {"stem": None, "calc": False, "hint": "15 students like music, and 7 of them also like art.",
     "parts": [{"l": "", "q": "Using the information in Question 5, a student is chosen who likes music. Find the probability that this student also likes art.", "t": "num", "a": "7/15", "show": "\\tfrac7{15}", "web": FR}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": "The probability that it rains on any day is 0.3. If it rains, the probability that Sam is late is 0.4. If it does not rain, the probability that Sam is late is 0.1.", "calc": False,
     "hint": "Late: $0.3\\times0.4+0.7\\times0.1$. For (c), divide the 'rain and late' probability by $P(\\text{late})$.",
     "parts": [
      {"l": "a", "q": "Draw a tree diagram.", "t": "self", "marks": 2, "show": "First branches: rain 0.3, no rain 0.7. Then late 0.4 / on time 0.6 after rain, and late 0.1 / on time 0.9 after no rain."},
      {"l": "b", "q": "Find the probability that Sam is late.", "t": "num", "a": "0.19", "show": "0.12+0.07=0.19", "marks": 2},
      {"l": "c", "q": "Sam is late. Find the probability that it rained.", "t": "num", "a": "12/19", "show": "\\tfrac{0.12}{0.19}=\\tfrac{12}{19}", "marks": 2, "web": FR}]},
    {"stem": "A box has 3 red sweets and 5 green sweets. Two sweets are taken at random without replacement.", "calc": False, "web": FR,
     "hint": "Both green: $\\tfrac58\\times\\tfrac47$. Different colours: red then green, or green then red. All three red: $\\tfrac38\\times\\tfrac27\\times\\tfrac16$.",
     "parts": [
      {"l": "a", "q": "Find the probability that both are green.", "t": "num", "a": "5/14", "show": "\\tfrac5{14}", "marks": 2},
      {"l": "b", "q": "Find the probability that they are different colours.", "t": "num", "a": "15/28", "show": "\\tfrac{15}{28}", "marks": 3},
      {"l": "c", "q": "A third sweet is taken. Find the probability that all three are red.", "t": "num", "a": "1/56", "show": "\\tfrac1{56}", "marks": 2}]},
    {"stem": "$\\mathscr{E}=\\{1, 2, 3, \\dots, 20\\}$, $A=\\{\\text{multiples of }3\\}$ and $B=\\{\\text{factors of }24\\}$.", "calc": False,
     "hint": "$A=\\{3, 6, 9, 12, 15, 18\\}$ and $B=\\{1, 2, 3, 4, 6, 8, 12\\}$.",
     "parts": [
      {"l": "a", "q": "Draw a Venn diagram showing the elements of $A$ and $B$.", "t": "self", "marks": 2,
       "show": "$A$ only: 9, 15, 18. $A\\cap B$: 3, 6, 12. $B$ only: 1, 2, 4, 8. The other numbers up to 20 go outside both circles."},
      {"l": "b", "q": "A number is chosen at random from $\\mathscr{E}$. Find $P(A\\cup B)$.", "t": "num", "a": "1/2", "show": "\\tfrac12", "marks": 1, "web": FR},
      {"l": "c", "q": "A number chosen at random is in $B$. Find the probability that it is also in $A$.", "t": "num", "a": "3/7", "show": "\\tfrac37", "marks": 1}]},
    {"stem": "A dice is thrown 300 times and a six appears 75 times.", "calc": False, "hint": "(c) Six then not six, or not six then six: $2\\times0.25\\times0.75$.",
     "parts": [
      {"l": "a", "q": "Find the relative frequency of a six.", "t": "num", "a": "0.25", "show": "0.25", "marks": 1},
      {"l": "b", "q": "Estimate the number of sixes in 1000 throws.", "t": "num", "a": "250", "show": "250", "marks": 1},
      {"l": "c", "q": "The dice is thrown twice. Using your relative frequency, find the probability of exactly one six.", "t": "num", "a": "0.375", "show": "0.375", "marks": 2}]}]}]},
]
