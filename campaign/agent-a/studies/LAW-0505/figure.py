ink='#112e49'; teal='#007364'; red='#a3341f'; gray='#4c6373'; grid='#ccd8da'
z=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="495" font-family="DejaVu Sans,sans-serif"><title>Clock-axis exchange and spacelike charge running.</title><rect width="1120" height="495" fill="#f9fbfa"/>']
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
import math
label(36,42,'What happens if one axis changes?',21,ink,'start',700)
label(36,74,'Light speed relative to the matter slope',15,gray)
rows=Path('axis.log').read_text().split('m 4.185')[-1].splitlines()
pts=[(float(s.split()[1]),float(s.split()[-1])) for s in rows if s.startswith('a ')]
x=lambda a:{.5:100,1:191,2:282,10:373}[a]
y=lambda v:111+(1.003-v)*30000
for v in [1.002,1,.998,.996]:
    line(89,y(v),514,y(v),ink if v==1 else grid)
    label(80,y(v)+5,'%.3f'%v,14,gray,'end')
for a,v in pts[:4]:
    line(x(a),106,x(a),363)
    label(x(a),389,'%g'%a,14,gray,'middle')
    dot(x(a),y(v),teal if a==1 else red,5)
line(470,108,470,364)
dot(470,y(pts[-1][1]),red,5)
label(470,389,'10⁶',14,gray,'middle')
label(238,163,'Equal speeds only at 1',14,teal,'start',600)
label(36,434,'Hopping factor along the selected axis',15,ink,'start',600)
label(36,463,'Electron gap with Planck hopping. Markers are tested cases.',14,gray)
line(551,32,551,465)
label(580,42,'Would extra electrons be visible?',21,ink,'start',700)
label(580,74,'OPAL charge running  × 1,000',15,gray)
rows=Path('running.log').read_text().splitlines()
obs=float(rows[2].split()[2])*1000
err=float(rows[2].split()[4])*1000
vals=[float(s.split()[4])*1000 for s in rows if 'only electrons' in s][:3]
X=lambda t:746+27*t
for t in [0,3,6,9,12]:
    line(X(t),105,X(t),370)
    label(X(t),390,str(t),14,gray,'middle')
for i,(name,v) in enumerate(zip(['Measured','Standard Model','4 copies alone','8 copies alone','12 copies alone'],[obs,4.6]+vals)):
    h=130+i*54
    label(580,h+5,name,15,ink)
    if i==0:
        line(X(v-err),h,X(v+err),h,teal,4)
        for a in [v-err,v+err]:line(X(a),h-7,X(a),h+7,teal,2)
    dot(X(v),h,teal if i==0 else ink if i<3 else red,5)
    label(X(v)+ (32 if i==0 else 10),h+5,'%.2f'%v,14,gray)
label(580,434,'The horizontal bar shows one combined standard error.',14,ink,'start',600)
label(580,463,'Each unrooted field contributes four light Dirac copies.',14,gray)
Path('test.svg').write_text('\n'.join(z+['</svg>'])+'\n')
