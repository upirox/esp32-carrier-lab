import math, sys, itertools
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly
from sx import parse, find, findall, rot

path = sys.argv[1]; png = sys.argv[2]
MAINS = {'AC1', 'AC2', 'AC1_IN', 'AC2_IN'}
pcb = parse(open(path).read())


def f(v): return float(v)


def pad_poly(cx, cy, w, h, shape, a):
    if shape in ('circle',) or (shape == 'oval' and abs(w - h) < 1e-6):
        r = w / 2
        return [(cx + r * math.cos(t * math.pi / 12), cy + r * math.sin(t * math.pi / 12)) for t in range(24)]
    pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    out = []
    for x, y in pts:
        rx, ry = rot(x, y, a)
        out.append((cx + rx, cy + ry))
    return out


pads, lines, texts, crt = [], [], [], {}
for fp in findall(pcb, 'footprint'):
    at = find(fp, 'at'); fx, fy = f(at[1]), f(at[2]); fr = f(at[3]) if len(at) > 3 else 0
    ref = [t[2] for t in findall(fp, 'fp_text') if t[1] == 'reference'][0]
    T = lambda x, y: (lambda p: (fx + p[0], fy + p[1]))(rot(f(x), f(y), fr))
    for c in fp:
        if not isinstance(c, list):
            continue
        if c[0] == 'pad':
            pa = find(c, 'at'); sz = find(c, 'size'); net = find(c, 'net')
            ang = f(pa[3]) if len(pa) > 3 else 0
            cx, cy = T(pa[1], pa[2])
            dr = find(c, 'drill')
            pads.append(dict(ref=ref, num=str(c[1]), kind=c[2], net=str(net[2]) if net else '',
                             poly=pad_poly(cx, cy, f(sz[1]), f(sz[2]), c[3], ang), c=(cx, cy),
                             drill=f(dr[1]) if dr and len(dr) > 1 and dr[1] != 'oval' else 0))
        elif c[0] in ('fp_line',):
            ly = str(find(c, 'layer')[1]); s = find(c, 'start'); e = find(c, 'end')
            p1, p2 = T(s[1], s[2]), T(e[1], e[2])
            lines.append((ly, p1, p2))
            if ly == 'F.CrtYd':
                crt.setdefault(ref, []).extend([p1, p2])
        elif c[0] == 'fp_circle':
            ly = str(find(c, 'layer')[1]); ce = find(c, 'center'); e = find(c, 'end')
            r = math.hypot(f(e[1]) - f(ce[1]), f(e[2]) - f(ce[2]))
            p = T(ce[1], ce[2])
            pts = [(p[0] + r * math.cos(t * math.pi / 18), p[1] + r * math.sin(t * math.pi / 18)) for t in range(37)]
            for a, b in zip(pts, pts[1:]):
                lines.append((ly, a, b))
                if ly == 'F.CrtYd':
                    crt.setdefault(ref, []).extend([a, b])
        elif c[0] == 'fp_poly':
            ly = str(find(c, 'layer')[1]); pts = [T(q[1], q[2]) for q in find(c, 'pts')[1:]]
            for a, b in zip(pts, pts[1:] + pts[:1]):
                lines.append((ly, a, b))
        elif c[0] == 'fp_text' and 'hide' not in c:
            ly = str(find(c, 'layer')[1]); ta = find(c, 'at')
            if ly == 'F.SilkS':
                sz = f(find(find(find(c, 'effects'), 'font'), 'size')[1])
                texts.append((T(ta[1], ta[2]), str(c[2]), sz, f(ta[3]) if len(ta) > 3 else 0, None))

edges = []
for g in findall(pcb, 'gr_line'):
    ly = str(find(g, 'layer')[1]); s = find(g, 'start'); e = find(g, 'end')
    seg = ((f(s[1]), f(s[2])), (f(e[1]), f(e[2])))
    (edges if ly == 'Edge.Cuts' else lines).append(seg if ly == 'Edge.Cuts' else (ly,) + seg)
for g in findall(pcb, 'gr_text'):
    ta = find(g, 'at'); sz = f(find(find(find(g, 'effects'), 'font'), 'size')[1])
    j = find(find(g, 'effects'), 'justify')
    texts.append(((f(ta[1]), f(ta[2])), str(g[1]), sz, f(ta[3]) if len(ta) > 3 else 0, j[1] if j else None))
polys = [[(f(q[1]), f(q[2])) for q in find(g, 'pts')[1:]] for g in findall(pcb, 'gr_poly')]
zones = []
for z in findall(pcb, 'zone'):
    zones.append([(f(q[1]), f(q[2])) for q in find(find(z, 'polygon'), 'pts')[1:]])

# ---------------- checks ----------------
def segdist(p, a, b):
    ax, ay = a; bx, by = b; px, py = p
    dx, dy = bx - ax, by - ay
    L = dx * dx + dy * dy
    t = 0 if L == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def polydist(A, B):
    d = 1e9
    for P, Qp in ((A, B), (B, A)):
        for p in P:
            for a, b in zip(Qp, Qp[1:] + Qp[:1]):
                d = min(d, segdist(p, a, b))
    return d


issues = []
Wb = max(max(e[0][0], e[1][0]) for e in edges); Hb = max(max(e[0][1], e[1][1]) for e in edges)
holes = [p for p in pads if p['ref'].startswith('H')]
for p in pads:
    if p['ref'].startswith('H'):
        continue
    for e in edges:
        for v in p['poly']:
            d = segdist(v, *e)
            lim = 3.0 if p['net'] in MAINS else 0.4
            if d < lim and p['kind'] != 'np_thru_hole':
                issues.append('EDGE %s.%s %.2f' % (p['ref'], p['num'], d)); break
for a, b in itertools.combinations(pads, 2):
    if a['ref'].startswith('H') or b['ref'].startswith('H'):
        continue
    if a['net'] and a['net'] == b['net']:
        continue
    d = polydist(a['poly'], b['poly'])
    am, bm = a['net'] in MAINS, b['net'] in MAINS
    lim = 6.0 if am != bm else (2.4 if am and bm else 0.2)
    if math.hypot(a['c'][0] - b['c'][0], a['c'][1] - b['c'][1]) < 0.01:
        issues.append('COINCIDENT %s.%s %s.%s' % (a['ref'], a['num'], b['ref'], b['num']))
    elif d < lim:
        issues.append('CLR %s.%s(%s) - %s.%s(%s) %.2f < %.1f' % (a['ref'], a['num'], a['net'], b['ref'], b['num'], b['net'], d, lim))
for h in holes:  # screw head r=3 mm
    for p in pads:
        if p['net'] in MAINS:
            d = polydist(h['poly'], p['poly']) - (3.0 - 1.6)
            if d < 6:
                issues.append('SCREW %s - %s.%s %.2f' % (h['ref'], p['ref'], p['num'], d))
bbox = {r: (min(x for x, y in v), min(y for x, y in v), max(x for x, y in v), max(y for x, y in v)) for r, v in crt.items()}
for (r1, b1), (r2, b2) in itertools.combinations(bbox.items(), 2):
    ox = min(b1[2], b2[2]) - max(b1[0], b2[0]); oy = min(b1[3], b2[3]) - max(b1[1], b2[1])
    if ox > 0.05 and oy > 0.05:
        issues.append('COURTYARD %s/%s %.1fx%.1f' % (r1, r2, ox, oy))
print('\n'.join(issues) if issues else 'nessun problema')

# ---------------- render ----------------
fig, ax = plt.subplots(figsize=(Wb / 9, Hb / 9), dpi=150)
ax.set_facecolor('#1d4d2b')
col = {'F.SilkS': '#f0f0f0', 'F.Fab': '#d6a84a', 'F.CrtYd': '#888888'}
for z in zones:
    ax.add_patch(MPoly(z, closed=True, fill=True, fc='#ff000030', ec='#ff6060', lw=0.6, ls='--'))
for ly, a, b in lines:
    if ly in col:
        ax.plot([a[0], b[0]], [a[1], b[1]], color=col[ly], lw=0.6 if ly == 'F.SilkS' else 0.3,
                ls='-' if ly != 'F.CrtYd' else ':')
for p in pads:
    fc = '#e05050' if p['net'] in MAINS else ('#d4af37' if p['kind'] != 'np_thru_hole' else '#202020')
    ax.add_patch(MPoly(p['poly'], closed=True, fc=fc, ec='none'))
    if p['drill']:
        ax.add_patch(plt.Circle(p['c'], p['drill'] / 2, color='#202020'))
for pg in polys:
    ax.add_patch(MPoly(pg, closed=True, fc='#f0f0f0', ec='none'))
for e in edges:
    ax.plot([e[0][0], e[1][0]], [e[0][1], e[1][1]], color='yellow', lw=1)
for (x, y), t, sz, a, j in texts:
    ha = {'left': 'left', 'right': 'right'}.get(j, 'center')
    ax.text(x, y, t, color='white', fontsize=sz * 4.2, ha=ha, va='center', rotation=a, family='DejaVu Sans')
ax.set_xlim(-8, Wb + 2); ax.set_ylim(Hb + 2, -2); ax.set_aspect('equal')
ax.set_xticks(range(0, int(Wb) + 1, 10)); ax.set_yticks(range(0, int(Hb) + 1, 10))
ax.grid(True, color='#ffffff18', lw=0.3)
plt.tight_layout(); plt.savefig(png, facecolor='#102a18')
