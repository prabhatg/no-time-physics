from thermal import *
from scipy.interpolate import CubicHermiteSpline
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1050 555" width="1050" height="555"><rect width="1050" height="555" fill="#fafbf9"/>')
dark='#132b39'
teal='#00766c'
red='#b34223'
def title(x,y,s,n=15,c=dark,anchor='start',weight=400):
    print(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-size="{n}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def line(x,y,a,b,c='#ced9d9',w=1):
    print(f'<path d="M{x:.2f} {y:.2f} L{a:.2f} {b:.2f}" stroke="{c}" stroke-width="{w}"/>')
title(32,42,'Two thermal histories give different incoming waves',27,dark,'start',700)
title(32,72,'5.4316 meV scalar initially at rest with zero displacement at 10 TeV   /   Both curves pass 779 tabulated checks.',16)
title(32,120,'Trace fraction    1 − 3P/ρ',17,dark,'start',700)
title(726,120,'At the 170 GeV boundary',17,dark,'start',700)
X=lambda x:105+565*x/xmax
Y=lambda v:151+96*(-np.log10(v)-1.6)
for y,label in [(.01,'0.01'),(.001,'0.001'),(.0001,'0.0001'),(.00001,'0.00001')]:
    line(105,Y(y),670,Y(y))
    title(94,Y(y)+5,label,14,dark,'end')
for t in [170,300,500,1000,2000,5000,10000]:
    x=X(np.log(t/170))
    line(x,152,x,478)
    title(x,502,str(t),14,dark,'middle')
title(390,535,'Temperature (GeV)   •   Evolution runs from right to left',15,dark,'middle')
def poly(x,y,col,w):
    print('<polyline fill="none" stroke="%s" stroke-width="%s" points="'%(col,w)+' '.join('%.2f,%.2f'%(a,b) for a,b in zip(x,y))+'"/>')
raw=np.loadtxt('curve.csv',delimiter=',',skiprows=1).T
xs=np.linspace(0,xmax,450)
for i,col in [(1,teal),(3,red)]:
    f=CubicHermiteSpline(raw[0],raw[i],raw[i+1])
    v=f(xs)/(3*(p0+f.antiderivative()(xs))+f(xs))
    poly(X(xs),Y(v),col,3)
for y,col,label,val,info in [(170,teal,'Central reconstruction','564.91 ×','the target amplitude scale'),(315,red,'Fitted positive trace','&lt; 0.0001 ×','the target amplitude scale')]:
    line(727,y-5,755,y-5,col,4)
    title(766,y,label,16,col,'start',700)
    title(725,y+50,val,34,col,'start',700)
    title(727,y+76,info,15)
title(727,452,'The second curve was chosen to',15)
title(727,474,'cancel the wave. Pointwise errors',15)
title(727,496,'allow it. The microscopic theory',15)
title(727,518,'may still exclude it.',15)
print('</svg>')
