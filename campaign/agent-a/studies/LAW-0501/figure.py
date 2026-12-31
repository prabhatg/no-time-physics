ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="484" font-family="DejaVu Sans,sans-serif"><title>Route differences and polariton propagation</title><rect width="1120" height="484" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from flight import rows,reduce,pi
label(30,38,'A   What the links could see',22,ink,b=700)
label(30,66,'Boulder • paired or returned signal, parts in 10¹⁸',15,gray)
line(549,22,549,459)
label(579,38,'B   Motion after a local exchange',22,ink,b=700)
label(579,66,'GaAs microwires • ejection speed (μm/ps)',15,gray)
X=lambda v:280+107*v
for x in range(-2,3):
    line(X(x),101,X(x),352,ink if x==0 else grid)
    label(X(x),377,str(x),14,gray,'middle')
for i,(s,x,e) in enumerate([('2018 air − fiber',-.45,.61),('Older fiber return',-.2,.5),('Later extended return',.09,.16)]):
    y=141+90*i
    label(31,y-20,s,15,ink,b=600)
    label(515,y-20,'%.2f ± %.2f'%(x,e),14,gray,'end')
    line(X(x-2.773*e),y,X(x+2.773*e),y,'#9bbdb4',3)
    line(X(x-e),y,X(x+e),y,teal,7)
    dot(X(x),y,ink,5)
label(30,415,'Thick bars ±1 error, thin bars ±2.773 errors.',15)
label(30,442,'The campaign change of −103.68 is far off this scale.',15)
label(30,465,'Each test has different endpoints.',14,gray)
U=lambda x:630+(x+16)*22
V=lambda y:355-(y-1)*67
for y in range(1,5):
    line(630,V(y),1070,V(y))
    label(615,V(y)+5,str(y),14,gray,'end')
for x in (-16,-12,-8,-4,0,4):
    label(U(x),377,str(x),14,gray,'middle')
for eta,c in [(0,teal),(pi/4,red)]:
    curve([(U(d/10),V(2.38*reduce(d/10,eta=eta)/reduce(0,eta=eta))) for d in range(-150,36)],c)
for x,v in rows:dot(U(x),V(v),ink,5)
label(848,403,'Bare detuning (meV)',15,gray,'middle')
for x,c,s in [(580,teal,'Coherent mixing'),(810,red,'Half transfer per event')]:
    line(x,427,x+26,427,c,3)
    label(x+35,432,s,15)
label(580,462,'Both curves use the two near-zero readings for calibration.',14,gray)
open('test.svg','w').write('\n'.join(z+['</svg>','']))
