from evolve import state,m
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 510" width="980" height="510">
<rect width="980" height="510" fill="#fafaf7"/>
<g font-family="DejaVu Sans,sans-serif" fill="#132f3f">
<text x="34" y="44" font-weight="bold" font-size="24">Radiation alone can produce a nonzero curvature trace</text>
<text x="34" y="75" font-size="17">Local R / (3H²) at fixed total reference density 0.0001</text>''')
X=lambda f:115+785*float(f)
Y=lambda c:378-8100*float(c)
for i in [-.005,0,.01,.02,.03]:
    y=Y(i)
    print(f'<path d="M115 {y}h785" stroke="#a9b4b8" stroke-width="{2 if not i else 1}"/><text x="102" y="{y+5}" text-anchor="end">{i:g}</text>')
for i in range(5):
    x=X(i/4)
    print(f'<path d="M{x} 120V420" stroke="#cdd4d8"/><text x="{x}" y="444" text-anchor="middle">{i*25}%</text>')
data=[state(m.mpf(".0001"),m.mpf(i)/100,4) for i in range(101)]
for j,col,label,x in [(8,'#096961','Left observer',700),(9,'#ab402a','Right observer',171)]:
    print(f'<polyline fill="none" stroke="{col}" stroke-width="4" points="'+' '.join(f'{X(i/100):.2f},{Y(v[j]):.2f}' for i,v in enumerate(data))+'"/>')
    print(f'<text x="{x}" y="149" fill="{col}" font-size="17" font-weight="bold">{label}</text>')
print('''<text x="505" y="480" font-size="17" text-anchor="middle">Share of radiation assigned to the right metric</text></g></svg>''')
