import math
print('''<svg xmlns="http://www.w3.org/2000/svg" width="970" height="435" viewBox="0 0 970 435">
<title>Separate synthetic clock and spatial holdouts</title>
<rect width="970" height="435" fill="#f7f9fc"/>
<g font-family="DejaVu Sans, sans-serif" fill="#193449">
<text x="35" y="44" font-size="25" font-weight="bold">How much count exposure does each test need?</text>
<text x="36" y="76" font-size="16">Worst end of the simultaneous 99% interval, relative to the design value</text>
<rect x="304" y="100" width="304" height="224" fill="#e0f2eb"/>
<text x="38" y="119" font-size="15">Exposure</text><text x="312" y="119" font-size="15">Within 1%</text>''')
def axis(x):return 304+152*math.log10(x/.01)
for i in range(5):
    x=304+i*152
    print(f'<path stroke="#aec5d0" d="M{x} 129v195"/><text x="{x}" y="346" font-size="14" text-anchor="middle">{.01*10**i:g}%</text>')
i=0
for line in open('counts/transfer.log'):
    if not line.startswith('K/Ktrue'):continue
    t=line.split()
    y=148+69*i
    print(f'<text x="39" y="{y+17}" font-size="18">10{"⁶⁸"[i] if i<2 else "¹⁰" if i==2 else "¹²"}</text>')
    for ix,ref,color,label in [(4,225,'#126c72','Clock'),(7,.5143960576,'#b55721','Arm')]:
        error=100*max(abs(float(t[j])/ref-1) for j in (ix,ix+1))
        x=axis(error)
        print(f'<text x="128" y="{y+5}" fill="{color}" font-size="15">{label}</text><path stroke="{color}" stroke-width="3" d="M304 {y}H{x:.3f}"/><circle cx="{x:.3f}" cy="{y}" r="5" fill="{color}"/><text x="{x+10:.3f}" y="{y+5}" font-size="14">{error:.3g}%</text>')
        y+=24
    i+=1
    if i==3:break
assert i==3
print('''<text x="36" y="384" font-size="15">Exposure is retained count density divided by H⁴. One clock sets the units.</text>
<text x="36" y="409" font-size="15">Assumes tagged geodesic intervals in de Sitter geometry and a uniform Poisson process.</text>
</g></svg>''')
