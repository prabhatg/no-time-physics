from score import points
from loops import R
from math import sqrt
ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="484" font-family="DejaVu Sans,sans-serif"><title>Predicted shared recoil phase and observed cesium contrasts</title><rect width="1120" height="484" fill="#f9fbfa"/>']
def line(x,y,u,v,c=grid,w=1):
    z.append(f'<path d="M{x:.3f} {y:.3f}L{u:.3f} {v:.3f}" stroke="{c}" stroke-width="{w}"/>')
def label(x,y,s,size=14,c=ink,a='start',b=400):
    z.append(f'<text x="{x:.3f}" y="{y:.3f}" fill="{c}" font-size="{size}" font-weight="{b}" text-anchor="{a}">{s}</text>')
def dot(x,y,c,r):
    z.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" fill="{c}"/>')
def curve(vals,c):
    pts=' '.join('%.3f,%.3f'%xy for xy in vals)
    z.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="3"/>')
label(36,38,'A   A shared mass reverses the phase',22,ink,b=700)
label(36,66,'Prediction for free motion and equal kicks',16,gray)
label(596,38,'B   Can the source supply the phase?',22,ink,b=700)
label(596,66,'Xu et al.  •  All 44 contrasts with reported 1σ errors',16,gray)
X=lambda u:82+217*u
Y=lambda v:272-145*v
for v in (-.5,0,.5,1):
    line(X(0),Y(v),X(2),Y(v),gray if not v else grid)
    label(64,Y(v)+5,'%g'%v,14,gray,'end')
for u,s in [(0,'0'),(2/3,'⅔'),(1,'1'),(1.5,'1.5'),(2,'2')]:
    line(X(u),110,X(u),366)
    label(X(u),389,s,15,ink,'middle')
label(82,98,'Joint phase / simultaneous phase',14,gray)
curve([(X(u),Y(R(u)/2)) for u in (0,1,2)],teal)
dot(X(2/3),Y(0),red,5)
label(242,254,'Quadratic term cancels',14,red)
label(315,154,'Separate references',14,gray)
label(315,175,'give zero at every delay.',14,gray)
label(300,423,'Start delay / interval between kicks',16,ink,'middle')
label(300,457,'The phase changes sign before the second kick.',14,gray,'middle')
line(562,24,562,460)
X=lambda u:640+435*u/21
Y=lambda v:366-256*v/.8
for v in (0,.2,.4,.6,.8):
    line(X(0),Y(v),X(21),Y(v))
    label(626,Y(v)+5,'%g'%v,14,gray,'end')
for u in (0,5,10,15,20):
    line(X(u),110,X(u),366)
    label(X(u),389,str(u),15,ink,'middle')
label(640,98,'Contrast',14,gray)
label(798,137,'Joint quantum ceiling',15,teal)
label(798,161,'Independent processing',15,'#7355a5')
for j,c in [(0,teal),(1,'#7355a5')]:
    curve([(X(i/20),Y((1+1.3247944105*i/20)**-1 if j else (1+2*1.3247944105*i/20)**-.5)) for i in range(5,421)],c)
for _,t,m,s,A in points():
    c=red if (m-1/sqrt(1+2*A))/s>3.44636526 else ink
    line(X(t),Y(m-s),X(t),Y(m+s),c,1.6)
    dot(X(t),Y(m),c,4 if c==red else 2.8)
label(858,423,'Hold duration (s)',16,ink,'middle')
label(858,457,'One point exceeds the joint ceiling after correction.',14,red,'middle')
with open('test.svg','w') as f:f.write(''.join(z)+'</svg>\\n'.replace('\\n','\n'))
