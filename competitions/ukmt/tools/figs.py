"""Diagrams for the UKMT booklets, drawn as SVG with tools/svgfig.py and saved to competitions/ukmt/figs/.
fig(name, alt) in a spec shows one. Run on its own to redraw them all:  python3 competitions/ukmt/tools/figs.py"""
import math
import pathlib
import sys
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parents[2] / 'tools'))
from svgfig import Fig  # noqa: E402
SH = '#c3cad3'
WHITE = '#ffffff'


def arcpts(c, r, a0, a1, n=60):
    return [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def quad_sectors():
    P = [(0, 0), (6, 0.4), (5.2, 4.2), (1.2, 3.6)]
    return sectors(P, 1.1, 42)


def pent_sectors():
    P = [(0, 0), (4.6, -0.5), (6.2, 2.6), (3.2, 4.8), (-0.6, 3.4)]
    return sectors(P, 1.0, 40)


def sectors(P, r, scale):
    f = Fig(min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P), scale=scale)
    n = len(P)
    for i, v in enumerate(P):
        a, b = P[(i + 1) % n], P[i - 1]
        t0 = math.degrees(math.atan2(a[1] - v[1], a[0] - v[0]))
        t1 = math.degrees(math.atan2(b[1] - v[1], b[0] - v[0]))
        f.poly([v] + arcpts(v, r, t0, t0 + (t1 - t0) % 360), fill=SH, w=1.2)
    f.poly(P)
    return f


def staircase():
    f = Fig(0, 12, 0, 7, scale=24)
    f.poly([(0, 0), (12, 0), (12, 7), (9.5, 7), (9.5, 5.2), (7, 5.2), (7, 3.9), (3.8, 3.9), (3.8, 1.6), (0, 1.6)])
    f.side((0, 0), (12, 0), '12 cm', away=(6, 3)); f.side((12, 0), (12, 7), '7 cm', away=(6, 3))
    return f


def rect_point():
    f = Fig(0, 9, 0, 5, scale=34)
    P = (3.6, 2.9)
    f.poly([(0, 0), (9, 0), P], fill=SH, w=1.2); f.poly([(0, 5), (9, 5), P], fill=SH, w=1.2)
    f.poly([(0, 0), (9, 0), (9, 5), (0, 5)])
    for c in [(0, 0), (9, 0), (9, 5), (0, 5)]:
        f.line(c, P)
    f.text((4.2, 1.1), '12'); f.text((4.2, 4.25), '7'); f.label(P, '*P*', 0, 26)
    return f


def magic_tri():
    A, B, C = (0, 0), (6, 0), (3, 5.2)
    f = Fig(-0.5, 6.5, -0.5, 5.7, scale=36)
    f.poly([A, B, C])
    for p in [A, B, C, (3, 0), (4.5, 2.6), (1.5, 2.6)]:
        f.circle(p, 0.5, fill=WHITE)
    return f


# ---- Circles
def on_line(R, r, scale, labels):
    d = 2 * math.sqrt(R * r)
    f = Fig(-R, d + r, 0, 2 * R, scale=scale)
    f.line((-R, 0), (d + r, 0)); f.circle((0, R), R); f.circle((d, r), r)
    f.dot((0, 0)); f.dot((d, 0))
    return f, d


def ex_line():
    f, d = on_line(9, 4, 11, True)
    O, P, N = (0, 9), (d, 4), (0, 4)
    f.poly([O, P, N], w=1.3); f.line(O, (0, 0), w=1.3); f.line(P, (d, 0), w=1.3); f.right(N, O, P, 8)
    f.dot(O); f.dot(P)
    f.side(O, P, '13', away=N); f.side(O, N, '5', away=P); f.side((0, 0), (d, 0), '?', out=1, dist=15)
    return f


def three_circles():
    a, b, c = 2, 3, 4
    A, B = (0, 0), (a + b, 0)
    x = ((a + c) ** 2 - (b + c) ** 2 + (a + b) ** 2) / (2 * (a + b)); y = math.sqrt((a + c) ** 2 - x * x)
    C = (x, y)
    f = Fig(min(-a, x - c), max(a + b + b, x + c), -b, y + c, scale=17)
    for p, r in [(A, a), (B, b), (C, c)]:
        f.circle(p, r); f.dot(p)
    f.poly([A, B, C], dash=True, w=1.3)
    return f


def four_pack():
    f = Fig(0, 12, 0, 12, scale=16)
    f.poly([(0, 0), (12, 0), (12, 12), (0, 12)])
    for x in (3, 9):
        for y in (3, 9):
            f.circle((x, y), 3)
    f.circle((6, 6), 3 * math.sqrt(2) - 3, fill=SH)
    return f


def inside_centre():
    f = Fig(-8, 8, -8, 8, scale=12)
    f.circle((0, 0), 8, fill=SH); f.circle((0, 4), 4, fill=WHITE); f.dot((0, 0)); f.label((0, 0), '*O*', 270, 12)
    return f


def lens():
    f = Fig(0, 4, 0, 4, scale=44)
    f.poly(arcpts((0, 0), 4, 0, 90) + arcpts((4, 4), 4, 180, 270), fill=SH, w=1.2)
    f.poly([(0, 0), (4, 0), (4, 4), (0, 4)])
    f.side((0, 0), (4, 0), '4', away=(2, 2)); f.side((4, 0), (4, 4), '4', away=(2, 2))
    return f


def astroid():
    f = Fig(0, 10, 0, 10, scale=18)
    f.poly(arcpts((0, 0), 5, 90, 0) + arcpts((10, 0), 5, 180, 90) + arcpts((10, 10), 5, 270, 180) + arcpts((0, 10), 5, 0, -90), fill=SH, w=1.2)
    f.poly([(0, 0), (10, 0), (10, 10), (0, 10)]); f.side((0, 0), (10, 0), '10', away=(5, 5))
    return f


def swirl():
    f = Fig(-4, 4, -2, 4, scale=28)
    f.poly(arcpts((0, 0), 4, 0, 180) + arcpts((-2, 0), 2, 180, 0) + arcpts((2, 0), 2, 180, 360), fill=SH)
    f.line((-4, 0), (4, 0), dash=True, w=1.2)
    for p in [(-4, 0), (0, 0), (4, 0)]:
        f.dot(p)
    return f


def arbelos():
    f = Fig(-5, 5, 0, 5, scale=28, pad=26)
    f.poly(arcpts((0, 0), 5, 0, 180) + arcpts((-3, 0), 2, 180, 0) + arcpts((2, 0), 3, 180, 0), fill=SH)
    f.line((-5, 0), (5, 0), w=1.2); f.side((-5, 0), (-1, 0), '4', out=1); f.side((-1, 0), (5, 0), '6', out=1)
    return f


def lunes():
    A, B, C = (0, 6), (8, 0), (0, 0)      # right angle at C
    f = Fig(-3, 8.2, -4, 8.2, scale=19)
    f.poly(arcpts((0, 3), 3, 90, 270), fill=SH, w=1.3); f.poly(arcpts((4, 0), 4, 180, 360), fill=SH, w=1.3)
    t = math.degrees(math.atan2(3, -4))
    f.poly(arcpts((4, 3), 5, t, t + 180), fill=WHITE, w=1.3)
    f.poly([A, B, C], fill=WHITE); f.right(C, A, B)
    f.text((0.9, 3.0), '6'); f.text((4, 0.75), '8')
    return f


def sagitta():
    f = Fig(-10, 10, -10, 10, scale=10, pad=26)
    f.circle((0, 0), 10); f.line((-8, 6), (8, 6)); f.line((0, 0), (0, 10), w=1.3); f.line((0, 0), (8, 6), w=1.3)
    f.right((0, 6), (8, 6), (0, 0), 8); f.dot((0, 0))
    f.text((4, 7.2), '8', dy=3); f.text((-1.2, 7.9), '4'); f.text((-2.6, 3), '*r* − 4'); f.text((5, 2.4), '*r*')
    return f


def tangent_chord():
    r, h = 4, 7
    R = math.hypot(r, h)
    f = Fig(-R, R, -R, R, scale=11)
    f.circle((0, 0), R, fill=SH); f.circle((0, 0), r, fill=WHITE); f.line((-h, r), (h, r)); f.dot((0, 0))
    f.side((-h, r), (h, r), '14', out=-1, dist=9)
    return f


def semi_square():
    r = math.sqrt(20)
    f = Fig(-r, r, 0, r, scale=36)
    f.poly(arcpts((0, 0), r, 0, 180)); f.poly([(-2, 0), (2, 0), (2, 4), (-2, 4)], fill=SH); f.dot((0, 0))
    f.text((-1.6, 2), '4')
    return f


def roller():
    f = Fig(-4, 9, -2, 9, scale=17)
    f.poly([(0, 0), (5, 0), (5, 5), (0, 5)], fill=SH); f.circle((1.6, 7), 2); f.dot((1.6, 7))
    f.text((2.5, 2.5), '5 by 5')
    return f


def semi_circle_in():
    f = Fig(-6, 6, 0, 6, scale=22)
    f.poly(arcpts((0, 0), 6, 0, 180), fill=SH); f.circle((0, 3), 3, fill=WHITE); f.dot((0, 0))
    return f


def quarter_in():
    R = 1 + math.sqrt(2)
    f = Fig(0, R, 0, R, scale=74)
    f.poly([(0, 0)] + arcpts((0, 0), R, 0, 90)); f.circle((1, 1), 1, fill=SH); f.right((0, 0), (1, 0), (0, 1))
    return f


def three_semi():
    f = Fig(-4, 4, 0, 4, scale=36, pad=26)
    f.poly(arcpts((0, 0), 4, 0, 180)); f.poly(arcpts((-2, 0), 2, 0, 180)); f.poly(arcpts((2, 0), 2, 0, 180))
    f.circle((0, 4 - 4 / 3), 4 / 3, fill=SH)
    f.side((-4, 0), (0, 0), '4', out=1); f.side((0, 0), (4, 0), '4', out=1)
    return f




FIGS = {k: v for k, v in list(globals().items()) if callable(v) and getattr(v, '__module__', None) == __name__
        and k not in ('arcpts', 'sectors', 'on_line')}


def save_all():
    out = HERE.parent / 'figs'
    out.mkdir(exist_ok=True)
    for old in out.glob('*.svg'):
        old.unlink()
    for n, fn in FIGS.items():
        fn().save(out / f'{n}.svg')
    return len(FIGS)


if __name__ == '__main__':
    print(save_all(), 'figures drawn')
