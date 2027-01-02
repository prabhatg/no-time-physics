"""Render only calculated curves and fixed comparisons."""
from geometry import Curve,np
from pathlib import Path
p=Curve()
lines=Path('geometry.log').read_text().splitlines()
def delta(key):
    row=next(l.split() for l in lines if l.startswith(key+'_chi2_L_X_Q'))
    return float(row[2])-float(row[1])
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="414" viewBox="0 0 1080 414"><rect width="1080" height="414" fill="#f7f9fb"/>']
def text(x,y,msg,size=15,color='#172a40',anchor='start',bold=400):
    s.append(f'<text x="{x}" y="{y}" fill="{color}" text-anchor="{anchor}" font-family="DejaVu Sans,sans-serif" font-size="{size}" font-weight="{bold}">{msg}</text>')
def line(a,b,c,d,color='#cdd6df',width=1):
    s.append(f'<path d="M{a} {b} L{c} {d}" stroke="{color}" stroke-width="{width}"/>')
green,red,navy='#066b69','#ac412a','#172a40'
text(38,40,'The predicted crossing',23,navy,'start',700)
text(553,40,'Which curve fits better?',23,navy,'start',700)
text(38,71,'Effective equation of state  w(z)')
text(553,71,'Δχ²  =  record model minus fixed Λ')
def y(v):return 110+300*(-.7-v)
for v in [-.8,-1,-1.2,-1.4]:
    text(79,y(v)+5,f'{v:.1f}',15,navy,'end')
    line(90,y(v),493,y(v),navy if v==-1 else '#cdd6df')
for z in [0,.5,1,1.5,2]:text(90+200*z,356,str(z),14,navy,'middle')
text(290,390,'Redshift  z',15,navy,'middle')
z=np.linspace(0,2,241)
x=p.x*(1+z)**3
pts=' '.join(f'{90+200*a:.2f},{y(b):.2f}' for a,b in zip(z,-(1+3*x)/(2+2*x)))
s.append(f'<polyline points="{pts}" fill="none" stroke="{green}" stroke-width="4"/>')
k=round(90+200*(p.x**(-1/3)-1),2)
line(k,112,k,200,green,1.5)
text(186,123,'z = 0.431',16,green,'start',700)
s.append(f'<circle cx="{k:.2f}" cy="200" r="5" fill="{green}"/>')
text(467,190,'Λ')
line(824,107,824,316,navy)
for i,(key,label) in enumerate([('BAO','DESI DR2'),('Dovekie','DES-Dovekie'),('Unite','Unite')]):
    h=135+76*i
    v=round(delta(key),5)
    c=red if v>0 else green
    text(553,h+5,label,15)
    line(824,h,824+v*10,h,c,21)
    text(824+v*10+(9 if v>0 else -9),h+5,f'{v:+.2f}',15,c,'start' if v>0 else 'end',700)
text(795,350,'Favors records',15,green,'end')
text(817,350,'Favors Λ',15,red)
text(553,390,'Fixed CMB calibration. Supernova samples overlap.',14)
Path('test.svg').write_text('\n'.join(s+['</svg>'])+'\n')
