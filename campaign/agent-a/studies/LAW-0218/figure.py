# Draw conservative bounds from checks.log. The curves are analytical.
print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 334" role="img">
<title>Separating two mechanisms with equal endpoint response</title>
<rect width="940" height="334" fill="#f7fafc"/>
<g font-family="DejaVu Sans,sans-serif" fill="#183247">
<text x="28" y="36" font-size="21" font-weight="bold">First internal site</text>
<text x="491" y="36" font-size="21" font-weight="bold">Cost of resolving smaller chords</text>
<text x="28" y="62" font-size="14">Absolute amplitude relative to the open gate</text>
<text x="491" y="62" font-size="14">Lower bound on noise × normalized count moment</text>
<path d="M464 18V310" stroke="#c7d4dc"/>
<text x="30" y="114">Compressed order</text>
<text x="30" y="184">Resolved continuum</text>
<path d="M32 136H155" stroke="#087971" stroke-width="13"/>
<path d="M298 206H407" stroke="#9b482c" stroke-width="13"/>
<path d="M406 193L426 206L406 219Z" fill="#9b482c"/>
<text x="167" y="141" fill="#087971" font-weight="bold">≤ 1.3%</text>
<text x="224" y="211" fill="#9b482c" font-weight="bold">≥ 2.8%</text>
<path d="M32 247H412M547 87V247H897" stroke="#506678" fill="none"/>""")
def label(x,y,t):
    print(f'<text x="{x}" y="{y}" font-size="13" text-anchor="middle">{t}</text>')
for i in range(5):
    label(32+95*i,268,str(i)+'%')
    label(547+85*i,268,i*64)
for i in range(4):
    label(520,251-50*i,f'{i*.05:.2f}')
    print(f'<path d="M548 {247-50*i}h349" stroke="#d5e0e6"/>')
print('<polyline fill="none" stroke="#265e98" stroke-width="3" points="'+' '.join(f'{547+340*i/256:.2f},{247-1000*i*i/(512*927):.3f}' for i in range(257))+'"/>')
label(220,306,'Unit chord, cosine gate error at most 0.01')
label(715,306,'Number of octave bins in squared interval')
print('</g></svg>')
