"""Draw one exchange read as radar, and the seven held-out readings against the frozen gate."""
import csv
import math
from pathlib import Path

rows = {r['id']: r for r in csv.DictReader(open('data.csv'))}
num = lambda i, k: float(rows[i][k])
s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 440" width="960" height="440"><rect width="960" height="440" fill="#ffffff"/>']
ink, soft, grid, blue, orange, band = '#191919', '#666666', '#e5e5e5', '#257de0', '#f47230', '#f4f4f4'


def txt(x, y, t, c=ink, k=14, w=400, a='start'):
    s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="DejaVu Sans,sans-serif" font-size="{k}" font-weight="{w}" text-anchor="{a}" fill="{c}">{t}</text>')


def line(pts, c, w=2, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.append('<polyline points="' + ' '.join('%.2f,%.2f' % p for p in pts) + f'" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"{d}/>')


def dot(x, y, c, r=5):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}" stroke="#ffffff" stroke-width="2"/>')


# Left: one exchange with count ratio 2.
txt(24, 34, 'One count ratio fixes the rest', k=20, w=700)
txt(24, 58, 'A sends at count 12. B answers at once. A hears it at 48.', soft)
U = 5.2
X = lambda x: 86 + U * x
Y = lambda t: 396 - U * t
line([(X(0), Y(0)), (X(0), Y(56))], blue)
line([(X(0), Y(0)), (X(33.6), Y(56))], orange)
line([(X(0), Y(12)), (X(18), Y(30)), (X(0), Y(48))], soft, 1.5)
for t, label in ((0, '0'), (12, '12'), (48, '48')):
    dot(X(0), Y(t), blue)
    txt(X(0) - 12, Y(t) + 5, label, ink, 14, 400, 'end')
dot(X(18), Y(30), orange)
txt(X(18) + 12, Y(30) + 5, 'B reads 24', ink)
txt(X(0), Y(56) - 10, 'A', ink, 14, 700, 'middle')
txt(X(33.6), Y(56) - 10, 'B', ink, 14, 700, 'middle')
txt(152, 186, 'carrier', soft, 12)
facts = [('radar time (12 + 48)/2', '30'), ('radar distance (48 − 12)/2', '18'),
         ('speed 18/30', '3/5'), ('rate of B 24/30', '4/5')]
for j, (name, value) in enumerate(facts):
    y = 306 + 26 * j
    txt(236, y, name, soft, 13)
    txt(446, y, value, ink, 13, 700, 'end')
line([(236, 396), (446, 396)], grid, 1)
txt(236, 416, 'No ruler or light speed went in.', soft, 12)
line([(458, 24), (458, 420)], grid, 1)

# Right: the held-out readings in standard errors.
MEC2 = 510.99895
lever_e = (100 / MEC2) / (1 + 100 / MEC2)
gam_mu = math.sqrt(1 + 1 / num('mu-ring', 'value'))
lever_mu = (gam_mu - 1) / gam_mu
z = [
    ('electron gyroscope', (num('e-free', 'value') - num('e-trap', 'value')) / math.hypot(num('e-free', 'sigma'), num('e-trap', 'sigma'))),
    ('muon gyroscope', (num('mu-ring', 'value') - num('mu-theory', 'value')) / math.hypot(num('mu-ring', 'sigma'), num('mu-theory', 'sigma'))),
    ('positive muon decay clock', (2.1966 / 2.1969803 - 1) / math.hypot(0.0020 / 2.1969803, 2.1966 * 0.0000022 / 2.1969803 ** 2)),
    ('negative muon decay clock', (2.1948 / 2.196998 - 1) / math.hypot(0.0010 / 2.196998, 2.1948 * 0.000031 / 2.196998 ** 2)),
    ('mass of carried energy', num('mass', 'value') / num('mass', 'sigma')),
    ('ruler against clock', num('ruler', 'value') / num('ruler', 'sigma')),
    ('relay', num('relay', 'value') / num('relay', 'sigma')),
]
txt(478, 34, 'Seven other instruments, one frozen gate', k=20, w=700)
txt(478, 58, 'Departure from the prediction, in standard errors', soft)
ZX = lambda v: 802 + 42 * v
top, step = 92, 38
bottom = top + step * len(z)
s.append(f'<rect x="{ZX(-2):.1f}" y="{top - 6}" width="{ZX(2) - ZX(-2):.1f}" height="{bottom - top + 2}" fill="{band}"/>')
line([(ZX(0), top - 6), (ZX(0), bottom - 4)], grid, 1)
for g in (-2, 2):
    line([(ZX(g), top - 6), (ZX(g), bottom - 4)], soft, 1.5, '6 4')
for v in (-3, -2, -1, 0, 1, 2, 3):
    txt(ZX(v), bottom + 16, ('−' if v < 0 else '') + str(abs(v)), soft, 12, 400, 'middle')
inside = 0
for j, (name, v) in enumerate(z):
    y = top + step * j + 14
    line([(478, y + 18), (ZX(3) + 6, y + 18)], grid, 1)
    ok = abs(v) <= 2
    inside += ok
    txt(478, y + 5, name, ink, 13)
    if ok:
        dot(ZX(v), y, blue)
    else:
        d = 7
        s.append(f'<path d="M{ZX(v):.2f},{y - d:.2f} L{ZX(v) + d:.2f},{y:.2f} L{ZX(v):.2f},{y + d:.2f} L{ZX(v) - d:.2f},{y:.2f} Z" fill="{blue}" stroke="#ffffff" stroke-width="2"/>')
        txt(ZX(v) + 14, y + 5, ('−' if v < 0 else '+') + f'{abs(v):.2f}, outside', ink, 13, 700)
txt(ZX(2) + 6, top - 12, 'gate ±2', soft, 12, 400, 'middle')
txt(478, bottom + 44, f'{inside} of {len(z)} inside the gate. The frozen rule required all {len(z)}.', ink, 13, 700)
txt(478, bottom + 64, 'A miss somewhere among seven true readings has a 28% chance.', soft, 12)
Path('readings.svg').write_text('\n'.join(s + ['</svg>']) + '\n')
