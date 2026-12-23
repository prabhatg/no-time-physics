from bond import shell,u
import numpy as np
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 442" width="1080" height="442" font-family="sans-serif" fill="#182f43">','<rect width="1080" height="442" fill="#fbfaf7"/>']
ink='#182f43'
teal='#006e67'
rust='#b03a12'
def text(x,y,s,n=15,c=ink,a='start'):
    out.append(f'<text x="{x}" y="{y}" font-size="{n}" fill="{c}" text-anchor="{a}">{s}</text>')
def bar(x,y,X,Y,c='#d6d9d9',w=1):
    out.append(f'<path d="M{x:.2f},{y:.2f} L{X:.2f},{Y:.2f}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" fill="{c}" r="5"/>')
def curve(x,y,c):
    pts=' '.join('%.2f,%.2f'%(a,b) for a,b in zip(x,y))
    out.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.5"/>')
text(32,40,'LAW-0450    /    Where does the bond energy go?',25)
text(42,86,'One moving excitation',19)
text(574,86,'Two fixed emitters',19)
text(42,111,'Energy released by a port flip',15)
text(574,111,'Emission contrast along an axis',15)
x=np.linspace(0,1.12,101)
for i in [0,.5,1,1.5]:
    bar(76,332-126*i,500,332-126*i)
    text(65,337-126*i,f'{i:g}',13,ink,'end')
curve(76+x*375,332-126*(x+x*x/2),ink)
curve(76+x*375,332-126*x,teal)
curve(76+x*375,332-126*(x*x/2),rust)
bar(76+375*u,206,76+375*u,332,'#798492',1.6)
for y,c in [(1,ink),(u,teal),(1-u,rust)]:dot(76+375*u,332-126*y,c)
for v in (0,.25,.5,1):text(76+375*v,353,'%g'%v,14,ink,'middle')
text(76+375*u,353,'.732',14,ink,'middle')
text(88,160,'Wave + recoil = 1',16)
text(470,245,'Wave',15,teal,'middle')
text(470,299,'Recoil',15,rust,'middle')
text(284,381,'Wave frequency in gap units',15,ink,'middle')
for v in [-.2,0,.4,.8,1]:
    bar(620,298-158*v,1020,298-158*v)
    text(610,303-158*v,f'{v:g}',13,ink,'end')
x=np.linspace(1,8,141)
curve(620+400*(x-1)/7,298-158*np.sinc(x/np.pi),rust)
y=shell(1,48,[(j,0,0) for j in range(1,9)])[1]
for j,v in enumerate(y):
    dot(620+400*j/7,298-158*v,teal)
    text(620+400*j/7,353,str(j+1),14,ink,'middle')
text(687,161,'● Bond graph',16,teal)
text(865,161,'— Continuum',16,rust)
text(829,381,'Separation in links',15,ink,'middle')
text(38,420,'Left  ·  A free bond recoils.      Right  ·  Supports take the momentum, changing the emission frequency.',15)
out.append('</svg>')
open('response.svg','w').write('\n'.join(out)+'\n')
