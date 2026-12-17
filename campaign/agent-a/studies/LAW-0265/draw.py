from bridge import calc,nat
import numpy as np
from pathlib import Path
paths=np.loadtxt('paths.csv',delimiter=',')
curve=calc((.1,nat,0,1,130),'plot')
np.savetxt('portal.csv',curve,fmt='%.8g',delimiter=',')
navy='#132942';orange='#b24924';green='#00786e';blue='#3555ac';gray='#687a90'
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="572" viewBox="0 0 1060 572"><rect width="1060" height="572" fill="#fbfbfa"/>']
def label(x,y,txt,sz=17,col=navy,weight=400,anchor='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{sz}" font-family="DejaVu Sans,sans-serif" fill="{col}" font-weight="{weight}" text-anchor="{anchor}">{txt}</text>')
def line(x,y,a,b,col=gray):
    out.append(f'<path d="M{x} {y} L{a} {b}" stroke="{col}" stroke-width="1.1"/>')
def xy(x,y):return 259+75*x,307-75*y
def path(arr,col):
    ps=' '.join('%.2f,%.2f'%xy(x,y) for x,y in arr)
    out.append(f'<polyline points="{ps}" stroke="{col}" fill="none" stroke-width="3.6"/>')
    for i in (0,-1):
        x,y=xy(*arr[i])
        out.append(f'<circle cx="{x}" cy="{y}" r="4.7" fill="{col}"/>')
    a,b=xy(*arr[-10]); x,y=xy(*arr[-9]);v=np.array([x-a,y-b]);v=v/np.linalg.norm(v)
    p=v*10; q=np.array([-v[1],v[0]])*6
    ps=' '.join('%.2f,%.2f'%tuple(np.array([x,y])+i) for i in [p,-p+q,-p-q])
    out.append(f'<polygon points="{ps}" fill="{col}"/>')
label(36,45,'Two routes past the inflationary origin',29,navy,700)
label(36,78,'Computed trajectories with identical radial calibration and different sources of the initial force.',18)
out.append('<circle cx="259" cy="307" r="187.5" stroke="#93a1af" stroke-dasharray="6 5" fill="#eaf1f5"/>')
line(45,307,475,307);line(259,98,259,516)
label(465,331,'X/a');label(210,115,'Y/a')
for i in [-2,-1,1,2]:label(259+i*75,328,str(i),14,gray,400,'middle')
path(paths[:,4:6],orange);path(paths[:,8:10],blue);path(curve,green)
label(202,356,'Origin',15,gray)
line(239,339,259,307)
label(508,149,'01    Aligned condensate',19,orange,700)
label(508,181,'An inward speed of aH turns at radius 0.896 a.')
label(508,206,'The field stays on the negative side of X.')
label(508,259,'02    Five times the inward speed',19,blue,700)
label(508,291,'The field skirts the origin at 0.00645 a.')
label(508,316,'It reaches the vacuum radius at angle 0.075 rad.')
label(508,369,'03    Higgs portal and trace coupling',19,green,700)
label(508,401,'A force along Y takes the field past the origin.')
label(508,426,'The angular record at first arrival is 1.564 rad.')
label(508,451,'The amplitude and tilt require fitted inputs.')
label(36,548,'LAW-0265    a = 2.031 MeV. The dashed circle marks the local test region, r = 2.5 a. No measured trajectories.',15)
Path('plane.svg').write_text(''.join(out)+'</svg>\n')
