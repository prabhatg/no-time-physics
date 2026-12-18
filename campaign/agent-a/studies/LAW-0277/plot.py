from entropy.predict import cdf
print('''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="460" viewBox="0 0 840 460">
<rect width="840" height="460" fill="#fcfcf9"/>
<g font-family="DejaVu Sans,sans-serif" font-size="15" fill="#19364a">
<text x="50" y="39" font-size="23" font-weight="bold">Cumulative probability of the vacuum fraction</text>
<text x="50" y="68">Full entropy prior, before distance data. Shading marks the 0.65–0.75 interval.</text>
<rect x="541.5" y="112" width="71" height="280" fill="#ede3c7"/>''')
for j in range(6):
    y=392-56*j;x=80+142*j
    print(f'<path d="M80 {y} H790 M{x} 112 V392" stroke="#cbd5da"/><text x="64" y="{y+5}" text-anchor="end">{j/5:.1f}</text><text x="{x}" y="416" text-anchor="middle">{j/5:.1f}</text>')
for i,(name,t,col) in enumerate([("2 Gyr",1,"#ad4c26"),("3 Gyr",1.5,"#155c87"),("3.5 Gyr",1.75,"#157358")]):
    x=390+133*i
    print(f'<path d="M{x} 93 h30" stroke="{col}" stroke-width="4"/><text x="{x+40}" y="98">{name}</text>')
    pts=' '.join(f'{80+.71*j:.2f},{392-280*cdf(j/1000,t):.2f}' for j in range(1,1000))
    print(f'<polyline points="80,392 {pts} 790,112" stroke="{col}" stroke-width="3" fill="none"/>')
print('<text x="80" y="98">Peak in comoving production</text><text x="435" y="446" text-anchor="middle">Vacuum fraction ΩΛ</text></g></svg>')
