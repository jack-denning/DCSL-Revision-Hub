r"""Learn, Unit 2: Functions (SoW Unit 2: SL 2.1, 2.2, 2.3, 2.4, 2.5). AHL 2.14 is left out."""
from math import sqrt, log, exp
from learn_dsl import *


def root(f, a, b):
    for _ in range(200):
        m = (a + b) / 2
        if f(a) * f(m) <= 0: b = m
        else: a = m
    return (a + b) / 2


def pt(x, y): return f'({x!r}, {y!r})'


ANALYZE = ("On the TI-Nspire CX, open a <b>Graphs</b> page and enter the function. Set the window with <b>menu → Window/Zoom</b>. "
           "Then use <b>menu → Analyze Graph</b> for Zero, Minimum, Maximum and Intersection. The lower and upper bounds go on each side of the point you want.")
M1, M2 = (6 - sqrt(21)) / 3, (6 + sqrt(21)) / 3
f5 = lambda x: x ** 3 - 6 * x * x + 5 * x + 4
T = sqrt(5 / 3)
g5 = lambda x: x ** 3 - 5 * x + 2
h5 = lambda x: 2 ** x - 5 * x
hm = log(5 / log(2)) / log(2)
Z = [root(h5, 0, 1), root(h5, 4, 5)]
ER = root(lambda x: exp(x) - 4 + x, 0, 2)
cu = lambda x: x ** 3 - 3 * x - 1
CR = [root(cu, -2, -1), root(cu, -1, 0), root(cu, 1, 2)]
TR = [root(lambda x: 3 ** x - 10 + x * x, -4, -3), root(lambda x: 3 ** x - 10 + x * x, 0, 3)]
SR = [root(lambda x: sqrt(x + 4) - x * x + 2, -3, 0), root(lambda x: sqrt(x + 4) - x * x + 2, 0, 4)]
BE = [(27 - sqrt(489)) / .6, (27 + sqrt(489)) / .6]
K = lambda x: x ** 3 - 4 * x * x + 2 - x
KR = [root(K, -2, 0), root(K, 0, 2), root(K, 3, 6)]

UNIT = dict(id='U2', num=2, name='Functions', area='fun', keys=['x2', 'pow', 'sqrt', 'frac', 'br', 'le', 'ge', 'ne', 'cbrt'], lessons=[

lesson('lines', 'Equations of lines', 'Equations of straight lines', 'SL 2.1',
  r"The gradient $m$ tells you how far the line goes up for each 1 across. To find the equation of a line you need its gradient and one point. Horizontal lines are $y=k$ and vertical lines are $x=k$. To find where a line crosses the $x$-axis, put $y=0$. For the $y$-axis, put $x=0$.",
  ex(r"Find the equation of the line through $(-4,\ 1)$ and $(2,\ 13)$.",
     ("Find the gradient.", r"m=\frac{13-1}{2-(-4)}=\frac{12}{6}=2", "Keep the points in the same order on the top and the bottom."),
     ("Use the gradient and one of the points.", r"y-13=2(x-2)", "Either point gives the same line."),
     (r"Write it in the form $y=mx+c$.", r"y=2x+9", r"Check with the other point: $2(-4)+9=1$.")),
  ask(False, r"A line passes through $(3,\ -2)$ and $(9,\ 2)$. Write its equation in the form $ax+by+d=0$.", "",
     N("Find the gradient.", "2/3", r"m=\tfrac23", hint=r"$\dfrac{2-(-2)}{9-3}$.", why=r"$\tfrac46=\tfrac23$."),
     N(r"The line is $y=\tfrac23x+c$. Find $c$.", "-4", "c=-4", hint=r"Put in $x=3$ and $y=-2$.", why=r"$-2=2+c$."),
     Q("Multiply by 3 and rearrange so that one side is 0.", "2x-3y-12=0", "2x-3y-12=0", hint=r"$3y=2x-12$.")),
  [ask(False, r"A line has equation $5x+2y=14$.", "Make $y$ the subject to read off the gradient.",
     N("Find its gradient.", "-5/2", r"-\tfrac52", w=[W("5", "Make $y$ the subject first."), W("-5", "Divide every term by 2.")]), N(r"Find its $y$-intercept.", "7"), N(r"Find its $x$-intercept.", "14/5", r"\tfrac{14}5", hint="Put $y=0$.")),
   ask(False, "Find the equation of the line", "Find the gradient, then use one point.",
     Q(r"with gradient $-4$ through $(2,\ 3)$", "y=-4x+11", "y=-4x+11"), Q(r"through $(0,\ 6)$ and $(4,\ 0)$", "y=-3x/2+6", r"y=-\tfrac32x+6")),
   ask(False, r"Write down the equation of the line through $(5,\ -3)$ that is", r"Every point on a horizontal line has the same $y$-coordinate.",
     LN("horizontal", "y=-3"), LN("vertical", "x=5")),
   ask(False, r"A tank holds 900 litres of water. It empties at 12.5 litres per minute.", r"The gradient is the rate of change. It is negative because the volume goes down.",
     E(r"Find a formula for the volume $V$ litres after $t$ minutes.", "900-12.5t", "V=900-12.5t", vars=['t']), N("After how many minutes is the tank empty?", "72", chk=900 / 12.5),
     C("What does the gradient tell you?", ["How much water there is at the start", "How long the tank takes to empty", "How much water is lost each minute"], 2))],
  laws=[r"m=\dfrac{y_2-y_1}{x_2-x_1}", r"y=mx+c", r"y-y_1=m(x-x_1)", r"ax+by+d=0"], before=['B7'], later=[('4', 'lines')]),

lesson('parallel', 'Parallel and perpendicular', 'Parallel and perpendicular lines', 'SL 2.1',
  r"Parallel lines have the same gradient. For perpendicular lines, turn the gradient upside down and change its sign: $\tfrac23$ becomes $-\tfrac32$. Always make $y$ the subject before you read off a gradient.",
  ex(r"Find the equation of the line through $(8,\ 1)$ that is perpendicular to $4x-y=3$.",
     ("What is the gradient of the line you are given?", r"y=4x-3\quad\text{so the gradient is }4", ""),
     ("What is the perpendicular gradient?", r"m=-\tfrac14", r"Check: $4\times\left(-\tfrac14\right)=-1$."),
     ("Use the point.", r"1=-\tfrac14(8)+c\quad\Rightarrow\quad c=3", ""),
     ("Write down the equation.", r"y=-\tfrac14x+3", "")),
  ask(False, r"Line $L$ has equation $3x+4y=8$. A second line is perpendicular to $L$ and passes through $(6,\ 5)$. Find where the second line meets the $y$-axis.", "",
     N("Find the gradient of $L$.", "-3/4", r"-\tfrac34", hint=r"$4y=-3x+8$.", w=[W("3", "Make $y$ the subject first.")]),
     N("Find the gradient of the second line.", "4/3", r"\tfrac43", hint="Turn it upside down and change the sign."),
     Q("Find the equation of the second line.", "y=4x/3-3", r"y=\tfrac43x-3", hint=r"$5=\tfrac43\times6+c$."),
     PT(r"Write down the point where it meets the $y$-axis.", "(0, -3)", hint=r"At the $y$-axis, $x=0$.")),
  [ask(False, "Find the equation of the line", "Find the gradient you need, then use the point to find $c$.",
     Q(r"parallel to $y=5x-2$ through $(-1,\ 4)$", "y=5x+9", "y=5x+9"), Q(r"perpendicular to $y=-\tfrac13x+2$ through $(2,\ 1)$", "y=3x-5", "y=3x-5")),
   ask(False, "Are the two lines parallel, perpendicular or neither?", "Make $y$ the subject of each equation and compare the gradients.",
     C(r"$2x-6y=5$ and $y=-3x+1$", ["Parallel", "Perpendicular", "Neither"], 1), C(r"$6x+3y=1$ and $y=4-2x$", ["Parallel", "Perpendicular", "Neither"], 0), C(r"$y=5x$ and $5y=x+10$", ["Parallel", "Perpendicular", "Neither"], 2, hint=r"The gradients are 5 and $\tfrac15$. What do they multiply to?")),
   ask(False, r"$A$ is $(1,\ 7)$ and $B$ is $(7,\ k)$. $AB$ is perpendicular to $y=3x$.", r"The gradient of $AB$ must be $-\tfrac13$.", N(r"Find $k$.", "5", "k=5", hint=r"$\dfrac{k-7}{6}=-\tfrac13$.")),
   ask(False, r"Line $M$ is perpendicular to $y=3x-4$ and passes through $(0,\ 6)$.", "To find where two lines meet, solve their equations together.",
     Q("Find the equation of $M$.", "y=-x/3+6", r"y=-\tfrac13x+6"), PT("Find the point where the two lines meet.", "(3, 5)", hint=r"$3x-4=-\tfrac13x+6$. Multiply by 3."))],
  laws=[r"\text{parallel: }m_1=m_2", r"\text{perpendicular: }m_1\times m_2=-1"], before=['B7'], later=[('4', 'lines')]),

lesson('functions', 'Functions', 'Functions and function notation', 'SL 2.2',
  r"A function gives exactly one output for each input. Two inputs can share an output, but one input can't have two outputs. On a graph, every vertical line crosses a function at most once. $f(3)$ means 'put 3 in place of $x$'. $f(x)=3$ means 'which input gives 3?'.",
  ex(r"$f(x)=x^2-3x$. Find $f(-4)$, and solve $f(x)=10$.",
     (r"Put $-4$ in place of $x$. Where are brackets needed?", r"f(-4)=(-4)^2-3(-4)=16+12=28", r"$(-4)^2$ is positive 16."),
     (r"Now 10 is the output. Write an equation.", r"x^2-3x=10\quad\Rightarrow\quad x^2-3x-10=0", ""),
     ("Solve it.", r"(x-5)(x+2)=0\quad\Rightarrow\quad x=5\text{ or }x=-2", "")),
  ask(False, r"$g(x)=\dfrac{20}{x+1}$.", "",
     N(r"Find $g(4)$.", "4", "g(4)=4", hint=r"$\dfrac{20}{4+1}$."), N(r"Find $g(-6)$.", "-4", "g(-6)=-4", hint=r"$-6+1=-5$."),
     N(r"Solve $g(x)=5$.", "3", "x=3", hint=r"$\dfrac{20}{x+1}=5$, so $x+1=4$.", why="Here 5 is the output, and you were looking for the input."),
     N(r"Which value of $x$ can't be used?", "-1", "x=-1", hint="You can't divide by 0.", why=r"So we write $g(x)=\dfrac{20}{x+1}$, $x\neq-1$.")),
  [ask(False, r"$f(x)=7-2x^2$.", "Square first, then multiply by 2, then subtract from 7.",
     N(r"Find $f(3)$.", "-11", w=[W("-29", "Square the 3 before you multiply by 2.")]), N(r"Find $f(-1)$.", "5"), L(r"Solve $f(x)=-1$.", ["2", "-2"], r"x=\pm2")),
   ask(False, "Is each of these a function?", "Look for an input that has two different outputs.",
     C(r"The pairs $(1,4),\ (2,4),\ (3,5)$", ["Yes", "No"], 0, hint="Two inputs can share an output."), C(r"The pairs $(1,4),\ (1,6),\ (2,7)$", ["Yes", "No"], 1, hint="What is the output for 1?"),
     C(r"The circle $x^2+y^2=16$", ["Yes", "No"], 1, hint=r"When $x=0$, $y$ can be 4 or $-4$."), C(r"$y=|x|$", ["Yes", "No"], 0)),
   ask(False, r"$h(x)=3x+1$.", r"Put the whole of $2a$ or $x-2$ in place of $x$.",
     E(r"Find $h(2a)$.", "6a+1", "6a+1", vars=['a']), E(r"Find $h(x-2)$ in its simplest form.", "3x-5", "3x-5", hints=[{'e': '3x-1', 'msg': 'Multiply the whole bracket by 3.'}])),
   ask(True, r"The temperature of a drink, in °C, after $t$ minutes is $T(t)=22+60\times0.9^{t}$.", "A function can model a real situation: the input is the time, and the output is the temperature.",
     N(r"Find $T(0)$.", "82", r"82^\circ\text{C}", hint=r"$0.9^0=1$."), N("Find the temperature after 10 minutes.", 22 + 60 * .9 ** 10),
     C(r"What does $T(t)=50$ ask?", ["What is the temperature after 50 minutes?", "How much does the drink cool in 50 minutes?", "When is the temperature 50 °C?"], 2))],
  before=['B8', 'B4'], later=[('4', 'functions')]),

lesson('domain', 'Domain and range', 'Domain and range', 'SL 2.2',
  r"The domain is the set of inputs, along the $x$-axis. The range is the set of outputs, up the $y$-axis. To find the largest possible domain, look for two problems: dividing by 0, and the square root of a negative number. To find a range, think about the graph: its lowest point, its highest point and any values it never reaches.",
  ex(r"Find the largest possible domain and the range of $f(x)=\sqrt{6-2x}+1$.",
     ("What must be true about the number under the root?", r"6-2x\geqslant0", ""),
     ("Solve this to get the domain.", r"x\leqslant3", ""),
     ("What is the smallest value a square root can have?", r"\sqrt{6-2x}\geqslant0", "It is 0, when $x=3$."),
     ("So what is the range?", r"f(x)\geqslant1", "The root has 1 added to it.")),
  ask(False, r"$f(x)=(x-2)^2+3$ for $-1\leqslant x\leqslant4$. Find the range of $f$.", "",
     N(r"Find $f(-1)$.", "12", hint=r"$(-3)^2+3$."), N(r"Find $f(4)$.", "7"),
     N(r"What is the least value of $f(x)$?", "3", hint=r"A square is never negative. Which $x$ makes the bracket 0?", w=[W("7", "The lowest point isn't always at an end. Sketch the graph.")], why=r"This is at $x=2$, which is inside the domain."),
     I("Write down the range.", "3<=y<=12", r"3\leqslant f(x)\leqslant12", ph="e.g. 1 ⩽ y ⩽ 8", hint="From the least value to the greatest value.", why="Checking only the two ends would have missed the 3.")),
  [ask(False, r"The graph of $y=f(x)$ is shown.", r"Read the domain along the $x$-axis and the range up the $y$-axis. Look at the lowest and highest points.",
     I("Write down the domain.", "-2<=x<=4", r"-2\leqslant x\leqslant4", ph="e.g. 1 ⩽ x ⩽ 8"), I("Write down the range.", "-2<=y<=6", r"-2\leqslant y\leqslant6", ph="e.g. 1 ⩽ y ⩽ 8", hint="The lowest point is not at an end."), graph='dr'),
   ask(False, "Write down the largest possible domain and the range.", "For the domain, avoid negative square roots and dividing by 0. For the range, think about which outputs are possible.",
     I(r"$f(x)=\sqrt{x+7}$: domain", "x>=-7", r"x\geqslant-7"), I("range", "y>=0", r"f(x)\geqslant0", ph="e.g. y > 1"), I(r"$g(x)=\dfrac{5}{x-4}$: domain", "x!=4", r"x\neq4", ph="e.g. x ≠ 1"), I("range", "y!=0", r"g(x)\neq0", ph="e.g. y ≠ 1", hint="Can 5 divided by something ever be 0?")),
   ask(False, "Find the range of", "Sketch the graph, or think about the least and greatest possible outputs.",
     I(r"$f(x)=8-3x$ for $-2\leqslant x\leqslant5$", "-7<=y<=14", r"-7\leqslant f(x)\leqslant14", ph="e.g. 1 ⩽ y ⩽ 8", hint="The line slopes down, so the left end gives the greatest value."),
     I(r"$g(x)=x^2+2$ for $x\in\mathbb{R}$", "y>=2", r"g(x)\geqslant2", ph="e.g. y > 1"), I(r"$h(x)=9-x^2$ for $x\in\mathbb{R}$", "y<=9", r"h(x)\leqslant9", ph="e.g. y > 1")),
   ask(False, "Find the largest possible domain of", "Write down what must be true, then solve it.",
     I(r"$\sqrt{4x-9}$", "x>=9/4", r"x\geqslant\tfrac94"), I(r"$\dfrac{1}{2x+3}$", "x!=-3/2", r"x\neq-\tfrac32", ph="e.g. x ≠ 1"), I(r"$\dfrac{1}{\sqrt{x-6}}$", "x>6", "x>6", hint="Both problems matter here: the root can't be of a negative number, and it can't be 0."))],
  graphs={'dr': {'x': [-4, 6], 'y': [-4, 8], 'step': 2, 'fns': [{'f': '0.5*x*x-2', 'dom': [-2, 4], 'label': 'y = f(x)'}], 'pts': [[-2, 0, ''], [4, 6, '']]}},
  before=['B8', 'B5'], later=[('4', 'functions')]),

lesson('features', 'Key features of graphs', 'Sketching graphs and key features', 'SL 2.3, 2.4',
  r"A sketch shows the right shape with the important points labelled: the intercepts, the maximum and minimum points, and any asymptotes. An asymptote is a line that the graph gets closer and closer to. Zeros are the $x$-values where the graph crosses the $x$-axis. 'Draw' means use graph paper and a scale, but 'sketch' doesn't.",
  ex(r"Use your GDC to find the key features of $y=x^3-6x^2+5x+4$.",
     ("Graph it. Does the window show the whole shape?", r"-2\leqslant x\leqslant6,\quad-15\leqslant y\leqslant10", "Change the window until you can see every turning point."),
     (r"Find the $y$-intercept without the GDC.", r"(0,\ 4)", "Put $x=0$."),
     ("Use Analyze Graph to find the maximum and minimum points.", rf"({sf(M1)},\ {sf(f5(M1))})\text{{ and }}({sf(M2)},\ {sf(f5(M2))})", "Give GDC answers to 3 s.f."),
     ("Find the zeros.", r"x\approx" + r",\ ".join(sf(root(f5, *r)) for r in ((-1, 0), (1, 2), (4, 6))), "A cubic can have up to three.")),
  ask(True, r"Find the key features of $f(x)=x^3-5x+2$.", "",
     PT(r"Write down the $y$-intercept.", "(0, 2)", hint="Put $x=0$."),
     L("Find the zeros, to 3 s.f.", ["2", sqrt(2) - 1, -1 - sqrt(2)], r"x=-2.41,\ 0.414,\ 2", hint="Use Analyze Graph → Zero three times.", why="There are three zeros, so the graph crosses the $x$-axis three times."),
     PT("Find the coordinates of the local maximum point.", pt(-T, g5(-T)), f"({sf(-T)},\\ {sf(g5(-T))})"), PT("Find the coordinates of the local minimum point.", pt(T, g5(T)), f"({sf(T)},\\ {sf(g5(T))})")),
  [ask(False, r"$y=x^2+2x-3$.", r"Factorise to find the zeros. The minimum point is halfway between them.",
     L("Find the zeros.", ["-3", "1"], r"x=-3,\ 1"), G("", 'par', r"\text{through }(-3,0),\ (-1,-4),\ (0,-3),\ (1,0)")),
   ask(True, r"$f(x)=\dfrac{12x}{x^2+4}$.", "Use a window that shows large positive and negative values of $x$. " + ANALYZE,
     PT("Find the coordinates of the maximum point.", "(2, 3)"), PT("Find the coordinates of the minimum point.", "(-2, -3)"), LN("Write down the equation of the horizontal asymptote.", "y=0", hint=r"What happens to $f(x)$ when $x$ is very large?")),
   ask(True, r"$g(x)=2^x-5x$.", "Use Analyze Graph. You may need to change the window to see the minimum point.",
     L("Find the zeros, to 3 s.f.", Z, rf"x\approx{sf(Z[0])},\ {sf(Z[1])}"), PT("Find the coordinates of the minimum point.", pt(hm, h5(hm)), f"({sf(hm)},\\ {sf(h5(hm))})")),
   ask(True, r"$f(x)=\sqrt x$ and $g(x)=0.25x$, for $x\geqslant0$. You can graph $y=f(x)-g(x)$ by entering f1(x)−f2(x).", "Enter f and g first, then the difference as a third function.",
     PT(r"Find the maximum point of $y=f(x)-g(x)$.", "(4, 1)"), N(r"Find the positive zero of $y=f(x)-g(x)$.", "16", "x=16", hint="Zoom out.", chk=16))],
  after=ANALYZE, graphs={'par': {'x': [-5, 3], 'y': [-6, 6], 'step': 1, 'fns': [{'f': 'x*x+2*x-3', 'label': 'y = x² + 2x − 3'}], 'pts': [[-3, 0, '(−3, 0)'], [-1, -4, '(−1, −4)'], [0, -3, '(0, −3)'], [1, 0, '(1, 0)']], 'keys': 'the zeros, the minimum point and the y-intercept'}},
  before=['B8'], later=[('5', 'features'), ('4B', 'technology')]),

lesson('intersections', 'Intersections', 'Solving equations with graphs', 'SL 2.4',
  r"The solutions of $f(x)=g(x)$ are the $x$-coordinates of the points where the two graphs cross. So you can solve almost any equation by graphing both sides. Zoom out to check that you have found every crossing point. Read the question: does it want the points, or only the $x$-values?",
  ex(r"Solve $e^x=4-x$.",
     ("Which two graphs should you draw?", r"y=e^x\quad\text{and}\quad y=4-x", ""),
     ("How many times do they cross?", r"\text{once}", "One graph always goes up and the other always goes down."),
     ("Use Analyze Graph → Intersection.", rf"({sf(ER)},\ {sf(4 - ER)})", ""),
     ("Which part of this is the answer?", rf"x\approx{sf(ER)}", r"The question asks for $x$ only.")),
  ask(True, r"Solve $x^3-2x=x+1$.", "",
     N(r"Graph $y=x^3-2x$ and $y=x+1$. How many times do they cross?", "3", hint=r"Look closely between $x=-2$ and $x=0$."),
     L("Find all the solutions, to 3 s.f.", CR, r"x\approx" + r",\ ".join(sf(c) for c in CR)),
     N(r"Find the $y$-coordinate of the crossing point on the right.", CR[2] + 1, hint=r"Read it from the GDC, or work out $x+1$.")),
  [ask(True, r"Find the points where $y=x^2-3$ and $y=2x+1$ cross.", "This asks for points, so give both coordinates of each one.",
     PTS("", [pt(1 + sqrt(5), 3 + 2 * sqrt(5)), pt(1 - sqrt(5), 3 - 2 * sqrt(5))], r"(-1.24,\ -1.47),\ (3.24,\ 7.47)")),
   ask(True, "Solve, giving your answers to 3 s.f.", "Graph each side as its own function.",
     L(r"$3^x=10-x^2$", TR, rf"x\approx{sf(TR[0])},\ {sf(TR[1])}"), L(r"$\sqrt{x+4}=x^2-2$", SR, rf"x\approx{sf(SR[0])},\ {sf(SR[1])}")),
   ask(True, r"A company makes $n$ bags each day. The cost is $C=200+15n$ dollars and the income is $R=42n-0.3n^2$ dollars.", "The company breaks even when the cost and the income are equal. Profit = income − cost.",
     L("Find the two values of $n$, to 3 s.f., where the graphs of $C$ and $R$ cross.", BE, rf"n\approx{sf(BE[0])},\ {sf(BE[1])}", letter='n'),
     N("Find the greatest possible daily profit, in dollars.", "407.5", r"\$407.50", chk=-0.3 * 2025 + 27 * 45 - 200, hint=r"Graph $R-C$ and find its maximum point."),
     N("How many bags should the company make each day for this profit?", "45"))],
  before=['B8'], later=[('5', 'features'), ('4B', 'technology')]),

lesson('composite', 'Composite functions', 'Composite functions', 'SL 2.5',
  r"$(f\circ g)(x)$ means $f(g(x))$: do $g$ first, then put the answer into $f$. The function nearest to $x$ goes first. The order matters, so $(f\circ g)(x)$ and $(g\circ f)(x)$ are usually different.",
  ex(r"$f(x)=4x-3$ and $g(x)=x^2+1$. Find $(g\circ f)(2)$ and $(f\circ g)(x)$.",
     (r"For $(g\circ f)(2)$, which function comes first?", r"f(2)=5", "$f$ is nearest to the 2."),
     (r"Put this into $g$.", r"g(5)=26\quad\text{so}\quad(g\circ f)(2)=26", ""),
     (r"For $(f\circ g)(x)$, put the whole of $g(x)$ in place of $x$ in $f$.", r"f(x^2+1)=4(x^2+1)-3", "Use brackets."),
     ("Simplify.", r"(f\circ g)(x)=4x^2+1", "")),
  ask(False, r"$f(x)=\sqrt{x+5}$ and $g(x)=2x+1$.", "",
     N(r"To find $(f\circ g)(5)$, first find $g(5)$.", "11"), N(r"Now find $(f\circ g)(5)$.", "4", hint=r"$\sqrt{11+5}$."),
     E(r"Find $(f\circ g)(x)$.", "sqrt(2x+6)", r"\sqrt{2x+6}", dom=[0, 4], hint=r"$\sqrt{(2x+1)+5}$."),
     I(r"Find the largest possible domain of $f\circ g$.", "x>=-3", r"x\geqslant-3", hint=r"$2x+6\geqslant0$.")),
  [ask(False, r"$f(x)=5-x$ and $g(x)=3x^2$.", "The function nearest to $x$ goes first.",
     N(r"Find $(f\circ g)(2)$.", "-7", w=[W("27", r"That's $(g\circ f)(2)$. Do $g$ first here.")]), N(r"Find $(g\circ f)(2)$.", "27", w=[W("-7", r"That's $(f\circ g)(2)$. Do $f$ first here.")]), E(r"Find $(g\circ f)(x)$.", "3(5-x)^2", "3(5-x)^2")),
   ask(False, r"$f(x)=x^2+1$ and $g(x)=2x-5$.", r"Put $2x-5$ in place of $x$ in $f$.", L(r"Solve $(f\circ g)(x)=17$.", ["9/2", "1/2"], r"x=\tfrac12,\ \tfrac92", hint=r"$(2x-5)^2=16$, so $2x-5=\pm4$.")),
   ask(False, r"$f(x)=2x+1$ and $g(x)=ax-4$.", r"Find $(f\circ g)(3)$ in terms of $a$.", N(r"$(f\circ g)(3)=11$. Find $a$.", "3", "a=3", hint=r"$2(3a-4)+1=11$.")),
   ask(False, r"$h(x)=(x+6)^3$ can be written as $(f\circ g)(x)$.", r"What happens to $x$ first? That is $g$.", E(r"Given that $f(x)=x^3$, write down $g(x)$.", "x+6", "g(x)=x+6"))],
  before=['B3', 'B8'], later=[('4', 'composite'), ('4B', 'composite')]),

lesson('inverse', 'Inverse functions', 'Inverse functions', 'SL 2.2, 2.5',
  r"The inverse $f^{-1}$ undoes $f$. It is not $\dfrac1{f(x)}$. To find it, write $y=f(x)$, swap $x$ and $y$, then make $y$ the subject. Swapping $x$ and $y$ means that the graph of $f^{-1}$ is the reflection of the graph of $f$ in the line $y=x$. It also means that the domain of $f^{-1}$ is the range of $f$, and the range of $f^{-1}$ is the domain of $f$.",
  ex(r"Find $f^{-1}(x)$ for $f(x)=\dfrac{5x-4}{3}$.",
     (r"Write $y=f(x)$, then swap $x$ and $y$.", r"x=\frac{5y-4}{3}", ""),
     (r"Make $y$ the subject. What comes first?", r"3x=5y-4\quad\Rightarrow\quad3x+4=5y", ""),
     ("Finish, and use the right notation.", r"f^{-1}(x)=\frac{3x+4}{5}", ""),
     ("Check with a number.", r"f(2)=2,\quad f^{-1}(2)=\frac{10}{5}=2", "The inverse takes you back to where you started.")),
  ask(False, r"Find $f^{-1}(x)$ for $f(x)=\dfrac{3x}{x-4}$, $x\neq4$.", r"",
     F(r"Swap $x$ and $y$, then multiply up: $x(y-4)=3y$. Expand, and collect the $y$ terms on the left.", [r"y\,(x-", ("3",), r")=", ("4",), r"x"], r"y(x-3)=4x", hint=r"$xy-4x=3y$, so $xy-3y=4x$.", why=r"Getting $y$ as a common factor is the key step when $y$ appears twice."),
     E(r"Write down $f^{-1}(x)$.", "4x/(x-3)", r"f^{-1}(x)=\dfrac{4x}{x-3}", dom=[4, 9]),
     N(r"Which value of $x$ is not in the domain of $f^{-1}$?", "3", "x=3", why=r"This means that $f(x)$ can never equal 3, so the range of $f$ is $f(x)\neq3$.")),
  [ask(False, r"Find $f^{-1}(x)$.", r"Swap $x$ and $y$, then make $y$ the subject.",
     E(r"$f(x)=6x+1$", "(x-1)/6", r"\dfrac{x-1}6", hints=[{'e': '1/(6x+1)', 'msg': r'$f^{-1}(x)$ is not one over $f(x)$.'}]), E(r"$f(x)=9-x$", "9-x", "9-x", hint="This function is its own inverse."), E(r"$f(x)=x^3+5$", "cbrt(x-5)", r"\sqrt[3]{x-5}", dom=[6, 12], web="Type cube roots as cbrt(x+1)."), E(r"$f(x)=\dfrac4x-1$, $x\neq0$", "4/(x+1)", r"\dfrac4{x+1}", dom=[0, 4])),
   ask(False, r"$f(x)=x^3+2x$.", r"$f^{-1}(12)$ is the input that gives 12. You don't need a formula.", N(r"Find $f^{-1}(12)$.", "2", hint=r"Solve $x^3+2x=12$ by trying small whole numbers.")),
   ask(False, r"The graph of $y=f(x)$ passes through $(-2,\ 5)$ and $(3,\ -1)$. The domain of $f$ is $-2\leqslant x\leqslant6$ and the range is $-4\leqslant f(x)\leqslant5$.", r"Everything to do with $x$ and $y$ swaps over.",
     PTS(r"Write down two points on the graph of $y=f^{-1}(x)$.", ["(5, -2)", "(-1, 3)"], r"(5,\ -2),\ (-1,\ 3)"), I(r"Write down the domain of $f^{-1}$.", "-4<=x<=5", r"-4\leqslant x\leqslant5", ph="e.g. 1 ⩽ x ⩽ 8"), I(r"Write down the range of $f^{-1}$.", "-2<=y<=6", r"-2\leqslant y\leqslant6", ph="e.g. 1 ⩽ y ⩽ 8")),
   ask(False, r"$f(x)=3x-8$.", r"The graphs of $f$ and $f^{-1}$ are reflections in $y=x$.", PT(r"Find the point where the graphs of $f$ and $f^{-1}$ meet.", "(4, 4)", hint=r"It lies on $y=x$, so solve $3x-8=x$.")),
   ask(False, r"$f(x)=\dfrac x4+2$.", r"An inverse undoes the function.", E(r"Find $f^{-1}(x)$.", "4x-8", "4x-8", hints=[{'e': '4x-2', 'msg': 'Subtract 2 first, then multiply everything by 4.'}]), E(r"Find $(f\circ f^{-1})(x)$.", "x", "x", hint="Put one into the other and simplify.", why=r"$x\mapsto x$ is called the identity function."))],
  laws=[r"(f\circ f^{-1})(x)=(f^{-1}\circ f)(x)=x"], before=['B4'], later=[('4', 'inverse'), ('4B', 'composite')]),
],
check=[
 ('lines', ask(False, r"A line passes through $(-3,\ 4)$ and $(5,\ 0)$.", "Find the gradient first.", Q("Find its equation.", "y=-x/2+5/2", r"y=-\tfrac12x+\tfrac52"))),
 ('parallel', ask(False, r"Find the equation of the line through $(5,\ 0)$ that is perpendicular to $y=-\tfrac12x+\tfrac52$.", "Turn the gradient upside down and change its sign.", Q("", "y=2x-10", "y=2x-10"))),
 ('functions', ask(False, r"$f(x)=x^2+4x$.", "In (b), 21 is the output.", N(r"Find $f(-3)$.", "-3"), L(r"Solve $f(x)=21$.", ["3", "-7"], r"x=3,\ -7"))),
 ('domain', ask(False, "", "Think about the smallest and largest possible values.", I(r"Find the largest possible domain of $\sqrt{3x-12}$.", "x>=4", r"x\geqslant4"), I(r"Find the range of $f(x)=10-2x$ for $0\leqslant x\leqslant7$.", "-4<=y<=10", r"-4\leqslant f(x)\leqslant10", ph="e.g. 1 ⩽ y ⩽ 8"))),
 ('features', ask(True, r"$f(x)=x^3-4x^2+2$.", "Use Analyze Graph → Minimum.", PT("Find the coordinates of the local minimum point.", pt(8 / 3, 2 - 256 / 27), r"(2.67,\ -7.48)"))),
 ('intersections', ask(True, r"Solve $x^3-4x^2+2=x$.", "Graph both sides and find every crossing point.", L("", KR, r"x\approx" + r",\ ".join(sf(c) for c in KR)))),
 ('composite', ask(False, r"$f(x)=2x-9$ and $g(x)=x^2$.", "The function nearest to $x$ goes first.", N(r"Find $(f\circ g)(4)$.", "23"), L(r"Solve $(g\circ f)(x)=25$.", ["7", "2"], r"x=2,\ 7"))),
 ('inverse', ask(False, r"Find $f^{-1}(x)$ for $f(x)=\dfrac{2x+5}{x}$, $x\neq0$.", r"Swap, multiply by $y$, then collect the $y$ terms.", E("", "5/(x-2)", r"\dfrac5{x-2}", dom=[3, 8]))),
 ('U1#arith-series', ask(False, r"From Unit 1: find $\displaystyle\sum_{k=1}^{15}(4k+3)$.", "Find the first and last terms.", N("", "525", chk=sum(4 * k + 3 for k in range(1, 16))))),
 ('U1#rational', ask(False, r"From Unit 1: find the value of $9^{-\frac32}$.", "Root, then power, then one over.", N("", "1/27", r"\tfrac1{27}", chk=9 ** -1.5))),
])
