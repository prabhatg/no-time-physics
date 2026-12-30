ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="484" font-family="DejaVu Sans,sans-serif"><title>Computed phase and measured photon delays</title><rect width="1120" height="484" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from math import log10
label(34,38,'A   Where does the phase go?',22,ink,b=700)
label(34,66,'Simulated shared recoil   •   q = 0.25, K = 2',16,gray)
label(590,38,'B   When does a photon return?',22,ink,b=700)
label(590,66,'Tomm et al.   •   12 measured pulses',16,gray)
X=lambda i:90+69*i
Y=lambda v:202-420*v
for v in [-.4,-.2,0,.2]:
    line(X(0),Y(v),X(6),Y(v))
    label(73,Y(v)+5,'%g'%v,14,gray,'end')
for i in range(7):
    line(X(i),114,X(i),370)
    label(X(i),394,str(i),14,gray,'middle')
label(90,99,'Joint phase (rad)',14)
a=[x.split() for x in open('pair.log') if x.startswith('0.25 ') and x.split()[2:4]==['0','none']]
for idx,c in [(4,'#8a509a'),(5,teal)]:
    xy=[(X(int(r[1])),Y(float(r[idx]))) for r in a]
    curve(xy,c)
    for x,y in xy:dot(x,y,c,4)
line(X(0),Y(0),X(6),Y(0),red,2)
label(100,175,'Fully compensated',14,red)
label(255,317,'Autonomous',15,teal)
label(176,353,'Fixed intervals',15,'#8a509a')
label(300,427,'Start offset (sites)',16,ink,'middle')
label(300,459,'Each impulse sign lasts three sites.',14,gray,'middle')
line(550,28,550,455)
X=lambda u:645+304*log10(u/75)
Y=lambda v:370-(v-60)*2
for v in [75,100,125,150,175]:
    line(X(75),Y(v),X(1800),Y(v))
    label(629,Y(v)+5,str(v),14,gray,'end')
for u in [100,200,400,800,1600]:
    line(X(u),114,X(u),370)
    label(X(u),394,str(u),14,gray,'middle')
label(645,99,'Peak delay (ps)',14)
b=open('delaycheck.log').read().split('measured minus cavity peak\n')[1].splitlines()[:12]
b=sorted([list(map(float,r.split())) for r in b])
curve([(X(r[0]),Y(r[3])) for r in b],teal)
line(X(75),Y(75),X(1800),Y(75),red,2)
for r in b:dot(X(r[0]),Y(r[1]),ink,4.5)
label(830,257,'Cavity calculation',15,teal)
label(810,327,'Two lifetimes',15,red)
label(857,427,'Input intensity FWHM (ps, log scale)',16,ink,'middle')
label(857,459,'No individual error bars in the source table.',14,gray,'middle')
with open('test.svg','w') as f:f.write(''.join(z)+'</svg>\n')
