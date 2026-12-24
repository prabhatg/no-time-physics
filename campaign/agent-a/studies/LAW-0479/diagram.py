"""Figure from the two signed responses. No observed data."""
from slab import result, R, L0
from math import exp
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="490" viewBox="0 0 1080 490">',
   '<rect width="1080" height="490" fill="#f7f9fc"/>']
ink='#172e48';teal='#00736b';red='#ae4220'
def label(x,y,t,size=16,c=ink,bold=400):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-weight="{bold}" font-size="{size}" fill="{c}">{t}</text>')
def path(xy,c,width=1):
    d=' L'.join('%.3f %.3f'%pt for pt in xy)
    s.append(f'<path d="M{d}" fill="none" stroke="{c}" stroke-width="{width}"/>')
def line(x,y,a,b,c='#d8e0ea',width=1):path([(x,y),(a,b)],c,width)
label(32,42,'A mixed force can reveal the sign of the second pole',26,bold=700)
label(32,76,'LAW-0479    /    ideal tungsten slab and helium-3 probe    /    calculations only',17)
label(70,126,'Spin splitting magnitude (pHz)',19,bold=700)
label(602,126,'Spin divided by scaled acceleration',19,bold=700)
for a,lo,hi in [(76,0,15),(608,1,2.5)]:
    X=lambda z:a+5.45*(z-25)
    Y=lambda y:356-205*(y-lo)/(hi-lo)
    for i in range(4):
        y=lo+(hi-lo)*i/3
        line(a,Y(y),X(100),Y(y))
        label(a-36,Y(y)+5,'%g'%y)
        label(X(25+i*25)-11,382,str(25+i*25))
    label(a+130,409,'Surface gap (µm)')
    for j,col in [(2,red),(1,teal)]:
        def point(z):
            y=result(z)
            return (X(z),Y(-y[j]*1e12 if lo==0 else y[j]/(R*y[0])))
        path([point(i) for i in range(25,101)],col,3)
        for i in [25,50,75,100]:
            x,y=point(i)
            s.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="4.5" fill="{col}"/>')
line(76,453,114,453,teal,4);label(125,459,'Opposite signs in the mixed response',17,teal,700)
line(608,453,646,453,red,4);label(657,459,'Same-sign rival',17,red,700)
open('load.svg','w').write('\n'.join(s+['</svg>'])+'\n')
