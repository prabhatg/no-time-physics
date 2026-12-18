from math import cos,sin,pi
print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 447" role="img" aria-label="The opposite diagonal responses agree at long wavelengths but have opposite signs at wavelength four">
<rect width="900" height="447" fill="#f6f8fa" rx="12"/><g font-family="DejaVu Sans,sans-serif" fill="#102d42">
<text x="30" y="39" font-weight="bold" font-size="22">Same wavelength, reflected direction</text>
<text x="30" y="67" font-size="15">Normalized tensor response of the assumed frame on a simplicial lattice</text>''')
def a(t):return -.5+sin(t)/t+(1-cos(t))/t**2
def b(t):return (1-cos(t))*(6+18*cos(t)-4*t*sin(t))/(12*t*t)
for i in range(5):
    y=352-60*i
    print(f'<path d="M78 {y}h572" stroke="#b0c6cd"/><text x="32" y="{y+5}" font-size="14">{i/4:.2f}</text>')
for i in range(7):
    n=4*2**i
    t=2*pi/n
    x=78+i*94
    print(f'<text x="{x}" text-anchor="middle" y="384" font-size="14">{n}</text>')
    for f,c in [(a,'#006b76'),(b,'#bc481a')]:
        print(f'<circle cx="{x}" cy="{352-240*f(t):.2f}" r="4.4" fill="{c}"/>')
for f,c in [(a,'#006b76'),(b,'#bc481a')]:
    pts=' '.join('%.2f,%.2f'%(78+94*i/50,352-240*f(pi/2**(1+i/50))) for i in range(301))
    print(f'<polyline fill="none" stroke="{c}" stroke-width="2.5" points="{pts}"/>')
print('''<text x="352" y="421" text-anchor="middle" font-size="15">Sites per axis, first harmonic</text>
<text x="683" y="137" font-size="16" font-weight="bold">Four sites</text>
<g fill="#006b76"><text x="683" y="177" font-size="15">Along (1, −1)</text><text x="683" y="206" font-size="22">+0.541905</text></g>
<g fill="#bc481a"><text x="683" y="252" font-size="15">Along (1, 1)</text><text x="683" y="281" font-size="22">−0.009564</text></g>
<text x="683" y="330" font-size="14">Both approach 1</text><text x="683" y="350" font-size="14">at long wavelength.</text>
</g></svg>''')
