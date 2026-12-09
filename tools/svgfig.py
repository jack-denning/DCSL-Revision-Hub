"""Small SVG drawing helper for question diagrams (shared by all the hubs' build tools).

Coordinates are in 'world' units (y up); `scale` pixels per unit. Text markup: *x* is italic, #a# is bold (vectors).
Usage:
    f = Fig(-1, 6, -1, 4, scale=50)
    f.poly([(0, 0), (5, 0), (2, 3)]); f.label((0, 0), 'A', 225)
    f.save('figs/name.svg')
The SVG has no background and uses one ink colour, so it reads the same in colour and black-and-white mode.
"""
import html
import math
import pathlib
import re

INK = '#1d2733'
GRID = '#c9d1db'
FONT = "Helvetica, Arial, sans-serif"


def _f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def _spans(s):
    out = []
    for t in re.split(r'(\*[^*]+\*|#[^#]+#)', s):
        if not t:
            continue
        if t[0] == '*' and len(t) > 2:
            out.append(f'<tspan font-style="italic">{html.escape(t[1:-1])}</tspan>')
        elif t[0] == '#' and len(t) > 2:
            out.append(f'<tspan font-weight="700">{html.escape(t[1:-1])}</tspan>')
        else:
            out.append(html.escape(t))
    return ''.join(out)


class Fig:
    def __init__(self, xmin, xmax, ymin, ymax, scale=40, pad=22, yscale=None):
        self.x0, self.x1, self.y0, self.y1 = xmin, xmax, ymin, ymax
        self.sx = scale
        self.sy = yscale if yscale is not None else scale
        self.pad = pad
        self.el = []
        self.w = (xmax - xmin) * self.sx + 2 * pad
        self.h = (ymax - ymin) * self.sy + 2 * pad

    # ---- coordinates
    def X(self, x):
        return self.pad + (x - self.x0) * self.sx

    def Y(self, y):
        return self.pad + (self.y1 - y) * self.sy

    def P(self, p):
        return self.X(p[0]), self.Y(p[1])

    # ---- shapes
    def line(self, p, q, dash=False, w=1.6, col=INK):
        (a, b), (c, d) = self.P(p), self.P(q)
        da = ' stroke-dasharray="6 4"' if dash else ''
        self.el.append(f'<line x1="{_f(a)}" y1="{_f(b)}" x2="{_f(c)}" y2="{_f(d)}" stroke="{col}" stroke-width="{w}"{da} stroke-linecap="round"/>')

    def poly(self, pts, close=True, dash=False, w=1.6, fill='none'):
        s = ' '.join(f'{_f(a)},{_f(b)}' for a, b in map(self.P, pts))
        da = ' stroke-dasharray="6 4"' if dash else ''
        tag = 'polygon' if close else 'polyline'
        self.el.append(f'<{tag} points="{s}" fill="{fill}" stroke="{INK}" stroke-width="{w}"{da} stroke-linejoin="round"/>')

    def circle(self, c, r, dash=False, w=1.6, fill='none'):
        a, b = self.P(c)
        da = ' stroke-dasharray="6 4"' if dash else ''
        self.el.append(f'<ellipse cx="{_f(a)}" cy="{_f(b)}" rx="{_f(r * self.sx)}" ry="{_f(r * self.sy)}" fill="{fill}" stroke="{INK}" stroke-width="{w}"{da}/>')

    def ellipse(self, c, rx, ry, dash=False, w=1.6, half=None):
        """half='bottom' or 'top' draws only that half (for the hidden back of a cylinder or cone base)."""
        a, b = self.P(c)
        RX, RY = rx * self.sx, ry * self.sy
        da = ' stroke-dasharray="5 4"' if dash else ''
        if half is None:
            self.el.append(f'<ellipse cx="{_f(a)}" cy="{_f(b)}" rx="{_f(RX)}" ry="{_f(RY)}" fill="none" stroke="{INK}" stroke-width="{w}"{da}/>')
            return
        sweep = 0 if half == 'bottom' else 1
        self.el.append(f'<path d="M{_f(a - RX)},{_f(b)} A{_f(RX)},{_f(RY)} 0 0 {sweep} {_f(a + RX)},{_f(b)}" fill="none" stroke="{INK}" stroke-width="{w}"{da}/>')

    def arc(self, c, r, a0, a1, w=1.6, dash=False):
        """Arc anticlockwise from angle a0 to a1 (degrees)."""
        pts = [(c[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / 48)), c[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / 48))) for i in range(49)]
        self.poly(pts, close=False, w=w, dash=dash)

    def dot(self, p, r=2.8):
        a, b = self.P(p)
        self.el.append(f'<circle cx="{_f(a)}" cy="{_f(b)}" r="{r}" fill="{INK}"/>')

    def cross(self, p, s=4):
        a, b = self.P(p)
        self.el.append(f'<path d="M{_f(a - s)},{_f(b - s)} L{_f(a + s)},{_f(b + s)} M{_f(a - s)},{_f(b + s)} L{_f(a + s)},{_f(b - s)}" stroke="{INK}" stroke-width="1.6"/>')

    # ---- text
    def text(self, p, s, anchor='middle', size=15, dy=5, dx=0, bold=False):
        a, b = self.P(p)
        spans = _spans(s)
        fw = ' font-weight="600"' if bold else ''
        self.el.append(f'<text x="{_f(a + dx)}" y="{_f(b + dy)}" font-family="{FONT}" font-size="{size}" fill="{INK}" text-anchor="{anchor}"{fw}>{spans}</text>')

    def label(self, p, s, deg, dist=15, size=15):
        """Text placed `dist` pixels from point p in the direction `deg` (0 = right, 90 = up)."""
        a, b = self.P(p)
        a += dist * math.cos(math.radians(deg))
        b -= dist * math.sin(math.radians(deg))
        spans = _spans(s)
        self.el.append(f'<text x="{_f(a)}" y="{_f(b + size * 0.35)}" font-family="{FONT}" font-size="{size}" fill="{INK}" text-anchor="middle">{spans}</text>')

    def side(self, p, q, s, out=1, dist=14, size=14, away=None, t=0.5):
        """Label the middle of segment pq, pushed out to one side. With `away` (a world point, e.g. the centre of
        the shape) the label goes on the side of pq away from that point; otherwise out = +1 or −1 picks the side."""
        (a, b), (c, d) = self.P(p), self.P(q)
        mx, my = a + (c - a) * t, b + (d - b) * t
        L = math.hypot(c - a, d - b) or 1
        nx, ny = -(d - b) / L, (c - a) / L
        if away is not None:
            ax, ay = self.P(away)
            if (ax - mx) * nx + (ay - my) * ny > 0:
                nx, ny = -nx, -ny
        else:
            nx, ny = nx * out, ny * out
        # beside a steep side the text starts (or ends) at the offset point, so long labels don't cross the line
        anchor = 'middle' if abs(nx) < 0.6 else ('start' if nx > 0 else 'end')
        k = dist if anchor == 'middle' else dist * 0.6
        self.el.append(f'<text x="{_f(mx + nx * k)}" y="{_f(my + ny * k + size * 0.35)}" font-family="{FONT}" font-size="{size}" fill="{INK}" text-anchor="{anchor}">{_spans(s)}</text>')

    # ---- angle marks
    def _dir(self, v, p):
        (a, b), (c, d) = self.P(v), self.P(p)
        return math.degrees(math.atan2(-(d - b), c - a))

    def angle(self, v, p, q, label=None, r=22, ldist=None, size=14):
        """Arc at vertex v between rays v→p and v→q (the smaller angle), with an optional label inside."""
        t1, t2 = self._dir(v, p), self._dir(v, q)
        d = (t2 - t1) % 360
        if d > 180:
            t1, t2 = t2, t1
            d = 360 - d
        a, b = self.P(v)
        pts = [(a + r * math.cos(math.radians(t1 + d * i / 30)), b - r * math.sin(math.radians(t1 + d * i / 30))) for i in range(31)]
        self.el.append('<polyline points="' + ' '.join(f'{_f(x)},{_f(y)}' for x, y in pts) + f'" fill="none" stroke="{INK}" stroke-width="1.3"/>')
        if label:
            mid = math.radians(t1 + d / 2)
            L = ldist or (r + 14 + 2 * len(label))
            spans = _spans(label)
            self.el.append(f'<text x="{_f(a + L * math.cos(mid))}" y="{_f(b - L * math.sin(mid) + size * 0.35)}" font-family="{FONT}" font-size="{size}" fill="{INK}" text-anchor="middle">{spans}</text>')

    def right(self, v, p, q, s=11):
        """Right-angle square at v between rays v→p and v→q."""
        (a, b), (c, d), (e, g) = self.P(v), self.P(p), self.P(q)
        u = ((c - a), (d - b)); L = math.hypot(*u); u = (u[0] / L * s, u[1] / L * s)
        w = ((e - a), (g - b)); M = math.hypot(*w); w = (w[0] / M * s, w[1] / M * s)
        pts = [(a + u[0], b + u[1]), (a + u[0] + w[0], b + u[1] + w[1]), (a + w[0], b + w[1])]
        self.el.append('<polyline points="' + ' '.join(f'{_f(x)},{_f(y)}' for x, y in pts) + f'" fill="none" stroke="{INK}" stroke-width="1.3"/>')

    def ticks(self, p, q, n=1, s=6):
        """n equal-length marks across the middle of segment pq."""
        (a, b), (c, d) = self.P(p), self.P(q)
        L = math.hypot(c - a, d - b)
        ux, uy = (c - a) / L, (d - b) / L
        nx, ny = -uy, ux
        mx, my = (a + c) / 2, (b + d) / 2
        for i in range(n):
            o = (i - (n - 1) / 2) * 5
            x, y = mx + ux * o, my + uy * o
            self.el.append(f'<line x1="{_f(x - nx * s)}" y1="{_f(y - ny * s)}" x2="{_f(x + nx * s)}" y2="{_f(y + ny * s)}" stroke="{INK}" stroke-width="1.4"/>')

    def chevron(self, p, q, n=1, s=6, at=0.5):
        """Parallel-line arrow marks (>) on segment pq."""
        (a, b), (c, d) = self.P(p), self.P(q)
        L = math.hypot(c - a, d - b)
        ux, uy = (c - a) / L, (d - b) / L
        nx, ny = -uy, ux
        mx, my = a + (c - a) * at, b + (d - b) * at
        for i in range(n):
            o = (i - (n - 1) / 2) * 6
            x, y = mx + ux * o, my + uy * o
            self.el.append(f'<polyline points="{_f(x - ux * s - nx * s)},{_f(y - uy * s - ny * s)} {_f(x)},{_f(y)} {_f(x - ux * s + nx * s)},{_f(y - uy * s + ny * s)}" fill="none" stroke="{INK}" stroke-width="1.5"/>')

    def arrow(self, p, q, at=1.0, w=1.6, dash=False):
        """Segment pq with an arrowhead at fraction `at` along it (1.0 = the end; 0.55 for a vector on a side)."""
        self.line(p, q, dash=dash, w=w)
        self.chevron(p, q, 1, 7, at)

    def north(self, p, length=1.0):
        a = (p[0], p[1] + length)
        self.arrow(p, a, 1.0, w=1.3)
        self.label(a, 'N', 90, 10, 13)

    # ---- graphs
    def grid(self, x0=None, x1=None, y0=None, y1=None, step=1, ystep=None):
        x0 = self.x0 if x0 is None else x0; x1 = self.x1 if x1 is None else x1
        y0 = self.y0 if y0 is None else y0; y1 = self.y1 if y1 is None else y1
        ys = ystep or step
        x = x0
        while x <= x1 + 1e-9:
            self.line((x, y0), (x, y1), w=0.8, col=GRID); x += step
        y = y0
        while y <= y1 + 1e-9:
            self.line((x0, y), (x1, y), w=0.8, col=GRID); y += ys

    def axes(self, x0, x1, y0, y1, xstep=1, ystep=1, xlabel='*x*', ylabel='*y*', every=1, yevery=None, origin_label=True, xfmt=None, yfmt=None):
        self.arrow((x0, 0 if y0 <= 0 <= y1 else y0), (x1, 0 if y0 <= 0 <= y1 else y0), w=1.4)
        self.arrow((0 if x0 <= 0 <= x1 else x0, y0), (0 if x0 <= 0 <= x1 else x0, y1), w=1.4)
        ax = 0 if y0 <= 0 <= y1 else y0
        ay = 0 if x0 <= 0 <= x1 else x0
        yevery = yevery or every
        k = 0
        v = math.ceil(x0 / xstep) * xstep
        while v < x1 - 1e-9:
            if abs(v - ay) > 1e-9 or (origin_label and abs(v) < 1e-9 and not (x0 < 0 < x1)):
                if k % every == 0:
                    self.line((v, ax), (v, ax - 3 / self.sy), w=1.2)
                    self.text((v, ax), xfmt(v) if xfmt else _f(v), size=12, dy=17)
            v += xstep; k += 1
        k = 0
        v = math.ceil(y0 / ystep) * ystep
        while v < y1 - 1e-9:
            if abs(v - ax) > 1e-9:
                if k % yevery == 0:
                    self.line((ay, v), (ay - 3 / self.sx, v), w=1.2)
                    self.text((ay, v), yfmt(v) if yfmt else _f(v), size=12, dx=-7, dy=4, anchor='end')
            v += ystep; k += 1
        if xlabel.startswith('*') or len(xlabel) <= 3:
            self.text((x1, ax), xlabel, anchor='start', dx=8, dy=5, size=14)
        else:
            self.text(((x0 + x1) / 2, ax), xlabel, dy=36, size=13)
        self.text((ay, y1), ylabel, anchor='middle' if (ylabel.startswith('*') or len(ylabel) <= 3) else 'start', dx=0 if len(ylabel) <= 3 else -6, dy=-8, size=14 if len(ylabel) <= 3 else 13)
        if x0 < 0 < x1 and y0 < 0 < y1:
            self.text((0, 0), '0', size=12, dx=-5, dy=15, anchor='end')

    def curve(self, f, a, b, n=200, w=2.0, ylim=None):
        pts = []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            y = f(x)
            if ylim and not (ylim[0] <= y <= ylim[1]):
                if len(pts) > 1:
                    self.poly(pts, close=False, w=w)
                pts = []
                continue
            pts.append((x, y))
        if len(pts) > 1:
            self.poly(pts, close=False, w=w)

    # ---- output
    def _bounds(self):
        """Pixel bounds of everything drawn, with text widths estimated, so labels are never cut off."""
        xs, ys = [], []
        num = lambda k, e: float(re.search(k + r'="(-?[\d.]+)"', e).group(1))
        for e in self.el:
            if e.startswith('<text'):
                x, y = num('x', e), num('y', e)
                size = num('font-size', e)
                plain = re.sub(r'<[^>]+>', '', e)
                w = len(html.unescape(plain)) * size * 0.56
                anchor = re.search(r'text-anchor="(\w+)"', e).group(1)
                x0 = x - w / 2 if anchor == 'middle' else x if anchor == 'start' else x - w
                xs += [x0, x0 + w]; ys += [y - size * 0.8, y + size * 0.25]
            elif e.startswith('<line'):
                xs += [num('x1', e), num('x2', e)]; ys += [num('y1', e), num('y2', e)]
            elif e.startswith(('<polyline', '<polygon')):
                for a, b in re.findall(r'(-?[\d.]+),(-?[\d.]+)', re.search(r'points="([^"]+)"', e).group(1)):
                    xs.append(float(a)); ys.append(float(b))
            elif e.startswith('<ellipse'):
                cx, cy, rx, ry = num('cx', e), num('cy', e), num('rx', e), num('ry', e)
                xs += [cx - rx, cx + rx]; ys += [cy - ry, cy + ry]
            elif e.startswith('<circle'):
                cx, cy, r = num('cx', e), num('cy', e), num('r', e)
                xs += [cx - r, cx + r]; ys += [cy - r, cy + r]
            elif e.startswith('<path'):
                pairs = [(float(a), float(b)) for a, b in re.findall(r'(-?[\d.]+),(-?[\d.]+)', e)]
                m = re.search(r'A(-?[\d.]+),(-?[\d.]+)', e)
                ry = float(m.group(2)) if m else 0
                for a, b in pairs:
                    xs.append(a); ys += [b - ry, b + ry]
        return min(xs), min(ys), max(xs), max(ys)

    def svg(self, margin=6):
        x0, y0, x1, y1 = self._bounds()
        x0, y0 = math.floor(x0 - margin), math.floor(y0 - margin)
        W, H = math.ceil(x1 + margin) - x0, math.ceil(y1 + margin) - y0
        self.size = (W, H)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{x0} {y0} {W} {H}">' + ''.join(self.el) + '</svg>\n')

    def save(self, path):
        path = pathlib.Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.svg())
        return self.size


def oblique(p, ang=35, k=0.5):
    """3D helper: (x, y, z) to 2D with an oblique projection; z is depth into the page."""
    x, y, z = p
    return (x + k * z * math.cos(math.radians(ang)), y + k * z * math.sin(math.radians(ang)))
