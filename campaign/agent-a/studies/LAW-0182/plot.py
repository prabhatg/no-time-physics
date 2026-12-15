from pathlib import Path
import numpy as np
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="670" viewBox="0 0 1080 670"><rect width="1080" height="670" fill="#f8faf9"/>']
ink='#173148';blue='#086683';red='#b34326';grey='#4d6370'
def label(x,y,s,h=16,c=ink,anchor='start',weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,sans-serif" font-size="{h}" font-weight="{weight}" text-anchor="{anchor}" fill="{c}">{s}</text>')
def line(x,y,u,v,c=grey,w=1):
    svg.append(f'<path d="M{x},{y} L{u},{v}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c=blue):
    svg.append(f'<circle cx="{x}" cy="{y}" r="4" fill="{c}"/>')
def axes(x,y,title,ticks,maxy,desc):
    label(x-34,y-25,title,18,ink,weight=700)
    for val in ticks:
        b=y+170*(1-val/maxy)
        line(x,b,x+418,b,'#d5dedf')
        label(x-9,b+5,str(val),14,grey,'end')
    label(x+209,y+218,desc,14,grey,'middle')
    return lambda p:x+418*p,lambda v:y+170*(1-v/maxy)
def curve(xx,yy,c):
    for i in range(1,len(xx)):line(xx[i-1],yy[i-1],xx[i],yy[i],c,2.5)
    for x,y in zip(xx,yy):dot(x,y,c)
def ticks(X,xx,names,y):
    for a,b in zip(xx,names):label(X(a),y,b,14,grey,'middle')
label(34,39,'LAW-0182   /   Charge, field response and speed',25,weight=700)
phase=Path('phase.log').read_text().splitlines()
force=Path('force.log').read_text().splitlines()
X,Y=axes(78,107,'1   Bulk twist stiffness falls before 0.33',[0,1,2,3,4,5],5.3,'Square mass   ·   side 6 faces / side 4 with carriers')
m=np.array([.1,.10652,.14,.17,.2,.23,.26,.29,.33,.4])
h=[np.mean([float(x.split()[4].split('(')[0]) for x in phase if x.startswith('b6') and float(x.split()[0][3:])==a]) for a in m]
curve(X((m-.1)/.3),Y(np.array(h)),blue)
for val in [.10652,.2,.23,.33]:
    z=np.mean([float(x.split()[6]) for x in force if x.startswith('.') and float(x.split()[0])==val])
    dot(X((val-.1)/.3),Y(z),red)
ticks(X,[0,1/3,2/3,1],['0.1','0.2','0.3','0.4'],298)
label(291,128,'Faces',14,blue);label(355,128,'With carriers',14,red)
X,Y=axes(597,107,'2   Inverse coupling at square mass 0.10652',[0,50,100,150],150,'Periodic box   ·   short force vs twist and curvature')
v=float([s for s in force if s.startswith('potential')][0].split()[8])
values=[v]+list(map(float,phase[next(i for i,x in enumerate(phase) if x.startswith('quadratic'))].split()[-2:]))[::-1]
for j,z in enumerate(values):
    a=X((j+.5)/3)
    line(a,Y(0),a,Y(z),red if j==2 else blue,72)
    label(a,Y(z)+21,f'{z:.1f}',15,'white','middle',700)
ticks(X,[1/6,.5,5/6],['Force','Twist','Quadratic'],298)
X,Y=axes(78,404,'3   Matched slope ratios change with time',[0,.5,1,1.5],1.75,'Slab   ·   Euclidean separation in links')
line(X(0),Y(1),X(1),Y(1),grey,1.6)
for i,c in enumerate([blue,red]):
    for j in [2,3]:
        u=float(next(x for x in phase if x.startswith('full '+str(j))).split()[10+i])
        e=float(next(x for x in phase if x.startswith('err '+str(j)+' ')).split()[10+i])
        a=X(.25+(j-2)*.5+(i-.5)*.12)
        line(a,Y(u-e),a,Y(u+e),c,2)
        dot(a,Y(u),c)
ticks(X,[.25,.75],['2','3'],596)
label(94,425,'Axial',14,blue);label(148,425,'Diagonal',14,red)
X,Y=axes(597,404,'4   Strong flux suppresses wave motion',[0,.1,.2,.3],.32,'Mean electric flux   ·   four-site transverse secant')
v=[x.split() for x in Path('field/four.log').read_text().splitlines() if x.startswith('π ')]
k=np.array([0,2,5,10,20])
curve(X(k/20),Y(np.array([float([row for row in v if int(row[1])==f][-1][-2]) for f in k])),blue)
ticks(X,k/20,list(map(str,k)),596)
label(34,655,'Each panel tests a different observable. The slab ratios and four-site secant do not determine a bulk limiting speed.',15,grey)
Path('tests.svg').write_text('\n'.join(svg+['</svg>'])+'\n')
