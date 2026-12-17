import numpy as np
print('''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="398" viewBox="0 0 920 398">
<rect width="100%" height="100%" fill="#f7fafb"/>
<g font-family="DejaVu Sans,sans-serif" fill="#172d40">
<text x="34" y="35" font-size="21" font-weight="bold">Can one visible sector pass both tests?</text>
<text x="34" y="59" font-size="14">Thermal axion and radial gas  ·  fixed inflation calibration  ·  open circles fail the pivot test</text>''')
data=[l.split() for l in open('scan.log') if not l.startswith('grid')]
for i,(label,lo,hi,ticks) in enumerate([('Extra radiation ΔN_eff',.02,.11,[.02,.04,.06,.08,.10]),('Pivot shift + 0.08',-.06,.09,[-.05,0,.05])]):
    x0=82+442*i
    def X(q):return x0+336*np.log(q/30)/np.log(4)
    def Y(v):return 297-184*(v-lo)/(hi-lo)
    print(f'<text x="{x0}" y="99" font-size="16" font-weight="bold">{label}</text>')
    upper,lower=[(.10,.02),(.05,-.05)][i]
    print(f'<rect fill="#d4ebe4" x="{x0}" y="{Y(upper):.3f}" width="336" height="{Y(lower)-Y(upper):.3f}"/>')
    for v in ticks:
        print(f'<path d="M{x0} {Y(v):.3f}h336" stroke="#abbcc4"/><text x="{x0-9}" y="{Y(v)+4:.3f}" font-size="12" text-anchor="end">{v:.2f}</text>')
    for v in [30,45,60,90,120]:
        print(f'<text x="{X(v):.3f}" y="316" font-size="12" text-anchor="middle">{v}</text>')
    print(f'<text x="{x0+168}" y="336" font-size="13" text-anchor="middle">Carrier mass (TeV)</text>')
    for h,color in [(0,'#096568'),(1,'#bd4f21')]:
        dots=[(X(float(l[0])/1000),Y(float(l[12+i])+i*.08),abs(float(l[13])+.08)<.05) for l in data if int(l[2])==h]
        path=' '.join(f'{x:.3f},{y:.3f}' for x,y,v in dots)
        print(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="2"/>')
        for x,y,v in dots:
            fill=color if v else 'white'
            print(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="3.4" stroke-width="1.8" stroke="{color}" fill="{fill}"/>')
print('''<text x="100" y="375" font-size="14" fill="#096568">●   Matched profiles (h = 0)</text>
<text x="370" y="375" font-size="14" fill="#bd4f21">●   Mismatch (h = 1)</text>
<text x="645" y="375" font-size="14">Shading marks test bands</text></g></svg>''')
