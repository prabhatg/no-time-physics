"""Profiles of coexisting solutions at the same charge."""
from cold import *
from pathlib import Path
q=3000.
_,E,w,S=old(q)
_,H,W,T=ordered(q)
ink='#152e44'
teal='#086c66'
red='#ae4828'
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 470" role="img" aria-label="Two distinct radial profiles at equal charge"><rect width="940" height="470" fill="#f6f9fa"/>']
def text(x,y,label,color=ink,size=17,weight=400,anchor='start'):
    a.append(f'<text x="{x}" y="{y}" font-family="sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{label}</text>')
def line(x,y,z,t,c='#d8e1e4'):
    a.append(f'<path d="M{x} {y} L{z} {t}" stroke="{c}"/>')
text(38,46,'Two possible interiors at the same charge',ink,28,700)
text(38,80,'Normalized charge 3,000    •    Solid curves show the charged field F. Dashed curves show the neutral field S.')
r=np.linspace(.001,15,201)
for X,title,C,Y,e in [(70,'Original droplet',teal,S,E),(518,'Ordered interior',red,T,H)]:
    text(X,124,title,C,21,700)
    for j in range(5):
        y=352-48*j
        line(X,y,X+365,y)
        text(X-12,y+5,f'{j/2:.1f}',ink,14,400,'end')
    for j in range(0,16,3):
        x=X+365*j/15
        text(x,377,j,ink,15,400,'middle')
    text(X+182,407,'Radius in inverse mass units',ink,16,400,'middle')
    f=Y.sol(r)
    for z,dash in [(f[0],'none'),(f[2] if len(f)>2 else np.zeros_like(r),'7 5')]:
        pts=' '.join(f'{X+365*t/15:.1f},{352-96*b:.1f}' for t,b in zip(r,z))
        a.append(f'<polyline points="{pts}" fill="none" stroke="{C}" stroke-dasharray="{dash}" stroke-width="3.5"/>')
    text(X,444,f'Energy per charge (scaled)   {e:.5f}',C,19,600)
Path('response.svg').write_text(''.join(a)+'</svg>'+chr(10))
