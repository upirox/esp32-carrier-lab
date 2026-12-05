"""Vectorise the oxid logo (from oxid-engrave.svg geometry) into filled polygons in mm."""
import math, os, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

def _seg(px, py, x1, y1, x2, y2):
    dx, dy = x2 - x1, y2 - y1
    t = np.clip(((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy), 0, 1)
    return np.hypot(px - x1 - t * dx, py - y1 - t * dy)

def _rrect(px, py, x, y, w, h, r):
    cx, cy = x + w / 2, y + h / 2
    qx, qy = np.abs(px - cx) - (w / 2 - r), np.abs(py - cy) - (h / 2 - r)
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r <= 0

def inside(px, py):
    # arc stroke r=38, width 11, round caps, from -17.0deg sweeping +304deg (screen coords)
    a0 = math.atan2(48.89 - 60, 96.34 - 60); a1 = math.atan2(23.66 - 60, 71.11 - 60)
    ang = np.arctan2(py - 60, px - 60)
    rel = (ang - a0) % (2 * math.pi)
    sweep = (a1 - a0) % (2 * math.pi)
    d_arc = np.where(rel <= sweep, np.abs(np.hypot(px - 60, py - 60) - 38),
                     np.minimum(np.hypot(px - 96.34, py - 48.89), np.hypot(px - 71.11, py - 23.66)))
    ring = d_arc <= 5.5
    dot = np.hypot(px - 86.87, py - 33.13) <= 4.6
    x = ((_seg(px, py, 45.15, 45.15, 74.85, 74.85) <= 4.5) | (_seg(px, py, 74.85, 45.15, 45.15, 74.85) <= 4.5)) \
        & ~_rrect(px, py, 50.5, 50.5, 19, 19, 3.4)
    chip = _rrect(px, py, 54, 54, 12, 12, 2.4)
    for p in (55.98, 59.34, 62.7):
        chip |= _rrect(px, py, p, 51.83, 1.32, 2.17, 0) | _rrect(px, py, p, 66.0, 1.32, 2.17, 0)
        chip |= _rrect(px, py, 51.83, p, 2.17, 1.32, 0) | _rrect(px, py, 66.0, p, 2.17, 1.32, 0)
    chip &= ~_rrect(px, py, 58.1, 58.1, 3.84, 3.84, 1.0)
    return ring | dot | x | chip

def _area(p):
    return 0.5 * sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p)))

def _pip(pt, poly):
    x, y = pt; c = False
    for i in range(len(poly)):
        x1, y1 = poly[i - 1]; x2, y2 = poly[i]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c

def _simplify(p, tol):
    keep = [p[0]]
    for q in p[1:]:
        if math.hypot(q[0] - keep[-1][0], q[1] - keep[-1][1]) >= tol:
            keep.append(q)
    return keep

def polygons(size_mm=20.0, step=0.06):
    g = np.arange(10, 110, step)
    X, Y = np.meshgrid(g, g)
    Z = inside(X, Y).astype(float)
    cs = plt.contour(X, Y, Z, [0.5]); plt.close('all')
    segs = [[tuple(v) for v in s] for s in cs.allsegs[0] if len(s) > 4]
    xs = [v[0] for s in segs for v in s]; ys = [v[1] for s in segs for v in s]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    k = size_mm / max(max(xs) - min(xs), max(ys) - min(ys))
    segs = [_simplify([((x - cx) * k, (y - cy) * k) for x, y in s], 0.04) for s in segs]
    outers = [s for s in segs if not any(_pip(s[0], o) for o in segs if o is not s)]
    holes = [s for s in segs if s not in outers]
    out = []
    for o in outers:
        if _area(o) < 0: o = o[::-1]
        for h in [h for h in holes if _pip(h[0], o)]:
            if _area(h) > 0: h = h[::-1]
            i, j = min(((i, j) for i in range(len(o)) for j in range(len(h))),
                       key=lambda ij: math.hypot(o[ij[0]][0] - h[ij[1]][0], o[ij[0]][1] - h[ij[1]][1]))
            o = o[:i + 1] + h[j:] + h[:j + 1] + o[i:]
        out.append(o)
    return out

if __name__ == '__main__':
    P = polygons()
    print(len(P), [len(p) for p in P])
    fig, ax = plt.subplots(figsize=(4, 4))
    for p in P:
        ax.fill([x for x, y in p], [y for x, y in p], 'k')
    ax.set_aspect('equal'); ax.invert_yaxis(); plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo', 'check.png'))
