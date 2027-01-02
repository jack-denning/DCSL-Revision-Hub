r"""Learn, Unit 3: Geometry (SoW Unit 3: SL 3.1, 3.2, 3.3). Degrees only; the ambiguous case of the sine rule and radians come in Unit 10."""
import sys, pathlib
from math import sqrt, pi, sin, cos, tan, asin, acos, atan, degrees as D, radians as R
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from svgfig import Fig, oblique
from learn_dsl import *

S_ = lambda d: sin(R(d))
C_ = lambda d: cos(R(d))
T_ = lambda d: tan(R(d))


def fit(f):
    """The SVG, never stretched to more than 1.3 times its natural size."""
    t = f.svg()
    return t.replace('<svg ', f'<svg style="max-width:{min(360, round(f.size[0] * 1.3))}px" ', 1)


def cen(*p): return (sum(a for a, _ in p) / len(p), sum(b for _, b in p) / len(p))


def tri(A, B, C, names='ABC', sides=(None, None, None), angles=(None, None, None), right=None, scale=40):
    """Triangle with vertex names, side labels (BC, CA, AB) and angle labels at A, B, C; right = index of the right angle."""
    P = [A, B, C]
    f = Fig(min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P), scale)
    f.poly(P)
    c = cen(*P)
    from math import atan2
    for p, n in zip(P, names):
        if n != ' ':
            f.label(p, f'*{n}*', D(atan2(p[1] - c[1], p[0] - c[0])), 13)
    for (i, j), s in zip(((1, 2), (2, 0), (0, 1)), sides):
        if s: f.side(P[i], P[j], s, away=c)
    for i, a in enumerate(angles):
        if a: f.angle(P[i], P[(i + 1) % 3], P[(i + 2) % 3], a)
    if right is not None: f.right(P[right], P[(right + 1) % 3], P[(right + 2) % 3])
    return fit(f)


def solid(pts, edges, dashed=(), names={}, lines=(), labels=(), scale=30):
    """A solid drawn from 3D points (x right, y up, z back). labels: (p, q, text)."""
    q = {k: oblique(v, 35, .5) for k, v in pts.items()}
    f = Fig(min(p[0] for p in q.values()), max(p[0] for p in q.values()), min(p[1] for p in q.values()), max(p[1] for p in q.values()), scale)
    for e in edges: f.line(q[e[0]], q[e[1]])
    for e in dashed: f.line(q[e[0]], q[e[1]], dash=True, w=1.2)
    for e in lines: f.line(q[e[0]], q[e[1]], w=2.4)
    for k, d in names.items(): f.label(q[k], f'*{k}*', d, 13)
    far = {'d': (-4, 50), 'r': (-50, 2), 'l': (50, 2)}   # push each label down, right or left of its line
    for a, b, t, o in labels: f.side(q[a], q[b], t, away=far[o], dist=22 if o != 'd' else 15)
    return fit(f)


def cuboid(w, h, d, ws, hs, ds, diag=True, scale=30):
    p = {'A': (0, 0, 0), 'B': (w, 0, 0), 'C': (w, 0, d), 'D': (0, 0, d), 'E': (0, h, 0), 'F': (w, h, 0), 'G': (w, h, d), 'H': (0, h, d)}
    return solid(p, ['AB', 'BC', 'AE', 'BF', 'CG', 'EF', 'FG', 'GH', 'HE'], ['AD', 'DC', 'DH'] + (['AC'] if diag else []),
                 {'A': 225, 'B': 300, 'C': 340, 'D': 160, 'E': 180, 'F': 300, 'G': 30, 'H': 120}, ['AG'] if diag else [],
                 [('A', 'B', ws, 'd'), ('B', 'C', ds, 'd'), ('C', 'G', hs, 'r')], scale)


def pyramid(a, h, al, scale=30):
    p = {'A': (0, 0, 0), 'B': (a, 0, 0), 'C': (a, 0, a), 'D': (0, 0, a), 'V': (a / 2, h, a / 2), 'M': (a / 2, 0, a / 2)}
    return solid(p, ['AB', 'BC', 'VA', 'VB', 'VC'], ['AD', 'DC', 'VD', 'AC', 'VM'], {'A': 225, 'B': 300, 'C': 0, 'D': 170, 'V': 90, 'M': 300}, [],
                 [('A', 'B', al, 'd')], scale)


def north_path(pts, names, labs, scale=14):
    f = Fig(min(p[0] for p in pts) - 2, max(p[0] for p in pts) + 2, min(p[1] for p in pts) - 2, max(p[1] for p in pts) + 5, scale)
    f.poly(pts, close=False)
    f.line(pts[0], pts[-1], dash=True)
    for p, n, d in zip(pts, names, (200, 30, 300)):
        f.label(p, f'*{n}*', d, 13)
    for p in pts[:-1]: f.north(p, 5)
    f.side(pts[0], pts[1], labs[0], away=pts[2]); f.side(pts[1], pts[2], labs[1], away=pts[0])
    return fit(f)


def brg(p, r, b): return (p[0] + r * S_(b), p[1] + r * C_(b))


B1 = brg((0, 0), 20, 70); C1 = brg(B1, 15, 160)
AC2 = sqrt(81 + 196 - 252 * C_(105)); BAC2 = D(asin(14 * S_(105) / AC2))
SINE = r"\dfrac{a}{\sin A}=\dfrac{b}{\sin B}=\dfrac{c}{\sin C}"
DEG = "Check that your GDC is set to degrees."

UNIT = dict(id='U3', num=3, name='Geometry', area='geo', keys=['x2', 'sqrt', 'frac', 'pi', 'sin', 'cos', 'tan', 'br'], lessons=[

lesson('distance3d', '3D coordinates', 'Distance and midpoint in 3D', 'SL 3.1',
  r"Points in 3D have three coordinates, $(x,\ y,\ z)$. The distance formula is Pythagoras with one more term. To find a midpoint, take the mean of each pair of coordinates.",
  ex(r"$A$ is $(2,\ -3,\ 5)$ and $B$ is $(8,\ 0,\ 3)$. Find $AB$ and the midpoint of $AB$.",
     ("Find the difference in each coordinate.", r"6,\quad3,\quad-2", ""),
     ("Square them, add them and take the square root.", r"AB=\sqrt{6^2+3^2+(-2)^2}=\sqrt{49}=7", ""),
     ("Find the mean of each pair of coordinates.", r"\left(\tfrac{2+8}2,\ \tfrac{-3+0}2,\ \tfrac{5+3}2\right)=(5,\ -1.5,\ 4)", "For a midpoint you add. For a distance you subtract.")),
  ask(False, r"$M(3,\ 1,\ 0)$ is the midpoint of $PQ$, and $P$ is $(-1,\ 4,\ 2)$.", "",
     N(r"Find the $x$-coordinate of $Q$.", "7", hint=r"From $-1$ to 3 is a step of 4. Take the same step again."),
     P3(r"Write down the coordinates of $Q$.", "(7, -2, -2)", hint=r"Do the same for $y$ and $z$: from 4 to 1, and from 2 to 0."),
     N(r"Find the exact length of $PQ$.", "sqrt(116)", r"\sqrt{116}=2\sqrt{29}", exact=True, hint=r"The differences are 8, $-6$ and $-4$.", why=r"$8^2+(-6)^2+(-4)^2=116$.")),
  [ask(False, "Find", "Subtract for a distance, and add then halve for a midpoint.",
     N(r"the distance from $(0,\ 0,\ 0)$ to $(2,\ 6,\ 9)$", "11", chk=sqrt(121)), P3(r"the midpoint of $(1,\ 5,\ -2)$ and $(7,\ -3,\ 8)$", "(4, 1, 3)")),
   ask(False, r"$C$ is $(k,\ 1,\ 2)$ and $E$ is $(5,\ 3,\ -1)$. The distance $CE$ is 7.", r"Square both sides of the distance formula.", L(r"Find the possible values of $k$.", ["11", "-1"], r"k=11\text{ or }-1", letter='k', hint=r"$(k-5)^2+4+9=49$.")),
   ask(True, r"A drone takes off from $(0,\ 0,\ 0)$ and hovers at $(120,\ 50,\ 40)$. The units are metres.", "It flies in a straight line, so find the 3D distance first.",
     N("How far is the drone from its starting point?", sqrt(18500)), N("It flies straight back at 8 m s$^{-1}$. How many seconds does this take?", sqrt(18500) / 8))],
  laws=[r"d=\sqrt{(x_1-x_2)^2+(y_1-y_2)^2+(z_1-z_2)^2}", r"\left(\dfrac{x_1+x_2}{2},\ \dfrac{y_1+y_2}{2},\ \dfrac{z_1+z_2}{2}\right)"], before=['B7'], later=[('8', 'distance')]),

lesson('volume', 'Volume and surface area', 'Volume and surface area', 'SL 3.1',
  r"$r$ is the radius, $h$ the vertical height and $l$ the slant height. Don't mix up $h$ and $l$: in a cone, $l^2=r^2+h^2$. For a solid made of two parts, add the volumes. For its surface area, count only the faces you can touch, not the ones inside. A hemisphere is half a sphere, and a solid one also has a flat circle.",
  ex(r"A solid cone has radius 9 cm and height 12 cm. Find its volume and its total surface area, in terms of $\pi$.",
     ("Put the radius and height into the volume formula.", r"V=\tfrac13\pi\times9^2\times12=324\pi\text{ cm}^3", ""),
     ("The surface area needs the slant height. How do you find it?", r"l=\sqrt{9^2+12^2}=15\text{ cm}", ""),
     ("Which faces can you touch?", r"\pi rl+\pi r^2=135\pi+81\pi", "The curved surface and the circular base."),
     ("Add them.", r"216\pi\text{ cm}^2", "")),
  ask(False, r"A toy is a cone joined to a hemisphere. Both have radius 6 cm, and the cone is 8 cm high. Give your answers in terms of $\pi$.", "",
     N("Find the volume of the cone, in cm³.", "96pi", r"96\pi", hint=r"$\tfrac13\pi\times36\times8$."), N("Find the volume of the whole toy, in cm³.", "240pi", r"240\pi", hint=r"Hemisphere: $\tfrac23\pi\times6^3=144\pi$.", why=r"$96\pi+144\pi$."),
     N("Find the slant height of the cone, in cm.", "10", hint=r"$\sqrt{6^2+8^2}$."),
     N("Find the surface area of the toy, in cm².", "132pi", r"132\pi", hint=r"Curved part of the cone, $\pi rl$, plus half a sphere, $2\pi r^2$.", w=[W("168pi", "The flat circle is inside the toy, so don't count it.")], why=r"$60\pi+72\pi$. The circle where they join is inside the toy."), web="Type π as pi."),
  [ask(True, "Find the volume and the total surface area of", "Use the formulas. For the pyramid, find the slant height of a triangular face first.",
     N("a sphere with radius 7.5 cm: volume", 4 / 3 * pi * 7.5 ** 3, r"1770\text{ cm}^3"), N("surface area", 4 * pi * 7.5 ** 2, r"707\text{ cm}^2"),
     N("a right pyramid with a square base of side 10 cm and height 12 cm: volume", "400", chk=100 * 4), N("total surface area", "360", hint=r"The slant height of each face is $\sqrt{5^2+12^2}=13$ cm.", chk=100 + 4 * 65, w=[W("340", "Use the slant height of a face, 13 cm, not the height of the pyramid."), W("260", "That's the four triangles. Add the base.")])),
   ask(False, r"A sphere has volume $288\pi$ cm³.", r"$\tfrac43\pi r^3=288\pi$.", N("Find its radius, in cm.", "6", hint=r"$r^3=216$.")),
   ask(True, r"A cylinder has radius 4 cm and height 15 cm. A cone with the same radius and height is removed from it.", "A cone is a third of the cylinder around it.", N("Find the volume that is left, in cm³.", "160pi", r"160\pi\approx503", chk=240 * pi - 80 * pi)),
   ask(True, "A cone holds exactly 100 cm³ of water when it is full. Its radius is 4 cm.", r"Put the values into $V=\tfrac13\pi r^2h$ and rearrange.", N("Find its height, in cm.", 300 / (16 * pi)))],
  laws=[r"V_{\text{pyramid}}=\tfrac13Ah", r"V_{\text{cone}}=\tfrac13\pi r^2h", r"A_{\text{curved cone}}=\pi rl", r"V_{\text{sphere}}=\tfrac43\pi r^3", r"A_{\text{sphere}}=4\pi r^2"], before=['B9'], later=[('8', 'volume')]),

lesson('right-trig', 'Right-angled triangles', 'Right-angled triangles', 'SL 3.2, 3.3',
  r"Label the sides from the angle you are using: opposite, adjacent and hypotenuse. Then choose the ratio that has the side you know and the side you want. To find an angle, use the inverse: $\sin^{-1}$, $\cos^{-1}$ or $\tan^{-1}$. " + DEG,
  ex("A ladder 7 m long leans against a vertical wall. Its foot is 2 m from the wall. Find the angle it makes with the ground.",
     ("Which two sides do you know, seen from the angle?", r"\text{adjacent}=2,\quad\text{hypotenuse}=7", "The ladder is the hypotenuse."),
     ("Which ratio uses these?", r"\cos\theta=\frac27", ""),
     ("Use the inverse to find the angle.", r"\theta=\cos^{-1}\left(\tfrac27\right)\approx73.4^\circ", ""),
     fig=tri((0, 0), (2, 0), (2, 6.708), '   ', (None, '7 m', '2 m'), ('*θ*', None, None), 1, 26)),
  ask(True, "An isosceles triangle has sides of 15 cm, 15 cm and 18 cm.", "",
     N("Draw the line of symmetry. How long is the base of each right-angled half?", "9", hint="It cuts the 18 cm side in half."),
     N("Find the height of the triangle, in cm.", "12", hint=r"$\sqrt{15^2-9^2}$."),
     N("Find the size of each equal angle.", D(acos(.6)), r"53.1^\circ", hint=r"$\cos\theta=\dfrac9{15}$."), N("Find the area of the triangle, in cm².", "108", hint=r"$\tfrac12\times18\times12$.", chk=9 * 12),
     fig=tri((0, 0), (6, 0), (3, 4), '   ', ('15 cm', '15 cm', '18 cm'), scale=32)),
  [ask(True, "In a right-angled triangle, find", "Label the sides first, then choose sin, cos or tan.",
     N(r"the side opposite an angle of $41^\circ$, when the hypotenuse is 18 cm", 18 * S_(41)), N(r"the side adjacent to an angle of $63^\circ$, when the opposite side is 9.5 cm", 9.5 / T_(63), w=[W(repr(9.5 * T_(63)), r"$\tan63^\circ=\dfrac{9.5}{x}$, so divide by $\tan63^\circ$.")]), N("the angle whose opposite side is 6 cm and adjacent side is 11 cm", D(atan(6 / 11)))),
   ask(True, "A rectangle is 14 cm long and 9 cm wide.", "The diagonal cuts the rectangle into two right-angled triangles.", N("Find the angle between a diagonal and a long side.", D(atan(9 / 14)))),
   ask(True, "A circle has radius 10 cm. A chord of the circle is 12 cm long.", "Draw a radius to one end of the chord, and a line from the centre to the middle of the chord.",
     N("How far is the chord from the centre, in cm?", "8", hint=r"$\sqrt{10^2-6^2}$."), N("Find the angle between the two radii at the ends of the chord.", 2 * D(asin(.6)), hint=r"Half of the angle has sine $\tfrac6{10}$.", w=[W(repr(D(asin(.6))), "That's half of the angle.")]))],
  laws=[r"\sin\theta=\dfrac{\text{opp}}{\text{hyp}}", r"\cos\theta=\dfrac{\text{adj}}{\text{hyp}}", r"\tan\theta=\dfrac{\text{opp}}{\text{adj}}"], before=['B9'], later=[('8', 'righttri')]),

lesson('sine-rule', 'The sine rule', 'The sine rule', 'SL 3.2',
  r"Use the sine rule when you know a side and the angle opposite it, plus one more side or angle. Side $a$ is opposite angle $A$, and so on. To find a side, put the sides on top. To find an angle, turn the whole rule upside down. " + DEG,
  ex(r"In triangle $ABC$, $A=52^\circ$, $B=71^\circ$ and $a=14$ cm. Find $b$.",
     ("Which side and opposite angle do you know?", r"a=14,\quad A=52^\circ", ""),
     ("Put the values into the sine rule.", r"\frac{b}{\sin71^\circ}=\frac{14}{\sin52^\circ}", ""),
     ("Rearrange and work it out.", rf"b=\frac{{14\sin71^\circ}}{{\sin52^\circ}}\approx{sf(14 * S_(71) / S_(52))}\text{{ cm}}", "71° is bigger than 52°, so $b$ should be longer than $a$. It is."),
     fig=tri((0, 0), (6.8, 0), (3.98, 5.1), 'ABC', ('14 cm', '*b*', None), ('52°', '71°', None), scale=30)),
  ask(True, r"In triangle $ABC$, $a=15$ cm, $b=11$ cm and $A=68^\circ$.", "",
     N(r"Find the value of $\sin B$.", 11 * S_(68) / 15, hint=r"$\dfrac{\sin B}{11}=\dfrac{\sin68^\circ}{15}$."),
     N(r"Find angle $B$.", D(asin(11 * S_(68) / 15)), hint=r"Use $\sin^{-1}$."),
     N(r"Find angle $C$.", 112 - D(asin(11 * S_(68) / 15)), hint=r"The angles add up to $180^\circ$."),
     N(r"Find $c$, in cm.", 15 * S_(112 - D(asin(11 * S_(68) / 15))) / S_(68), hint=r"$c=\dfrac{15\sin C}{\sin68^\circ}$. Use unrounded values.")),
  [ask(True, r"In triangle $PQR$, $P=35^\circ$, $Q=102^\circ$ and $p=9$ cm.", "You know $p$ and $P$, so use that pair.",
     N(r"Find $q$, in cm.", 9 * S_(102) / S_(35)), N(r"Find $r$, in cm.", 9 * S_(43) / S_(35), hint=r"Find angle $R$ first: $180-35-102$.")),
   ask(True, r"A triangle has a side of 12 cm opposite an angle of $95^\circ$, and a side of 7 cm.", "To find an angle, put the sines on top.", N("Find the angle opposite the 7 cm side.", D(asin(7 * S_(95) / 12)))),
   ask(True, r"Two lighthouses, $A$ and $B$, are 500 m apart on a straight coast. A boat is at $C$. Angle $BAC=64^\circ$ and angle $ABC=49^\circ$.", "Find the third angle first. It is opposite the 500 m side.",
     N(r"Find $AC$, the distance from $A$ to the boat, in metres.", 500 * S_(49) / S_(67)), N("Find the shortest distance from the boat to the coast, in metres.", 500 * S_(49) / S_(67) * S_(64), hint=r"Draw a line from $C$ at right angles to $AB$."),
     fig=tri((0, 0), (7, 0), (2.5, 5.16), 'ABC', (None, None, '500 m'), ('64°', '49°', None), scale=30))],
  laws=[SINE], before=['B9'], later=[('9', 'sinerule')]),

lesson('cosine-rule', 'The cosine rule', 'The cosine rule', 'SL 3.2',
  r"Use the cosine rule when you know two sides and the angle between them, or all three sides. $a$ is always the side opposite the angle $A$. If the cosine comes out negative, the angle is bigger than $90^\circ$. The largest angle is opposite the longest side.",
  ex(r"A triangle has sides of 9 cm and 14 cm with an angle of $37^\circ$ between them. Find the third side.",
     ("Why can't you use the sine rule?", r"\text{no side and opposite angle are both known}", ""),
     ("Put the values into the cosine rule.", r"a^2=9^2+14^2-2(9)(14)\cos37^\circ", ""),
     ("Work it out in one go on your GDC.", rf"a^2\approx{sf(81 + 196 - 252 * C_(37), 4)}", "Multiply before you subtract."),
     ("Take the square root.", rf"a\approx{sf(sqrt(81 + 196 - 252 * C_(37)))}\text{{ cm}}", ""),
     fig=tri((0, 0), (7, 0), (3.6, 2.71), '   ', (None, '9 cm', '14 cm'), ('37°', None, None), scale=36)),
  ask(True, "A triangle has sides of 4 cm, 7 cm and 9 cm. Find its largest angle.", "",
     C("Which side is opposite the largest angle?", ["4 cm", "7 cm", "9 cm"], 2),
     N("Find the cosine of this angle, as a fraction.", "-2/7", r"-\tfrac27", hint=r"$\cos C=\dfrac{4^2+7^2-9^2}{2\times4\times7}$. The 9 is the one you subtract.", w=[W("2/7", r"$16+49-81$ is negative.")], why="It is negative, so the angle is more than 90°.", chk=-16 / 56),
     N("Find the angle.", D(acos(-2 / 7)), hint=r"$\cos^{-1}\left(-\tfrac27\right)$.")),
  [ask(True, "Find", "Two sides and the angle between them: find the third side. Three sides: find an angle.",
     N(r"the third side of a triangle with sides of 6.2 cm and 8.5 cm and an angle of $115^\circ$ between them", sqrt(6.2 ** 2 + 8.5 ** 2 - 2 * 6.2 * 8.5 * C_(115))), N("the smallest angle in a triangle with sides of 10 cm, 13 cm and 15 cm", D(acos(294 / 390)), hint="The smallest angle is opposite the 10 cm side.")),
   ask(False, "Which rule would you use first?", "Look for a side and its opposite angle. If you have a pair, use the sine rule.",
     C("You know all three sides and want an angle.", ["Sine rule", "Cosine rule"], 1), C("You know two angles and one side, and want another side.", ["Sine rule", "Cosine rule"], 0), C("You know two sides and the angle between them, and want the third side.", ["Sine rule", "Cosine rule"], 1)),
   ask(True, r"A parallelogram has sides of 8 cm and 5 cm. One of its angles is $60^\circ$.", "Each diagonal is the third side of a triangle. Neighbouring angles in a parallelogram add up to 180°.",
     N("Find the length of the shorter diagonal, in cm.", "7", chk=sqrt(64 + 25 - 40)), N("Find the length of the longer diagonal, in cm.", sqrt(129), hint=r"Use the other angle, $120^\circ$."))],
  laws=[r"a^2=b^2+c^2-2bc\cos A", r"\cos A=\dfrac{b^2+c^2-a^2}{2bc}"], before=['B9'], later=[('9', 'cosinerule')]),

lesson('area', 'Area of a triangle', 'Area of any triangle', 'SL 3.2',
  r"If you know two sides and the angle between them, you can find the area without the height. The angle must be the one between the two sides. If you only know the three sides, find an angle with the cosine rule first.",
  ex(r"A triangle has sides of 11 cm and 16 cm, with an angle of $54^\circ$ between them. Find its area.",
     ("Is the angle between the two sides?", r"\text{yes, so use }\tfrac12ab\sin C", ""),
     ("Put the values in.", r"\tfrac12\times11\times16\times\sin54^\circ", ""),
     ("Work it out.", rf"\approx{sf(88 * S_(54))}\text{{ cm}}^2", ""),
     fig=tri((0, 0), (6.4, 0), (2.59, 3.56), '   ', (None, '11 cm', '16 cm'), ('54°', None, None), scale=36)),
  ask(False, "A triangle has sides of 7 cm, 8 cm and 13 cm. Find its exact area.", "",
     N("Find the cosine of the angle between the 7 cm and 8 cm sides.", "-1/2", r"-\tfrac12", hint=r"$\dfrac{7^2+8^2-13^2}{2\times7\times8}$.", chk=-56 / 112),
     N("Write down this angle.", "120", r"120^\circ", hint=r"$\cos60^\circ=\tfrac12$, and this angle is obtuse."),
     N("Find the exact area, in cm².", "14sqrt(3)", r"14\sqrt3", exact=True, hint=r"$\tfrac12\times7\times8\times\sin120^\circ$, and $\sin120^\circ=\dfrac{\sqrt3}2$.", chk=28 * S_(120))),
  [ask(True, "Find the area of a triangle with", "Half × side × side × sine of the angle between them.",
     N(r"sides of 9 cm and 12 cm and an angle of $30^\circ$ between them", "27", chk=54 * .5), N(r"sides of 6.4 cm and 7.9 cm and an angle of $103^\circ$ between them", .5 * 6.4 * 7.9 * S_(103))),
   ask(False, r"A triangle has area 45 cm². Two of its sides are 12 cm and $x$ cm, with an angle of $30^\circ$ between them.", "Put everything into the formula and solve.", N(r"Find $x$.", "15", "x=15", hint=r"$\tfrac12\times12\times x\times\tfrac12=45$.")),
   ask(True, "A regular hexagon has sides of 8 cm.", "Lines from the centre cut it into six equilateral triangles.", N("Find its area, in cm².", 96 * sqrt(3), r"96\sqrt3\approx166"))],
  laws=[r"\text{Area}=\tfrac12ab\sin C"], before=['B9'], later=[('9', 'cosinerule')]),

lesson('angles3d', 'Angles in 3D', 'Angles in 3D shapes', 'SL 3.1',
  r"Look for a right-angled triangle inside the shape, and draw it on its own in 2D. The angle between a line and a plane is the angle between the line and its 'shadow' on the plane. Often you need to find one length with Pythagoras before you can find the angle.",
  ex(r"A cuboid has $AB=12$ cm, $BC=9$ cm and $CG=8$ cm. Find the angle between $AG$ and the base $ABCD$.",
     (r"What is the 'shadow' of $AG$ on the base?", r"AC", "$G$ is directly above $C$."),
     (r"Find the length of $AC$.", r"AC=\sqrt{12^2+9^2}=15\text{ cm}", ""),
     (r"Draw triangle $ACG$. Where is the right angle?", r"\text{at }C,\quad AC=15,\quad CG=8", ""),
     ("Use the opposite and adjacent sides.", rf"\tan\theta=\frac8{{15}}\quad\Rightarrow\quad\theta\approx{sf(D(atan(8 / 15)))}^\circ", ""),
     fig=cuboid(6, 4, 4.5, '12 cm', '8 cm', '9 cm')),
  ask(True, r"$VABCD$ is a right pyramid. Its square base has sides of 14 cm. $M$ is the centre of the base, and $VM=24$ cm.", "",
     N(r"Find $AC$, in cm.", 14 * sqrt(2), hint=r"$\sqrt{14^2+14^2}$."), N(r"Find $AM$, in cm.", 7 * sqrt(2), hint=r"$M$ is halfway along $AC$."),
     N(r"Find the angle between $VA$ and the base.", D(atan(24 / (7 * sqrt(2)))), hint=r"In triangle $VMA$, the right angle is at $M$: $\tan\theta=\dfrac{VM}{AM}$."),
     N(r"$N$ is the midpoint of $AB$. Find the angle between $VN$ and the base.", D(atan(24 / 7)), hint=r"$MN$ is half of a side: 7 cm.", why="This is a different angle from the one for the edge $VA$, so check which line the question asks about."),
     fig=pyramid(5, 6.5, '14 cm')),
  [ask(True, "A cube has sides of 5 cm.", "The longest diagonal goes from one corner, through the middle, to the opposite corner.",
     N("Find the exact length of its longest diagonal, in cm.", "sqrt(75)", r"\sqrt{75}=5\sqrt3", exact=True), N("Find the angle between this diagonal and the base.", D(atan(1 / sqrt(2))))),
   ask(True, r"$O$ is $(0,\ 0,\ 0)$ and $P$ is $(2,\ 3,\ 7)$.", r"The shadow of $OP$ on the $xy$-plane goes from $O$ to $(2,\ 3,\ 0)$.", N(r"Find the angle between $OP$ and the $xy$-plane.", D(atan(7 / sqrt(13))))),
   ask(True, r"A cuboid has $AB=10$ cm, $BC=4$ cm and $CG=3$ cm.", r"Angle $ABG$ is a right angle, because $AB$ is perpendicular to the face that contains $BG$.", N(r"Find the angle between $AG$ and $AB$.", D(acos(10 / sqrt(125))), hint=r"$AG=\sqrt{10^2+4^2+3^2}$, and $\cos\theta=\dfrac{AB}{AG}$."), fig=cuboid(6.5, 2.2, 3.2, '10 cm', '3 cm', '4 cm')),
   ask(True, r"A right pyramid $VABCD$ has a square base with sides of 10 cm and a height of 12 cm.", r"Triangle $VAC$ is isosceles. Cut it in half down $VM$.", N(r"Find angle $AVC$.", 2 * D(atan(5 * sqrt(2) / 12)), w=[W(repr(D(atan(5 * sqrt(2) / 12))), "That's half of the angle.")], hint=r"$AM=5\sqrt2$ and $VM=12$."))],
  before=['B9'], later=[('8', 'angles3d')]),

lesson('bearings', 'Bearings and elevation', 'Bearings, elevation and depression', 'SL 3.3',
  r"Bearings are measured clockwise from north and have three figures, such as $047^\circ$. To find the bearing back again, add or subtract $180^\circ$. An angle of elevation is measured up from the horizontal, and an angle of depression is measured down from the horizontal. Always draw a diagram first, with a north line at every point.",
  ex(r"From the top of a cliff 85 m high, the angle of depression of a boat is $28^\circ$. How far is the boat from the foot of the cliff?",
     ("Draw a diagram. Where is the 28° angle?", r"\text{between the horizontal and the line down to the boat}", "It is not inside the triangle, next to the cliff."),
     ("Which angle inside the triangle is also 28°?", r"\text{the angle at the boat}", "These are alternate angles between parallel lines."),
     ("Use the opposite and adjacent sides.", rf"\tan28^\circ=\frac{{85}}d\quad\Rightarrow\quad d=\frac{{85}}{{\tan28^\circ}}\approx{sf(85 / T_(28))}\text{{ m}}", ""),
     fig=tri((0, 0), (7.5, 0), (0, 4), '   ', (None, '85 m', '*d*'), (None, '28°', None), 0, 34)),
  ask(True, r"A ship sails 20 km from $A$ to $B$ on a bearing of $070^\circ$. Then it sails 15 km from $B$ to $C$ on a bearing of $160^\circ$.", "",
     N(r"Find the bearing of $A$ from $B$.", "250", r"250^\circ", hint=r"The opposite direction: $70+180$."),
     N(r"Find angle $ABC$.", "90", r"90^\circ", hint=r"At $B$, it is the angle between the directions $250^\circ$ and $160^\circ$.", why="So the triangle has a right angle at $B$."),
     N(r"Find $AC$, in km.", "25", hint=r"$\sqrt{20^2+15^2}$."),
     N(r"Find angle $BAC$.", D(atan(.75)), hint=r"$\tan\theta=\dfrac{15}{20}$."),
     N(r"Find the bearing of $C$ from $A$.", 70 + D(atan(.75)), r"107^\circ", hint=r"$C$ is further round clockwise than $B$, so add to $70^\circ$."),
     fig=north_path([(0, 0), B1, C1], 'ABC', ('20 km', '15 km'), 12)),
  [ask(False, "Find the bearing back again when the bearing out is", "Add 180° if the bearing is less than 180°. Otherwise subtract it.", N(r"$132^\circ$", "312", r"312^\circ"), N(r"$215^\circ$", "35", r"035^\circ", why=r"Written as a bearing, this is $035^\circ$.")),
   ask(True, r"A walker goes 9 km from $A$ to $B$ on a bearing of $040^\circ$, then 14 km from $B$ to $C$ on a bearing of $115^\circ$.", r"Find angle $ABC$ first, then use the cosine rule and the sine rule.",
     N(r"Find angle $ABC$.", "105", r"105^\circ", hint=r"The bearing of $A$ from $B$ is $220^\circ$."), N(r"Find $AC$, in km.", AC2), N(r"Find the bearing of $C$ from $A$.", 40 + BAC2, hint=r"Find angle $BAC$ with the sine rule, then add $40^\circ$."),
     fig=north_path([(0, 0), brg((0, 0), 9, 40), brg(brg((0, 0), 9, 40), 14, 115)], 'ABC', ('9 km', '14 km'), 16)),
   ask(True, r"Two buildings are 40 m apart. The shorter one is 25 m high. From its top, the angle of elevation of the top of the taller one is $33^\circ$.", "The horizontal line starts at the top of the shorter building.", N("Find the height of the taller building, in metres.", 25 + 40 * T_(33), w=[W(repr(40 * T_(33)), "That's how much taller it is. Add the 25 m.")]))],
  before=['B9'], later=[('8', 'righttri')]),
],
check=[
 ('distance3d', ask(False, r"$A$ is $(4,\ -1,\ 6)$ and $B$ is $(0,\ 3,\ -1)$.", "Subtract, square, add, square root.", N("Find $AB$.", "9", chk=sqrt(81)))),
 ('volume', ask(False, r"A solid cone has radius 5 cm and slant height 13 cm. Give your answers in terms of $\pi$.", "Find the height with Pythagoras for the volume.", N("Find its volume, in cm³.", "100pi", r"100\pi"), N("Find its total surface area, in cm².", "90pi", r"90\pi"), web="Type π as pi.")),
 ('right-trig', ask(True, r"A ramp rises 0.8 m over a horizontal distance of 9 m.", "You know the opposite and adjacent sides.", N("Find the angle it makes with the ground.", D(atan(.8 / 9))))),
 ('sine-rule', ask(True, r"In triangle $ABC$, $A=44^\circ$, $C=83^\circ$ and $c=17$ cm.", "You know $c$ and $C$, so use that pair.", N("Find $a$, in cm.", 17 * S_(44) / S_(83)))),
 ('cosine-rule', ask(True, r"A triangle has sides of 5 cm, 8 cm and 11 cm.", "The largest angle is opposite the longest side.", N("Find its largest angle.", D(acos((25 + 64 - 121) / 80))))),
 ('area', ask(True, r"Two sides of a triangle are 13 cm and 20 cm. The angle between them is $76^\circ$.", "Half × side × side × sine of the angle between them.", N("Find its area, in cm².", 130 * S_(76)))),
 ('angles3d', ask(True, r"A right pyramid has a square base with sides of 8 cm, and its height is 9 cm.", "Half of the base's diagonal is the shadow of the edge.", N("Find the angle between a sloping edge and the base.", D(atan(9 / (4 * sqrt(2))))))),
 ('bearings', ask(True, r"$B$ is 30 km from $A$ on a bearing of $125^\circ$.", "Draw the north line and a right-angled triangle.", N(r"How far south of $A$ is $B$, in km?", 30 * C_(55)), N(r"Write down the bearing of $A$ from $B$.", "305", r"305^\circ"))),
 ('U2#inverse', ask(False, r"From Unit 2: $f(x)=\dfrac{x}{5}-3$.", "Swap $x$ and $y$.", E(r"Find $f^{-1}(x)$.", "5x+15", "5x+15"))),
 ('U1#geo-seq', ask(False, r"From Unit 1: a geometric sequence has $u_2=6$ and $u_4=54$, and all its terms are positive.", "From $u_2$ to $u_4$ you multiply by $r$ twice.", N("Find $u_6$.", "486", chk=6 * 81))),
])
