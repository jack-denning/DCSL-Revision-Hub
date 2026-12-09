r"""AA HL booklets H9-H12, from the department's AA HL revision booklets (same questions and numbering).

Online, each PDF section is a tab with its rules box, a worked example and the questions; the
exam-style questions form the last tab, "Exam style". Calculator instructions are for the TI-Nspire CX (non-CAS).
"""
from math import sqrt, pi, log, exp, acos, asin, degrees, cos, sin

VEC = "Type vectors like (2, -1, 3) or 2i - j + 3k."
PT = "Type the point like (1, 2, -3)."
LINE = "Type the line like r = (1, 2, 3) + λ(2, -1, 4). Type λ as lambda, or use t."
PLANE = "Type the plane like 2x - y + 4z = 12."
DEG = "Give the angle in degrees, to 3 s.f."
ANGLE = "On the TI-Nspire CX, in degree mode, enter cos⁻¹(…) for the angle."
VEC_FORM = {"re": r"^(r=)?[^=]*$", "msg": "Right line. Now write it in vector form, r = (…) + λ(…)."}
PARAM_FORM = {"re": r"^x=[^,]*,y=[^,]*,z=[^,]*$", "msg": "Right line. Now write it in parametric form: x = …, y = …, z = …"}
CART_FORM = {"re": r"^[^=λ]*=[^=λ]*=[^=λ]*$", "msg": "Right line. Now write it in Cartesian form: (x − x₀)/l = (y − y₀)/m = (z − z₀)/n."}
LINES4 = ["coincident", "parallel", "intersecting", "skew"]


def sub(u, v): return [a - b for a, b in zip(u, v)]
def dot(u, v): return sum(a * b for a, b in zip(u, v))
def norm(u): return sqrt(dot(u, u))
def cross(u, v): return [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]


def bis(f, a, b):
    for _ in range(200):
        m = (a + b) / 2
        if (f(m) < 0) == (f(a) < 0):
            a = m
        else:
            b = m
    return (a + b) / 2


Fcdf = lambda x: 3 / 32 * (2 * x * x - x ** 3 / 3)
H12Q10e = bis(lambda a: Fcdf(a) - 0.9, 2, 4)
A9, B9 = [2, -1, 3], [1, 4, -2]

BOOKLETS = [
# ================================================================ H9
{
 "id": "H9", "file": "booklets/H09-vectors-scalar-product.js", "pdf": "pdfs/AA-HL-H09-vectors-and-the-scalar-product.pdf",
 "name": "Vectors and the scalar product",
 "keys": ["vec3", "i", "j", "k", "sqrt", "frac", "br", "pm"],
 "sections": [
  {"id": "basics", "tab": "Vector basics", "title": "Vector basics",
   "note": {"text": "$\\overrightarrow{AB}=\\boldsymbol b-\\boldsymbol a$; $|\\boldsymbol v|=\\sqrt{v_1^2+v_2^2+v_3^2}$ (formula booklet); unit vector $\\dfrac{\\boldsymbol v}{|\\boldsymbol v|}$. "
                    "$\\boldsymbol u$ and $\\boldsymbol v$ are parallel if $\\boldsymbol u=k\\boldsymbol v$."},
   "examples": [{"q": "$A$ is $(3,\\ 0,\\ -1)$ and $B$ is $(5,\\ -2,\\ 0)$. Find $\\overrightarrow{AB}$, $|\\overrightarrow{AB}|$ and the unit vector in the direction of $\\overrightarrow{AB}$.",
     "rows": [["\\overrightarrow{AB}=\\boldsymbol b-\\boldsymbol a=\\begin{pmatrix}2\\\\-2\\\\1\\end{pmatrix}", "end minus start"],
              ["|\\overrightarrow{AB}|=\\sqrt{4+4+1}=3", ""],
              ["\\tfrac13\\begin{pmatrix}2\\\\-2\\\\1\\end{pmatrix}", "divide by the magnitude"]]}],
   "qs": [
    {"stem": "$\\boldsymbol a=\\begin{pmatrix}2\\\\-1\\\\3\\end{pmatrix}$ and $\\boldsymbol b=\\begin{pmatrix}1\\\\4\\\\-2\\end{pmatrix}$. Find", "calc": False,
     "hint": "Add or subtract the components. $|\\boldsymbol a|=\\sqrt{2^2+1^2+3^2}$. A unit vector is $\\dfrac{\\boldsymbol b}{|\\boldsymbol b|}$; a vector of magnitude 7 is 7 times the unit vector (either direction).",
     "web": VEC,
     "parts": [
      {"l": "a", "q": "$\\boldsymbol a+\\boldsymbol b$", "t": "vec", "a": "(3,3,1)", "show": "\\begin{pmatrix}3\\\\3\\\\1\\end{pmatrix}", "chk": [a + b for a, b in zip(A9, B9)]},
      {"l": "a", "q": "$2\\boldsymbol a-3\\boldsymbol b$", "t": "vec", "a": "(1,-14,12)", "show": "\\begin{pmatrix}1\\\\-14\\\\12\\end{pmatrix}", "chk": [2 * a - 3 * b for a, b in zip(A9, B9)]},
      {"l": "b", "q": "$|\\boldsymbol a|$", "t": "num", "a": "sqrt(14)", "exact": True, "show": "\\sqrt{14}", "chk": norm(A9)},
      {"l": "c", "q": "the unit vector in the direction of $\\boldsymbol b$", "t": "vec", "a": "(1/sqrt(21))(1,4,-2)", "exact": True, "show": "\\tfrac{1}{\\sqrt{21}}\\begin{pmatrix}1\\\\4\\\\-2\\end{pmatrix}",
       "par": "Right direction, but a unit vector has magnitude 1: divide by $|\\boldsymbol b|=\\sqrt{21}$.", "web": "Type it like (1/√21)(1, 4, -2).", "chk": [x / norm(B9) for x in B9]},
      {"l": "d", "q": "a vector of magnitude 7 parallel to $\\boldsymbol b$", "t": "vec", "a": "(7/sqrt(21))(1,4,-2)", "pm": True, "exact": True, "show": "\\pm\\tfrac{7}{\\sqrt{21}}\\begin{pmatrix}1\\\\4\\\\-2\\end{pmatrix}",
       "par": "Right direction. Now make its magnitude 7: multiply the unit vector by 7.", "chk": [7 * x / norm(B9) for x in B9]}]},
    {"stem": "$A$ is $(1,\\ 2,\\ -1)$ and $B$ is $(4,\\ 0,\\ 3)$.", "calc": False,
     "hint": "$\\overrightarrow{AB}=\\boldsymbol b-\\boldsymbol a$. The midpoint is the average of the coordinates. $\\overrightarrow{OC}=\\overrightarrow{OA}+2\\overrightarrow{AB}$.",
     "parts": [
      {"l": "", "q": "Find $\\overrightarrow{AB}$.", "t": "vec", "a": "(3,-2,4)", "show": "\\begin{pmatrix}3\\\\-2\\\\4\\end{pmatrix}", "web": VEC},
      {"l": "", "q": "Find $|\\overrightarrow{AB}|$.", "t": "num", "a": "sqrt(29)", "exact": True, "show": "\\sqrt{29}", "chk": norm([3, -2, 4])},
      {"l": "", "q": "Find the midpoint of $AB$.", "t": "point3", "a": "(5/2,1,1)", "show": "\\left(\\tfrac52,\\ 1,\\ 1\\right)", "web": PT},
      {"l": "", "q": "Find the point $C$ for which $\\overrightarrow{AC}=2\\overrightarrow{AB}$.", "t": "point3", "a": "(7,-2,7)", "show": "(7,\\ -2,\\ 7)", "chk": [1 + 6, 2 - 4, -1 + 8]}]},
    {"stem": None, "calc": False, "hint": "(a) Parallel means one is a multiple of the other: compare the first and third components to find the multiple. (b) Show $\\overrightarrow{AC}$ is a multiple of $\\overrightarrow{AB}$.",
     "parts": [
      {"l": "a", "q": "Find $k$ if $\\begin{pmatrix}2\\\\k\\\\-4\\end{pmatrix}$ is parallel to $\\begin{pmatrix}-1\\\\3\\\\2\\end{pmatrix}$.", "t": "num", "a": "-6", "show": "k=-6"},
      {"l": "b", "q": "Show that $A(1,\\ 1,\\ 1)$, $B(3,\\ 4,\\ 0)$ and $C(7,\\ 10,\\ -2)$ are collinear.", "t": "self",
       "show": "$\\overrightarrow{AB}=\\begin{pmatrix}2\\\\3\\\\-1\\end{pmatrix}$ and $\\overrightarrow{AC}=\\begin{pmatrix}6\\\\9\\\\-3\\end{pmatrix}=3\\overrightarrow{AB}$. They are parallel and share the point $A$, so $A$, $B$ and $C$ are collinear."}]}]},
  {"id": "scalar", "tab": "Scalar product", "title": "The scalar product",
   "note": {"text": "$\\boldsymbol v\\cdot\\boldsymbol w=v_1w_1+v_2w_2+v_3w_3=|\\boldsymbol v||\\boldsymbol w|\\cos\\theta$ (formula booklet). Perpendicular vectors have $\\boldsymbol v\\cdot\\boldsymbol w=0$."},
   "examples": [{"q": "Find the angle between $\\begin{pmatrix}1\\\\2\\\\2\\end{pmatrix}$ and $\\begin{pmatrix}3\\\\0\\\\-4\\end{pmatrix}$.",
     "rows": [["\\boldsymbol v\\cdot\\boldsymbol w=3+0-8=-5", "the scalar product"],
              ["|\\boldsymbol v|=3,\\ \\ |\\boldsymbol w|=5", ""],
              ["\\cos\\theta=\\dfrac{-5}{15}=-\\tfrac13\\;\\Rightarrow\\;\\theta=109.5^\\circ", "an obtuse angle, because the scalar product is negative"]]}],
   "qs": [
    {"stem": "Using $\\boldsymbol a$ and $\\boldsymbol b$ from Question 1,", "calc": True, "hint": "$\\cos\\theta=\\dfrac{\\boldsymbol a\\cdot\\boldsymbol b}{|\\boldsymbol a||\\boldsymbol b|}$ with $|\\boldsymbol a|=\\sqrt{14}$ and $|\\boldsymbol b|=\\sqrt{21}$. " + ANGLE,
     "parts": [
      {"l": "", "q": "find $\\boldsymbol a\\cdot\\boldsymbol b$", "t": "num", "a": "-8", "show": "-8", "chk": dot(A9, B9)},
      {"l": "", "q": "find the angle between $\\boldsymbol a$ and $\\boldsymbol b$", "t": "num", "a": repr(degrees(acos(dot(A9, B9) / (norm(A9) * norm(B9))))), "show": "118^\\circ", "web": DEG,
       "wrong": [{"v": repr(acos(dot(A9, B9) / (norm(A9) * norm(B9)))), "sf": True, "msg": "That's the angle in radians. Give it in degrees."}]}]},
    {"stem": None, "calc": False, "hint": "Perpendicular means the scalar product is 0: $3t+2t-4=0$.",
     "parts": [{"l": "", "q": "Find the value of $t$ for which $\\begin{pmatrix}t\\\\2\\\\-1\\end{pmatrix}$ and $\\begin{pmatrix}3\\\\t\\\\4\\end{pmatrix}$ are perpendicular.", "t": "num", "a": "4/5", "show": "5t-4=0;\\ t=\\tfrac45"}]},
    {"stem": "$A$ is $(1,\\ 0,\\ 2)$, $B$ is $(3,\\ 1,\\ 0)$ and $C$ is $(0,\\ 2,\\ 1)$.", "calc": True,
     "hint": "Angle $BAC$ is the angle between $\\overrightarrow{AB}$ and $\\overrightarrow{AC}$: both vectors start at $A$. " + ANGLE,
     "parts": [{"l": "", "q": "Find angle $BAC$.", "t": "num", "a": repr(degrees(acos(2 / (3 * sqrt(6))))), "show": "74.2^\\circ", "web": DEG}]},
    {"stem": "$OABC$ is a rhombus with $\\overrightarrow{OA}=\\boldsymbol a$ and $\\overrightarrow{OC}=\\boldsymbol c$.", "calc": False,
     "hint": "The diagonals are $\\overrightarrow{OB}=\\boldsymbol a+\\boldsymbol c$ and $\\overrightarrow{AC}=\\boldsymbol c-\\boldsymbol a$. In a rhombus, $|\\boldsymbol a|=|\\boldsymbol c|$.",
     "parts": [{"l": "", "q": "Use the scalar product to prove that its diagonals are perpendicular.", "t": "self",
                "show": "$(\\boldsymbol a+\\boldsymbol c)\\cdot(\\boldsymbol c-\\boldsymbol a)=|\\boldsymbol c|^2-|\\boldsymbol a|^2=0$, because the sides of a rhombus are equal. So the diagonals are perpendicular."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "$\\overrightarrow{OA}=\\begin{pmatrix}3\\\\1\\\\-2\\end{pmatrix}$ and $\\overrightarrow{OB}=\\begin{pmatrix}1\\\\-1\\\\2\\end{pmatrix}$.", "calc": False,
     "hint": "(b) $\\cos A\\hat OB=\\dfrac{\\overrightarrow{OA}\\cdot\\overrightarrow{OB}}{|\\overrightarrow{OA}||\\overrightarrow{OB}|}$. (c) Set $\\left(\\overrightarrow{OA}+k\\overrightarrow{OB}\\right)\\cdot\\overrightarrow{OB}=0$.",
     "parts": [
      {"l": "a", "q": "Find $\\overrightarrow{AB}$.", "t": "vec", "a": "(-2,-2,4)", "show": "\\begin{pmatrix}-2\\\\-2\\\\4\\end{pmatrix}", "marks": 1, "web": VEC},
      {"l": "b", "q": "Find the exact value of $\\cos A\\hat OB$.", "t": "num", "a": "-1/sqrt(21)", "exact": True, "show": "\\dfrac{-2}{\\sqrt{14}\\sqrt6}=-\\dfrac{1}{\\sqrt{21}}", "marks": 3,
       "chk": dot([3, 1, -2], [1, -1, 2]) / (norm([3, 1, -2]) * norm([1, -1, 2]))},
      {"l": "c", "q": "Find $k$ such that $\\overrightarrow{OA}+k\\overrightarrow{OB}$ is perpendicular to $\\overrightarrow{OB}$.", "t": "num", "a": "1/3", "show": "-2+6k=0,\\ k=\\tfrac13", "marks": 3}]},
    {"stem": None, "calc": False, "hint": "Let $\\boldsymbol v=\\begin{pmatrix}x\\\\y\\\\z\\end{pmatrix}$. The scalar products give $x+z=0$ and $y+z=0$. Pick $z=-1$, then divide by the magnitude.",
     "parts": [{"l": "", "q": "Find a unit vector that is perpendicular to both $\\begin{pmatrix}1\\\\0\\\\1\\end{pmatrix}$ and $\\begin{pmatrix}0\\\\1\\\\1\\end{pmatrix}$, using the scalar product.", "t": "vec",
                "a": "(1/sqrt(3))(1,1,-1)", "pm": True, "exact": True, "show": "\\pm\\tfrac{1}{\\sqrt3}\\begin{pmatrix}1\\\\1\\\\-1\\end{pmatrix}", "marks": 4,
                "par": "Right direction, but a unit vector has magnitude 1: divide by its magnitude.", "web": "Type it like (1/√3)(1, 1, -1)."}]},
    {"stem": "$A$ is $(2,\\ -1,\\ 3)$, $B$ is $(4,\\ 3,\\ 1)$ and $C$ is $(0,\\ 1,\\ 5)$.", "calc": False,
     "hint": "(b) Show $\\overrightarrow{AB}\\cdot\\overrightarrow{AC}=0$. (c) Area $=\\tfrac12|\\overrightarrow{AB}||\\overrightarrow{AC}|$ for a right angle at $A$. (d) $\\overrightarrow{OD}=\\overrightarrow{OB}+\\overrightarrow{AC}$.",
     "parts": [
      {"l": "a", "q": "Find $\\overrightarrow{AB}$.", "t": "vec", "a": "(2,4,-2)", "show": "\\begin{pmatrix}2\\\\4\\\\-2\\end{pmatrix}", "marks": 1, "web": VEC},
      {"l": "a", "q": "Find $\\overrightarrow{AC}$.", "t": "vec", "a": "(-2,2,2)", "show": "\\begin{pmatrix}-2\\\\2\\\\2\\end{pmatrix}", "marks": 1},
      {"l": "b", "q": "Show that angle $BAC$ is a right angle.", "t": "self", "marks": 2, "show": "$\\overrightarrow{AB}\\cdot\\overrightarrow{AC}=-4+8-4=0$, so the angle is $90^\\circ$."},
      {"l": "c", "q": "Find the exact area of triangle $ABC$.", "t": "num", "a": "6sqrt(2)", "exact": True, "show": "\\tfrac12\\sqrt{24}\\sqrt{12}=6\\sqrt2", "marks": 3, "chk": 0.5 * norm([2, 4, -2]) * norm([-2, 2, 2])},
      {"l": "d", "q": "Find the coordinates of $D$ such that $ABDC$ is a rectangle.", "t": "point3", "a": "(2,5,3)", "show": "D(2,\\ 5,\\ 3)", "marks": 2, "web": PT},
      {"l": "e", "q": "Find the exact length of the diagonal $BC$.", "t": "num", "a": "6", "show": "6", "marks": 2, "chk": norm(sub([0, 1, 5], [4, 3, 1]))}]}]}
 ]},
# ================================================================ H10
{
 "id": "H10", "file": "booklets/H10-vector-lines.js", "pdf": "pdfs/AA-HL-H10-vector-equations-of-lines.pdf",
 "name": "Vector equations of lines",
 "keys": ["vec3", "lam", "sqrt", "frac", "br"],
 "sections": [
  {"id": "equations", "tab": "Equations of a line", "title": "Equations of a line",
   "note": {"text": "From the formula booklet: vector form $\\boldsymbol r=\\boldsymbol a+\\lambda\\boldsymbol b$; parametric $x=x_0+\\lambda l$, $y=y_0+\\lambda m$, $z=z_0+\\lambda n$; "
                    "Cartesian $\\dfrac{x-x_0}{l}=\\dfrac{y-y_0}{m}=\\dfrac{z-z_0}{n}$."},
   "examples": [{"q": "Find a vector equation of the line through $A(1,\\ 0,\\ 4)$ and $B(3,\\ -1,\\ 2)$, and write it in Cartesian form.",
     "rows": [["\\overrightarrow{AB}=\\begin{pmatrix}2\\\\-1\\\\-2\\end{pmatrix}", "the direction"],
              ["\\boldsymbol r=\\begin{pmatrix}1\\\\0\\\\4\\end{pmatrix}+\\lambda\\begin{pmatrix}2\\\\-1\\\\-2\\end{pmatrix}", "a point on the line, plus $\\lambda$ times the direction"],
              ["\\dfrac{x-1}{2}=\\dfrac{y}{-1}=\\dfrac{z-4}{-2}", "make $\\lambda$ the subject of each component and equate"]]}],
   "qs": [
    {"stem": "The line passes through $(1,\\ -2,\\ 3)$ with direction $\\begin{pmatrix}2\\\\1\\\\-1\\end{pmatrix}$.", "calc": False,
     "hint": "Vector form: $\\boldsymbol r=$ point $+\\lambda\\,$direction. Parametric: one equation for each of $x$, $y$ and $z$. Cartesian: make $\\lambda$ the subject of each and set them equal.",
     "parts": [
      {"l": "", "q": "Write the equation of the line in vector form.", "t": "vline", "a": "(1,-2,3)+λ(2,1,-1)", "form": VEC_FORM, "show": "\\boldsymbol r=\\begin{pmatrix}1\\\\-2\\\\3\\end{pmatrix}+\\lambda\\begin{pmatrix}2\\\\1\\\\-1\\end{pmatrix}", "web": LINE},
      {"l": "", "q": "Write it in parametric form.", "t": "vline", "a": "x=1+2λ, y=-2+λ, z=3-λ", "form": PARAM_FORM, "show": "x=1+2\\lambda,\\ y=-2+\\lambda,\\ z=3-\\lambda", "web": "Type it like x = 1 + 2λ, y = -2 + λ, z = 3 - λ."},
      {"l": "", "q": "Write it in Cartesian form.", "t": "vline", "a": "(x-1)/2=(y+2)/1=(z-3)/-1", "form": CART_FORM, "show": "\\dfrac{x-1}{2}=\\dfrac{y+2}{1}=\\dfrac{z-3}{-1}", "web": "Type it like (x-1)/2 = (y+2)/1 = (z-3)/-1."}]},
    {"stem": None, "calc": False,
     "hint": "(a) The direction is $\\overrightarrow{AB}$ (or any multiple of it). (b) Find $\\lambda$ from one component and check the others. (c) Read the point from the numerators and the direction from the denominators.",
     "parts": [
      {"l": "a", "q": "Find a vector equation of the line through $A(2,\\ 0,\\ 1)$ and $B(5,\\ 3,\\ -2)$.", "t": "vline", "a": "(2,0,1)+λ(1,1,-1)", "show": "\\boldsymbol r=\\begin{pmatrix}2\\\\0\\\\1\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\1\\\\-1\\end{pmatrix}", "web": LINE},
      {"l": "b", "q": "Does $C(8,\\ 6,\\ -5)$ lie on this line?", "t": "choice", "opts": ["Yes", "No"], "a": 0, "show": "\\text{yes: }\\lambda=6\\text{ (with direction }(1,\\ 1,\\ -1))"},
      {"l": "c", "q": "Write the line $\\dfrac{x+1}{3}=\\dfrac{y-2}{-1}=\\dfrac{z}{2}$ in vector form.", "t": "vline", "a": "(-1,2,0)+λ(3,-1,2)", "form": VEC_FORM,
       "show": "\\boldsymbol r=\\begin{pmatrix}-1\\\\2\\\\0\\end{pmatrix}+\\lambda\\begin{pmatrix}3\\\\-1\\\\2\\end{pmatrix}"}]},
    {"stem": None, "calc": True, "hint": "Use the scalar product of the direction vectors, and take its modulus for the acute angle: $\\cos\\theta=\\dfrac{|\\boldsymbol d_1\\cdot\\boldsymbol d_2|}{|\\boldsymbol d_1||\\boldsymbol d_2|}$. " + ANGLE,
     "parts": [{"l": "", "q": "Find the acute angle between two lines with direction vectors $\\begin{pmatrix}1\\\\2\\\\2\\end{pmatrix}$ and $\\begin{pmatrix}2\\\\-1\\\\2\\end{pmatrix}$.", "t": "num",
                "a": repr(degrees(acos(4 / 9))), "show": "\\cos\\theta=\\tfrac49;\\ 63.6^\\circ", "web": DEG}]},
    {"stem": "A drone moves so that its position after $t$ seconds is $\\boldsymbol r=\\begin{pmatrix}1\\\\2\\\\0\\end{pmatrix}+t\\begin{pmatrix}3\\\\-1\\\\2\\end{pmatrix}$ metres.", "calc": False,
     "hint": "The speed is the magnitude of the velocity vector $\\begin{pmatrix}3\\\\-1\\\\2\\end{pmatrix}$. For the position, put $t=2$.",
     "parts": [
      {"l": "", "q": "Find its speed.", "t": "num", "a": "sqrt(14)", "exact": True, "show": "\\sqrt{14}\\text{ m s}^{-1}", "chk": norm([3, -1, 2])},
      {"l": "", "q": "Find its position when $t=2$.", "t": "point3", "a": "(7,0,4)", "show": "(7,\\ 0,\\ 4)", "web": PT}]}]},
  {"id": "relationships", "tab": "Two lines", "title": "Relationships between lines",
   "note": {"text": "Parallel if the directions are multiples (coincident if they also share a point). Otherwise, equate the components: "
                    "if values of $\\lambda$ and $\\mu$ satisfy all three equations, the lines intersect; if not, the lines are skew."},
   "examples": [{"q": "Do the lines $\\boldsymbol r=\\begin{pmatrix}0\\\\1\\\\2\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\1\\\\0\\end{pmatrix}$ and $\\boldsymbol r=\\begin{pmatrix}3\\\\0\\\\1\\end{pmatrix}+\\mu\\begin{pmatrix}0\\\\1\\\\1\\end{pmatrix}$ intersect?",
     "rows": [["\\lambda=3,\\ \\ 1+\\lambda=\\mu", "equate the $x$ and $y$ components"], ["2=1+\\mu", "equate the $z$ components"],
              ["\\lambda=3\\Rightarrow\\mu=4,\\ \\text{but the }z\\text{ equation needs }\\mu=1", "the three equations are inconsistent"],
              ["\\text{not parallel and no intersection: skew}", "the directions are not multiples"]]}],
   "qs": [
    {"stem": "$L_1$: $\\boldsymbol r=\\begin{pmatrix}1\\\\2\\\\3\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\-1\\\\2\\end{pmatrix}$. Determine whether $L_1$ is parallel to, intersects or is skew to each line, and find any point of intersection.",
     "calc": False,
     "hint": "First compare the directions. If they are not multiples, equate the components: solve two of the equations for $\\lambda$ and $\\mu$, then check the third.",
     "parts": [
      {"l": "a", "q": "$L_2$: $\\boldsymbol r=\\begin{pmatrix}4\\\\-1\\\\9\\end{pmatrix}+\\mu\\begin{pmatrix}2\\\\1\\\\-1\\end{pmatrix}$", "t": "choice", "opts": LINES4, "a": 2, "show": "\\text{intersecting}"},
      {"l": "a", "q": "Find the point of intersection of $L_1$ and $L_2$.", "t": "point3", "a": "(4,-1,9)", "show": "(4,\\ -1,\\ 9)\\ (\\lambda=3,\\ \\mu=0)", "web": PT},
      {"l": "b", "q": "$L_3$: $\\boldsymbol r=\\begin{pmatrix}4\\\\-1\\\\7\\end{pmatrix}+\\mu\\begin{pmatrix}2\\\\1\\\\-1\\end{pmatrix}$", "t": "choice", "opts": LINES4, "a": 3, "show": "\\text{skew: }\\lambda=3,\\ \\mu=0\\text{, but then }9\\neq7"},
      {"l": "c", "q": "$L_4$: $\\boldsymbol r=\\begin{pmatrix}0\\\\0\\\\1\\end{pmatrix}+t\\begin{pmatrix}-2\\\\2\\\\-4\\end{pmatrix}$", "t": "choice", "opts": LINES4, "a": 1,
       "show": "\\text{parallel }(-2\\times\\text{ the direction of }L_1)\\text{, not coincident}"}]},
    {"stem": "$P$ is the point $(3,\\ 1,\\ 0)$ and the line is $\\boldsymbol r=\\begin{pmatrix}1\\\\0\\\\2\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\1\\\\0\\end{pmatrix}$.", "calc": False,
     "hint": "A general point on the line is $F(1+\\lambda,\\ \\lambda,\\ 2)$. $\\overrightarrow{PF}$ must be perpendicular to the direction: $\\overrightarrow{PF}\\cdot\\begin{pmatrix}1\\\\1\\\\0\\end{pmatrix}=0$.",
     "parts": [
      {"l": "", "q": "Find the foot of the perpendicular from $P$ to the line.", "t": "point3", "a": "(5/2,3/2,2)", "show": "\\lambda=\\tfrac32;\\ \\left(\\tfrac52,\\ \\tfrac32,\\ 2\\right)", "web": PT},
      {"l": "", "q": "Hence find the shortest distance from $P$ to the line.", "t": "num", "a": "3/sqrt(2)", "exact": True, "show": "\\dfrac{3}{\\sqrt2}", "chk": norm(sub([2.5, 1.5, 2], [3, 1, 0]))}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 7–8 are Section A (short) and question 9 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 7, "stem": "The line $L$ passes through $A(2,\\ 1,\\ 0)$ and $B(4,\\ 0,\\ 3)$.", "calc": False,
     "hint": "(b) Use the $y$ and $z$ components to find $\\lambda$, then the $x$ component gives $k$. (c) The $z$-axis has direction $\\begin{pmatrix}0\\\\0\\\\1\\end{pmatrix}$.",
     "parts": [
      {"l": "a", "q": "Find a vector equation of $L$.", "t": "vline", "a": "(2,1,0)+λ(2,-1,3)", "show": "\\boldsymbol r=\\begin{pmatrix}2\\\\1\\\\0\\end{pmatrix}+\\lambda\\begin{pmatrix}2\\\\-1\\\\3\\end{pmatrix}", "marks": 2, "web": LINE},
      {"l": "b", "q": "The point $C(k,\\ 2,\\ -3)$ lies on $L$. Find $k$.", "t": "num", "a": "0", "show": "\\lambda=-1,\\ k=0", "marks": 2},
      {"l": "c", "q": "Find the exact value of the cosine of the angle between $L$ and the $z$-axis.", "t": "num", "a": "3/sqrt(14)", "exact": True, "show": "\\dfrac{3}{\\sqrt{14}}", "marks": 2}]},
    {"stem": "Drone $A$ has position $\\begin{pmatrix}1\\\\2\\\\3\\end{pmatrix}+t\\begin{pmatrix}2\\\\-1\\\\1\\end{pmatrix}$ and drone $B$ has position $\\begin{pmatrix}5\\\\2\\\\1\\end{pmatrix}+t\\begin{pmatrix}0\\\\-1\\\\2\\end{pmatrix}$ after $t$ seconds.",
     "calc": False, "hint": "The drones collide if they are at the same point at the <b>same</b> time $t$. Equate the $x$ components to find $t$, then check the others.",
     "parts": [
      {"l": "a", "q": "Show that the drones collide, and find when.", "t": "num", "a": "2", "show": "t=2", "marks": 2, "web": "Give the time in seconds."},
      {"l": "a", "q": "Find where they collide.", "t": "point3", "a": "(5,0,5)", "show": "(5,\\ 0,\\ 5)", "marks": 2, "web": PT},
      {"l": "b", "q": "Find the speed of drone $A$.", "t": "num", "a": "sqrt(6)", "exact": True, "show": "\\sqrt6\\text{ m s}^{-1}", "marks": 1}]},
    {"stem": "$L_1$: $\\boldsymbol r=\\begin{pmatrix}1\\\\2\\\\3\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\-1\\\\2\\end{pmatrix}$, $\\ L_2$: $\\boldsymbol r=\\begin{pmatrix}4\\\\-1\\\\9\\end{pmatrix}+\\mu\\begin{pmatrix}2\\\\1\\\\-1\\end{pmatrix}$, $\\ L_3$: $\\boldsymbol r=\\begin{pmatrix}4\\\\-1\\\\7\\end{pmatrix}+\\mu\\begin{pmatrix}2\\\\1\\\\-1\\end{pmatrix}$.",
     "calc": True, "hint": "(a) Solve $1+\\lambda=4+2\\mu$ and $2-\\lambda=-1+\\mu$, then check the $z$ components. (b) Use the modulus of the scalar product of the directions. " + ANGLE,
     "parts": [
      {"l": "a", "q": "Show that $L_1$ and $L_2$ intersect, and find the point of intersection.", "t": "point3", "a": "(4,-1,9)", "show": "(4,\\ -1,\\ 9)", "marks": 4, "web": PT},
      {"l": "b", "q": "Find the acute angle between $L_1$ and $L_2$.", "t": "num", "a": repr(degrees(acos(1 / 6))), "show": "\\cos\\theta=\\tfrac16;\\ 80.4^\\circ", "marks": 3, "web": DEG},
      {"l": "c", "q": "Show that $L_1$ and $L_3$ are skew.", "t": "self", "marks": 3, "show": "The directions are not multiples, so the lines are not parallel. The $x$ and $y$ equations give $\\lambda=3$, $\\mu=0$, but then the $z$ components are $9\\neq7$: the equations are inconsistent, so the lines are skew."},
      {"l": "d", "q": "Write down a Cartesian equation of $L_1$.", "t": "vline", "a": "(x-1)/1=(y-2)/-1=(z-3)/2", "form": CART_FORM, "show": "\\dfrac{x-1}{1}=\\dfrac{y-2}{-1}=\\dfrac{z-3}{2}", "marks": 1,
       "web": "Type it like (x-1)/1 = (y-2)/-1 = (z-3)/2."}]}]}
 ]},
# ================================================================ H11
{
 "id": "H11", "file": "booklets/H11-vector-product-planes.js", "pdf": "pdfs/AA-HL-H11-vector-product-and-planes.pdf",
 "name": "Vector product and planes",
 "keys": ["vec3", "lam", "sqrt", "frac", "br"],
 "sections": [
  {"id": "vector", "tab": "Vector product", "title": "The vector product",
   "note": {"text": "From the formula booklet: $\\boldsymbol v\\times\\boldsymbol w=\\begin{pmatrix}v_2w_3-v_3w_2\\\\v_3w_1-v_1w_3\\\\v_1w_2-v_2w_1\\end{pmatrix}$ is perpendicular to both $\\boldsymbol v$ and $\\boldsymbol w$, "
                    "and $|\\boldsymbol v\\times\\boldsymbol w|=|\\boldsymbol v||\\boldsymbol w|\\sin\\theta$ is the area of a parallelogram."},
   "examples": [{"q": "Find the area of the triangle with sides $\\boldsymbol v=\\begin{pmatrix}1\\\\1\\\\0\\end{pmatrix}$ and $\\boldsymbol w=\\begin{pmatrix}0\\\\2\\\\1\\end{pmatrix}$.",
     "rows": [["\\boldsymbol v\\times\\boldsymbol w=\\begin{pmatrix}1\\times1-0\\times2\\\\0\\times0-1\\times1\\\\1\\times2-1\\times0\\end{pmatrix}=\\begin{pmatrix}1\\\\-1\\\\2\\end{pmatrix}", "use the formula"],
              ["\\tfrac12|\\boldsymbol v\\times\\boldsymbol w|=\\tfrac12\\sqrt6", "half the parallelogram"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Use the formula, one component at a time. Then check the scalar product of your answer with each vector is 0.",
     "parts": [
      {"l": "", "q": "Find $\\begin{pmatrix}1\\\\2\\\\-1\\end{pmatrix}\\times\\begin{pmatrix}3\\\\0\\\\2\\end{pmatrix}$.", "t": "vec", "a": "(4,-5,-6)", "show": "\\begin{pmatrix}4\\\\-5\\\\-6\\end{pmatrix}", "web": VEC, "chk": cross([1, 2, -1], [3, 0, 2])},
      {"l": "", "q": "Verify that it is perpendicular to both vectors.", "t": "self", "show": "Scalar products: $4-10+6=0$ and $12+0-12=0$."}]},
    {"stem": None, "calc": False,
     "hint": "(a) The area is $|\\boldsymbol v\\times\\boldsymbol w|$. (b) Use $\\tfrac12|\\overrightarrow{AB}\\times\\overrightarrow{AC}|$. (c) Expand like brackets, using $\\boldsymbol a\\times\\boldsymbol a=\\boldsymbol 0$ and $\\boldsymbol b\\times\\boldsymbol a=-\\boldsymbol a\\times\\boldsymbol b$.",
     "parts": [
      {"l": "a", "q": "Find the area of the parallelogram with sides $\\begin{pmatrix}2\\\\1\\\\0\\end{pmatrix}$ and $\\begin{pmatrix}1\\\\-1\\\\3\\end{pmatrix}$.", "t": "num", "a": "3sqrt(6)", "exact": True,
       "show": "|(3,\\ -6,\\ -3)|=3\\sqrt6", "chk": norm(cross([2, 1, 0], [1, -1, 3]))},
      {"l": "b", "q": "Find the area of the triangle with vertices $A(1,\\ 0,\\ 0)$, $B(0,\\ 2,\\ 0)$ and $C(0,\\ 0,\\ 3)$.", "t": "num", "a": "7/2", "show": "\\tfrac12|(6,\\ 3,\\ 2)|=\\tfrac72",
       "chk": 0.5 * norm(cross([-1, 2, 0], [-1, 0, 3]))},
      {"l": "c", "q": "Simplify $(\\boldsymbol a+\\boldsymbol b)\\times(\\boldsymbol a-\\boldsymbol b)$.", "t": "self",
       "show": "$\\boldsymbol a\\times\\boldsymbol a-\\boldsymbol a\\times\\boldsymbol b+\\boldsymbol b\\times\\boldsymbol a-\\boldsymbol b\\times\\boldsymbol b=\\boldsymbol 0-\\boldsymbol a\\times\\boldsymbol b-\\boldsymbol a\\times\\boldsymbol b-\\boldsymbol 0=-2\\boldsymbol a\\times\\boldsymbol b$."}]}]},
  {"id": "planes", "tab": "Planes", "title": "Equations of planes",
   "note": {"text": "$\\boldsymbol r=\\boldsymbol a+\\lambda\\boldsymbol b+\\mu\\boldsymbol c$; $\\ \\boldsymbol r\\cdot\\boldsymbol n=\\boldsymbol a\\cdot\\boldsymbol n$; $\\ ax+by+cz=d$, where $\\boldsymbol n=\\begin{pmatrix}a\\\\b\\\\c\\end{pmatrix}$ is normal to the plane. "
                    "A normal is $\\boldsymbol b\\times\\boldsymbol c$."},
   "examples": [{"q": "Find the Cartesian equation of the plane through $(2,\\ 1,\\ 0)$ containing the directions $\\begin{pmatrix}1\\\\0\\\\1\\end{pmatrix}$ and $\\begin{pmatrix}0\\\\1\\\\2\\end{pmatrix}$.",
     "rows": [["\\boldsymbol n=\\begin{pmatrix}1\\\\0\\\\1\\end{pmatrix}\\times\\begin{pmatrix}0\\\\1\\\\2\\end{pmatrix}=\\begin{pmatrix}-1\\\\-2\\\\1\\end{pmatrix}", "a normal is perpendicular to both directions"],
              ["-x-2y+z=-2-2+0=-4", "$d=\\boldsymbol a\\cdot\\boldsymbol n$"],
              ["x+2y-z=4", "multiply by $-1$ to tidy it"]]}],
   "qs": [
    {"stem": None, "calc": False,
     "hint": "(a) $d=\\boldsymbol a\\cdot\\boldsymbol n$. (b) A normal is $\\overrightarrow{AB}\\times\\overrightarrow{AC}$. (c) A normal is the vector product of the two direction vectors.",
     "web": PLANE,
     "parts": [
      {"l": "a", "q": "Find the Cartesian equation of the plane through $(1,\\ 2,\\ 3)$ with normal $\\begin{pmatrix}2\\\\-1\\\\4\\end{pmatrix}$.", "t": "plane", "a": "2x-y+4z=12", "show": "2x-y+4z=12"},
      {"l": "b", "q": "Find the Cartesian equation of the plane through $A(1,\\ 0,\\ 0)$, $B(0,\\ 2,\\ 0)$ and $C(0,\\ 0,\\ 3)$.", "t": "plane", "a": "6x+3y+2z=6", "show": "6x+3y+2z=6"},
      {"l": "c", "q": "Write $\\boldsymbol r=\\begin{pmatrix}1\\\\1\\\\0\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\0\\\\2\\end{pmatrix}+\\mu\\begin{pmatrix}0\\\\1\\\\-1\\end{pmatrix}$ in Cartesian form.", "t": "plane", "a": "2x-y-z=1", "show": "2x-y-z=1"}]}]},
  {"id": "intersections", "tab": "Intersections", "title": "Intersections and angles",
   "note": {"text": "Line and plane: substitute the parametric form. Two planes: the direction of the line of intersection is $\\boldsymbol n_1\\times\\boldsymbol n_2$. "
                    "Angle between a line and a plane: $\\sin\\theta=\\dfrac{|\\boldsymbol d\\cdot\\boldsymbol n|}{|\\boldsymbol d||\\boldsymbol n|}$. Angle between planes: the angle between their normals."},
   "examples": [{"q": "Find where the line $\\boldsymbol r=\\begin{pmatrix}0\\\\1\\\\1\\end{pmatrix}+t\\begin{pmatrix}1\\\\1\\\\2\\end{pmatrix}$ meets the plane $x+y+z=10$.",
     "rows": [["t+(1+t)+(1+2t)=10", "substitute $x=t$, $y=1+t$, $z=1+2t$"],
              ["4t+2=10\\;\\Rightarrow\\;t=2", ""],
              ["(2,\\ 3,\\ 5)", "put $t=2$ into the line"]]}],
   "qs": [
    {"stem": "The line $\\boldsymbol r=\\begin{pmatrix}1\\\\0\\\\2\\end{pmatrix}+t\\begin{pmatrix}1\\\\2\\\\-1\\end{pmatrix}$ meets the plane $2x-y+4z=12$ at $P$.", "calc": True,
     "hint": "(a) Substitute $x=1+t$, $y=2t$, $z=2-t$ into the plane. (b) Use $\\sin\\theta$, not $\\cos\\theta$: $\\sin\\theta=\\dfrac{|\\boldsymbol d\\cdot\\boldsymbol n|}{|\\boldsymbol d||\\boldsymbol n|}$.",
     "parts": [
      {"l": "a", "q": "Find the coordinates of $P$.", "t": "point3", "a": "(1/2,-1,5/2)", "show": "t=-\\tfrac12;\\ P\\left(\\tfrac12,\\ -1,\\ \\tfrac52\\right)", "web": PT},
      {"l": "b", "q": "Find the angle between the line and the plane.", "t": "num", "a": repr(degrees(asin(4 / sqrt(126)))), "show": "20.9^\\circ", "web": DEG,
       "wrong": [{"v": repr(90 - degrees(asin(4 / sqrt(126)))), "sf": True, "msg": "That's the angle between the line and the <b>normal</b>. Use $\\sin\\theta$, or subtract from $90^\\circ$."}]}]},
    {"stem": "$\\Pi_1$: $x+y+z=6$ and $\\Pi_2$: $2x-y+z=3$.", "calc": True,
     "hint": "(a) The direction is $\\boldsymbol n_1\\times\\boldsymbol n_2$. For a point, put $z=0$ and solve $x+y=6$, $2x-y=3$. (b) Use the angle between the normals. " + ANGLE,
     "parts": [
      {"l": "a", "q": "Find a vector equation of their line of intersection.", "t": "vline", "a": "(3,3,0)+λ(2,1,-3)", "show": "\\boldsymbol r=\\begin{pmatrix}3\\\\3\\\\0\\end{pmatrix}+\\lambda\\begin{pmatrix}2\\\\1\\\\-3\\end{pmatrix}", "web": LINE},
      {"l": "b", "q": "Find the angle between the planes.", "t": "num", "a": repr(degrees(acos(2 / sqrt(18)))), "show": "61.9^\\circ", "web": DEG}]},
    {"stem": "Describe the geometric arrangement of each set of planes.", "calc": False,
     "hint": "Try to solve each system. (b) Equation 1 + equation 2 has left-hand side $2x+3y+4z$, the same as equation 3, but the right-hand side is 9, not 10.",
     "parts": [
      {"l": "a", "q": "$x+y+z=6$, $\\ 2x-y+z=3$, $\\ x+2y-z=2$", "t": "choice", "opts": ["They meet at a single point", "They meet in a line", "They have no common point"], "a": 0, "show": "\\text{a single point}"},
      {"l": "a", "q": "Find the point.", "t": "point3", "a": "(1,2,3)", "show": "(1,\\ 2,\\ 3)", "web": PT},
      {"l": "b", "q": "$x+y+z=3$, $\\ x+2y+3z=6$, $\\ 2x+3y+4z=10$", "t": "choice", "opts": ["They meet at a single point", "They meet in a line", "They have no common point"], "a": 2,
       "show": "\\text{no common point}"},
      {"l": "b", "q": "No two of the planes are parallel. Describe the arrangement.", "t": "self", "show": "The three planes form a triangular prism: each pair meets in a line, and the three lines are parallel."}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 7–8 are Section A (short), question 9 is Section B (longer) and question 10 is in the style of Paper 3. Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 7, "stem": "$A$ is $(2,\\ 1,\\ 0)$, $B$ is $(3,\\ -1,\\ 2)$ and $C$ is $(0,\\ 2,\\ 1)$.", "calc": False,
     "hint": "$\\overrightarrow{AB}=\\begin{pmatrix}1\\\\-2\\\\2\\end{pmatrix}$ and $\\overrightarrow{AC}=\\begin{pmatrix}-2\\\\1\\\\1\\end{pmatrix}$. The vector product is a normal to the plane; use $A$ to find $d$.",
     "parts": [
      {"l": "a", "q": "Find $\\overrightarrow{AB}\\times\\overrightarrow{AC}$.", "t": "vec", "a": "(-4,-5,-3)", "show": "\\begin{pmatrix}-4\\\\-5\\\\-3\\end{pmatrix}", "marks": 3, "web": VEC, "chk": cross([1, -2, 2], [-2, 1, 1])},
      {"l": "b", "q": "Find the exact area of triangle $ABC$.", "t": "num", "a": "5sqrt(2)/2", "exact": True, "show": "\\dfrac{5\\sqrt2}{2}", "marks": 2, "chk": 0.5 * norm([-4, -5, -3])},
      {"l": "c", "q": "Find the Cartesian equation of the plane $ABC$.", "t": "plane", "a": "4x+5y+3z=13", "show": "4x+5y+3z=13", "marks": 2, "web": PLANE}]},
    {"stem": None, "calc": True, "hint": "Find the angle between the normals $\\begin{pmatrix}2\\\\-1\\\\2\\end{pmatrix}$ and $\\begin{pmatrix}1\\\\2\\\\-2\\end{pmatrix}$, taking the modulus of the scalar product for the acute angle. " + ANGLE,
     "parts": [{"l": "", "q": "Find the acute angle between the planes $2x-y+2z=5$ and $x+2y-2z=1$.", "t": "num", "a": repr(degrees(acos(4 / 9))), "show": "\\cos\\theta=\\tfrac49;\\ 63.6^\\circ", "marks": 4, "web": DEG}]},
    {"stem": "The plane $\\Pi$ has equation $x-2y+2z=1$, and $P$ is the point $(5,\\ -3,\\ 4)$.", "calc": False,
     "hint": "(a) The direction is the normal of $\\Pi$. (b) Substitute the line into $\\Pi$ to find $t$. (c) The distance is $|t|\\times|\\boldsymbol n|$. (d) The reflection is at $2t$. (e) Show a point of the line is on $\\Pi$ and its direction is perpendicular to the normal.",
     "parts": [
      {"l": "a", "q": "Find a vector equation of the line through $P$ perpendicular to $\\Pi$.", "t": "vline", "a": "(5,-3,4)+λ(1,-2,2)", "show": "\\boldsymbol r=\\begin{pmatrix}5\\\\-3\\\\4\\end{pmatrix}+t\\begin{pmatrix}1\\\\-2\\\\2\\end{pmatrix}", "marks": 2, "web": LINE},
      {"l": "b", "q": "Find the coordinates of $F$, the foot of the perpendicular from $P$ to $\\Pi$.", "t": "point3", "a": "(3,1,0)", "show": "19+9t=1,\\ t=-2;\\ F(3,\\ 1,\\ 0)", "marks": 3, "web": PT},
      {"l": "c", "q": "Find the distance from $P$ to $\\Pi$.", "t": "num", "a": "6", "show": "6", "marks": 2, "chk": norm(sub([5, -3, 4], [3, 1, 0]))},
      {"l": "d", "q": "Find the reflection of $P$ in $\\Pi$.", "t": "point3", "a": "(1,5,-4)", "show": "(1,\\ 5,\\ -4)", "marks": 2, "chk": [2 * 3 - 5, 2 * 1 + 3, 2 * 0 - 4]},
      {"l": "e", "q": "Show that the line $\\boldsymbol r=\\begin{pmatrix}1\\\\0\\\\0\\end{pmatrix}+s\\begin{pmatrix}2\\\\1\\\\0\\end{pmatrix}$ lies in $\\Pi$.", "t": "self", "marks": 3,
       "show": "$(1,\\ 0,\\ 0)$ is on $\\Pi$: $1-0+0=1$. The direction is perpendicular to the normal: $\\begin{pmatrix}2\\\\1\\\\0\\end{pmatrix}\\cdot\\begin{pmatrix}1\\\\-2\\\\2\\end{pmatrix}=2-2+0=0$. So the whole line lies in $\\Pi$."}]},
    {"stem": "This question explores how three planes can intersect. Consider $\\Pi_1$: $x+y+z=1$, $\\ \\Pi_2$: $x+2y+kz=2$, $\\ \\Pi_3$: $2x+3y+4z=m$.", "calc": False,
     "hint": "(a) The determinant of the coefficients is $3-k$. (b) Add the equations of $\\Pi_1$ and $\\Pi_2$ with $k=3$. (c) Subtract $\\Pi_1$ from $\\Pi_2$ to get $y+2z=1$, then let $z=\\lambda$. (e) Solve with $k=4$ and $m=3$.",
     "parts": [
      {"l": "a", "q": "Show that the planes meet at a single point unless $k=3$.", "t": "self", "marks": 3, "show": "The determinant of the coefficients is $1(8-3k)-1(4-2k)+1(3-4)=3-k$, which is non-zero unless $k=3$, so there is a unique solution unless $k=3$."},
      {"l": "b", "q": "When $k=3$, show that $\\Pi_1+\\Pi_2$ gives $2x+3y+4z=3$.", "t": "self", "marks": 1, "show": "$(x+y+z)+(x+2y+3z)=1+2$, so $2x+3y+4z=3$."},
      {"l": "b", "q": "Hence find the value of $m$ for which the planes meet in a line.", "t": "num", "a": "3", "show": "m=3", "marks": 2},
      {"l": "c", "q": "For these values of $k$ and $m$, find a vector equation of the common line.", "t": "vline", "a": "(0,1,0)+λ(1,-2,1)", "show": "\\boldsymbol r=\\begin{pmatrix}0\\\\1\\\\0\\end{pmatrix}+\\lambda\\begin{pmatrix}1\\\\-2\\\\1\\end{pmatrix}", "marks": 3, "web": LINE},
      {"l": "d", "q": "When $k=3$ and $m\\neq3$, explain why the planes have no common point, and show that no two of them are parallel. Describe the arrangement.", "t": "self", "marks": 3,
       "show": "Any common point would satisfy $2x+3y+4z=3$ (from $\\Pi_1+\\Pi_2$) and $2x+3y+4z=m\\neq3$: impossible. The normals $(1,1,1)$, $(1,2,3)$ and $(2,3,4)$ are not multiples of each other, so no two planes are parallel. $\\Pi_3$ is parallel to the line $\\Pi_1\\cap\\Pi_2$ but does not contain it: the planes form a triangular prism."},
      {"l": "e", "q": "Find the point of intersection when $k=4$ and $m=3$.", "t": "point3", "a": "(0,1,0)", "show": "(0,\\ 1,\\ 0)", "marks": 2, "web": PT}]}]}
 ]},
# ================================================================ H12
{
 "id": "H12", "file": "booklets/H12-bayes-continuous.js", "pdf": "pdfs/AA-HL-H12-bayes-theorem-and-continuous-random-variables.pdf",
 "name": "Bayes’ theorem and continuous random variables",
 "keys": ["x2", "pow", "sqrt", "frac", "cbrt", "ln", "exp", "pi", "br", "pm"],
 "sections": [
  {"id": "bayes", "tab": "Bayes’ theorem", "title": "Bayes’ theorem",
   "note": {"text": "From the formula booklet: $P(B\\mid A)=\\dfrac{P(B)P(A\\mid B)}{P(A)}$, where $P(A)=P(B)P(A\\mid B)$ $+\\,P(B')P(A\\mid B')$, extended to three events $B_1$, $B_2$, $B_3$. "
                    "A tree diagram is usually the clearest method."},
   "examples": [{"q": "Box $X$ is chosen with probability 0.4 and box $Y$ with probability 0.6. 10% of the pens in $X$ and 5% of those in $Y$ are broken. A broken pen is found. Find the probability it came from $X$.",
     "rows": [["P(X\\cap\\text{broken})=0.4\\times0.1=0.04", "the branch you want"],
              ["P(\\text{broken})=0.04+0.6\\times0.05=0.07", "add every branch that ends in “broken”"],
              ["P(X\\mid\\text{broken})=\\dfrac{0.04}{0.07}=\\tfrac47", ""]]}],
   "qs": [
    {"stem": "Machine $A$ makes 60% of a factory’s components and machine $B$ makes the rest. 3% of $A$’s components and 3.5% of $B$’s components are faulty. A component is chosen at random and is faulty.",
     "calc": False, "hint": "$P(A\\cap F)=0.6\\times0.03$ and $P(F)=0.6\\times0.03+0.4\\times0.035$.",
     "parts": [{"l": "", "q": "Find the probability that it was made by machine $A$.", "t": "num", "a": "9/16", "show": "\\dfrac{0.018}{0.032}=\\tfrac{9}{16}", "chk": 0.018 / (0.018 + 0.4 * 0.035)}]},
    {"stem": "A student travels to school by bus, by car or on foot, with probabilities 0.5, 0.3 and 0.2. The probabilities that the student is late are 0.2, 0.1 and 0.25 respectively.",
     "calc": False, "hint": "(a) Add the three “late” branches. (b) Divide the bus branch by your answer to (a).",
     "parts": [
      {"l": "a", "q": "Find the probability that the student is late.", "t": "num", "a": "0.18", "show": "0.18", "chk": 0.5 * 0.2 + 0.3 * 0.1 + 0.2 * 0.25},
      {"l": "b", "q": "Given that the student is late, find the probability that they came by bus.", "t": "num", "a": "5/9", "show": "\\tfrac59", "chk": 0.1 / 0.18}]},
    {"stem": "2% of a population have a disease. A test gives a positive result for 95% of people with the disease and for 5% of people without it.", "calc": False,
     "hint": "$P(D\\cap+)=0.02\\times0.95$ and $P(+)=0.02\\times0.95+0.98\\times0.05$.",
     "parts": [
      {"l": "", "q": "Find the probability that a person who tests positive has the disease.", "t": "num", "a": "19/68", "show": "\\tfrac{19}{68}\\approx0.279", "chk": 0.019 / 0.068},
      {"l": "", "q": "Comment on your answer.", "t": "self", "show": "It is low (about 28%), because most positive results come from the large group of people without the disease."}]}]},
  {"id": "discrete", "tab": "Discrete", "title": "Discrete random variables",
   "note": {"text": "From the formula booklet: $\\operatorname{Var}(X)=E\\left(X^2\\right)-[E(X)]^2$; $\\ E(aX+b)=aE(X)+b$; $\\ \\operatorname{Var}(aX+b)=a^2\\operatorname{Var}(X)$."},
   "examples": [{"q": "$X$ takes the values 0, 1 and 2 with probabilities 0.5, 0.3 and 0.2. Find $\\operatorname{Var}(X)$ and $\\operatorname{Var}(3X-1)$.",
     "rows": [["E(X)=0.3+0.4=0.7", ""], ["E\\left(X^2\\right)=0.3+0.8=1.1", ""],
              ["\\operatorname{Var}(X)=1.1-0.49=0.61", "$E\\left(X^2\\right)-[E(X)]^2$"],
              ["\\operatorname{Var}(3X-1)=9\\times0.61=5.49", "the $-1$ makes no difference to the spread"]]}],
   "qs": [
    {"stem": "The random variable $X$ has this distribution. Find", "calc": False,
     "web": "<table class=\"dtab\"><tr><th>$x$</th><td>1</td><td>2</td><td>3</td><td>4</td></tr><tr><th>$P(X=x)$</th><td>0.1</td><td>0.3</td><td>0.3</td><td>0.3</td></tr></table>",
     "hint": "$E(X)=\\sum xP(X=x)$ and $E\\left(X^2\\right)=\\sum x^2P(X=x)$. For (c) and (d), use the formulas with $a=-2$ and $b=5$.",
     "parts": [
      {"l": "a", "q": "$E(X)$", "t": "num", "a": "2.8", "show": "2.8", "chk": 0.1 + 0.6 + 0.9 + 1.2},
      {"l": "b", "q": "$\\operatorname{Var}(X)$", "t": "num", "a": "0.96", "show": "0.96", "chk": (0.1 + 1.2 + 2.7 + 4.8) - 2.8 ** 2},
      {"l": "c", "q": "$E(5-2X)$", "t": "num", "a": "-0.6", "show": "-0.6", "chk": 5 - 2 * 2.8},
      {"l": "d", "q": "$\\operatorname{Var}(5-2X)$", "t": "num", "a": "3.84", "show": "3.84", "chk": 4 * 0.96, "wrong": [{"v": "-1.92", "msg": "Variance can't be negative: $\\operatorname{Var}(aX+b)=a^2\\operatorname{Var}(X)$."}]}]}]},
  {"id": "continuous", "tab": "Continuous", "title": "Continuous random variables",
   "note": {"text": "$\\int f(x)\\,dx=1$ over the domain; $P(a<X<b)=\\int_a^bf(x)\\,dx$; $E(X)=\\int xf(x)\\,dx$; $\\operatorname{Var}(X)=\\int x^2f(x)\\,dx-\\mu^2$. "
                    "Median $m$: $\\int_{-\\infty}^mf(x)\\,dx=\\tfrac12$. Mode: where $f$ is greatest."},
   "examples": [{"q": "$X$ has probability density function $f(x)=kx$ for $0\\leqslant x\\leqslant2$. Find $k$ and the median.",
     "rows": [["\\int_0^2kx\\,dx=2k=1\\;\\Rightarrow\\;k=\\tfrac12", "the total probability is 1"],
              ["\\int_0^m\\tfrac12x\\,dx=\\tfrac{m^2}{4}=\\tfrac12", "half the probability lies below the median"],
              ["m=\\sqrt2", "take the positive root"]]}],
   "qs": [
    {"stem": "$X$ has probability density function $f(x)=kx^2$ for $0\\leqslant x\\leqslant3$, and 0 otherwise.", "calc": False,
     "hint": "(a) $\\int_0^3kx^2\\,dx=9k=1$. (c) $E(X)=\\int_0^3x\\cdot\\tfrac{x^2}{9}\\,dx$. (d) Solve $\\int_0^m\\tfrac{x^2}{9}\\,dx=\\tfrac12$. (e) $f$ is increasing.",
     "parts": [
      {"l": "a", "q": "Find $k$.", "t": "num", "a": "1/9", "show": "\\tfrac19"},
      {"l": "b", "q": "Find $P(X<2)$.", "t": "num", "a": "8/27", "show": "\\tfrac{8}{27}", "chk": 8 / 27},
      {"l": "c", "q": "Find $E(X)$.", "t": "num", "a": "9/4", "show": "\\tfrac94", "chk": 81 / 36},
      {"l": "d", "q": "Find the median.", "t": "num", "a": "3/cbrt(2)", "exact": True, "show": "\\dfrac{3}{\\sqrt[3]2}\\approx2.38", "chk": (27 / 2) ** (1 / 3), "web": "Type a cube root like cbrt(2)."},
      {"l": "e", "q": "State the mode.", "t": "num", "a": "3", "show": "3"}]},
    {"stem": "$X$ has probability density function $f(x)=\\tfrac12\\sin x$ for $0\\leqslant x\\leqslant\\pi$.", "calc": False,
     "hint": "(a) The graph is symmetrical about $x=\\tfrac\\pi2$, where it is greatest. (b) Integrate $\\tfrac12x^2\\sin x$ by parts twice; then $\\operatorname{Var}(X)=E\\left(X^2\\right)-\\left(\\tfrac\\pi2\\right)^2$.",
     "parts": [
      {"l": "a", "q": "Write down $E(X)$, using symmetry.", "t": "num", "a": "pi/2", "exact": True, "show": "\\tfrac\\pi2"},
      {"l": "a", "q": "Write down the mode.", "t": "num", "a": "pi/2", "exact": True, "show": "\\tfrac\\pi2"},
      {"l": "b", "q": "Use integration by parts to show that $E\\left(X^2\\right)=\\dfrac{\\pi^2}{2}-2$.", "t": "self",
       "show": "$\\int_0^\\pi\\tfrac12x^2\\sin x\\,dx=\\tfrac12\\left[-x^2\\cos x\\right]_0^\\pi+\\int_0^\\pi x\\cos x\\,dx=\\tfrac{\\pi^2}{2}+\\left[x\\sin x\\right]_0^\\pi-\\int_0^\\pi\\sin x\\,dx=\\tfrac{\\pi^2}{2}+0-2$."},
      {"l": "b", "q": "Hence find $\\operatorname{Var}(X)$.", "t": "num", "a": "pi^2/4-2", "exact": True, "show": "\\dfrac{\\pi^2}{4}-2\\approx0.467", "chk": pi ** 2 / 2 - 2 - pi ** 2 / 4}]},
    {"stem": "$f(x)=\\tfrac12e^{-x/2}$ for $x\\geqslant0$.", "calc": True,
     "hint": "$P(X>3)=\\int_3^\\infty\\tfrac12e^{-x/2}\\,dx=e^{-1.5}$. For the median, solve $1-e^{-m/2}=\\tfrac12$.",
     "parts": [
      {"l": "", "q": "Find $P(X>3)$.", "t": "num", "a": "e^(-1.5)", "show": "e^{-1.5}\\approx0.223", "chk": exp(-1.5)},
      {"l": "", "q": "Find the exact median.", "t": "num", "a": "2ln(2)", "exact": True, "show": "2\\ln2", "chk": 2 * log(2)}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam style",
   "note": {"text": "Questions 8–9 are Section A (short) and question 10 is Section B (longer). Marks are shown in brackets."},
   "examples": [],
   "qs": [
    {"num": 8, "stem": "Bag $A$ holds 3 red and 2 blue counters; bag $B$ holds 1 red and 3 blue counters. A fair die is rolled: if it shows a six, a counter is taken from bag $A$; otherwise, from bag $B$.",
     "calc": False, "hint": "$P(\\text{red})=\\tfrac16\\cdot\\tfrac35+\\tfrac56\\cdot\\tfrac14$. Then divide the bag $A$ branch by this.",
     "parts": [{"l": "", "q": "Given that the counter is red, find the probability that it came from bag $A$.", "t": "num", "a": "12/37", "show": "P(\\text{red})=\\tfrac{37}{120};\\ \\tfrac{12}{37}", "marks": 5,
                "chk": (1 / 6 * 3 / 5) / (1 / 6 * 3 / 5 + 5 / 6 * 1 / 4)}]},
    {"stem": "$X$ takes the values 0, 1, 2 with probabilities $p$, $0.5$, $0.5-p$, and $\\operatorname{Var}(X)=0.45$.", "calc": False,
     "hint": "$E(X)=1.5-2p$ and $E\\left(X^2\\right)=2.5-4p$. Then $2.5-4p-(1.5-2p)^2=0.45$ gives $20p^2-10p+1=0$. Check both answers give valid probabilities.",
     "parts": [{"l": "", "q": "Find the possible values of $p$.", "t": "list", "a": ["(5+sqrt(5))/20", "(5-sqrt(5))/20"], "show": "p=\\dfrac{5\\pm\\sqrt5}{20}\\ \\text{(both valid)}", "marks": 6,
                "web": "Type both values, separated by a comma.", "chk": [(5 + sqrt(5)) / 20, (5 - sqrt(5)) / 20]}]},
    {"stem": "$f(x)=\\dfrac{3}{32}x(4-x)$ for $0\\leqslant x\\leqslant4$, and 0 otherwise.", "calc": True,
     "hint": "(b) The graph is a parabola symmetrical about $x=2$. (c) $E\\left(X^2\\right)=\\int_0^4x^2f(x)\\,dx=4.8$. (e) Solve $\\int_0^af(x)\\,dx=0.9$: on the TI-Nspire CX use <b>menu → Algebra → Numerical Solve</b>. (f) $\\operatorname{Var}(aX+b)=a^2\\operatorname{Var}(X)$.",
     "parts": [
      {"l": "a", "q": "Show that $f$ is a probability density function.", "t": "self", "marks": 2, "show": "$f(x)\\geqslant0$ on $[0,\\ 4]$, and $\\tfrac{3}{32}\\left[2x^2-\\tfrac{x^3}{3}\\right]_0^4=\\tfrac{3}{32}\\left(32-\\tfrac{64}{3}\\right)=1$."},
      {"l": "b", "q": "Write down the mode.", "t": "num", "a": "2", "show": "2", "marks": 1},
      {"l": "b", "q": "Write down $E(X)$.", "t": "num", "a": "2", "show": "2", "marks": 1},
      {"l": "c", "q": "Find $\\operatorname{Var}(X)$.", "t": "num", "a": "0.8", "show": "0.8", "marks": 3, "chk": 3 / 32 * (4 ** 5 / 4 - 4 ** 5 / 5) - 4},
      {"l": "d", "q": "Find $P(1<X<3)$.", "t": "num", "a": "0.6875", "show": "0.6875", "marks": 2, "chk": Fcdf(3) - Fcdf(1)},
      {"l": "e", "q": "Find $a$ such that $P(X<a)=0.9$.", "t": "num", "a": repr(H12Q10e), "show": "3.22", "marks": 2},
      {"l": "f", "q": "Find $\\operatorname{Var}(3X+2)$.", "t": "num", "a": "7.2", "show": "7.2", "marks": 1, "chk": 9 * 0.8}]}]}
 ]},
]
