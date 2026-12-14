import json
a,b=[r for r in json.load(open('rail.json')) if r['n']==8 and .78<r['t']<.79]
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 465" role="img">
<title>Same energy profile, different signed source correlations</title>
<rect width="850" height="465" fill="#f7fafb"/><g font-family="sans-serif" fill="#14324b">
<text x="26" y="36" font-size="23" font-weight="bold">What the energy profile misses</text>
<text x="26" y="63" font-size="16">Eight thermal sites after a contact action of π/4, with the measurement axes held fixed</text>
<text x="26" y="103" font-weight="bold">Share of transferred energy</text>
<text x="26" y="126">Both orientations</text>
<text x="26" y="264" font-weight="bold">Signed correlation</text>
<text x="26" y="288">Source X times the</text><text x="26" y="310">thermal spin string</text>
<text x="26" y="348" fill="#006f62">● Forward coupling</text>
<text x="26" y="374" fill="#af4925">● Reversed coupling</text>''')
for y in (207,324):
    print(f'<path d="M265 {y}H826" stroke="#97abba"/>')
for i,(v,w,z) in enumerate(zip(a['data'][0],a['data'][1],b['data'][1])):
    assert abs(v-b['data'][0][i])<1e-10
    x=297+70*i
    print(f'<rect x="{x-18}" y="{207-v*315}" width="36" height="{v*315}" fill="#356795"/><text x="{x}" y="{196-v*315}" font-size="14" text-anchor="middle">{v:.1%}</text>')
    for dx,n,k in [(-10,w,'#006f62'),(10,z,'#af4925')]:
        print(f'<rect x="{x+dx-8}" y="{min(324,324-151*n)}" width="16" height="{abs(n)*151}" fill="{k}"/>')
    print(f'<text x="{x}" y="429" text-anchor="middle">{i+1}</text>')
print('<text x="545" y="451" text-anchor="middle">Site</text></g></svg>')
