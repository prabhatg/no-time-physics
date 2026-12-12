import json
d=json.load(open('direct.json'))
e=json.load(open('challenge.json'))
a=[100*max(abs(x['first']-y['first']) for x,y in zip(p['rows'],q['rows'])) for p,q in zip(d[::2],d[1::2])]
b=[100*m['first'] for r in e['result'] for m in r['mix']]
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 844 390" role="img">
<title>Largest first-click probability change per matched pair in percentage points</title>
<rect width="844" height="390" fill="#f7fafc"/>
<g fill="#163347" font-family="sans-serif">
<text x="24" y="36" font-weight="bold" font-size="23">Matched clock records, different arrival orders</text>
<text x="24" y="64" font-size="16">Largest shift in the probability of arriving first, in percentage points</text>
<text x="272" y="105" text-anchor="middle" font-weight="bold">Launch order matched</text>
<text x="653" y="105" text-anchor="middle" font-weight="bold">Internal comparison also matched</text>''')
for tick in [0,2,4,6,8]:
    y=316-21*tick
    color='#af4526' if tick==2 else '#c6d6dd'
    print(f'<path d="M52 {y} H818" stroke="{color}" stroke-dasharray="4 3"/><text x="26" y="{y+5}">{tick}</text>')
for vals,x,color in [(a,58,'#135778'),(b,499,'#0b7866')]:
    for i,v in enumerate(vals):
        xx=x+i*53
        y=316-21*v
        print(f'<rect x="{xx}" y="{y}" width="37" height="{21*v}" fill="{color}"/><text x="{xx+18}" y="{y-7}" font-size="14" text-anchor="middle">{v:.2f}</text><text x="{xx+18}" y="338" text-anchor="middle">{i+1}</text>')
print('<text x="25" y="374" font-size="15">Above 2 points, no single prediction can be within 1 point of both devices in a pair.</text></g></svg>')
