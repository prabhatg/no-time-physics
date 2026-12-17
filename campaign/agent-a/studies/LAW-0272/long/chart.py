"""Deterministic vector figure from saved records."""
import numpy as np
out=['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="540" viewBox="0 0 980 540" font-family="DejaVu Sans, sans-serif" fill="#182D44"><rect width="100%" height="100%" fill="#FAFAF8"/>']
def label(x,y,s,size=16,col='#182D44',anchor='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" text-anchor="{anchor}">{s}</text>')
def path(points,col,width=1):
    out.append(f'<polyline fill="none" stroke="{col}" stroke-width="{width}" points="'+ ' '.join('%.2f,%.2f'%p for p in points)+'"/>')
label(35,40,'The larger box crosses the proposed ceiling',27)
label(35,69,'Trailing five-record mean of radial count J, including the homogeneous mode',17)
x=lambda a:99+(a-12000)*.102
y=lambda a:431-12300*(a-.171)
for j in range(174,196,4):
    path([(99,y(j/1000)),(915,y(j/1000))],'#d5dce0')
    label(86,y(j/1000)+5,'%.3f'%(j/1000),14,anchor='end')
for i in range(12000,20001,2000):
    label(x(i),455,str(i),15,anchor='middle')
label(507,479,'Evolution coordinate mt',15,anchor='middle')
for i,(s,c,k) in enumerate(zip(['finer','second','third','bigger'],['#326BBC','#8E5C99','#C76C19','#007765'],['L32 · 268','L32 · 269','L32 · 270','L36 · 268'])):
    a=np.loadtxt(s+'.data')
    z=np.convolve(a[:,4],np.ones(5)/5,'valid')
    pts=[(x(t),y(v)) for t,v in zip(a[4:,0],z) if t>=12000]
    assert min(t[1] for t in pts)>100
    path(pts,c,3)
    path([(130+192*i,101),(156+192*i,101)],c,4)
    label(164+192*i,106,k,16,c)
yy=y(.1745715662)
out.append(f'<path d="M99 {yy}H915" stroke="#a0252d" stroke-width="2" stroke-dasharray="6,4"/>')
label(110,yy+22,'Ceiling 0.17457',14,'#a0252d')
label(35,517,'Numerical fields  ·  56³ at mL=32, 64³ at mL=36  ·  One larger-box seed leaves the volume effect unresolved.',15)
print(''.join(out)+'</svg>')
