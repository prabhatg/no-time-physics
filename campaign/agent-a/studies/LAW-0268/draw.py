from pathlib import Path
import numpy as np
u=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 506" width="960" height="506"><rect width="960" height="506" fill="#fafbfc"/>']
def label(x,y,s,size=14,anchor='start',c='#173451',w=400):
    u.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-weight="{w}" text-anchor="{anchor}" font-size="{size}" fill="{c}">{s}</text>')
def path(x,y,c,t=2):
    coords=' '.join('%.2f,%.2f'%(a,b) for a,b in zip(x,y))
    u.append(f'<polyline fill="none" stroke="{c}" stroke-width="{t}" points="{coords}"/>')
label(38,38,'What survives the breakup?',25,w=700)
label(38,65,'Half-energy launch   /   40-unit averages   /   s = mσ t in a periodic box',15)
co=['#027874','#5747ae','#c15717']
for i,name in enumerate(['Two fields  32³','Two fields  48³','Radial only  32³']):
    a=43+i*219
    path([a,a+23],[96,96],co[i],4);label(a+33,101,name,15)
for i in [0,1]:
    a=82+456*i
    label(a,146,['Mean pressure / energy','Angular share of energy'][i],18,w=700)
    def X(s):return a+370*(s-100)/540
    def Y(q):return 398-219*q/(.36 if i==0 else .7)
    for v in ([0,.1,.2,.3,1/3] if not i else [0,.2,.4,.6]):
        path([a,a+370],[Y(v)]*2,'#8b9daa' if v==1/3 else '#d8e1e8',1)
        label(a-9,Y(v)+5,'1/3' if v==1/3 else '%g'%v,13,'end')
    if not i:label(a+367,Y(1/3)-6,'radiation',13,'end')
    for s in [120,240,360,480,600]:label(X(s),420,str(s),13,'middle')
    for k,n in enumerate(['late','long','only']):
        r=np.loadtxt('lattice/'+n+'.csv',delimiter=',')
        x=np.arange(120,640,40);y=[]
        for s in x:
            z=r[(r[:,0]>=s)&(r[:,0]<=s+40)]
            y.append(np.trapezoid(z[:,[2,4][i]],z[:,0])/40)
        path(X(x+20),Y(np.array(y)),co[k],3 if k!=1 else 2)
        for t,v in zip(X(x+20),Y(np.array(y))):
            u.append(f'<circle cx="{t:.1f}" cy="{v:.1f}" r="{4 if k==0 else 2}" fill="{co[k]}"/>')
    label(a+185,445,'s',15,'middle')
label(38,481,'The two grid resolutions nearly overlap. Angular energy does not establish visible radiation.',15)
Path('pressure.svg').write_text('\n'.join(u+['</svg>','']))
