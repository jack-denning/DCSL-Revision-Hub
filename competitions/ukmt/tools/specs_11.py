from math import cos, pi, sin, sqrt
from common import EX, challenge, fig, mcq, num, one, parts, poly_area as A, section

HX = [(cos(pi * k / 3), sin(pi * k / 3)) for k in range(6)]
QD = [(0, 0), (8, .8), (6.4, 5.6), (1.4, 4.4)]
MD = [((QD[i - 1][0] + QD[i][0]) / 2, (QD[i - 1][1] + QD[i][1]) / 2) for i in range(4)]
pic = lambda q, *a: {**q, "fig": fig(*a)}

BOOKLETS = [{
 "id": "11", "file": "booklets/11-area.js", "pdf": "", "name": "Area", "keys": ["x2", "sqrt", "frac", "br"],
 "sections": [
  section("triangles", "Triangles", "Triangles: same base, same height",
    "Area of a triangle $=\\tfrac12\\times\\text{base}\\times\\text{height}$. "
    "Sliding the top corner parallel to the base doesn't change the area. "
    "Triangles with the same height have areas in the same ratio as their bases. "
    "A line from a corner to the middle of the opposite side cuts a triangle in half.",
    ("In triangle $ABC$, the point $D$ is on $BC$ with $BD:DC=2:3$. The area of $ABC$ is 40. Find the area of $ABD$.", [("ABD:ADC=2:3", "same height, so use the bases"), ("\\tfrac25\\times40=16", "")]),
    pic(one("The rectangle has area 40. Find the area of the shaded triangle.", 20, "20", "What are the base and height of the triangle, compared with the rectangle?", 40 * A([(0, 0), (8, 0), (2.7, 5)]) / 40), "rect_tri", "A rectangle with a shaded triangle on its base and its top corner on the opposite side", 270),
    pic(parts("The triangle joins a corner of the square to the midpoints of two sides. The square has side 8.", "Find the areas of the three unshaded triangles.",
          num("a", "Find the shaded area.", 24, "64-16-16-8=24", A([(0, 0), (8, 4), (4, 8)])), num("b", "What fraction of the square is shaded?", "3/8", "\\tfrac38", A([(0, 0), (8, 4), (4, 8)]) / 64)), "corner_tri", "A square of side 8 with a shaded triangle joining a corner to the midpoints of two sides", 210),
    pic(parts("Triangle $ABC$ has area 60. $D$ is on $BC$ with $BD:DC=1:2$. $E$ is the midpoint of $AD$. Find the area of triangle", "Start with triangle $ABD$. Which triangles share a height?",
          num("a", "$ABD$", 20, "20", 60 * A([(0, 0), (3, 0), (3.6, 5.4)]) / A([(0, 0), (9, 0), (3.6, 5.4)])), num("b", "$BDE$", 10, "10", 60 * A([(0, 0), (3, 0), (3.3, 2.7)]) / 24.3), num("c", "$AEC$", 20, "20", 60 * A([(3.6, 5.4), (3.3, 2.7), (9, 0)]) / 24.3)), "ceva", "Triangle ABC with D on BC and E the midpoint of AD, joined to B and C", 310),
    pic(one("A rectangle is cut into four smaller rectangles. Three of their areas are shown. Find the fourth area.", 15, "15", "Compare the top two rectangles: they have the same height, so their widths are in the ratio 6 : 9.", 9 * 10 / 6), "four_rects", "A rectangle cut into four: 6 and 9 on top, 10 and an unknown area below", 270)),
  section("subtract", "Whole minus parts", "Whole minus parts",
    "If a shape is awkward, draw a rectangle round it and take the corners away. "
    "You can slide pieces together to close a gap. "
    "When two shapes overlap: total covered = first + second − overlap.",
    ("Find the area of the shaded square." + fig("tilted", "A shaded tilted square inside a square; each side is split into 1 and 3", 190), [("4\\times4=16", "the whole square"), ("4\\times\\tfrac12\\times1\\times3=6", "the four corner triangles"), ("16-6=10", "")]),
    parts("A picture measures 20 cm by 30 cm. It has a frame 5 cm wide all the way round.", "The frame adds 5 cm on both sides.",
          num("a", "Find the area of the frame, in cm².", 600, "30\\times40-20\\times30=600", 30 * 40 - 600), num("b", "What percentage of the whole area is frame?", 50, "50\\%", 100 * 600 / 1200)),
    pic(parts("Squares of area 36 and 25 overlap. The overlap has area 8.", "Take the overlap away from each square.",
          num("a", "Find the total shaded area.", 45, "28+17=45", 36 + 25 - 2 * 8), num("b", "The overlap changes size. Find the difference between the two shaded areas now.", 11, "36-25=11", (36 - 5) - (25 - 5), hint="Call the overlap $x$. What happens to $x$ when you subtract?")), "overlap_sq", "Two overlapping squares, shaded except where they overlap", 250),
    pic(one("A garden measures 12 m by 8 m. Two straight paths, each 2 m wide, cross it as shown. Find the shaded area, in m².", 60, "10\\times6=60", "Slide the four shaded pieces together. What rectangle do they make?", 96 - 24 - 16 + 4), "paths", "A 12 m by 8 m rectangle crossed by a horizontal and a vertical path", 300),
    pic(one("The grid squares have side 1. Find the shaded area.", 17, "25-4\\times2=17", "Draw a square round the shape and find the four corner triangles.", A([(0, 1), (4, 0), (5, 4), (1, 5)])), "grid_quad", "A tilted quadrilateral on a 5 by 5 grid", 200)),
  section("scaling", "Scaling", "Scaling: length and area",
    "If lengths are multiplied by $k$, areas are multiplied by $k^2$. "
    "Going back from areas to lengths, take the square root. "
    "Cut a shape into identical small triangles and count them. "
    "A regular hexagon is made of 6 equilateral triangles.",
    ("Two equilateral triangles have sides 1 and 4. How many of the small ones fit in the large one?", [("4\\div1=4", "length scale factor"), ("4^2=16", "area scale factor")]),
    parts("", "Find the length scale factor first. Square it for areas.",
          num("a", "Two similar shapes have lengths in the ratio 2 : 3. The smaller has area 20. Find the area of the larger.", 45, "20\\times\\tfrac94=45", 20 * (3 / 2) ** 2),
          num("b", "A square has 16 times the area of another square. How many times longer are its sides?", 4, "4", sqrt(16)),
          num("c", "The sides of a square are increased by 20%. By what percentage does its area increase?", 44, "1.2^2=1.44", (1.2 ** 2 - 1) * 100)),
    pic(one("A line joins the midpoints of two sides of a triangle. The shaded part has area 27. Find the area of the whole triangle.", 36, "27\\div\\tfrac34=36", "The small triangle at the top is similar to the whole one. What fraction of the whole is it?", 27 * A([(0, 0), (8, 0), (5, 6)]) / A([(0, 0), (8, 0), (6.5, 3), (2.5, 3)])), "half_line", "A triangle with a line joining the midpoints of two sides; the lower part is shaded", 260),
    parts("An equilateral triangle has side 5.", "Cut it into equilateral triangles of side 1.",
          num("a", "How many equilateral triangles of side 1 does it contain, with no gaps or overlaps?", 25, "25", sum(range(1, 10, 2))), num("b", "A triangle of side 1 is cut off each corner. What fraction of the original triangle is left?", "22/25", "\\tfrac{22}{25}", 1 - 3 / 25)),
    pic(one("The regular hexagon has area 24. Find the area of the shaded triangle.", 12, "12", "Join the centre to all six corners. Compare the pieces inside and outside the shaded triangle.", 24 * A(HX[::2]) / A(HX)), "hexagon", "A regular hexagon with a shaded triangle joining alternate corners", 200)),
  section("algebra", "Area with algebra", "Area with algebra",
    "Call a length $x$ and write the other lengths using $x$. "
    "Identical pieces that line up give you an equation. "
    "You may be able to find the area without finding every side.",
    ("A rectangle is twice as long as it is wide. Its area is 72. Find its width.", [("w\\times2w=72", "call the width $w$"), ("w^2=36", ""), ("w=6", "")]),
    one("A square is cut into four identical rectangles by three parallel cuts. Each rectangle has perimeter 30. Find the area of the square.", 144, "12^2=144", "Call the side of the square $4x$. What are the sides of each rectangle?", (30 / 2.5) ** 2),
    one("A rectangle keeps the same area if its width goes up by 2 and its length goes down by 3. It also keeps the same area if its width goes down by 2 and its length goes up by 6. Find its area.", 72, "6\\times12=72", "Call the width $w$ and the length $l$. Expand $(w+2)(l-3)=wl$.",
        next(w * l for w in range(3, 60) for l in range(4, 60) if (w + 2) * (l - 3) == w * l == (w - 2) * (l + 6))),
    pic(one("Seven identical rectangles fit together to make a large rectangle. The large rectangle has perimeter 38. Find its area.", 84, "12\\times7=84", "Four widths match three lengths. So the sides of each small rectangle are $3x$ and $4x$.", (4 * 3) * (3 + 4) * (38 / (2 * (12 + 7))) ** 2), "seven", "A large rectangle made of four upright rectangles above three lying flat", 270)),
  challenge("Diagrams are not always to scale, so don't measure them.",
    pic(mcq("1–15", "Three lines are drawn across a square: both diagonals, and a line through the middle, parallel to two of the sides. What fraction of the square is shaded?", ["1/6", "1/8", "1/10", "1/12", "1/16"], "B", "\\text{B}\\quad\\tfrac18", "What fraction of the square is each of the four large triangles?", A([(4, 4), (4, 0), (8, 0)]) / 64, 1 / 8), "diag_mid", "A square with both diagonals and a vertical middle line; one small triangle is shaded", 200),
    mcq("1–15", "Every side of a photograph is made 50% longer. By what percentage does its area increase?", ["50%", "75%", "100%", "125%", "225%"], "D", "\\text{D}\\quad 125\\%", "Try a photograph that measures 2 by 2.", (1.5 ** 2 - 1) * 100, 125),
    pic(mcq("16–20", "The midpoints of the sides of a quadrilateral are joined, as shown. The quadrilateral has area 30. What is the area of the shaded shape?", ["10", "12", "15", "20", "it depends on the quadrilateral"], "C", "\\text{C}\\quad 15", "Draw a diagonal. What fraction of each half is cut off at its corner?", 30 * A(MD) / A(QD), 15), "midpoints", "A quadrilateral with its midpoints joined to make a shaded shape inside", 270),
    pic(mcq("16–20", "The diagonals of a trapezium divide it into four triangles. The two shaded triangles touch the parallel sides and have areas 8 and 18. What is the area of the trapezium?", ["26", "38", "44", "50", "52"], "D", "\\text{D}\\quad 50", "The shaded triangles are similar. What is the ratio of their lengths? Then compare triangles with the same height.", 18 * A([(0, 0), (9, 0), (7, 5), (1, 5)]) / A([(0, 0), (9, 0), (4.2, 3)]), 50), "trapezium", "A trapezium with both diagonals; the triangles on the parallel sides are shaded, with areas 8 and 18", 300),
    pic(mcq("21–25", "A point inside an equilateral triangle is 1, 2 and 3 units from the three sides. What is the area of the triangle?", ["6√3", "9√3", "18", "12√3", "36"], "D", "\\text{D}\\quad 12\\sqrt3", "Join the point to the three corners. What do the three triangles add up to, compared with the whole?", 6 * 6 / sqrt(3), 12 * sqrt(3)), "viviani", "An equilateral triangle with an inside point and perpendicular lines of length 1, 2 and 3 to the sides", 240),
    pic(mcq("21–25", "Each corner of a square is joined to the midpoint of a side, as shown. What fraction of the square is shaded?", ["1/4", "1/5", "1/6", "1/8", "1/9"], "B", "\\text{B}\\quad\\tfrac15", "Move the four small triangles to make squares the same size as the shaded one.", A([(4, 2), (8, 4), (6, 8), (2, 6)]) / 100, 1 / 5), "pinwheel", "A square with four lines from its corners to midpoints of sides, making a shaded square in the middle", 210)),
 ]}]
