ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="484" font-family="DejaVu Sans,sans-serif"><title>X-ray angular ratios and two-gap contrast test</title><rect width="1120" height="484" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from hanle import dat,phase,score
from math import sqrt
label(36,38,'A   What survives without timestamps?',21,ink,b=700)
label(36,66,'Nitrogen X-rays  •  measured angular yield ratio',16,gray)
label(592,38,'B   A second splitting tests the clock',21,ink,b=700)
label(592,66,'Design predictions  •  the same counter at both gaps',16,gray)
x=lambda n:82+83*(n-2)
y=lambda v:362-242*v
u=lambda r:634+890*(r-.34)
v=lambda a:362-460*a
for i in range(6):
    t=i/5
    line(x(2),y(t),x(7),y(t))
    label(66,y(t)+5,'%.1f'%t,14,gray,'end')
    label(x(i+2),387,str(i+2),15,gray,'middle')
    line(u(.34),v(i/10),u(.81),v(i/10))
    label(621,v(i/10)+4,'%.1f'%(i/10),14,gray,'end')
    if i<5:label(u(.4+i/10),387,'%.1f'%(.4+i/10),15,gray,'middle')
label(36,99,'Parallel / perpendicular',15,ink)
label(590,99,'Visibility at double the gap',15,ink)
for f,t in [(lambda a:phase(a).real,red),(lambda a:1/(1+a*a),ink),(lambda a:phase(a,start=.5).real,teal)]:
    curve([(x(j+2),y(b)) for j,b in enumerate(score(f)[2])],t)
for j,(_,b,d,_) in enumerate(dat):
    r=x(j+2)
    line(r,y(b+d),r,y(b-d),'black',1.7)
    for q in [b+d,b-d]:line(r-5,y(q),r+5,y(q),'black',1.6)
    dot(r,y(b),'#000',4)
label(291,415,'Upper level n',16,gray,'middle')
label(839,415,'Visibility at the first gap',16,gray,'middle')
# t = inverse squared first visibility minus one
W=1/sqrt(5)
line(u(W),v(0),u(W),v(.5),gray,1.3)
for f,t,b in [(lambda D:1/sqrt(1+4*D-D*D/2),red,.33333333),(lambda D:1/sqrt(1+4*D),ink,1/sqrt(17)),(lambda D:1/sqrt(1+4*D/(1-D/9)**2),teal,5/sqrt(1321))]:
    curve([(u(r),v(f(1/r**2-1))) for r in [.350+i*.001 for i in range(461)] if f(1/r**2-1)<=.5],t)
    dot(u(W),v(b),t,5)
    label(u(W)-12,v(b)-9,'%.3f'%b,13,t,'end',700)
for j,(c,nam,nam2) in enumerate([(red,'Fair, direct exit','Fair'),(ink,'Ordinary decay','Ordinary decay'),(teal,'Half-step start','Prompt mixture')]):
    for start,pos,s in [(37,169,nam),(593,162,nam2)]:
        r=start+pos*j
        line(r,452,r+23,452,c,3)
        label(r+30,457,s,14,c)
with open('test.svg','w') as f:f.write(''.join(z)+'</svg>\n')
