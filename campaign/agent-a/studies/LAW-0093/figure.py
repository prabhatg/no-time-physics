import json
data={(i,w):a for i,w,a in json.load(open('seven.json'))}
print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 414" role="img">
<title>Identical first two receipts, separated third receipt</title>
<desc>Guide A gives 0.07444 at receipt three. Guide B gives 0.42506. Both started at 0.5 and then zero.</desc>
<rect width="840" height="414" fill="#fafbf7"/>
<g font-family="DejaVu Sans, sans-serif" fill="#192942">
<text x="42" y="37" font-size="23" font-weight="bold">The third receipt separates the guides</text>
<text x="42" y="65" font-size="15">Signed contrast per launch   ·   width 0.6   ·   missed returns count as zero</text>""")
X=lambda i:82+i*98
Y=lambda p:329-p*440
for n in range(6):
    y=Y(n/10)
    print(f'<path d="M75 {y} H788" stroke="#ccd6dc"/><text x="36" y="{y+5}">{n/10:.1f}</text>')
for i in range(8):
    print(f'<text x="{X(i)-5}" y="355">{i+1}</text>')
for j,color in enumerate(['#007670','#b04123']):
    pts=[(X(i),Y(v[5])) for i,v in enumerate(data[j,.6])]
    s=' '.join(f'{x},{y:.3f}' for x,y in pts)
    print(f'<polyline points="{s}" stroke="{color}" stroke-width="3" fill="none"/>')
    for x,y in pts:
        print(f'<circle cx="{x}" cy="{y:.3f}" r="{6-2*j}" fill="{color}"/>')
    print(f'<text x="298" y="{pts[2][1]-9:.3f}" font-weight="bold" fill="{color}">{data[j,.6][2][5]:.5f}</text>')
    print(f'<text x="{570+110*j}" y="97" font-weight="bold" fill="{color}">● Guide {"AB"[j]}</text>')
print('<text x="424" y="391" text-anchor="middle">Completed contact number</text></g></svg>')
