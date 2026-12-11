"""Diagrams for the 0580 diagnostic and exam-style papers, drawn as SVG with tools/svgfig.py.

FIGS maps a name to (folder, draw function, alt text, caption). build_assess.py draws every figure a question uses,
saves it to 0580/<folder>/figs/<name>.svg and stores {src, alt, w, cap} with the question.
Run on its own to draw them all and write a gallery page:  python3 0580/tools/figs_assess.py
"""
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
SITE = HERE.parent
sys.path.insert(0, str(HERE.parent.parent / 'tools'))
from svgfig import Fig  # noqa: E402

NTS = 'NOT TO SCALE'


def pol(c, r, deg):
    return (c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg)))


def mid(p, q, t=0.5):
    return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)


def bbox_fig(pts, scale=40, pad=26):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return Fig(min(xs), max(xs), min(ys), max(ys), scale=scale, pad=pad)


# ------------------------------------------------------------------ building blocks
def triangle(A, B, C, names=('A', 'B', 'C'), sides=None, angles=None, right=None, scale=40, ticks=None, extra=None, show=True):
    """sides: {('A','B'): '9.2 cm'}; angles: {'A': '64°'}; right: vertex name; ticks: {('A','B'): 1}."""
    P = dict(zip(names, (A, B, C)))
    f = bbox_fig([A, B, C], scale)
    f.poly([A, B, C])
    cx, cy = (A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3
    for n, p in P.items():
        if show:
            f.label(p, n, math.degrees(math.atan2(p[1] - cy, p[0] - cx)), 14)
    for (a, b), s in (sides or {}).items():
        f.side(P[a], P[b], s, dist=12, away=(cx, cy))
    for n, s in (angles or {}).items():
        others = [P[k] for k in P if k != n]
        f.angle(P[n], others[0], others[1], s)
    if right:
        others = [P[k] for k in P if k != right]
        f.right(P[right], others[0], others[1])
    for (a, b), k in (ticks or {}).items():
        f.ticks(P[a], P[b], k)
    if extra:
        extra(f, P)
    return f


def grid_with(shapes, x0, x1, y0, y1, scale=28):
    f = Fig(x0 - 0.3, x1 + 0.8, y0 - 0.6, y1 + 0.6, scale=scale)
    f.grid(x0, x1, y0, y1)
    f.axes(x0, x1 + 0.5, y0, y1 + 0.4, 1, 1)
    for pts, name, lab in shapes:
        f.poly(pts, w=2.0)
        f.text(lab, name, size=15, bold=True)
    return f


def sector(r_label, ang, r=3.0, scale=40, start=None):
    start = 90 - ang / 2 if start is None else start
    O = (0, 0)
    A, B = pol(O, r, start), pol(O, r, start + ang)
    pts = [O, A, B] + [pol(O, r, start + ang * i / 20) for i in range(21)]
    f = bbox_fig(pts, scale)
    f.line(O, A); f.line(O, B); f.arc(O, r, start, start + ang)
    f.angle(O, A, B, f'{ang:g}°', r=16, ldist=30)
    f.side(O, A, r_label, dist=10, away=pol(O, r * 0.5, start + ang / 2))
    f.dot(O, 2.2)
    return f


def cone(r_lab, h_lab=None, slant_lab=None, r=1.6, h=3.0, scale=42):
    f = Fig(-r - 0.3, r + 1.6, -0.8, h + 0.3, scale=scale)
    ry = r * 0.28
    f.ellipse((0, 0), r, ry, half='top', dash=True)
    f.ellipse((0, 0), r, ry, half='bottom')
    f.line((-r, 0), (0, h)); f.line((r, 0), (0, h))
    f.line((0, 0), (r, 0), w=1.3)
    f.text((r / 2, -ry), r_lab, dy=19, size=14)
    if h_lab:
        f.line((0, 0), (0, h), dash=True, w=1.3)
        f.right((0, 0), (0, 1), (1, 0), 8)
        f.side((0, 0), (0, h), h_lab, dist=8, away=(1, h / 2))
    if slant_lab:
        f.side((r, 0), (0, h), slant_lab, dist=8, away=(0, 0))
    return f


def cylinder(r_lab, h_lab, r=1.4, h=2.6, scale=42):
    f = Fig(-r - 0.3, r + 1.4, -0.7, h + 0.7, scale=scale)
    ry = r * 0.28
    f.ellipse((0, h), r, ry)
    f.ellipse((0, 0), r, ry, half='top', dash=True)
    f.ellipse((0, 0), r, ry, half='bottom')
    f.line((-r, 0), (-r, h)); f.line((r, 0), (r, h))
    f.line((0, h), (r, h), w=1.3); f.dot((0, h), 2)
    f.text((r / 2, h), r_lab, dy=-7 - ry * scale, size=14)
    f.side((r, h), (r, 0), h_lab, dist=8, away=(0, h / 2))
    return f


def speed_time(pts, tmax, vmax, tstep, vstep, scale_t, scale_v, tevery=1, vevery=1):
    f = Fig(-0.12 * tmax, tmax * 1.08, -0.12 * vmax, vmax * 1.1, scale=scale_t, yscale=scale_v, pad=20)
    f.grid(0, tmax, 0, vmax, tstep, vstep)
    f.axes(0, tmax * 1.05, 0, vmax * 1.07, tstep, vstep, 'Time (s)', 'Speed (m/s)', every=tevery, yevery=vevery)
    f.poly(pts, close=False, w=2.2)
    return f


def vec_tri(O, A, B, names=('O', 'A', 'B'), a='a', b='b', marks=(), extra_lines=(), at=0.5):
    """Triangle with vector arrows on OA (labelled a) and OB (labelled b). marks: [(point, name, deg)]."""
    f = bbox_fig([O, A, B] + [m[0] for m in marks], 44)
    f.poly([O, A, B])
    f.arrow(O, A, at + 0.05); f.arrow(O, B, at + 0.05)
    cx, cy = (O[0] + A[0] + B[0]) / 3, (O[1] + A[1] + B[1]) / 3
    f.side(O, A, f'#{a}#', dist=12, size=16, away=(cx, cy), t=at)
    f.side(O, B, f'#{b}#', dist=12, size=16, away=(cx, cy), t=at)
    for p, n in zip((O, A, B), names):
        f.label(p, n, math.degrees(math.atan2(p[1] - cy, p[0] - cx)), 14)
    for p, q in extra_lines:
        f.line(p, q)
    for p, n, d in marks:
        f.dot(p, 2.6); f.label(p, n, d, 14)
    return f


def boldvec(f):
    return f


def cuboid(L, W, H, names='ABCDEFGH', labels=None, diag=True, scale=26, k=0.55, ang=35):
    """Base ABCD (A front-left, B front-right, C back-right, D back-left), E..H above A..D."""
    def p3(x, y, z):  # x right, y depth, z up
        return (x + k * y * math.cos(math.radians(ang)), z + k * y * math.sin(math.radians(ang)))
    A, B, C, Dd = p3(0, 0, 0), p3(L, 0, 0), p3(L, W, 0), p3(0, W, 0)
    E, F, G, Hh = p3(0, 0, H), p3(L, 0, H), p3(L, W, H), p3(0, W, H)
    f = bbox_fig([A, B, C, Dd, E, F, G, Hh], scale, 30)
    for p, q in [(A, B), (B, C), (E, F), (F, G), (G, Hh), (Hh, E), (A, E), (B, F), (C, G)]:
        f.line(p, q)
    for p, q in [(A, Dd), (Dd, C), (Dd, Hh)]:
        f.line(p, q, dash=True, w=1.3)
    if diag:
        f.line(A, G, w=1.5); f.line(A, C, dash=True, w=1.3)
    for p, n, d in zip([A, B, C, Dd, E, F, G, Hh], names, [225, 315, 0, 180, 180, 0, 45, 135]):
        if n != ' ':
            f.label(p, n, d, 13)
    if labels:
        ctr = p3(L / 2, W / 2, H / 2)
        f.side(A, B, labels[0], dist=12, away=ctr)
        f.side(B, C, labels[1], dist=10, away=ctr)
        f.side(C, G, labels[2], dist=10, away=ctr)
    return f


def pyramid(base_lab, h_lab, s=6, h=9, scale=20, k=0.55, ang=30, names='ABCDV'):
    def p3(x, y, z):
        return (x + k * y * math.cos(math.radians(ang)), z + k * y * math.sin(math.radians(ang)))
    A, B, C, Dd = p3(0, 0, 0), p3(s, 0, 0), p3(s, s, 0), p3(0, s, 0)
    M = p3(s / 2, s / 2, 0)
    V = p3(s / 2, s / 2, h)
    f = bbox_fig([A, B, C, Dd, V], scale, 30)
    for p, q in [(A, B), (B, C), (V, A), (V, B), (V, C)]:
        f.line(p, q)
    for p, q in [(A, Dd), (Dd, C), (V, Dd), (A, C)]:
        f.line(p, q, dash=True, w=1.3)
    f.line(V, M, dash=True, w=1.3)
    f.dot(M, 2)
    for p, n, d in zip([A, B, C, Dd, V], names, [225, 315, 20, 160, 90]):
        f.label(p, n, d, 13)
    f.side(A, B, base_lab, dist=12, away=M)
    f.side(M, V, h_lab, dist=8, away=A)
    return f


# ------------------------------------------------------------------ exam figures
def f_p2a_vec():
    O, A, C = (0, 0), (5, 0), (1.6, 3)
    B = (A[0] + C[0], A[1] + C[1])
    M = mid(A, B); N = mid(O, B, 2 / 3)
    f = bbox_fig([O, A, B, C], 46)
    f.poly([O, A, B, C])
    f.arrow(O, A, 0.55); f.arrow(O, C, 0.55)
    ctr = mid(O, B)
    f.side(O, A, '#a#', dist=12, size=16, away=ctr); f.side(O, C, '#c#', dist=12, size=16, away=ctr)
    f.line(O, B, w=1.3); f.line(M, N, w=1.3)
    for p, n, d in [(O, 'O', 225), (A, 'A', 315), (B, 'B', 45), (C, 'C', 135), (M, 'M', 0), (N, 'N', 110)]:
        f.label(p, n, d, 14)
    f.dot(M, 2.4); f.dot(N, 2.4)
    return f


def f_p2a_grid():
    return grid_with([([(1, 1), (4, 1), (1, 3)], 'T', (1.8, 1.5))], -7, 6, -5, 4)


def f_tangents(ang=48):
    O = (0, 0); r = 1.6
    d = r / math.sin(math.radians(ang / 2))
    P = (-d, 0)
    t = 90 - ang / 2  # angle at O between OP direction and OA
    A = pol(O, r, 180 - t); B = pol(O, r, 180 + t)
    f = Fig(-d - 0.5, r + 0.3, -r - 0.3, r + 0.3, scale=44)
    f.circle(O, r); f.dot(O, 2.4)
    f.line(P, A); f.line(P, B); f.line(O, A, w=1.3); f.line(O, B, w=1.3)
    f.angle(P, A, B, f'{ang}°', r=26, ldist=44)
    for p, n, dd in [(O, 'O', 0), (P, 'P', 180), (A, 'A', 100), (B, 'B', 260)]:
        f.label(p, n, dd, 14)
    return f


def f_tri30():
    A, B, C = (0, 0), (4.5, 0), (4.5, 4.5 * math.tan(math.radians(30)))
    return triangle(A, B, C, sides={('A', 'C'): '12 cm'}, angles={'A': '30°'}, right='B', scale=48)


def f_p4a_speed():
    return speed_time([(0, 0), (8, 20), (38, 20), (50, 0)], 52, 24, 2, 2, 7, 8, tevery=5, vevery=2)


def f_p4a_tri():
    A = (0, 0); B = pol(A, 4.6, 64); C = (6.25, 0)
    return triangle(A, B, C, sides={('A', 'B'): '9.2 cm', ('A', 'C'): '12.5 cm'}, angles={'A': '64°'}, scale=40)


def f_p4a_cuboid():
    return cuboid(12, 5, 7, labels=('12 cm', '5 cm', '7 cm'), scale=20)


def f_tree():
    f = Fig(-0.2, 8.6, -3.4, 3.4, scale=38)
    R, NR = (2.8, 1.7), (2.8, -1.7)
    f.line((0, 0), R); f.line((0, 0), NR)
    f.text(mid((0, 0), R), '0.3', dy=-8, dx=-10, size=14); f.text(mid((0, 0), NR), '0.7', dy=20, dx=-10, size=14)
    f.text((R[0] + 0.1, R[1]), 'Rain', anchor='start', dy=5, size=14)
    f.text((NR[0] + 0.1, NR[1]), 'No rain', anchor='start', dy=5, size=14)
    for S, pl, pn in [(R, '0.4', '0.6'), (NR, '0.15', '0.85')]:
        s = (S[0] + 1.9, S[1])
        L, N = (s[0] + 2.4, s[1] + 0.85), (s[0] + 2.4, s[1] - 0.85)
        f.line(s, L); f.line(s, N)
        f.text(mid(s, L), pl, dy=-8, dx=-8, size=14); f.text(mid(s, N), pn, dy=20, dx=-8, size=14)
        f.text((L[0] + 0.1, L[1]), 'Late', anchor='start', dy=5, size=14)
        f.text((N[0] + 0.1, N[1]), 'Not late', anchor='start', dy=5, size=14)
    return f


def f_p4a_vec():
    O, P, Q = (0, 0), (1.2, 3.4), (5.5, 0.6)
    R = mid(P, Q, 2 / 5)
    return vec_tri(O, P, Q, ('O', 'P', 'Q'), 'p', 'q', marks=[(R, 'R', 60)])


def f_p4a_bearing():
    P = (0, 0)
    Q = pol(P, 3.2, 90 - 70)
    R = pol(Q, 2.0, 90 - 160)
    f = Fig(-0.6, 5.3, -0.8, 3.0, scale=52)
    f.north(P, 1.4); f.north(Q, 1.4)
    f.line(P, Q); f.line(Q, R); f.line(P, R, dash=True, w=1.3)
    f.side(P, Q, '8 km', dist=10, away=R); f.side(Q, R, '5 km', dist=10, away=P)
    f.angle(P, (0, 1), Q, '70°', r=24, ldist=40)
    f.angle(Q, (Q[0], Q[1] + 1), R, '160°', r=18, ldist=38)
    for p, n, d in [(P, 'P', 225), (Q, 'Q', 175), (R, 'R', 315)]:
        f.label(p, n, d, 14)
    return f


def f_m2a_vec():
    O, A, B = (0, 0), (5.4, 0.4), (1.8, 3.4)
    Pp = mid(A, B, 3 / 5)
    return vec_tri(O, A, B, ('O', 'A', 'B'), 'a', 'b', marks=[(Pp, 'P', 45)])


def f_m2a_grid():
    return grid_with([([(2, 1), (5, 1), (5, 3)], 'S', (4.1, 1.55))], -5, 6, -2, 7)


def f_diam(ang=27):
    O = (0, 0); r = 2
    A, C = pol(O, r, 180), pol(O, r, 0)
    B = pol(O, r, 180 - 2 * ang)
    f = Fig(-r - 0.4, r + 0.4, -r - 0.3, r + 0.4, scale=44)
    f.circle(O, r); f.dot(O, 2.4)
    f.poly([A, B, C])
    f.angle(A, B, C, f'{ang}°', r=30, ldist=48)
    for p, n, d in [(A, 'A', 180), (B, 'B', 60), (C, 'C', 0), (O, 'O', 270)]:
        f.label(p, n, d, 14)
    return f


def f_m2a_tri():
    A, B, C = (0, 0), (5, 0), (5, math.sqrt(11))
    return triangle(A, B, C, sides={('A', 'B'): '5 cm', ('B', 'C'): '√11 cm'}, right='B', scale=46, show=False)


def f_parallel_tri(AD, DB, DE_lab=None, BC_lab=None, AD_lab=None, DB_lab=None):
    A, B, C = (1.3, 4.0), (0, 0), (5.2, 0)
    t = AD / (AD + DB)
    D, E = mid(A, B, t), mid(A, C, t)
    f = bbox_fig([A, B, C], 46)
    f.poly([A, B, C]); f.line(D, E)
    f.chevron(D, E, 1, 6); f.chevron(B, C, 1, 6)
    for p, n, d in [(A, 'A', 90), (B, 'B', 225), (C, 'C', 315), (D, 'D', 180), (E, 'E', 0)]:
        f.label(p, n, d, 14)
    if AD_lab:
        f.side(A, D, AD_lab, dist=10, away=C)
    if DB_lab:
        f.side(D, B, DB_lab, dist=10, away=C)
    if DE_lab:
        f.side(D, E, DE_lab, dist=10, away=B)
    if BC_lab:
        f.side(B, C, BC_lab, dist=12, away=A)
    return f


def f_m4a_speed():
    return speed_time([(0, 0), (12, 18), (24, 18), (39, 0)], 42, 20, 3, 2, 8, 9, tevery=2, vevery=2)


def f_m4a_tri():
    B = (0, 0); C = (4.5, 0); A = pol(B, 7.0, 118)
    return triangle(A, B, C, sides={('A', 'B'): '14 cm', ('B', 'C'): '9 cm'}, angles={'B': '118°'}, scale=30)


def f_m4a_pyr():
    return pyramid('10 cm', '12 cm', s=10, h=12, scale=15, names='ABCDV')


def f_frustum(R=8, H=20, r_cut=4, h_cut=10, labs=('8 cm', '20 cm', '10 cm'), scale=11):
    f = Fig(-R - 5, R + 6, -R * 0.45, H + 1, scale=scale)
    ry = 0.28
    f.ellipse((0, 0), R, R * ry, half='top', dash=True)
    f.ellipse((0, 0), R, R * ry, half='bottom')
    top = H - h_cut
    rt = R * h_cut / H
    f.ellipse((0, top), rt, rt * ry)
    f.line((-R, 0), (-rt, top)); f.line((R, 0), (rt, top))
    f.line((-rt, top), (0, H), dash=True, w=1.3); f.line((rt, top), (0, H), dash=True, w=1.3)
    f.line((0, 0), (R, 0), w=1.3)
    f.text((R / 2, -R * ry), labs[0], dy=19, size=14)
    f.line((R + 2.5, 0), (R + 2.5, H), w=1.1); f.line((R + 1.9, 0), (R + 3.1, 0), w=1.1); f.line((R + 1.9, H), (R + 3.1, H), w=1.1)
    f.text((R + 3.0, H / 2), labs[1], anchor='start', size=13)
    f.line((-R - 0.3, top), (-R - 0.3, H), w=1.1); f.line((-R - 0.8, top), (-R + 0.2, top), w=1.1); f.line((-R - 0.8, H), (-R + 0.2, H), w=1.1)
    f.text((-R - 0.6, (top + H) / 2), labs[2], anchor='end', size=13)
    return f


def f_m4a_vec():
    O, A, B = (0, 0), (5.6, 0.3), (2.0, 3.6)
    M, N = mid(O, A), mid(O, B)
    return vec_tri(O, A, B, ('O', 'A', 'B'), 'a', 'b', marks=[(M, 'M', 270), (N, 'N', 160)], extra_lines=[(M, N)], at=0.27)


def f_m4a_tower():
    T, F = (0, 3.0), (0, 0)
    B1 = (3.0 / math.tan(math.radians(52)), 0)
    B2 = (3.0 / math.tan(math.radians(35)), 0)
    f = Fig(-0.8, B2[0] + 0.6, -0.6, 3.5, scale=60)
    f.line(F, T, w=2.4)
    f.line((-0.4, 0), (B2[0] + 0.3, 0))
    f.line(T, (B2[0] + 0.2, 3.0), dash=True, w=1.2)
    f.line(T, B1); f.line(T, B2)
    f.angle(T, (1, 3.0), B2, '35°', r=70, ldist=92)
    f.angle(T, (1, 3.0), B1, '52°', r=30, ldist=50)
    f.side(F, T, '60 m', dist=8, away=B1)
    f.right(F, T, B1, 9)
    f.dot(B1, 3); f.dot(B2, 3)
    f.label(B1, 'Boat', 270, 16, 13); f.label(B2, 'Boat', 270, 16, 13)
    return f


# ------------------------------------------------------------------ diagnostic figures
def f_d_line():
    f = Fig(-3.2, 3.2, -0.5, 2.4, scale=48)
    O = (0, 0)
    f.line((-3, 0), (3, 0)); f.line(O, pol(O, 2.6, 70))
    f.angle(O, (3, 0), pol(O, 1, 70), '(2*x* + 10)°', r=20, ldist=68)
    f.angle(O, (-3, 0), pol(O, 1, 70), '(3*x* + 20)°', r=26, ldist=72)
    return f


def f_d_iso():
    A, B, C = (2, 4.4), (0, 0), (4, 0)
    return triangle(A, B, C, angles={'A': '48°'}, ticks={('A', 'B'): 1, ('A', 'C'): 1}, scale=40)


def f_d_centre():
    O = (0, 0); r = 2
    A, C, B = pol(O, r, 200), pol(O, r, 340), pol(O, r, 95)
    f = Fig(-r - 0.4, r + 0.4, -r - 0.4, r + 0.4, scale=44)
    f.circle(O, r); f.dot(O, 2.4)
    f.poly([A, O, C], close=False); f.poly([A, B, C], close=False)
    f.angle(O, A, C, '124°', r=16, ldist=30)
    for p, n, d in [(A, 'A', 200), (B, 'B', 95), (C, 'C', 340), (O, 'O', 90)]:
        f.label(p, n, d, 14)
    return f


def f_d_cyclic():
    O = (0, 0); r = 2
    A, B, C, Dd = pol(O, r, 215), pol(O, r, 120), pol(O, r, 20), pol(O, r, 290)
    f = Fig(-r - 0.4, r + 0.4, -r - 0.4, r + 0.4, scale=44)
    f.circle(O, r)
    f.poly([A, B, C, Dd])
    f.angle(A, B, Dd, '3*x*°', r=22, ldist=40)
    f.angle(C, B, Dd, '(*x* + 40)°', r=22, ldist=52)
    for p, n, d in [(A, 'A', 215), (B, 'B', 120), (C, 'C', 20), (Dd, 'D', 290)]:
        f.label(p, n, d, 14)
    return f


def f_d_tangent():
    O = (0, 0); r = 1.6
    T = (0, -r); P = (r * math.tan(math.radians(52)), -r)
    f = Fig(-r - 0.3, P[0] + 0.5, -r - 0.5, r + 0.3, scale=44)
    f.circle(O, r); f.dot(O, 2.4)
    f.line((-1.2, -r), (P[0] + 0.3, -r)); f.line(O, T, w=1.3); f.line(O, P, w=1.3)
    f.angle(O, T, P, '52°', r=20, ldist=34)
    for p, n, d in [(O, 'O', 120), (T, 'T', 250), (P, 'P', 300)]:
        f.label(p, n, d, 14)
    return f


def f_d_chord():
    O = (0, 0); r = 10
    A, B = (-8, -6), (8, -6)
    f = Fig(-r - 1, r + 1, -r - 1, r + 1, scale=8.5)
    f.circle(O, r); f.dot(O, 2.4); f.label(O, 'O', 90, 12)
    f.line(A, B); f.line(O, (0, -6), dash=True, w=1.3)
    f.right((0, -6), (0, 0), B, 8)
    f.side(A, B, '16 cm', dist=12, away=O)
    f.side(O, (0, -6), '6 cm', dist=6, away=(3, -3))
    return f


def f_d_soh1():
    A, B, C = (0, 0), (7.2, 0), (7.2, 5.4)
    return triangle(A, B, C, sides={('A', 'B'): '7.2 cm', ('B', 'C'): '5.4 cm'}, right='B', scale=32)


def f_d_soh2():
    A, C = (0, 0), (15 * math.cos(math.radians(38)), 0)
    B = (C[0], 15 * math.sin(math.radians(38)))
    return triangle(A, B, C, sides={('A', 'B'): '15 cm'}, angles={'A': '38°'}, right='C', scale=24)


def f_d_exact():
    A, B = (0, 0), (4, 0)
    C = (4, 4 * math.tan(math.radians(60)))
    return triangle(A, B, C, sides={('A', 'C'): '8 cm'}, angles={'A': '60°'}, right='B', scale=30)


def f_d_cliff():
    f = Fig(-0.8, 5.0, -0.5, 2.9, scale=56)
    T, F = (0, 2.4), (0, 0)
    Bt = (2.4 / math.tan(math.radians(28)), 0)
    f.poly([(-0.8, 0), F, T, (-0.8, 2.4)], close=False, w=2.2)
    f.line(F, (Bt[0] + 0.4, 0))
    f.line(T, (Bt[0] + 0.3, 2.4), dash=True, w=1.2)
    f.line(T, Bt)
    f.angle(T, (1, 2.4), Bt, '28°', r=34, ldist=50)
    f.side(F, T, '45 m', dist=8, away=(1, 1))
    f.dot(Bt, 3); f.label(Bt, 'Boat', 270, 16, 13)
    return f


def f_d_bearing():
    P = (0, 0); Q = pol(P, 3.0, 90 - 40)
    f = Fig(-0.6, 2.6, -0.5, 3.0, scale=56)
    f.north(P, 2.2)
    f.line(P, Q)
    f.angle(P, (0, 1), Q, '40°', r=30, ldist=44)
    f.side(P, Q, '12 km', dist=10, away=(0, 2))
    f.dot(P, 2.6); f.dot(Q, 2.6)
    return f


def f_d_sine1():
    A = (0, 0); C_ = 180 - 52 - 71
    b = 9 * math.sin(math.radians(71)) / math.sin(math.radians(52))
    C = (b, 0) if False else pol(A, b, 0)
    B = pol(A, 9 * math.sin(math.radians(C_)) / math.sin(math.radians(52)), 52)
    return triangle(A, B, C, sides={('B', 'C'): '9 cm'}, angles={'A': '52°', 'B': '71°'}, scale=30)


def f_d_sine2():
    A = (0, 0); B = pol(A, 11, 40)
    C_ang = math.asin(11 * math.sin(math.radians(40)) / 8)
    Bang = math.pi - math.radians(40) - C_ang
    b = 8 * math.sin(Bang) / math.sin(math.radians(40))
    C = (b, 0)
    return triangle(A, B, C, sides={('A', 'B'): '11 cm', ('B', 'C'): '8 cm'}, angles={'A': '40°'}, scale=24)


def f_d_cos1():
    A, B = (0, 0), (11, 0)
    x = (36 - 64 + 121) / 22
    C = (x, math.sqrt(36 - x * x))
    return triangle(A, B, C, sides={('A', 'B'): '11 cm', ('A', 'C'): '6 cm', ('B', 'C'): '8 cm'}, scale=26, show=False)


def f_d_cos2():
    P = (0, 0); R = (11, 0); Q = pol(P, 8, 35)
    return triangle(P, Q, R, names=('P', 'Q', 'R'), sides={('P', 'Q'): '8 cm', ('P', 'R'): '11 cm'}, angles={'P': '35°'}, scale=26)


def f_d_cuboid():
    return cuboid(8, 5, 4, labels=('8 cm', '5 cm', '4 cm'), scale=26)


def f_d_pyr():
    return pyramid('6 cm', '9 cm', s=6, h=9, scale=20)


def f_d_enl():
    return grid_with([([(2, 1), (4, 1), (2, 2)], 'P', (2.55, 1.35)), ([(3, 2), (7, 2), (3, 4)], 'Q', (3.85, 2.6))], -1, 8, -1, 5)


def f_d_mid():
    O, A, B = (0, 0), (5.4, 0.3), (1.6, 3.4)
    return vec_tri(O, A, B, marks=[(mid(A, B), 'M', 45)])


def f_d_quarter():
    O, A, B = (0, 0), (5.4, 0.3), (1.6, 3.4)
    return vec_tri(O, A, B, marks=[(mid(A, B, 1 / 4), 'P', 45)])


def f_d_speed():
    return speed_time([(0, 0), (8, 24), (20, 24)], 22, 28, 2, 4, 14, 7, tevery=2, vevery=1)


def f_d_trap():
    A, B, C, Dd = (0, 0), (11, 0), (8.5, 5), (1.5, 5)
    f = bbox_fig([A, B, C, Dd], 24)
    f.poly([A, B, C, Dd])
    f.line(Dd, (1.5, 0), dash=True, w=1.3); f.right((1.5, 0), (1.5, 1), (2, 0), 8)
    ctr = (5.5, 2.5)
    f.side(A, B, '11 cm', dist=12, away=ctr); f.side(Dd, C, '7 cm', dist=12, away=ctr); f.side((1.5, 0), Dd, '5 cm', dist=6, away=(0, 2.5))
    f.chevron(A, B, 1, 6, 0.75); f.chevron(Dd, C, 1, 6, 0.75)
    return f


def f_d_semi():
    f = Fig(-0.3, 16.6, -0.6, 8.6, scale=17)
    f.poly([(12, 0), (0, 0), (0, 8), (12, 8)], close=False)
    f.line((12, 0), (12, 8), dash=True, w=1.2)
    f.arc((12, 4), 4, -90, 90)
    f.side((0, 0), (12, 0), '12 cm', dist=12, away=(6, 4)); f.side((0, 0), (0, 8), '8 cm', dist=8, away=(6, 4))
    return f


def f_sector(r, ang):
    return lambda: sector(f'{r} cm', ang, r=2.6)


def f_d_prism():
    def p3(x, y, z, k=0.55, ang=30):
        return (x + k * y * math.cos(math.radians(ang)), z + k * y * math.sin(math.radians(ang)))
    A, B, C = p3(0, 0, 0), p3(8, 0, 0), p3(0, 0, 6)
    A2, B2, C2 = p3(0, 15, 0), p3(8, 15, 0), p3(0, 15, 6)
    f = bbox_fig([A, B, C, A2, B2, C2], 16, 30)
    f.poly([A, B, C]); f.line(B, B2); f.line(C, C2); f.line(B2, C2); f.line(A, A2, dash=True, w=1.3)
    f.line(A2, B2, dash=True, w=1.3); f.line(A2, C2, dash=True, w=1.3)
    f.right(A, B, C, 8)
    f.side(A, B, '8 cm', dist=12, away=C); f.side(A, C, '6 cm', dist=8, away=B); f.side(B, B2, '15 cm', dist=10, away=C)
    return f


def f_d_cone():
    return cone('6 cm', '8 cm', None, r=1.8, h=2.4, scale=48)


def f_d_cylhemi():
    r, h = 1.3, 3.0
    f = Fig(-r - 0.3, r + 1.6, -0.6, h + r + 0.3, scale=40)
    ry = r * 0.28
    f.ellipse((0, h), r, ry, half='bottom')
    f.ellipse((0, h), r, ry, half='top', dash=True)
    f.ellipse((0, 0), r, ry, half='top', dash=True)
    f.ellipse((0, 0), r, ry, half='bottom')
    f.line((-r, 0), (-r, h)); f.line((r, 0), (r, h))
    f.arc((0, h), r, 0, 180)
    f.line((0, 0), (r, 0), w=1.2); f.text((r / 2, -ry), '3 cm', dy=19, size=14)
    f.side((r, h), (r, 0), '10 cm', dist=8, away=(0, h / 2))
    return f


def f_d_frustum():
    return f_frustum(6, 12, 2, 4, ('6 cm', '12 cm', '4 cm'), scale=13)


# ------------------------------------------------------------------ mock version B
def f_m2b_vec():
    O, A, B = (0, 0), (5.4, 0.4), (1.8, 3.4)
    return vec_tri(O, A, B, ('O', 'A', 'B'), 'a', 'b', marks=[(mid(A, B, 1 / 4), 'P', 45)])


def f_m2b_centre():
    O = (0, 0); r = 2
    A, C, B = pol(O, r, 206), pol(O, r, 334), pol(O, r, 95)
    f = Fig(-r - 0.4, r + 0.4, -r - 0.4, r + 0.4, scale=44)
    f.circle(O, r); f.dot(O, 2.4)
    f.poly([A, O, C], close=False); f.poly([A, B, C], close=False)
    f.angle(O, A, C, '128°', r=16, ldist=30)
    for p, n, d in [(A, 'A', 206), (B, 'B', 95), (C, 'C', 334), (O, 'O', 90)]:
        f.label(p, n, d, 14)
    return f


def f_m4b_tri():
    P = (0, 0); R = (5.6, 0); Q = pol(P, 4.25, 47)
    return triangle(P, Q, R, names=('P', 'Q', 'R'), sides={('P', 'Q'): '8.5 cm', ('P', 'R'): '11.2 cm'}, angles={'P': '47°'}, scale=40)


def f_m4b_cylhemi():
    r, h = 1.3, 2.6
    f = Fig(-r - 0.3, r + 1.6, -0.6, h + r + 0.3, scale=40)
    ry = r * 0.28
    f.ellipse((0, h), r, ry, half='bottom')
    f.ellipse((0, h), r, ry, half='top', dash=True)
    f.ellipse((0, 0), r, ry, half='top', dash=True)
    f.ellipse((0, 0), r, ry, half='bottom')
    f.line((-r, 0), (-r, h)); f.line((r, 0), (r, h))
    f.arc((0, h), r, 0, 180)
    f.line((0, 0), (r, 0), w=1.2); f.text((r / 2, -ry), '3 cm', dy=19, size=14)
    f.side((r, h), (r, 0), '8 cm', dist=8, away=(0, h / 2))
    return f


def f_m4b_ladder():
    F, W, T = (0, 0), (2.1, 0), (2.1, math.sqrt(6.5 ** 2 - 2.1 ** 2))
    return triangle(F, W, T, names=('F', 'W', 'T'), sides={('F', 'W'): '2.1 m', ('F', 'T'): '6.5 m'}, right='W', scale=30, show=False)


# ------------------------------------------------------------------ registry: name -> (folder, draw, alt, caption)
FIGS = {
    'p2a-vectors': ('exam', f_p2a_vec, 'Parallelogram OABC. OA is labelled a and OC is labelled c. M is the midpoint of AB and N is a point on the diagonal OB, joined to M.', NTS),
    'p2a-grid-T': ('exam', f_p2a_grid, 'A coordinate grid from x = −7 to 6 and y = −5 to 4 with triangle T drawn on it.', None),
    'p2a-tangents': ('exam', f_tangents, 'A circle with centre O. Tangents from P touch the circle at A and B. Angle APB is 48°.', NTS),
    'p2a-sector': ('exam', lambda: sector('6 cm', 150, r=2.4), 'A sector with radius 6 cm and angle 150°.', NTS),
    'p2a-cone': ('exam', lambda: cone('3 cm', None, '5 cm', r=1.5, h=2.6), 'A cone with base radius 3 cm and slant height 5 cm.', NTS),
    'p2a-tri30': ('exam', f_tri30, 'Right-angled triangle ABC with the right angle at B. Angle A is 30° and AC is 12 cm.', NTS),
    'p4a-speed': ('exam', f_p4a_speed, 'Speed–time graph. The speed rises in a straight line from 0 m/s at 0 s to 20 m/s at 8 s, stays at 20 m/s until 38 s, then falls in a straight line to 0 m/s at 50 s.', None),
    'p4a-triangle': ('exam', f_p4a_tri, 'Triangle ABC with AB = 9.2 cm, AC = 12.5 cm and angle BAC = 64°.', NTS),
    'p4a-cuboid': ('exam', f_p4a_cuboid, 'Cuboid ABCDEFGH with base ABCD. AB = 12 cm, BC = 5 cm and CG = 7 cm. The diagonal AG and the base diagonal AC are drawn.', NTS),
    'p4a-sector': ('exam', lambda: sector('15 cm', 108, r=2.6), 'A sector with radius 15 cm and angle 108°.', NTS),
    'p4a-tree': ('exam', f_tree, 'Tree diagram. Rain 0.3, no rain 0.7. After rain: late 0.4, not late 0.6. After no rain: late 0.15, not late 0.85.', None),
    'p4a-vectors': ('exam', f_p4a_vec, 'Triangle OPQ. OP is labelled p and OQ is labelled q. R is a point on PQ.', NTS),
    'p4a-bearing': ('exam', f_p4a_bearing, 'A boat sails 8 km from P to Q on a bearing of 070°, then 5 km from Q to R on a bearing of 160°. North lines are drawn at P and Q.', NTS),
    'm2a-vectors': ('exam', f_m2a_vec, 'Triangle OAB. OA is labelled a and OB is labelled b. P is a point on AB.', NTS),
    'm2a-grid-S': ('exam', f_m2a_grid, 'A coordinate grid from x = −5 to 6 and y = −2 to 7 with triangle S drawn on it.', None),
    'm2a-diameter': ('exam', f_diam, 'A circle with centre O. AC is a diameter and B is on the circle. Angle BAC is 27°.', NTS),
    'm2a-sector': ('exam', lambda: sector('8 cm', 45, r=3.0), 'A sector with radius 8 cm and angle 45°.', NTS),
    'm2a-cylinder': ('exam', lambda: cylinder('3 cm', '8 cm'), 'A cylinder with radius 3 cm and height 8 cm.', NTS),
    'm2a-parallel': ('exam', lambda: f_parallel_tri(6, 3, None, '12 cm', '6 cm', '3 cm'), 'Triangle ABC with D on AB and E on AC. DE is parallel to BC. AD = 6 cm, DB = 3 cm and BC = 12 cm.', NTS),
    'm4a-speed': ('exam', f_m4a_speed, 'Speed–time graph. The speed rises in a straight line from 0 m/s at 0 s to 18 m/s at 12 s, stays at 18 m/s until 24 s, then falls in a straight line to 0 m/s at 39 s.', None),
    'm4a-triangle': ('exam', f_m4a_tri, 'Triangle ABC with AB = 14 cm, BC = 9 cm and angle ABC = 118°.', NTS),
    'm4a-pyramid': ('exam', f_m4a_pyr, 'A pyramid with a square base ABCD of side 10 cm. The vertex V is 12 cm vertically above the centre of the base.', NTS),
    'm4a-frustum': ('exam', lambda: f_frustum(), 'A cone of radius 8 cm and height 20 cm. A small cone of height 10 cm is cut from the top, leaving a frustum.', NTS),
    'm4a-vectors': ('exam', f_m4a_vec, 'Triangle OAB. OA is labelled a and OB is labelled b. M is the midpoint of OA, N is the midpoint of OB, and MN is drawn.', NTS),
    'm4a-tower': ('exam', f_m4a_tower, 'A vertical tower 60 m tall. From the top, the angles of depression of two boats in a line with the tower are 52° and 35°.', NTS),
    'm2b-grid-T': ('exam', lambda: grid_with([([(1, 1), (3, 1), (1, 4)], 'T', (1.55, 1.75))], -6, 5, -5, 5), 'A coordinate grid from x = −6 to 5 and y = −5 to 5 with triangle T drawn on it. T has vertices (1, 1), (3, 1) and (1, 4).', None),
    'm2b-vectors': ('exam', f_m2b_vec, 'Triangle OAB. OA is labelled a and OB is labelled b. P is a point on AB, nearer to A.', NTS),
    'm2b-centre': ('exam', f_m2b_centre, 'A circle with centre O. A, B and C are on the circle, with B on the major arc. Angle AOC is 128°.', NTS),
    'm4b-speed': ('exam', lambda: speed_time([(0, 0), (8, 20), (28, 20), (40, 0)], 42, 24, 2, 2, 7, 8, tevery=4, vevery=2), 'Speed–time graph. The speed rises in a straight line from 0 m/s at 0 s to 20 m/s at 8 s, stays at 20 m/s until 28 s, then falls in a straight line to 0 m/s at 40 s.', None),
    'm4b-triangle': ('exam', f_m4b_tri, 'Triangle PQR with PQ = 8.5 cm, PR = 11.2 cm and angle QPR = 47°.', NTS),
    'm4b-cuboid': ('exam', lambda: cuboid(10, 6, 4, labels=('10 cm', '6 cm', '4 cm'), scale=22), 'Cuboid ABCDEFGH with base ABCD. AB = 10 cm, BC = 6 cm and CG = 4 cm. The diagonal AG and the base diagonal AC are drawn.', NTS),
    'm4b-cylhemi': ('exam', f_m4b_cylhemi, 'A solid made from a cylinder of radius 3 cm and height 8 cm with a hemisphere on top.', NTS),
    'm4b-ladder': ('exam', f_m4b_ladder, 'A ladder 6.5 m long leans against a vertical wall. Its foot is 2.1 m from the wall.', NTS),
    # diagnostic
    'd-line': ('diagnostic', f_d_line, 'Two angles on a straight line, (3x + 20)° and (2x + 10)°.', NTS),
    'd-isosceles': ('diagnostic', f_d_iso, 'Triangle ABC with AB = AC marked as equal and angle BAC = 48°.', NTS),
    'd-centre': ('diagnostic', f_d_centre, 'Circle with centre O. A, B and C are on the circle, with B on the major arc. Angle AOC is 124°.', NTS),
    'd-cyclic': ('diagnostic', f_d_cyclic, 'Cyclic quadrilateral ABCD. Angle DAB is 3x° and angle BCD is (x + 40)°.', NTS),
    'd-tangent': ('diagnostic', f_d_tangent, 'Circle with centre O. PT is a tangent at T. Angle TOP is 52°.', NTS),
    'd-chord': ('diagnostic', f_d_chord, 'Circle with centre O. A chord of length 16 cm is 6 cm from the centre.', NTS),
    'd-parallel': ('diagnostic', lambda: f_parallel_tri(4, 6, '5 cm', None, '4 cm', '6 cm'), 'Triangle ABC with D on AB and E on AC. DE is parallel to BC. AD = 4 cm, DB = 6 cm and DE = 5 cm.', NTS),
    'd-soh1': ('diagnostic', f_d_soh1, 'Right-angled triangle ABC with the right angle at B. AB = 7.2 cm and BC = 5.4 cm.', NTS),
    'd-soh2': ('diagnostic', f_d_soh2, 'Right-angled triangle ABC with the right angle at C. AB = 15 cm and angle BAC = 38°.', NTS),
    'd-exact': ('diagnostic', f_d_exact, 'Right-angled triangle ABC with the right angle at B. Angle BAC = 60° and AC = 8 cm.', NTS),
    'd-cliff': ('diagnostic', f_d_cliff, 'A vertical cliff 45 m high. From the top, the angle of depression of a boat is 28°.', NTS),
    'd-bearing': ('diagnostic', f_d_bearing, 'A ship sails 12 km on a bearing of 040°, measured clockwise from north.', NTS),
    'd-sine1': ('diagnostic', f_d_sine1, 'Triangle ABC with angle A = 52°, angle B = 71° and BC = 9 cm.', NTS),
    'd-sine2': ('diagnostic', f_d_sine2, 'Triangle ABC with AB = 11 cm, BC = 8 cm and angle A = 40°.', NTS),
    'd-cos1': ('diagnostic', f_d_cos1, 'A triangle with sides 6 cm, 8 cm and 11 cm.', NTS),
    'd-cos2': ('diagnostic', f_d_cos2, 'Triangle PQR with PQ = 8 cm, PR = 11 cm and angle QPR = 35°.', NTS),
    'd-cuboid': ('diagnostic', f_d_cuboid, 'Cuboid ABCDEFGH measuring 8 cm by 5 cm by 4 cm, with the diagonal AG and the base diagonal AC drawn.', NTS),
    'd-pyramid': ('diagnostic', f_d_pyr, 'A pyramid with a square base of side 6 cm. The vertex V is 9 cm vertically above the centre of the base.', NTS),
    'd-enlarge': ('diagnostic', f_d_enl, 'A coordinate grid from x = −1 to 8 and y = −1 to 5. Triangle P has vertices (2, 1), (4, 1) and (2, 2). Triangle Q has vertices (3, 2), (7, 2) and (3, 4).', None),
    'd-midpoint': ('diagnostic', f_d_mid, 'Triangle OAB. OA is labelled a and OB is labelled b. M is the midpoint of AB.', NTS),
    'd-quarter': ('diagnostic', f_d_quarter, 'Triangle OAB. OA is labelled a and OB is labelled b. P is a point on AB.', NTS),
    'd-speed': ('diagnostic', f_d_speed, 'Speed–time graph. The speed rises in a straight line from 0 m/s at 0 s to 24 m/s at 8 s, then stays at 24 m/s until 20 s.', None),
    'd-trapezium': ('diagnostic', f_d_trap, 'A trapezium with parallel sides 7 cm and 11 cm, 5 cm apart.', NTS),
    'd-semicircle': ('diagnostic', f_d_semi, 'A rectangle 12 cm by 8 cm with a semicircle joined to one of its 8 cm sides.', NTS),
    'd-sector9': ('diagnostic', lambda: sector('9 cm', 80, r=2.6), 'A sector with radius 9 cm and angle 80°.', NTS),
    'd-sector7': ('diagnostic', lambda: sector('7 cm', 135, r=2.4), 'A sector with radius 7 cm and angle 135°.', NTS),
    'd-prism': ('diagnostic', f_d_prism, 'A prism whose cross-section is a right-angled triangle with shorter sides 6 cm and 8 cm. The prism is 15 cm long.', NTS),
    'd-cone': ('diagnostic', f_d_cone, 'A cone with base radius 6 cm and perpendicular height 8 cm.', NTS),
    'd-cylhemi': ('diagnostic', f_d_cylhemi, 'A solid made from a cylinder of radius 3 cm and height 10 cm with a hemisphere on top.', NTS),
    'd-frustum': ('diagnostic', f_d_frustum, 'A cone of radius 6 cm and height 12 cm. A small cone of height 4 cm is cut from the top, leaving a frustum.', NTS),
}


def make(name):
    """Draw one figure and return the dict stored with the question."""
    folder, draw, alt, cap = FIGS[name]
    w, h = draw().save(SITE / folder / 'figs' / f'{name}.svg')
    d = {'src': f'figs/{name}.svg', 'alt': alt, 'w': w}
    if cap:
        d['cap'] = cap
    return d


if __name__ == '__main__':
    rows = []
    for n in FIGS:
        d = make(n)
        rows.append(f'<div style="display:inline-block;vertical-align:top;margin:8px;padding:8px;border:1px solid #ddd;background:#fff"><div style="font:12px sans-serif">{n}</div>'
                    f'<img src="../{FIGS[n][0]}/{d["src"]}" style="max-width:{d["w"]}px"><div style="font:10px sans-serif;text-align:right">{d.get("cap", "")}</div></div>')
    (SITE / 'tools' / 'figs-gallery.html').write_text('<!doctype html><body style="background:#f4f5f7;width:1500px">' + ''.join(rows) + '</body>')
    print(len(FIGS), 'figures drawn; gallery at 0580/tools/figs-gallery.html')
