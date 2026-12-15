from math import pi,sqrt
from pathlib import Path
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="505" viewBox="0 0 1000 505" role="img" aria-label="Conditional inverse Newton coefficients by spectrum and regulator">','<rect width="1000" height="505" fill="#f7f8f2"/>']
def txt(x,y,t,size=16,color='#102b42',weight=400):
    s.append(f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{size}" fill="{color}" font-weight="{weight}">{t}</text>')
txt(28,43,"One mode count gives different gravitational strengths",28,weight=700)
txt(28,74,"Induced inverse Newton coefficient relative to the target, for fixed reduced Planck spacing",17)
def x(v):return 310+260*v
for a in [0,.5,1,1.5,2,2.5]:
    color='#ad4129' if a==1 else '#ccd7de'
    s.append(f'<path d="M{x(a)} 120 v295" stroke="{color}" stroke-width="2"/>')
    txt(x(a)-9,111,'1 target' if a==1 else str(a),14,'#ad4129' if a==1 else '#143247')
for i,(label,w) in enumerate([("Minimal Standard Model",1),("With three sterile Weyl fields",4),("Bicubic partial spectrum",54),("Minimal supersymmetric SM",111),("Bicubic plus 24 neutral fields",126)]):
    y=150+58*i
    txt(28,y+6,label,17)
    a=x(w/(24*pi))
    b=x(w/(12*sqrt(2)*pi))
    s.append(f'<path d="M{a:.4f} {y} H{b:.4f}" stroke="#536e85" stroke-width="3"/><circle cx="{a:.4f}" cy="{y}" r="7" fill="#006954"/><path d="M{b:.4f} {y-9} v18" stroke="#24496b" stroke-width="3"/>')
    txt(a-14,y+23,'%.3f'%(w/(24*pi)),13,'#006954',600)
txt(28,454,"Green dots show the common proper-time cutoff. Blue ticks mark the sharp upper limit.",17)
txt(28,482,"Free, massless, minimally coupled fields only. The bicubic rows omit the gravitational and string towers.",15)
Path("weights.svg").write_text('\n'.join(s+['</svg>','']))
