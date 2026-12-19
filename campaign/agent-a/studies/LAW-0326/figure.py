from math import exp,log,sqrt
print("""<svg xmlns="http://www.w3.org/2000/svg" width="950" height="458" viewBox="0 0 950 458">
<title>Normalized clock rate across two equal mass spheres</title>
<rect width="950" height="458" fill="#fafaf6"/>
<g font-family="system-ui,sans-serif" fill="#142f43">
<text x="38" y="44" font-size="25" font-weight="700">Same mass profile and spatial geometry, different clocks</text>
<text x="38" y="77" font-size="16">Static solutions with M = 1 and R = 10. Rates refer to a distant clock.</text>
<text x="654" y="154" font-size="16" fill="#096d76">Zero radial pressure</text>
<text x="654" y="180" font-size="16" fill="#ba4e26">Central pressure 0.05 ρ</text>
<text x="654" y="247" font-size="33" font-weight="700">−0.402%</text>
<text x="654" y="274" font-size="15">Central rate difference</text>
<text x="654" y="319" font-size="15">Same proper radius 10.3675</text>
<text x="654" y="343" font-size="15">Same surface rate 0.8944</text>""")
def Y(a):return 374-(a-.84)*4500
for i in range(7):
    a=.84+i*.01
    y=Y(a)
    print(f'<path d="M92 {y}H610" stroke="#d6dfdd"/><text x="42" y="{y+5}" font-size="14">{a:.2f}</text>')
for j in range(6):
    print(f'<text x="{92+103.6*j}" y="401" text-anchor="middle" font-size="14">{j*2}</text>')
for alpha,color in [(0,'#096d76'),(.05,'#ba4e26')]:
    pts=[]
    for j in range(201):
        u=(j/200)**2
        k=.2
        f=1-k*u
        I=(1-u)/k+(1-k)*log((1-k)/f)/k**2
        rate=sqrt(.8)*(.8/f)**.25*exp(-.15*alpha*I)
        pts.append(f'{92+518*j/200:.3f},{Y(rate):.3f}')
    print(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="3.3"/>')
print('<text x="350" y="434" text-anchor="middle" font-size="15">Areal radius</text></g></svg>')
