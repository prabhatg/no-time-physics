from transfer import *
print('''<svg xmlns="http://www.w3.org/2000/svg" width="980" height="524" viewBox="0 0 980 524">
<rect width="980" height="524" fill="#f8fafc"/>
<g font-family="DejaVu Sans, sans-serif" fill="#132942">
<text x="38" y="43" font-size="25" font-weight="bold">What can the two outer stations distinguish?</text>
<text x="38" y="72" font-size="16">Middle drive at ω = 2.5 · Predicted complex ratio of normalized echoes</text>
<text x="38" y="113" font-size="14">In phase</text>
<text x="508" y="113" font-size="14">Quadrature</text>''')
for idx,offset in enumerate([38,508]):
 def point(x):return offset+85+310*(x+.45)/.65
 for i in range(-4,3):
    a=point(i/10)
    color='#7991a9' if i==0 else '#d6dfe8'
    print(f'<path d="M{a} 130v257" stroke="{color}"/><text x="{a}" y="410" font-size="13" text-anchor="middle">{i/10:.1f}</text>')
 for j,name,col,Y in [(1,'Same','#146766',175),(-1,'Split','#a03923',260),(0,'Massless','#464986',345)]:
    print(f'<text x="{offset}" y="{Y+5}" font-size="15" font-weight="bold" fill="{col}">{name}</text>')
    def read(R):
        u=ratios(vec(R,2.5,j))[1]
        return u.imag if idx else u.real
    x=point(read(1))
    a,b=sorted([point(read(.95)),point(read(1.05))])
    print(f'<path d="M{a} {Y}H{b}" stroke="{col}" stroke-opacity=".4" stroke-width="8" stroke-linecap="round"/><circle cx="{x}" cy="{Y}" r="6" fill="{col}"/><text x="{x}" y="{Y-16}" font-size="15" text-anchor="middle" fill="{col}">{read(1):+.4f}</text>')
print('''<text x="38" y="458" font-size="15">Dots use R = 1. Bars join the values at R = 0.95 and 1.05 with unit spacing.</text>
<text x="38" y="486" font-size="15">Synthetic point probes · Values assume equal reference paths and a single polarized target.</text>
</g></svg>''')
