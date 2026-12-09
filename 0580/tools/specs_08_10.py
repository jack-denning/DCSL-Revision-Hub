r"""0580 Extended booklets 8-10 (Algebra), from the department's revision PDFs."""
from math import sqrt
from common import (choice, LIST, TOP, FULLY, ONEFRAC, ONEFRAC_MSG, COMPSQ, COMPSQ_MSG, EXPANDED, EXP_MSG, fact)

EXPD = {"form": {"re": EXPANDED, "msg": EXP_MSG}}
FAC = {"form": fact()}
ONE = {"form": {"re": ONEFRAC, "msg": ONEFRAC_MSG}}
CSQ = {"form": {"re": COMPSQ, "msg": COMPSQ_MSG}}
XY = {"vars": ["x", "y"]}


def q2(*roots, exact=False):
    return {"t": "list", "a": list(roots), "exact": exact}


BOOKLETS = [
# ================================================================ 8
{
 "id": "8", "file": "booklets/08-algebraic-manipulation.js", "pdf": "pdfs/0580-08-algebraic-manipulation.pdf", "name": "Algebraic manipulation",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "ge"],
 "sections": [
  {"id": "substitution", "tab": "Substitution", "title": "Substitution and simplifying",
   "note": {"text": "Put negative values in brackets when substituting: if $b=-2$, then $b^2=(-2)^2=4$. To simplify, collect like terms: $x^2$ terms, $xy$ terms and numbers are each collected separately."},
   "examples": [{"q": "Find the value of $p^2-3pq$ when $p=-4$ and $q=2$.",
     "rows": [["(-4)^2-3(-4)(2)", "negatives in brackets"], ["=16+24=40", ""]]}],
   "qs": [
    {"stem": "$a=3$, $b=-2$ and $c=0.5$. Find the value of", "calc": False, "hint": "Replace each letter with its value in brackets, then use the order of operations.",
     "parts": [
      {"l": "a", "q": "$2a-3b$", "t": "num", "a": "12", "show": "12"},
      {"l": "b", "q": "$a^2b$", "t": "num", "a": "-18", "show": "-18"},
      {"l": "c", "q": "$\\dfrac{(a-b)^2}{c}$", "t": "num", "a": "50", "show": "50"},
      {"l": "d", "q": "$b^3-4ac$", "t": "num", "a": "-14", "show": "-14"}]},
    {"stem": None, "calc": False, "hint": "Collect the $x^2$ terms, the $xy$ terms and the numbers separately.",
     "parts": [{"l": "", "q": "Simplify $4x^2-2xy+7-x^2+5xy-3$.", "t": "expr", "a": "3x^2+3xy+4", **XY, **EXPD, "show": "3x^2+3xy+4"}]}]},
  {"id": "expanding", "tab": "Expanding", "title": "Expanding brackets",
   "note": {"text": "Multiply every term in one bracket by every term in the other. For three brackets, expand two first, then multiply by the third."},
   "examples": [{"q": "Expand and simplify $(x+2)(x-1)(x+4)$.",
     "rows": [["(x+2)(x-1)=x^2+x-2", "two brackets first"], ["(x^2+x-2)(x+4)=x^3+4x^2+x^2+4x-2x-8", "every term times every term"], ["=x^3+5x^2+2x-8", "collect like terms"]]}],
   "qs": [
    {"stem": "Expand and simplify", "calc": False, "web": "Type it like x^2 + 2x - 15.", "hint": "Each term in the first bracket multiplies each term in the second. $(2x-3)^2$ means $(2x-3)(2x-3)$.",
     "parts": [
      {"l": "a", "q": "$3x(2x-4y)$", "t": "expr", "a": "6x^2-12xy", **XY, **EXPD, "show": "6x^2-12xy"},
      {"l": "b", "q": "$(x+5)(x-3)$", "t": "expr", "a": "x^2+2x-15", **EXPD, "show": "x^2+2x-15"},
      {"l": "c", "q": "$(3x+y)(x-4y)$", "t": "expr", "a": "3x^2-11xy-4y^2", **XY, **EXPD, "show": "3x^2-11xy-4y^2"},
      {"l": "d", "q": "$(2x-3)^2$", "t": "expr", "a": "4x^2-12x+9", **EXPD, "show": "4x^2-12x+9"},
      {"l": "e", "q": "$(x-1)(x+2)(x+3)$", "t": "expr", "a": "x^3+4x^2+x-6", **EXPD, "show": "x^3+4x^2+x-6"},
      {"l": "f", "q": "$(2x+1)(x-2)(x+4)$", "t": "expr", "a": "2x^3+5x^2-14x-8", **EXPD, "show": "2x^3+5x^2-14x-8"}]}]},
  {"id": "factorising", "tab": "Factorising", "title": "Factorising",
   "note": {"text": "Always take out a common factor first. Difference of two squares: $a^2x^2-b^2y^2=(ax-by)(ax+by)$. Group in pairs for four terms. "
                    "To complete the square: $x^2+bx+c=\\left(x+\\tfrac b2\\right)^2-\\left(\\tfrac b2\\right)^2+c$."},
   "examples": [{"q": "Factorise $6x^2+x-2$.",
     "rows": [["6\\times(-2)=-12:\\ \\text{numbers }4\\text{ and }-3", "multiply to $-12$, add to 1"], ["6x^2+4x-3x-2=2x(3x+2)-(3x+2)", "split the middle term, group in pairs"], ["=(2x-1)(3x+2)", ""]]},
    {"q": "Write $x^2-10x+4$ in the form $(x+p)^2+q$.",
     "rows": [["(x-5)^2=x^2-10x+25", "half of $-10$ is $-5$"], ["x^2-10x+4=(x-5)^2-25+4=(x-5)^2-21", ""]]}],
   "qs": [
    {"stem": "Factorise fully.", "calc": False, "web": "Type it like (x-4)(x+3).", "hint": "Common factor first. Then look for a difference of two squares, or two numbers that multiply to $ac$ and add to $b$.",
     "parts": [
      {"l": "a", "q": "$9x^2+15xy$", "t": "expr", "a": "3x(3x+5y)", **XY, **FAC, "show": "3x(3x+5y)"},
      {"l": "b", "q": "$ax+bx+3ay+3by$", "t": "expr", "a": "(a+b)(x+3y)", "vars": ["a", "b", "x", "y"], **FAC, "show": "(a+b)(x+3y)", "hint": "Group: $x(a+b)+3y(a+b)$."},
      {"l": "c", "q": "$4x^2-25y^2$", "t": "expr", "a": "(2x-5y)(2x+5y)", **XY, **FAC, "show": "(2x-5y)(2x+5y)"},
      {"l": "d", "q": "$x^2+10x+25$", "t": "expr", "a": "(x+5)^2", **FAC, "show": "(x+5)^2"},
      {"l": "e", "q": "$x^2-x-12$", "t": "expr", "a": "(x-4)(x+3)", **FAC, "show": "(x-4)(x+3)"},
      {"l": "f", "q": "$2x^2+7x-15$", "t": "expr", "a": "(2x-3)(x+5)", **FAC, "show": "(2x-3)(x+5)"},
      {"l": "g", "q": "$6x^2-13x+6$", "t": "expr", "a": "(2x-3)(3x-2)", **FAC, "show": "(2x-3)(3x-2)"},
      {"l": "h", "q": "$x^3-9x$", "t": "expr", "a": "x(x-3)(x+3)", **FAC, "show": "x(x-3)(x+3)", "hint": "Take out $x$, then $x^2-9$ is a difference of two squares."},
      {"l": "i", "q": "$2x^3+2x^2-12x$", "t": "expr", "a": "2x(x+3)(x-2)", **FAC, "show": "2x(x+3)(x-2)"}]},
    {"stem": "Write in the form $a(x+p)^2+q$.", "calc": False, "web": "Type it like (x+4)^2 - 13.", "hint": "Halve the coefficient of $x$ to get $p$, then subtract $p^2$. For (c), take out the 2 from the $x$ terms first.",
     "parts": [
      {"l": "a", "q": "$x^2+8x+3$", "t": "expr", "a": "(x+4)^2-13", **CSQ, "show": "(x+4)^2-13"},
      {"l": "b", "q": "$x^2-5x+2$", "t": "expr", "a": "(x-5/2)^2-17/4", **CSQ, "show": "\\left(x-\\tfrac52\\right)^2-\\tfrac{17}4"},
      {"l": "c", "q": "$2x^2-12x+7$", "t": "expr", "a": "2(x-3)^2-11", **CSQ, "show": "2(x-3)^2-11", "hint": "$2(x^2-6x)+7=2[(x-3)^2-9]+7$."}]}]},
  {"id": "fractions", "tab": "Algebraic fractions", "title": "Algebraic fractions",
   "note": {"text": "Factorise first, then cancel common factors. Add or subtract over a common denominator. To divide, multiply by the reciprocal."},
   "examples": [{"q": "Write $\\dfrac{2}{x}+\\dfrac{3}{x+1}$ as a single fraction.",
     "rows": [["\\dfrac{2(x+1)}{x(x+1)}+\\dfrac{3x}{x(x+1)}", "common denominator $x(x+1)$"], ["=\\dfrac{5x+2}{x(x+1)}", "add the tops"]]}],
   "qs": [
    {"stem": "Write as a single fraction in its simplest form.", "calc": False, "web": "Type it like (5x-12)/6, using brackets round the top and the bottom.",
     "hint": "Find a common denominator, rewrite each fraction over it, then add or subtract the tops. To divide, multiply by the reciprocal.",
     "parts": [
      {"l": "a", "q": "$\\dfrac x3+\\dfrac{x-4}{2}$", "t": "expr", "a": "(5x-12)/6", **ONE, "show": "\\dfrac{5x-12}{6}"},
      {"l": "b", "q": "$\\dfrac{2x}{3}-\\dfrac{3(x-5)}{2}$", "t": "expr", "a": "(45-5x)/6", **ONE, "show": "\\dfrac{45-5x}{6}"},
      {"l": "c", "q": "$\\dfrac{3a}{4}\\div\\dfrac{9a}{10}$", "t": "num", "a": "5/6", "show": "\\tfrac56"},
      {"l": "d", "q": "$\\dfrac{1}{x-2}+\\dfrac{x+1}{x-3}$", "t": "expr", "a": "(x^2-5)/((x-2)(x-3))", **ONE, "show": "\\dfrac{x^2-5}{(x-2)(x-3)}"},
      {"l": "e", "q": "$\\dfrac{3}{x+1}-\\dfrac2x$", "t": "expr", "a": "(x-2)/(x(x+1))", **ONE, "show": "\\dfrac{x-2}{x(x+1)}"}]},
    {"stem": "Simplify", "calc": False, "hint": "Factorise the top and the bottom fully, then cancel the bracket they share.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{x^2-2x}{x^2-5x+6}$", "t": "expr", "a": "x/(x-3)", **ONE, "show": "\\dfrac{x}{x-3}"},
      {"l": "b", "q": "$\\dfrac{x^2-9}{2x^2+5x-3}$", "t": "expr", "a": "(x-3)/(2x-1)", **ONE, "show": "\\dfrac{x-3}{2x-1}"},
      {"l": "c", "q": "$\\dfrac{4x^2-1}{6x^2+3x}$", "t": "expr", "a": "(2x-1)/(3x)", **ONE, "show": "\\dfrac{2x-1}{3x}"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": None, "calc": False, "hint": "(a) Expand two brackets first. (b) Take out 3, then use the difference of two squares.",
     "parts": [
      {"l": "a", "q": "Expand and simplify $(x+3)(x-2)(2x-1)$.", "t": "expr", "a": "2x^3+x^2-13x+6", **EXPD, "show": "2x^3+x^2-13x+6", "marks": 3},
      {"l": "b", "q": "Factorise fully $3x^2-12$.", "t": "expr", "a": "3(x-2)(x+2)", **FAC, "show": "3(x-2)(x+2)", "marks": 2}]},
    {"stem": None, "calc": False, "hint": "Factorise: $2x^2+x-3=(2x+3)(x-1)$ and $x^2-1=(x-1)(x+1)$. Then multiply by the reciprocal and cancel.",
     "parts": [{"l": "", "q": "Simplify $\\dfrac{2x^2+x-3}{x^2-1}\\div\\dfrac{2x+3}{x+1}$.", "t": "num", "a": "1", "show": "\\dfrac{(2x+3)(x-1)}{(x-1)(x+1)}\\times\\dfrac{x+1}{2x+3}=1", "marks": 4}]},
    {"stem": None, "calc": False, "hint": "Common denominator $(x+3)(x-1)$. Take care subtracting: $2(x-1)-(x+3)$.",
     "parts": [{"l": "", "q": "Write $\\dfrac{2}{x+3}-\\dfrac{1}{x-1}$ as a single fraction in its simplest form.", "t": "expr", "a": "(x-5)/((x+3)(x-1))", **ONE, "show": "\\dfrac{x-5}{(x+3)(x-1)}", "marks": 3}]},
    {"stem": None, "calc": False, "hint": "Half of $-6$ is $-3$: $(x-3)^2=x^2-6x+9$. A square is never negative.",
     "parts": [
      {"l": "a", "q": "Write $x^2-6x+14$ in the form $(x-a)^2+b$.", "t": "expr", "a": "(x-3)^2+5", **CSQ, "show": "(x-3)^2+5", "marks": 2},
      {"l": "b", "q": "Hence explain why $x^2-6x+14>0$ for all values of $x$.", "t": "self", "marks": 1, "show": "$(x-3)^2\\geqslant0$, so $(x-3)^2+5\\geqslant5$: the expression is always at least 5, so it is positive."},
      {"l": "c", "q": "Write down the minimum value of $x^2-6x+14$ and the value of $x$ where it occurs.", "t": "fill", "pieces": [{"tex": "\\text{minimum}="}, {"s": 0}, {"tex": "\\quad\\text{at }x="}, {"s": 1}],
       "slots": [{"a": "5"}, {"a": "3"}], "show": "5,\\text{ at }x=3", "marks": 2}]},
    {"stem": None, "calc": False, "hint": "Write the two consecutive odd numbers as $2n-1$ and $2n+1$, and multiply.",
     "parts": [{"l": "", "q": "Show that the product of two consecutive odd numbers is always one less than a multiple of 4.", "t": "self", "marks": 3,
                "show": "$(2n-1)(2n+1)=4n^2-1$. $4n^2$ is a multiple of 4, so the product is one less than a multiple of 4."}]}]}]},
# ================================================================ 9
{
 "id": "9", "file": "booklets/09-linear-equations-and-formulas.js", "pdf": "pdfs/0580-09-linear-equations-and-formulas.pdf", "name": "Linear equations and formulas",
 "keys": ["x2", "pow", "sqrt", "frac", "pi", "br", "pm"],
 "sections": [
  {"id": "linear", "tab": "Linear equations", "title": "Linear equations",
   "note": {"text": "Do the same to both sides. Clear fractions by multiplying every term by the common denominator. Expand brackets, then collect the $x$ terms on one side."},
   "examples": [{"q": "Solve $\\dfrac{x+1}{2}-\\dfrac{x-2}{5}=2$.",
     "rows": [["5(x+1)-2(x-2)=20", "multiply every term by 10"], ["5x+5-2x+4=20", "take care with $-2\\times-2$"], ["3x=11,\\quad x=\\tfrac{11}3", ""]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "web": "Type a fraction like -16/5 if you need one.", "hint": "Expand brackets, multiply out any fractions, then collect $x$ terms on one side and numbers on the other.",
     "parts": [
      {"l": "a", "q": "$3x+4=10$", "t": "num", "a": "2", "show": "x=2"},
      {"l": "b", "q": "$5-2x=3(x+7)$", "t": "num", "a": "-16/5", "show": "x=-\\tfrac{16}5"},
      {"l": "c", "q": "$\\dfrac{x+3}{4}=2x-1$", "t": "num", "a": "1", "show": "x=1"},
      {"l": "d", "q": "$\\dfrac{2x-1}{3}-\\dfrac{x+2}{4}=1$", "t": "num", "a": "22/5", "show": "x=\\tfrac{22}5", "hint": "Multiply every term by 12: $4(2x-1)-3(x+2)=12$."}]},
    {"stem": "The angles of a triangle are $x^\\circ$, $(2x+10)^\\circ$ and $(3x-40)^\\circ$.", "calc": False, "hint": "The angles of a triangle add up to $180^\\circ$.",
     "parts": [{"l": "", "q": "Form and solve an equation to find $x$.", "t": "num", "a": "35", "show": "6x-30=180,\\ x=35"}]},
    {"stem": None, "calc": False, "hint": "The next even number after $2n$ is $2n+2$.", "web": "Type it like 4n^2 + 4n.",
     "parts": [{"l": "", "q": "Write an expression for the product of two consecutive even numbers, where the smaller is $2n$. Expand your answer.", "t": "expr", "a": "4n^2+4n", "vars": ["n"], **EXPD, "show": "2n(2n+2)=4n^2+4n"}]}]},
  {"id": "fractional", "tab": "Fractional equations", "title": "Fractional equations",
   "note": {"text": "Multiply both sides by every denominator. If you get a quadratic, rearrange it to $=0$ and solve. Check that your answers do not make a denominator zero."},
   "examples": [{"q": "Solve $\\dfrac{4}{x}=x-3$.",
     "rows": [["4=x(x-3)", "multiply both sides by $x$"], ["x^2-3x-4=0\\;\\Rightarrow\\;(x-4)(x+1)=0", ""], ["x=4\\text{ or }x=-1", "neither makes the denominator zero"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "web": LIST, "hint": "Multiply every term by all the denominators. In (b) and (c) you get a quadratic: rearrange to $=0$ and factorise.",
     "parts": [
      {"l": "a", "q": "$\\dfrac{x}{3x-2}=2$", "t": "num", "a": "4/5", "show": "x=\\tfrac45"},
      {"l": "b", "q": "$\\dfrac3{x+1}+\\dfrac2{x-2}=2$", **q2("0", "7/2"), "show": "x=0,\\ \\tfrac72", "hint": "$3(x-2)+2(x+1)=2(x+1)(x-2)$ gives $2x^2-7x=0$."},
      {"l": "c", "q": "$\\dfrac3{x-1}=\\dfrac x2$", **q2("3", "-2"), "show": "x=3,\\ -2"}]}]},
  {"id": "simultaneous", "tab": "Simultaneous equations", "title": "Simultaneous equations",
   "note": {"text": "Make the coefficients of one variable equal, then add or subtract to eliminate it. Substitute back to find the other variable. Check in the equation you did not use."},
   "examples": [{"q": "Solve $3x+2y=16$ and $x-2y=0$.",
     "rows": [["4x=16,\\quad x=4", "add: the $y$ terms cancel"], ["4-2y=0,\\quad y=2", "substitute back"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "hint": "Multiply one or both equations so that the $x$ or $y$ terms match, then add or subtract.",
     "parts": [
      {"l": "a", "q": "", "eqs": ["2x+y=11", "x-y=1"], "t": "fill", "pieces": [{"tex": "x="}, {"s": 0}, {"tex": "\\quad y="}, {"s": 1}], "slots": [{"a": "4"}, {"a": "3"}], "show": "x=4,\\ y=3"},
      {"l": "b", "q": "", "eqs": ["3x+2y=7", "5x-3y=18"], "t": "fill", "pieces": [{"tex": "x="}, {"s": 0}, {"tex": "\\quad y="}, {"s": 1}], "slots": [{"a": "3"}, {"a": "-1"}], "show": "x=3,\\ y=-1"},
      {"l": "c", "q": "", "eqs": ["4x-3y=1", "6x+5y=49"], "t": "fill", "pieces": [{"tex": "x="}, {"s": 0}, {"tex": "\\quad y="}, {"s": 1}], "slots": [{"a": "4"}, {"a": "5"}], "show": "x=4,\\ y=5"}]},
    {"stem": "3 pens and 2 rulers cost \\$4.10. 5 pens and 3 rulers cost \\$6.65.", "calc": False, "hint": "Let a pen cost $p$ and a ruler $r$: $3p+2r=4.10$ and $5p+3r=6.65$.",
     "parts": [{"l": "", "q": "Find the cost of one pen and of one ruler.", "t": "fill", "pieces": [{"tex": "\\text{pen }\\$"}, {"s": 0}, {"tex": "\\quad\\text{ruler }\\$"}, {"s": 1}],
                "slots": [{"a": "1.00"}, {"a": "0.55"}], "show": "\\text{pen \\$1.00, ruler \\$0.55}"}]}]},
  {"id": "subject", "tab": "Changing the subject", "title": "Changing the subject",
   "note": {"text": "Undo the operations in reverse order. If the subject appears twice, collect those terms on one side and factorise. Undo powers and roots last."},
   "examples": [{"q": "Make $x$ the subject of $y=\\dfrac{2x+1}{x-4}$.",
     "rows": [["y(x-4)=2x+1", "multiply by the denominator"], ["xy-4y=2x+1\\;\\Rightarrow\\;xy-2x=4y+1", "collect the $x$ terms"], ["x(y-2)=4y+1,\\quad x=\\dfrac{4y+1}{y-2}", "factorise, then divide"]]}],
   "qs": [
    {"stem": "Make $x$ the subject.", "calc": False, "web": "Type it like (y+3)/5 or sqrt((A-k)/3).", "hint": "Undo each step in reverse. In (e) and (f), get both $x$ terms on one side, then factorise out $x$.",
     "parts": [
      {"l": "a", "q": "$y=5x-3$", "t": "expr", "a": "(y+3)/5", "vars": ["y"], "show": "x=\\dfrac{y+3}5"},
      {"l": "b", "q": "$p=\\dfrac{2x+q}{r}$", "t": "expr", "a": "(p*r-q)/2", "vars": ["p", "q", "r"], "show": "x=\\dfrac{pr-q}2"},
      {"l": "c", "q": "$A=3x^2+k$", "t": "expr", "a": "sqrt((A-k)/3)", "vars": ["A", "k"], "dom": [4, 9], "show": "x=\\pm\\sqrt{\\dfrac{A-k}3}", "hint": "Subtract $k$, divide by 3, then square-root."},
      {"l": "d", "q": "$T=2\\pi\\sqrt{\\dfrac xg}$", "t": "expr", "a": "g*T^2/(4pi^2)", "vars": ["g", "T"], "dom": [1, 3], "show": "x=\\dfrac{gT^2}{4\\pi^2}", "hint": "Divide by $2\\pi$, then square both sides, then multiply by $g$."},
      {"l": "e", "q": "$ax+b=cx+d$", "t": "expr", "a": "(d-b)/(a-c)", "vars": ["a", "b", "c", "d"], "show": "x=\\dfrac{d-b}{a-c}"},
      {"l": "f", "q": "$y=\\dfrac{x+2}{x-3}$", "t": "expr", "a": "(3y+2)/(y-1)", "vars": ["y"], "show": "x=\\dfrac{3y+2}{y-1}"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": None, "calc": False, "hint": "Combine the left side: $\\dfrac{(x+1)-(x-1)}{(x-1)(x+1)}=\\dfrac{2}{x^2-1}$.", "web": LIST,
     "parts": [{"l": "", "q": "Solve $\\dfrac{1}{x-1}-\\dfrac{1}{x+1}=\\dfrac14$.", **q2("3", "-3"), "show": "\\dfrac2{x^2-1}=\\dfrac14,\\ x^2=9,\\ x=\\pm3", "marks": 4}]},
    {"stem": None, "calc": False, "hint": "Expand: $3x-3a=bx+2$. Collect the $x$ terms, then factorise.",
     "parts": [{"l": "", "q": "Make $x$ the subject of $3(x-a)=bx+2$.", "t": "expr", "a": "(2+3a)/(3-b)", "vars": ["a", "b"], "show": "x=\\dfrac{2+3a}{3-b}", "marks": 3}]},
    {"stem": "Adult tickets cost \\$$x$ and child tickets cost \\$$y$. 2 adult and 3 child tickets cost \\$47. 1 adult and 4 child tickets cost \\$41.", "calc": False,
     "hint": "$2x+3y=47$ and $x+4y=41$. Double the second equation and subtract.",
     "parts": [
      {"l": "a", "q": "Write down two equations and solve them to find $x$ and $y$.", "t": "fill", "pieces": [{"tex": "x="}, {"s": 0}, {"tex": "\\quad y="}, {"s": 1}], "slots": [{"a": "13"}, {"a": "7"}],
       "show": "2x+3y=47,\\ x+4y=41;\\ x=13,\\ y=7", "marks": 4},
      {"l": "b", "q": "Find the cost of 3 adult and 5 child tickets.", "t": "num", "a": "74", "show": "\\$74", "marks": 1}]},
    {"stem": "A rectangle has length $(2x+3)$ cm and width $(x-1)$ cm. Its perimeter is 34 cm.", "calc": False, "hint": "$2(2x+3)+2(x-1)=34$. Solve for $x$, then work out the length and width.",
     "parts": [{"l": "", "q": "Find its area.", "t": "num", "a": "52", "show": "x=5;\\ \\text{area }13\\times4=52\\text{ cm}^2", "marks": 3}]}]}]},
# ================================================================ 10
{
 "id": "10", "file": "booklets/10-quadratic-equations.js", "pdf": "pdfs/0580-10-quadratic-equations.pdf", "name": "Quadratic equations",
 "keys": ["x2", "pow", "sqrt", "frac", "br", "pm"],
 "sections": [
  {"id": "factorising", "tab": "Factorising", "title": "Solving by factorising",
   "note": {"text": "Rearrange to $ax^2+bx+c=0$, factorise, then set each factor equal to zero. Never divide by $x$: you lose the solution $x=0$."},
   "examples": [{"q": "Solve $2x^2+5x=3$.",
     "rows": [["2x^2+5x-3=0", "rearrange to $=0$"], ["(2x-1)(x+3)=0", "factorise"], ["x=\\tfrac12\\text{ or }x=-3", "each factor $=0$"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "web": LIST, "hint": "Get everything on one side, factorise, then make each bracket zero. In (d), take out the common factor $3x$.",
     "parts": [
      {"l": "a", "q": "$x^2-5x+6=0$", **q2("2", "3"), "show": "x=2,\\ 3"},
      {"l": "b", "q": "$x^2+3x=10$", **q2("2", "-5"), "show": "x=2,\\ -5"},
      {"l": "c", "q": "$2x^2-7x+3=0$", **q2("1/2", "3"), "show": "x=\\tfrac12,\\ 3"},
      {"l": "d", "q": "$3x^2=12x$", **q2("0", "4"), "show": "x=0,\\ 4"},
      {"l": "e", "q": "$4x^2-9=0$", **q2("3/2", "-3/2"), "show": "x=\\pm\\tfrac32"}]}]},
  {"id": "square", "tab": "Completing the square", "title": "Completing the square",
   "note": {"text": "$x^2+bx+c=\\left(x+\\tfrac b2\\right)^2-\\left(\\tfrac b2\\right)^2+c$. Then square-root both sides, remembering $\\pm$."},
   "examples": [{"q": "Solve $x^2+4x-1=0$, giving your answers in surd form.",
     "rows": [["(x+2)^2-4-1=0", "complete the square"], ["(x+2)^2=5", ""], ["x+2=\\pm\\sqrt5,\\quad x=-2\\pm\\sqrt5", "remember $\\pm$"]]}],
   "qs": [
    {"stem": None, "calc": False, "hint": "Half of 6 is 3: $(x+3)^2=x^2+6x+9$. Then solve $(x+3)^2=13$.",
     "parts": [
      {"l": "a", "q": "Write $x^2+6x-4$ in the form $(x+p)^2+q$.", "t": "expr", "a": "(x+3)^2-13", **CSQ, "show": "(x+3)^2-13"},
      {"l": "b", "q": "Hence solve $x^2+6x-4=0$, giving your answers in surd form.", **q2("-3+sqrt(13)", "-3-sqrt(13)", exact=True), "show": "x=-3\\pm\\sqrt{13}", "web": "Type it like -3±√13 (± is on the keys)."}]},
    {"stem": None, "calc": False, "hint": "$x^2-4x-1=(x-2)^2-5$.",
     "parts": [{"l": "", "q": "Solve $x^2-4x-1=0$ by completing the square, giving your answers in surd form.", **q2("2+sqrt(5)", "2-sqrt(5)", exact=True), "show": "x=2\\pm\\sqrt5"}]}]},
  {"id": "formula", "tab": "Quadratic formula", "title": "The quadratic formula",
   "note": {"text": "The quadratic formula is given in the List of formulas:", "laws": ["x=\\dfrac{-b\\pm\\sqrt{b^2-4ac}}{2a}"],
            "after": "Rearrange to $ax^2+bx+c=0$ first, and put negative values of $b$ and $c$ in brackets."},
   "examples": [{"q": "Solve $x^2-3x-5=0$, giving your answers to 2 decimal places.",
     "rows": [["x=\\dfrac{3\\pm\\sqrt{(-3)^2-4(1)(-5)}}{2}=\\dfrac{3\\pm\\sqrt{29}}{2}", "$a=1,\\ b=-3,\\ c=-5$"], ["x=4.19\\text{ or }x=-1.19", ""]]}],
   "qs": [
    {"stem": "Solve, giving your answers correct to 2 decimal places.", "calc": True, "web": LIST, "hint": "Write down $a$, $b$ and $c$, then substitute into the formula. Work out $b^2-4ac$ first.",
     "parts": [
      {"l": "a", "q": "$x^2+5x+2=0$", **q2("-0.44", "-4.56"), "show": "x=-0.44,\\ -4.56", "chk": [(-5 + sqrt(17)) / 2, (-5 - sqrt(17)) / 2], "tol": 0.005},
      {"l": "b", "q": "$2x^2-3x-4=0$", **q2("2.35", "-0.85"), "show": "x=2.35,\\ -0.85", "chk": [(3 + sqrt(41)) / 4, (3 - sqrt(41)) / 4], "tol": 0.005},
      {"l": "c", "q": "$3x^2+x-5=0$", **q2("1.14", "-1.47"), "show": "x=1.14,\\ -1.47", "chk": [(-1 + sqrt(61)) / 6, (-1 - sqrt(61)) / 6], "tol": 0.005}]},
    {"stem": None, "calc": False, "hint": "$b^2-4ac=36-8=28=4\\times7$, so $\\sqrt{28}=2\\sqrt7$. Then simplify the fraction.",
     "parts": [{"l": "", "q": "Solve $2x^2-6x+1=0$, giving your answers in the form $\\dfrac{a\\pm\\sqrt b}{c}$.", **q2("(3+sqrt(7))/2", "(3-sqrt(7))/2", exact=True), "show": "x=\\dfrac{3\\pm\\sqrt7}{2}", "web": "Type it like (3±√7)/2."}]}]},
  {"id": "forming", "tab": "Forming equations", "title": "Forming quadratic equations",
   "note": {"text": "Write an expression for the quantity, set up the equation, solve, and reject solutions that do not make sense (such as negative lengths)."},
   "examples": [{"q": "A square has side $(x+2)$ cm and area 49 cm². Find $x$.",
     "rows": [["(x+2)^2=49", ""], ["x+2=7\\text{ or }x+2=-7", ""], ["x=5", "reject $x=-9$: a length can't be negative"]]}],
   "qs": [
    {"stem": "A rectangle has length $(x+4)$ cm, width $(x-1)$ cm and area 36 cm².", "calc": False, "hint": "$(x+4)(x-1)=36$ gives $x^2+3x-40=0$.",
     "parts": [{"l": "", "q": "Find its dimensions.", "t": "fill", "pieces": [{"s": 0}, {"tex": "\\text{ cm by }"}, {"s": 1}, {"tex": "\\text{ cm}"}], "slots": [{"a": "9"}, {"a": "4"}],
                "show": "x^2+3x-40=0,\\ x=5;\\ 9\\text{ cm by }4\\text{ cm}"}]},
    {"stem": "The sides of a right-angled triangle are $x$ cm, $(x+7)$ cm and $(x+8)$ cm, where $(x+8)$ cm is the hypotenuse.", "calc": False,
     "hint": "Pythagoras: $x^2+(x+7)^2=(x+8)^2$. Expand and simplify to a quadratic.",
     "parts": [{"l": "", "q": "Find $x$.", "t": "num", "a": "5", "show": "x^2-2x-15=0,\\ x=5", "wrong": [{"v": "-3", "msg": "A length can't be negative: reject $x=-3$."}]}]}]},
  {"id": "nonlinear", "tab": "Linear and non-linear", "title": "Linear and non-linear simultaneous equations",
   "note": {"text": "Rearrange the linear equation, substitute into the non-linear one and solve the quadratic. Give your answers as pairs."},
   "examples": [{"q": "Solve $y=x+2$ and $y=x^2$.",
     "rows": [["x^2=x+2\\;\\Rightarrow\\;x^2-x-2=0", "substitute"], ["(x-2)(x+1)=0,\\quad x=2\\text{ or }-1", ""], ["(2,\\ 4)\\text{ and }(-1,\\ 1)", "find $y$ for each $x$"]]}],
   "qs": [
    {"stem": "Solve", "calc": False, "web": "Type the solutions as coordinates, e.g. (3, 4), (-4, -3).", "hint": "Substitute the linear equation into the other one, solve the quadratic, then find the matching values.",
     "parts": [
      {"l": "a", "q": "", "eqs": ["y=x+1", "x^2+y^2=25"], "t": "points", "a": ["(3, 4)", "(-4, -3)"], "show": "(3,\\ 4),\\ (-4,\\ -3)"},
      {"l": "b", "q": "", "eqs": ["y=2x-1", "y=x^2-2x+2"], "t": "points", "a": ["(1, 1)", "(3, 5)"], "show": "(1,\\ 1),\\ (3,\\ 5)"},
      {"l": "c", "q": "", "eqs": ["x+y=7", "xy=12"], "t": "points", "a": ["(3, 4)", "(4, 3)"], "show": "(3,\\ 4),\\ (4,\\ 3)"}]}]},
  {"id": "exam", "tab": "Exam style", "title": "Exam-style questions",
   "note": {"text": "Exam-style questions, with marks in brackets. Show your working in the real exam: here you only enter final answers."},
   "examples": [],
   "qs": [
    {"stem": None, "calc": False, "hint": "Two numbers that multiply to $6\\times(-12)=-72$ and add to 1: 9 and $-8$.",
     "parts": [
      {"l": "a", "q": "Factorise $6x^2+x-12$.", "t": "expr", "a": "(3x-4)(2x+3)", **FAC, "show": "(3x-4)(2x+3)", "marks": 2},
      {"l": "b", "q": "Hence solve $6x^2+x-12=0$.", **q2("4/3", "-3/2"), "show": "x=\\tfrac43,\\ -\\tfrac32", "marks": 1, "web": LIST}]},
    {"stem": "A rectangular lawn measures $x$ m by $(x+3)$ m. A path 1 m wide surrounds the lawn. The total area of the lawn and path is 70 m².", "calc": False,
     "hint": "The path adds 1 m on each side, so the outer rectangle is $(x+2)$ by $(x+5)$.",
     "parts": [
      {"l": "a", "q": "Show that $x^2+7x-60=0$.", "t": "self", "marks": 2, "show": "$(x+2)(x+5)=70$, so $x^2+7x+10=70$ and $x^2+7x-60=0$."},
      {"l": "b", "q": "Find the dimensions of the lawn.", "t": "fill", "pieces": [{"s": 0}, {"tex": "\\text{ m by }"}, {"s": 1}, {"tex": "\\text{ m}"}], "slots": [{"a": "5"}, {"a": "8"}],
       "show": "x=5:\\ 5\\text{ m by }8\\text{ m}", "marks": 3}]},
    {"stem": None, "calc": True, "hint": "(a) Multiply every term by $(x+1)(x-2)$. (b) Use the quadratic formula with $a=2$, $b=-9$, $c=1$.",
     "parts": [
      {"l": "a", "q": "Show that $\\dfrac{4}{x+1}+\\dfrac{3}{x-2}=2$ simplifies to $2x^2-9x+1=0$.", "t": "self", "marks": 3,
       "show": "$4(x-2)+3(x+1)=2(x+1)(x-2)$, so $7x-5=2x^2-2x-4$, which gives $2x^2-9x+1=0$."},
      {"l": "b", "q": "Solve $2x^2-9x+1=0$, giving your answers correct to 2 decimal places.", **q2("4.39", "0.11"), "show": "x=4.39,\\ 0.11", "marks": 3, "web": LIST,
       "chk": [(9 + sqrt(73)) / 4, (9 - sqrt(73)) / 4], "tol": 0.005}]},
    {"stem": None, "calc": False, "web": "Type the solutions as coordinates.", "hint": "(a) Substitute $y=2x$: $x^2+4x^2=20$. (b) Substitute $y=3-x$: the $x^2$ terms cancel.",
     "parts": [
      {"l": "a", "q": "Solve the simultaneous equations $x^2+y^2=20$ and $y=2x$.", "t": "points", "a": ["(2, 4)", "(-2, -4)"], "show": "(2,\\ 4),\\ (-2,\\ -4)", "marks": 3},
      {"l": "b", "q": "Solve the simultaneous equations $y=3-x$ and $x^2+xy=6$.", "t": "points", "a": ["(2, 1)"], "show": "(2,\\ 1)", "marks": 3}]},
    {"stem": "A ball is thrown upwards. Its height after $t$ seconds is $h=20t-5t^2$ metres.", "calc": False,
     "hint": "(a) $20t-5t^2=15$ gives $t^2-4t+3=0$. (b) $-5(t^2-4t)=-5[(t-2)^2-4]$.",
     "parts": [
      {"l": "a", "q": "Find the times when the ball is 15 m high.", "t": "list", "letter": "t", "a": ["1", "3"], "show": "t=1\\text{ and }t=3", "marks": 3, "web": "Type both times, separated by a comma."},
      {"l": "b", "q": "By writing $20t-5t^2$ in the form $a-5(t-b)^2$, find the greatest height and when it occurs.", "t": "fill",
       "pieces": [{"tex": "\\text{greatest height}="}, {"s": 0}, {"tex": "\\text{ m at }t="}, {"s": 1}], "slots": [{"a": "20"}, {"a": "2"}], "show": "20-5(t-2)^2;\\ 20\\text{ m at }t=2", "marks": 3}]}]}]},
]
