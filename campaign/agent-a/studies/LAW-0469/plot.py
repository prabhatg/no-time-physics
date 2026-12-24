from pathlib import Path
from cool import *
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="440" viewBox="0 0 1060 440">','<rect width="1060" height="440" fill="#f7fafb"/>']
ink='#192f46'
green='#00766a'
red='#bb4021'
blue='#6556ac'
def label(x,y,t,size=15,c=ink,anchor='start',w=400):
    s.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans, sans-serif" font-size="{size}" text-anchor="{anchor}" font-weight="{w}" fill="{c}">{t}</text>')
def line(x,y,X,Y,c='#cdd7de',width=1):
    s.append(f'<path d="M{x:.1f} {y:.1f} L{X:.1f} {Y:.1f}" stroke="{c}" stroke-width="{width}"/>')
label(38,45,'Escape is easiest in the middle',22,ink,'start',700)
label(38,75,'Barrier divided by temperature at charge 12,375',15)
label(557,45,'Changing the attempt rate',22,ink,'start',700)
label(557,75,'Charge interval for 10% to 90% conversion',15)
x=lambda T:76+395*T/3
y=lambda v:350-2.4*v
for i in range(5):
    line(76,y(25*i),471,y(25*i))
    label(65,y(25*i)+5,25*i,14,ink,'end')
for T in range(4):label(round(x(T)),375,T,14,ink,'middle')
for m,c in [('common',green),('massive',blue),('neutral',red)]:
    t,a=curves(12375,.04,34,80,m,False)[:2]
    T=np.linspace(.05,3,500)
    X=CubicSpline(t,a)(T)*unit/T
    pts=' '.join(f'{x(i):.1f},{y(j):.1f}' for i,j in zip(T,X) if j<=100)
    s.append(f'<polyline points="{pts}" stroke="{c}" fill="none" stroke-width="3.5"/>')
    i=np.argmin(X)
    s.append(f'<circle cx="{x(T[i]):.1f}" cy="{y(X[i]):.1f}" r="5" fill="{c}"/>')
label(225,132,'Common',15,green,'start',700)
label(345,181,'Mass shift',15,blue,'start',700)
label(245,301,'Neutral only',15,red,'start',700)
label(272,413,'Temperature (GeV)',16,ink,'middle')
rows=[l for l in Path('strip.log').read_text().splitlines() if l.startswith('h L N rate')][-3:]
xx=lambda q:575+(q-12150)*.9
for q in range(12200,12601,100):
    line(xx(q),108,xx(q),350)
    label(int(xx(q)),375,f'{q:,}',14,ink,'middle')
for i,(row,c) in enumerate(zip(rows[::-1],[red,green,blue])):
    rate,lo,mid,hi=map(float,row.split()[-4:])
    yy=151+i*86
    line(xx(lo),yy,xx(hi),yy,c,10)
    line(xx(mid),yy-13,xx(mid),yy+13,ink,3)
    label(int(xx(mid)),yy-20,f'{rate:g}×',15,c,'middle',700)
    label(int(xx(mid)),yy+31,f'{mid:,.0f}',15,ink,'middle')
label(785,413,'Normalized charge at three attempt rates',16,ink,'middle')
Path('window.svg').write_text('\n'.join(s+['</svg>'])+'\n')
