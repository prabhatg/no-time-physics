from fractions import Fraction as Q
print("""<svg xmlns="http://www.w3.org/2000/svg" width="920" height="370" viewBox="0 0 920 370" font-family="sans-serif" fill="#183451">
<title>Two probes with overlapping pasts</title>
<rect width="920" height="370" fill="#f4f7fa"/>
<text x="36" y="46" font-size="25" font-weight="bold">Can both probes fail?</text>
<text x="36" y="77" font-size="16">Condition on success at all eight earlier events.</text>
<path d="M100 282 V149 M100 282 L276 224 V149" stroke="#395974" stroke-width="3" fill="none"/>""")
for x,y,label in [(100,130,'A'),(276,130,'B'),(276,219,'Y × 6'),(100,297,'X × 2')]:
 print(f'<rect x="{x-53}" y="{y-21}" width="106" height="42" rx="12" fill="#183451"/><text x="{x}" y="{y+6}" text-anchor="middle" font-size="18" fill="white">{label}</text>')
for j,(name,color,p,q,r) in enumerate([('Two-sided determinant','#a63536',Q(8,9),Q(32,45),Q(32,55)),('Retarded noise','#006d64',Q(8,9),Q(32,81),Q(32,91))]):
 y=130+120*j
 prob=1-p-q+r
 print(f'<text x="414" y="{y}" font-size="19" font-weight="bold">{name}</text><text x="414" y="{y+33}" font-size="18">1 − {p} − {q} + {r}</text><text x="414" y="{y+65}" font-size="23" font-weight="bold" fill="{color}">= {prob}  ({float(prob):+.2%})</text>')
print('<text x="36" y="351" font-size="14">Causal links point upward. Each box groups mutually unrelated events. A and B share X.</text></svg>')
