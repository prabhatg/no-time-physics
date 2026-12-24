from pathlib import Path
a=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 372" width="980" height="372"><rect width="980" height="372" fill="white"/>']
def label(x,y,s,c='#142c43',size=15,bold=400,align='start'):
    a.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-weight="{bold}" text-anchor="{align}" font-size="{size}" fill="{c}">{s}</text>')
def line(x,y,u,v,col='#dbe3ea',w=1):
    a.append(f'<path d="M{x} {y} L{u} {v}" stroke="{col}" stroke-width="{w}"/>')
teal='#007970'
red='#b44121'
blue='#2255ad'
label(28,32,'A finite wall reverses the pressure',size=20,bold=700)
label(504,32,'One inertia fails across three intervals',size=20,bold=700)
label(28,60,'Dimensionless pressure, enlarged near the zero')
label(504,60,'Effective inertia in 1/GeV, physical mass convention')
l=Path('profile.log').read_text().splitlines()
scale=float(next(k for k in l if k.startswith('calibrated')).split()[6])

rows=[(float(u[2])*scale,float(u[3])) for u in (k.split() for k in l) if u[:2]==['row','0']]
node=float(next(k for k in l if k.startswith('calibrated')).split()[-1])
rows=sorted(rows+[(node,0)])
X=lambda x:68+350*(x-.5)
Y=lambda p:192-380*p
for v in [.2,.1,0,-.1]:
    line(68,Y(v),456,Y(v),'#899cac' if v==0 else '#dbe3ea')
    label(56,Y(v)+5,str(v),align='end')
for v in [.5,.75,1,1.25,1.5]:
    label(X(v),303,str(v),align='middle')
for x,p in rows:
    if .5<x<1.61:
        a.append(f'<circle cx="{X(x):.1f}" cy="{Y(p):.1f}" r="5" fill="{red if p==0 else teal}"/>')
line(X(node)+6,187,166,145,red,1.5)
label(174,145,'0.603 fm',red,16,700)
label(258,329,'Radius in fm',align='middle')
label(28,357,'Massless profile samples and computed node',teal,14)
B=lambda y:278-y*35
for y in range(1,6):
    label(536,B(y)+5,str(y),align='end')
    line(548,B(y),947,B(y))
line(548,B(5.10677),947,B(5.10677),red,2)
label(555,91,'Mass splitting requires 5.107',red,14,700)
g=Path('transfer.log').read_text().splitlines()
V=[list(map(float,k.split()[1:])) for k in g if k.startswith('effective')]
S=list(map(float,next(k for k in g if k.startswith('sigma_eff')).split()[1:4]))
for i,txt in enumerate(['0 to 0.25','0.25 to 0.5','0.5 to 1']):
    x=616+130*i
    label(x,303,txt,align='middle')
    line(x-9,B(V[0][i]-S[i]),x-9,B(V[0][i]+S[i]),teal,2)
    for j,color in enumerate([teal,blue]):
        a.append(f'<circle cx="{x-9+j*18}" cy="{B(V[j][i]):.1f}" r="6" fill="{color}"/>')
label(745,329,'Momentum transfer squared in GeV²',align='middle')
label(510,357,'Dipole with proxy error',teal,14,700)
label(754,357,'z expansion, central',blue,14,700)
Path('response.svg').write_text('\n'.join(a+['</svg>'])+'\n')
