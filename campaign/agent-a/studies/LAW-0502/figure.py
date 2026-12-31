ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="484" font-family="DejaVu Sans,sans-serif"><title>Optical transport. Gap prediction versus rubidium results and disorder in ytterbium.</title><rect width="1120" height="484" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
from data import rubidium,D_A,dis
def bars(x,y,e):
    line(x,y-e,x,y+e,teal,2)
    for v in [y-e,y+e]:line(x-5,v,x+5,v,teal,2)
def frame(x0,high,low,marks,steps,span,title,subtitle,foot):
    label(x0-22,43,title,22,ink,'start',700)
    label(x0-22,72,subtitle,15,gray)
    Y=lambda y:378-(y-low)*265/(high-low)
    X=lambda x:x0+435*x/span
    for a in marks:
        line(x0-10,Y(a),X(span)+10,Y(a))
        label(x0-17,Y(a)+5,str(a),14,gray,'end')
    for a in steps:
        label(X(a),406,str(a),14,gray,'middle')
    label(x0+215,441,foot,15,ink,'middle',600)
    return X,Y
x,y=frame(74,5.3,0,range(6),[0,4,8,12,15],15,'Rubidium  /  cells per cycle','The minimum gap predicts a five-cell step at depth 15.','Short lattice depth in short recoil units')
H=[(x(s),y(2/g**.5)) for (s,_,__),g in zip(rubidium(),[8.7939932,3.5924655,1.0857204,.3449198,.1598573])]
curve(H,red)
for a,b in H:dot(a,b,red,4)
for s,u,e in rubidium():
    bars(x(s),y(u),y(0)-y(e))
    dot(x(s),y(u),teal,5)
label(x(6),y(3), 'Gap prediction',15,red,'end',600)
label(x(13),y(.38),'Measured mean',15,teal,'end',600)
line(558,30,558,450)
x,y=frame(623,1.35,-.35,[-.25,0,.25,.5,.75,1,1.25],range(0,36,5),35,'Ytterbium  /  cells per cycle','Strong disorder suppresses the displacement.','Disorder depth in recoil units')
line(x(0),y(1),x(35),y(1),red,2)
label(x(35),y(1.08),'Exact unit rule',15,red,'end',600)
for t,row in D_A:
    if t in (0,35):bars(x(t),y(dis(row)),(y(0)-y(1))*(9 if t==0 else 17)/129.75)
    dot(x(t),y(dis(row)),teal,5)
label(x(1),y(.23),'Measured mean',15,teal,'start',600)
label(x(1),y(.09),'Endpoint errors shown',13,gray)
open('test.svg','w').write('\n'.join(z+['</svg>'])+'\n')
