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




# ---- Area
def _sq(n, scale=22, pad=22):
    f = Fig(0, n, 0, n, scale=scale, pad=pad)
    return f, [(0, 0), (n, 0), (n, n), (0, n)]


def rect_tri():
    f = Fig(0, 8, 0, 5, scale=30); f.poly([(0, 0), (8, 0), (2.7, 5)], fill=SH); f.poly([(0, 0), (8, 0), (8, 5), (0, 5)])
    return f


def corner_tri():
    f, S = _sq(8); f.poly([(0, 0), (8, 4), (4, 8)], fill=SH); f.poly(S)
    f.ticks((8, 0), (8, 4)); f.ticks((8, 4), (8, 8)); f.ticks((0, 8), (4, 8), 2); f.ticks((4, 8), (8, 8), 2); f.side((0, 0), (8, 0), '8', away=(4, 4))
    return f


def ceva():
    B, C, A = (0, 0), (9, 0), (3.6, 5.4)
    D = (3, 0); E = ((A[0] + D[0]) / 2, 2.7)
    f = Fig(0, 9, 0, 5.4, scale=30)
    f.poly([B, C, A]); f.line(A, D); f.line(B, E); f.line(E, C); f.dot(E)
    f.label(A, '*A*', 90, 12); f.label(B, '*B*', 200, 13); f.label(C, '*C*', -20, 13); f.label(D, '*D*', 270, 13); f.label(E, '*E*', 15, 15)
    return f


def four_rects():
    f = Fig(0, 10, 0, 6.4, scale=24); f.poly([(0, 0), (10, 0), (10, 6.4), (0, 6.4)]); f.line((4, 0), (4, 6.4)); f.line((0, 4), (10, 4))
    f.text((2, 5.2), '6'); f.text((7, 5.2), '9'); f.text((2, 2), '10'); f.text((7, 2), '?')
    return f


def tilted():
    f, S = _sq(4, 42); f.poly(S); f.poly([(1, 0), (4, 1), (3, 4), (0, 3)], fill=SH)
    f.side((0, 0), (1, 0), '1', away=(2, 2)); f.side((1, 0), (4, 0), '3', away=(2, 2))
    return f


def overlap_sq():
    f = Fig(0, 9, 0, 7.5, scale=24); a = [(0, 0), (6, 0), (6, 6), (0, 6)]; b = [(4, 2.5), (9, 2.5), (9, 7.5), (4, 7.5)]
    f.poly(a, fill=SH); f.poly(b, fill=SH); f.poly([(4, 2.5), (6, 2.5), (6, 6), (4, 6)], fill=WHITE)
    return f


def paths():
    f = Fig(0, 12, 0, 8, scale=22); f.poly([(0, 0), (12, 0), (12, 8), (0, 8)], fill=SH)
    f.poly([(0, 3), (12, 3), (12, 5), (0, 5)], fill=WHITE, w=1); f.poly([(7, 0), (9, 0), (9, 8), (7, 8)], fill=WHITE, w=1)
    f.poly([(7.06, 2.8), (8.94, 2.8), (8.94, 5.2), (7.06, 5.2)], fill=WHITE, w=0); f.poly([(0, 0), (12, 0), (12, 8), (0, 8)])
    f.side((0, 0), (12, 0), '12 m', away=(6, 4)); f.side((12, 0), (12, 8), '8 m', away=(6, 4))
    return f


def grid_quad():
    f = Fig(0, 5, 0, 5, scale=36); f.grid(0, 5, 0, 5); f.poly([(0, 1), (4, 0), (5, 4), (1, 5)], fill=SH)
    return f


def half_line():
    f = Fig(0, 8, 0, 6, scale=28); f.poly([(0, 0), (8, 0), (6.5, 3), (2.5, 3)], fill=SH); f.poly([(0, 0), (8, 0), (5, 6)])
    f.ticks((0, 0), (2.5, 3)); f.ticks((2.5, 3), (5, 6)); f.ticks((8, 0), (6.5, 3), 2); f.ticks((6.5, 3), (5, 6), 2)
    return f


def hexagon():
    H = [(math.cos(math.radians(60 * k)), math.sin(math.radians(60 * k))) for k in range(6)]
    f = Fig(-1, 1, -1, 1, scale=88); f.poly([H[0], H[2], H[4]], fill=SH); f.poly(H)
    return f


def seven():
    f = Fig(0, 12, 0, 7, scale=20)
    f.poly([(0, 0), (12, 0), (12, 7), (0, 7)]); f.line((0, 3), (12, 3))
    for x in (4, 8):
        f.line((x, 0), (x, 3))
    for x in (3, 6, 9):
        f.line((x, 3), (x, 7))
    return f


def diag_mid():
    f, S = _sq(8); f.poly([(4, 4), (4, 0), (8, 0)], fill=SH); f.poly(S); f.line((0, 0), (8, 8)); f.line((0, 8), (8, 0)); f.line((4, 0), (4, 8))
    return f


def midpoints():
    P = [(0, 0), (8, 0.8), (6.4, 5.6), (1.4, 4.4)]
    M = [((P[i][0] + P[(i + 1) % 4][0]) / 2, (P[i][1] + P[(i + 1) % 4][1]) / 2) for i in range(4)]
    f = Fig(0, 8, 0, 5.6, scale=30); f.poly(P); f.poly(M, fill=SH)
    return f


def trapezium():
    A, B, C, D = (0, 0), (9, 0), (7, 5), (1, 5); X = (3.6 + 0.6, 3)
    X = (A[0] + (C[0] - A[0]) * 0.6, 3)
    f = Fig(0, 9, 0, 5, scale=30); f.poly([A, B, X], fill=SH); f.poly([C, D, X], fill=SH); f.poly([A, B, C, D]); f.line(A, C); f.line(B, D)
    f.text((X[0] + 0.2, 1.1), '18'); f.text((X[0] - 0.1, 4.25), '8')
    return f


def viviani():
    s = 12 / math.sqrt(3); h = 6
    A, B, C = (0, 0), (s, 0), (s / 2, h)
    x = 1 / math.sqrt(3) + 2 * 2 / math.sqrt(3)      # 1 from AB, 2 from AC, 3 from BC
    P = (x, 1)
    foot = lambda p, q: (lambda t: (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))(((P[0] - p[0]) * (q[0] - p[0]) + (P[1] - p[1]) * (q[1] - p[1])) / ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2))
    f = Fig(0, s, 0, h, scale=34); f.poly([A, B, C]); f.dot(P)
    for (p, q), t, d in (((A, B), '1', (0.3, 0)), ((A, C), '2', (0, 0.35)), ((B, C), '3', (0, 0.35))):
        F = foot(p, q); f.line(P, F, w=1.3); f.right(F, P, q, 8); f.text(((P[0] + F[0]) / 2 + d[0], (P[1] + F[1]) / 2 + d[1]), t, size=14)
    return f


def pinwheel():
    f, S = _sq(10, 18)
    f.poly([(4, 2), (8, 4), (6, 8), (2, 6)], fill=SH)
    f.poly(S)
    for a, b in (((0, 0), (10, 5)), ((10, 0), (5, 10)), ((10, 10), (0, 5)), ((0, 10), (5, 0))):
        f.line(a, b)
    return f


# ---- Toolkit
def _dirp(p, deg, L):
    return (p[0] + L * math.cos(math.radians(deg)), p[1] + L * math.sin(math.radians(deg)))


def _zig(angs, labels, L=3.2):
    """Two parallel lines joined by a zigzag. angs: how steep each piece is; labels: at the top line, each bend, the bottom line."""
    P = [(0, 0)]
    for k, a in enumerate(angs):
        P.append(_dirp(P[-1], -a if k % 2 == 0 else 180 + a, L))
    lo = min(p[0] for p in P) - 1.2; hi = max(p[0] for p in P) + 1.6
    f = Fig(lo, hi, P[-1][1], 0, scale=34)
    f.line((lo, 0), (hi, 0)); f.line((lo, P[-1][1]), (hi, P[-1][1]))
    for x in (0, P[-1][1]):
        f.chevron((hi - 1.2, x), (hi, x))
    f.poly(P, close=False)
    f.angle(P[0], (hi, 0), P[1], labels[0], r=26)
    for k in range(1, len(P) - 1):
        f.angle(P[k], P[k - 1], P[k + 1], labels[k], r=20)
    end = (hi, P[-1][1]) if len(angs) % 2 == 0 else (lo, P[-1][1])
    f.angle(P[-1], end, P[-2], labels[-1], r=26)
    return f


def zig_ex():
    return _zig([35, 50], ['35°', '?', '50°'])


def zig_one():
    return _zig([40, 55], ['40°', '95°', '?'])


def zig_two():
    return _zig([30, 40, 25], ['30°', '70°', '?', '25°'])


def dart():
    A = (0, 0); D = (2.6, 1.15)
    B = _dirp(D, -10, 3.4); C = _dirp(D, 85, 2.6)
    f = Fig(0, B[0], 0, C[1], scale=42); f.poly([A, B, D, C])
    f.angle(A, B, C, '30°', r=30); f.angle(B, A, D, '25°', r=44, ldist=66); f.angle(C, A, D, '40°', r=26); f.angle(D, B, C, '?', r=16)
    return f


H6 = [(math.cos(math.radians(60 * k)), math.sin(math.radians(60 * k))) for k in range(6)]


def hex_corner():
    f = Fig(-1, 1, -1, 1, scale=80); f.poly([H6[1], H6[2], H6[3]], fill=SH); f.poly(H6)
    return f


def oct_grid():
    f = Fig(0, 3, 0, 3, scale=56)
    f.poly([(1, 0), (2, 0), (3, 1), (3, 2), (2, 3), (1, 3), (0, 2), (0, 1)], fill=SH)
    for k in range(4):
        f.line((k, 0), (k, 3), w=0.8); f.line((0, k), (3, k), w=0.8)
    return f


def quad_right():
    A, B, C = (0, 3), (0, 0), (4, 0)
    D = (4 + 12 * 0.6, 12 * 0.8)
    f = Fig(0, D[0], 0, D[1], scale=21); f.poly([A, B, C, D]); f.right(B, A, C, 8)
    f.side(A, B, '3', away=(3, 2)); f.side(B, C, '4', away=(3, 3)); f.side(C, D, '12', away=(3, 6)); f.side(D, A, '13', away=(5, 1))
    return f


def trap_iso():
    P = [(0, 0), (16, 0), (11, 12), (5, 12)]
    f = Fig(0, 16, 0, 12, scale=14); f.poly(P); c = (8, 6)
    f.side(P[0], P[1], '16', away=c); f.side(P[1], P[2], '13', away=c); f.side(P[2], P[3], '6', away=c); f.side(P[3], P[0], '13', away=c)
    return f


def tangents():
    r = 2; d = r / math.sin(math.radians(25)); P = (d, 0)
    T = _dirp((0, 0), 65, r); U = _dirp((0, 0), -65, r)
    f = Fig(-r, d, -r, r, scale=34); f.circle((0, 0), r); f.line(P, _dirp(P, math.degrees(math.atan2(T[1], T[0] - d)), 5)); f.line(P, _dirp(P, math.degrees(math.atan2(U[1], U[0] - d)), 5))
    f.line((0, 0), T); f.line((0, 0), U); f.dot((0, 0)); f.angle(P, T, U, '50°', r=30); f.angle((0, 0), U, T, '?', r=16)
    return f


def quarter_rect():
    f = Fig(0, 10, 0, 10, scale=18); f.poly([(0, 0)] + arcpts((0, 0), 10, 0, 90)); f.poly([(0, 0), (8, 0), (8, 6), (0, 6)], fill=SH)
    f.line((0, 6), (8, 0), dash=True); f.side((0, 0), (10, 0), '10', away=(5, 5))
    return f


def sq_tri():
    s = 4; E = (2, 4 + 2 * math.sqrt(3)); A, B, C, D = (0, 4), (4, 4), (4, 0), (0, 0)
    f = Fig(0, 4, 0, E[1], scale=26); f.poly([A, B, C, D]); f.poly([A, B, E]); f.line(E, D); f.line(E, C)
    for p, n, a in ((A, '*A*', 180), (B, '*B*', 0), (C, '*C*', 0), (D, '*D*', 180), (E, '*E*', 90)):
        f.label(p, n, a, 12)
    return f


def plus():
    f = Fig(0, 3, 0, 3, scale=54); f.poly([(1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (2, 2), (2, 3), (1, 3), (1, 2), (0, 2), (0, 1), (1, 1)], fill=SH)
    return f


def two_squares():
    f = Fig(0, 10, 0, 6, scale=26); f.poly([(0, 0), (6, 6), (10, 4)], fill=SH); f.poly([(0, 0), (6, 0), (6, 6), (0, 6)]); f.poly([(6, 0), (10, 0), (10, 4), (6, 4)])
    f.side((0, 0), (6, 0), '6', away=(5, 5)); f.side((6, 0), (10, 0), '4', away=(5, 5))
    return f


O8 = [(math.cos(math.radians(22.5 + 45 * k)), math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]


def octagon():
    f = Fig(-1, 1, -1, 1, scale=84); f.poly([O8[0], O8[3], O8[4], O8[7]], fill=SH); f.poly(O8)
    return f


def right_square():
    f = Fig(0, 6, 0, 3, scale=44); f.poly([(0, 0), (2, 0), (2, 2), (0, 2)], fill=SH); f.poly([(0, 0), (6, 0), (0, 3)])
    f.side((0, 0), (6, 0), '6', away=(1, 1)); f.side((0, 0), (0, 3), '3', away=(1, 1))
    return f


def star5():
    P = [(0, 4.4), (5.6, 5.4), (1.2, 0), (3.4, 6.8), (6, 0.8)]
    f = Fig(0, 6, 0, 6.8, scale=30); f.poly(P)
    n = 5
    for i, a in enumerate('abcde'):
        f.angle(P[i], P[i - 1], P[(i + 1) % n], f'*{a}*', r=22, ldist=33, size=13)
    return f


def iso36():
    A = (0, 0); B = _dirp(A, 18, 5); C = _dirp(A, -18, 5)
    s = 5 * 2 * math.sin(math.radians(18)); D = _dirp(A, -18, s)
    rot = lambda p: (-p[1], -p[0])
    A, B, C, D = map(rot, (A, C, B, _dirp((0, 0), 18, s)))
    f = Fig(min(B[0], C[0]), max(B[0], C[0]), B[1], 0, scale=42); f.poly([A, B, C]); f.line(B, D)
    f.ticks(A, D); f.ticks(D, B); f.ticks(B, C)
    for p, n, a in ((A, '*A*', 90), (B, '*B*', -20), (C, '*C*', 200), (D, '*D*', 160)):
        f.label(p, n, a, 13)
    return f


def fold():
    A, E, F_, D2, R = (0, 0), (5, 0), (4, 3), (1.8, -2.4), (0, 3)
    f = Fig(0, 9, -2.4, 3, scale=30); f.poly([E, (9, 0), (9, 3), F_], dash=True, w=1.2)
    f.poly([A, F_, R], fill=WHITE); f.poly([A, D2, E, F_], fill=SH)
    return f


def rot_square():
    f = Fig(-2, 5.2, -2, 4.6, scale=32); f.poly([(-2, -2), (2, -2), (2, 2), (-2, 2)])
    a = 25; Q = [(0, 0), _dirp((0, 0), a, 4), _dirp(_dirp((0, 0), a, 4), a + 90, 4), _dirp((0, 0), a + 90, 4)]
    t = 2 * math.tan(math.radians(a)); f.poly([(0, 0), (2, t), (2, 2), (-t, 2)], fill=SH); f.poly(Q); f.dot((0, 0))
    return f


def match_squares():
    f = Fig(0, 4, 0, 1, scale=50); f.poly([(0, 0), (4, 0), (4, 1), (0, 1)], w=2.4)
    for x in (1, 2, 3):
        f.line((x, 0), (x, 1), w=2.4)
    for x in range(5):
        f.dot((x, 0), 3.6); f.dot((x, 1), 3.6)
    return f


FIGS = {k: v for k, v in list(globals().items()) if callable(v) and getattr(v, '__module__', None) == __name__
        and k not in ('arcpts', 'sectors', 'on_line', '_sq', '_zig', '_dirp')}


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
