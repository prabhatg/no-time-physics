"""Deterministic log-scale comparison of two different truncations."""
from pathlib import Path
from math import log10
s=Path('score.log').read_text().splitlines()
f=Path('flow.log').read_text().splitlines()
a=list(map(float,next(x for x in s if x.startswith('shifts')).split()[1:]))+[0]
b=[float(x.split()[2]) for x in f[1:6]]
v=['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="520" viewBox="0 0 1060 520" font-family="DejaVu Sans, sans-serif"><rect width="1060" height="520" fill="#f7f9fc"/>']
def txt(x,y,t,size=15,color='#18304a',w=400):
    v.append(f'<text x="{x}" y="{y}" fill="{color}" font-weight="{w}" font-size="{size}">{t}</text>')
def X(a):return 173+(log10(abs(a))+20)*51
txt(37,47,'Strong phase after one downward log',28,w=700)
txt(38,79,'Same charged inputs, real admixture 10⁻⁶. Magnitudes only. Hermitian parity stays at zero.',17)
txt(38,117,'○   Frozen first order',16,'#075a96',700)
txt(289,117,'◆   Iterated one-loop running',16,'#af421a',700)
txt(633,117,'Shaded band  ·  PSI 90% power scales',15)
v.append(f'<rect x="{X(7.754898e-11)}" y="142" width="{X(2.741163e-10)-X(7.754898e-11)}" height="274" fill="#cbd7df"/>')
for k in range(-20,-3,2):
    x=X(10**k)
    v.append(f'<path d="M{x} 142V416" stroke="#d2dae4"/>')
    txt(x-14,444,'10'+str(k).translate(str.maketrans('-0123456789','⁻⁰¹²³⁴⁵⁶⁷⁸⁹')))
for i in range(5):
    y=171+54*i
    txt(38,y+5,'Branch '+str(i+1) if i<4 else 'Positive ratio',16,w=600)
    x=X(b[i])
    if a[i]:
        p=X(a[i])
        v.append(f'<path d="M{p} {y}H{x}" stroke="#798c9a" stroke-width="2"/><circle cx="{p}" cy="{y}" r="7" fill="white" stroke="#075a96" stroke-width="3"/>')
    else:txt(292,y+5,'First order vanishes',15,'#075a96')
    v.append(f'<path d="M{x} {y-9}l9 9 -9 9 -9 -9Z" fill="#af421a"/>')
txt(38,490,'LAW-0415   /   Conditional quark calculation. Finite matching and genuine higher-loop terms remain open.',15)
Path('results.svg').write_text(''.join(v)+'</svg>\n')
