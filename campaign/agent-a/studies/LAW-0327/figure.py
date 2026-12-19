import numpy as np
p=np.loadtxt('rays.dat')[4:132]
print("""<svg xmlns="http://www.w3.org/2000/svg" width="940" height="510" viewBox="0 0 940 510">
<title>Clock comparison by the phase of a returned pulse</title>
<rect width="940" height="510" fill="#fbfaf6"/>
<g font-family="system-ui,sans-serif" fill="#142f43">
<text x="40" y="44" font-size="24" font-weight="700">Same endpoint pressures, different returning light</text>
<text x="40" y="76" font-size="16">Fractional frequency change in parts per thousand at Ω = 0.12</text>
<text x="40" y="110" font-size="15" fill="#076761">Solid · single harmonic</text>
<text x="284" y="110" font-size="15" fill="#b85324">Dashed · added pressure harmonic</text>""")
for y in [-3,-2,-1,0,1,2,3]:
    h=270-43*y
    c='#9aa6ac' if y==0 else '#dde2df'
    print(f'<path d="M76 {h}H876" stroke="{c}"/><text x="43" y="{h+5}" font-size="14">{y}</text>')
for i,label in enumerate(['0','π/2','π','3π/2','2π']):
    print(f'<text text-anchor="middle" x="{76+i*200}" y="431" font-size="15">{label}</text>')
for j,col,dash in [(3,'#076761','none'),(6,'#b85324','9 5')]:
    pts=' '.join(f'{76+i*800/128:.4f},{270-43000*(p[i%128,j]-1):.5f}' for i in range(129))
    print(f'<polyline stroke="{col}" stroke-width="3.2" stroke-dasharray="{dash}" fill="none" points="{pts}"/>')
print('<text x="476" y="472" font-size="16" text-anchor="middle">Surface clock phase at emission</text></g></svg>')
