# Display the certified sign carrier, not the narrow resonant rational response.
from cut.coeff import coeff
from flint import arb_poly,arb
p=arb_poly([coeff(j,True)[0]*(-1)**j for j in range(245)])
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 440" width="850" height="440">
<rect width="850" height="440" fill="#fafaf7"/>
<g font-family="DejaVu Sans,sans-serif" fill="#153349" font-size="14">
<text x="54" y="39" font-size="23" font-weight="bold">The continuum changes sign</text>
<text x="54" y="66">The spectral density equals this curve times a strictly positive factor.</text>
<text x="75" y="102" font-weight="bold">−A(q)</text>
<rect x="246" y="114" width="54" height="224" fill="#facdbc" />
<path d="M273 303 L323 321 H410" stroke="#aa3716" stroke-width="1.5" fill="none"/>
<text x="419" y="326" fill="#a23413">Certified negative throughout 1.9 to 2.5</text>''')
for i in range(9):
    x=75+90*i
    print(f'<path d="M{x} 114V354" stroke="#d3dcdf"/><text x="{x}" y="378" text-anchor="middle">{i}</text>')
for i in range(-2,5):
    y=258-i*34
    print(f'<path d="M75 {y}H795" stroke="#cdd5db"/><text x="63" y="{y+5}" text-anchor="end">{i/10:.1f}</text>')
print('<path d="M75 258 H795" stroke="#244059" stroke-width="1.5" />')
pts=' '.join(f'{75+.9*j:.2f},{258+340*float(p((arb(j)/100)**2)):.3f}' for j in range(801))
print(f'<polyline points="{pts}" stroke="#116684" stroke-width="3.1" fill="none"/>')
print('<text x="435" y="411" text-anchor="middle">Mass in discreteness units q = Mℓ</text></g></svg>')
