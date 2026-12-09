"""Small numeric helpers for the AA SL diagnostic and exam specs (no scipy here).
Values are worked out independently of the answer strings, so build_assess.py can check them."""
import math


def ncdf(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def normcdf(x, mu, sd):
    return ncdf((x - mu) / sd)


def invnorm(p):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if ncdf(mid) < p:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def binpdf(n, p, k):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def bincdf(n, p, k):
    return sum(binpdf(n, p, i) for i in range(k + 1))


def root(f, a, b):
    """Bisection on [a, b], where f changes sign."""
    fa = f(a)
    for _ in range(200):
        m = (a + b) / 2
        fm = f(m)
        if (fm > 0) == (fa > 0):
            a, fa = m, fm
        else:
            b = m
    return (a + b) / 2


def integrate(f, a, b, n=20000):
    """Simpson's rule."""
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += f(a + i * h) * (4 if i % 2 else 2)
    return s * h / 3


def deriv(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


def num(v):
    """A value as an answer string with plenty of significant figures."""
    return repr(float(f'{v:.12g}'))


D = math.pi / 180
