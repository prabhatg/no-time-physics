import json
D={tuple(k):v for k,v in json.load(open('lattice.json'))}
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 440" role="img">
<title>Equal launch centers do not guarantee a zero reading</title>
<desc>All three overlapping widths miss the joint target. The bounded model gives a growing residual and weight on the backward side.</desc>
<rect width="900" height="440" fill="#f8f9f6"/>
<g fill="#152c45" font-family="DejaVu Sans, sans-serif">
<text x="36" y="42" font-size="24" font-weight="bold">When the two packets overlap</text>
<text x="36" y="72" font-size="16">Equal launch centers  ·  opposite exchange signs  ·  per injected pair</text>
<text x="36" y="116" font-weight="bold" fill="#006c65">Signed contrast</text>
<text x="484" y="116" font-weight="bold" fill="#984523">Weight on the backward side</text>''')
for j in range(2):
    X=85+444*j
    for i in range(6):
        y=340-i*36
        print(f'<path d="M{X} {y} h324" stroke="#c8d0da"/><text x="{X-48}" y="{y+5}" font-size="14">{i/100:.2f}</text>')
    for i,w in enumerate([.6,1,1.5]):
        v=D['pair',0,w,180,148]
        a=[3**.5/4*(v[3]-v[4]),sum(v[10:25])][j]
        x=X+54+i*108
        y=340-a*3600
        color=['#006c65','#984523'][j]
        print(f'<rect x="{x-27}" y="{y:.3f}" width="54" height="{340-y:.3f}" fill="{color}"/><text text-anchor="middle" x="{x}" y="{y-7:.3f}">{a:.4f}</text><text text-anchor="middle" x="{x}" y="366">{w:.1f}×</text>')
print('''<text x="450" y="409" text-anchor="middle">Input bandwidth factor   ·   point model predicts zero in both panels</text></g></svg>''')
