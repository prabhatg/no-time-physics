"""Draw the matched words with three kinds of record, and the emission ceiling."""
from math import sqrt
from pathlib import Path

s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 420" width="960" height="420"><rect width="960" height="420" fill="#f6f8fc"/>']
ink, slate, teal, rust, pale = '#173049', '#455d74', '#006c70', '#ab4823', '#dce6f2'


def txt(x, y, t, c=ink, k=15, w=400, a='start'):
    s.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="DejaVu Sans,sans-serif" font-size="{k}" font-weight="{w}" text-anchor="{a}" fill="{c}">{t}</text>')


def box(x, y, w, h, c, r=6):
    s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')


def line(pts, c, w=2):
    s.append('<polyline points="' + ' '.join('%.2f,%.2f' % p for p in pts) + f'" stroke="{c}" stroke-width="{w}" fill="none"/>')


def dot(x, y, r, c):
    s.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}"/>')


txt(24, 34, 'Same counts, different order', k=20, w=700)
txt(24, 60, 'What each kind of record holds after the word', slate, 14)
cols = [(204, 'ABAB', 'odd'), (318, 'AABB', 'even')]
for x, word, parity in cols:
    for i, ch in enumerate(word):
        box(x + i * 26, 84, 22, 26, teal if ch == 'A' else rust)
        txt(x + i * 26 + 11, 103, ch, 'white', 14, 700, 'middle')
    txt(x + 50, 130, parity, slate, 13, 400, 'middle')
rows = [('Energy ledger', 'fixed amount per event', ['2u + 2v', '2u + 2v'], False),
        ('Commuting meter', 'any commuting updates', ['same', 'same'], False),
        ('One-qubit record', 'half turns 45° apart', ['|1⟩', '|0⟩'], True),
        ('Emitter on one edge', 'reads the B parity', ['1 quantum', '0 quanta'], True),
        ('Carrier, controller', 'inside the apparatus', ['restored', 'restored'], False)]
for j, (name, note, vals, sees) in enumerate(rows):
    y = 166 + j * 46
    line([(24, y - 26), (414, y - 26)], pale, 1)
    txt(24, y - 4, name, ink, 14, 600)
    txt(24, y + 13, note, slate, 12)
    for (x, _, _), v in zip(cols, vals):
        box(x - 2, y - 19, 104, 30, '#e3f1ee' if sees else '#eceff4')
        txt(x + 50, y + 1, v, teal if sees else slate, 14, 600 if sees else 400, 'middle')
txt(24, 404, 'Counts never show order. A record must fail to commute.', slate, 14)
line([(440, 24), (440, 396)], '#d7e0eb', 1)

txt(470, 34, 'How far apart can the two histories read?', k=20, w=700)
txt(470, 60, 'Largest difference in emission probability per preparation', slate, 14)
X = lambda p: 510 + 400 * p
Y = lambda d: 350 - 250 * d
for d in (0, .25, .5, .75, 1):
    line([(X(0), Y(d)), (X(1), Y(d))], '#d7e0eb', 1)
    txt(500, Y(d) + 4, ('%.2f' % d).rstrip('0').rstrip('.') if d else '0', slate, 13, 400, 'end')
for p in (0, .25, .5, .75, 1):
    txt(X(p), 372, ('%.2f' % p).rstrip('0').rstrip('.') if p else '0', slate, 13, 400, 'middle')
line([(X(i / 400), Y(2 * sqrt(i / 400 * (1 - i / 400)))) for i in range(401)], teal, 3)
line([(X(0), Y(0)), (X(1), Y(0))], rust, 3)
dot(X(.25), Y(sqrt(3) / 2), 6, teal)
txt(X(.25) + 12, Y(sqrt(3) / 2) + 24, 'both probes, 0.866', teal, 14, 600)
dot(X(.25), Y(.5), 6, ink)
txt(X(.25) + 12, Y(.5) + 5, 'one probe alone, 0.5', ink, 14, 600)
dot(X(.25), Y(0), 6, rust)
txt(X(.5), Y(0) - 12, 'additive meter, carrier or controller: 0', rust, 14, 600, 'middle')
txt(X(.62), Y(.66), 'ceiling for any instrument', teal, 14, 400, 'middle')
txt(X(.62), Y(.66) + 19, '2√(p(1 − p))', teal, 14, 400, 'middle')
txt(X(.5), 398, 'Weight p of the branch where the two interactions anticommute', slate, 14, 400, 'middle')
Path('flag.svg').write_text('\n'.join(s + ['</svg>']) + '\n')
