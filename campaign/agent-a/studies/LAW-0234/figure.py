import csv
import itertools
with open('traces.csv') as f:
    panels=[list(g) for _,g in itertools.groupby(csv.DictReader(f),lambda r:(r['scale'],r['k']))]
print("""<svg xmlns="http://www.w3.org/2000/svg" width="928" height="480" viewBox="0 0 928 480">
<rect width="928" height="480" fill="#f8f8f3"/>
<g fill="#19334a" font-family="sans-serif">
<text x="36" y="38" font-size="23" font-weight="bold">Local curvature through the long-wave kinetic crossing</text>
<text x="36" y="68" font-size="15">Visible density seed at left edge  ·  Vertical line marks the zero of the momentum eigenvalue</text>""")
for left,rows,title,unit in [(80,panels[0],'Reference split',.01),(527,panels[4],'5/27 split',.05)]:
    print(f'<text x="{left}" y="109" font-size="17" font-weight="bold">{title}   k = {float(rows[0]["k"]):.5g}</text>')
    for y in range(-2,5):
        v=290-y*39
        print(f'<path d="M{left} {v} h355" stroke="{"#93a1aa" if not y else "#d8dbda"}"/><text x="{left-9}" y="{v+5}" text-anchor="end" font-size="13">{unit*y:.2f}</text>')
    for i,t in [(0,'−0.173'),(40,'0'),(80,'+0.173')]:
        x=left+355*i/80
        print(f'<text x="{x}" y="391" font-size="14" text-anchor="middle">{t}</text>')
    print(f'<path d="M{left+177.5} 129 v239" stroke="#636767" stroke-dasharray="4 5"/>')
    for obs,col in [('RicL','#006c61'),('WeylL','#aa4311')]:
        path=' '.join(f'{left+355*i/80:.2f},{290-float(row[obs])*39/unit:.2f}' for i,row in enumerate(rows))
        print(f'<polyline stroke="{col}" points="{path}" fill="none" stroke-width="3.5"/>')
print("""<text x="464" y="419" font-size="15" text-anchor="middle">Log hub expansion from the crossing</text>
<text x="79" y="456" fill="#006c61" font-weight="bold">Directional Ricci focusing</text>
<text x="361" y="456" fill="#aa4311" font-weight="bold">Electric Weyl difference</text>
<text x="638" y="456" font-size="14">m² per unit initial density contrast</text></g></svg>""")
