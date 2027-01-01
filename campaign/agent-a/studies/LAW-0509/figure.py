ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="495" font-family="DejaVu Sans,sans-serif"><title>Two constraints on electromagnetic matter.</title><rect width="1120" height="495" fill="#f9fbfa"/>']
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
from pathlib import Path
label(35,41,'Two tests of matter built from electromagnetic exchange',25,ink,b=700)
label(35,84,'Size inferred from hydrogen spectra',18,ink,b=700)
label(600,84,'Kinetic mass × light speed² / rest energy',18,ink,b=700)
X=lambda x:180+320*(x-.7)/.8
for i in range(5):
    x=.7+.2*i
    line(X(x),120,X(x),368)
    label(X(x),390,f'{x:.1f}',14,gray,'middle')
for i,(name,x,s) in enumerate([('2S–6P',.8406,.0015),('2S–2P',.833,.010),('2S–nS',.8433,.0031),('Muonic H',.84087,.00039)]):
    y=152+43*i
    label(39,y+5,name,15,ink)
    line(X(x-s),y,X(x+s),y,teal,4)
    dot(X(x),y,teal,4)
    label(X(x)+13,y+5,('%.4f'%x),14,teal)
x=X(1.30966)
line(x,119,x,368,red,2)
line(x,340,500,340,red,3)
label(x-10,333,'Field model ≥ 1.310',15,red,'end',700)
label(340,416,'Effective radius (fm)',14,ink,'middle')
A=lambda r:680+385*(r-.01)/.04
Y=lambda log:130-log*17
for i in range(0,13,3):
    line(680,Y(-i),1065,Y(-i))
    label(662,Y(-i)+5,'1' if i==0 else '10⁻'+str(i).translate(str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')),14,gray,'end')
for i in range(1,6):
    label(A(i/100),390,'%.2f'%(i/100),14,gray,'middle')
line(680,130,1065,130,teal,3)
label(680,118,'Recoil and annihilation ≈ 1',14,teal,b=700)
from math import pi
def point(r):return (A(r),Y(log10((160*pi/137.035999206)**2*r**7/(1-12*r))))
curve([point(.01+i*.0002) for i in range(201)],red)
for r in [.01,.025,.05]:dot(*point(r),red,4)
label(1065,240,'Leading loop model',14,red,'end',700)
label(873,416,'Edge amplitude / charge cost',14,ink,'middle')
label(35,455,'Left   The minimum assumes positive electric storage with no subtraction. Hydrogen radii use published QED fits.',14,gray)
label(35,478,'Right   The calculation assumes coherent first-order charge motion and a fourth-order magnetic response.',14,gray)
Path("test.svg").write_text(''.join(z)+'</svg>\n')
