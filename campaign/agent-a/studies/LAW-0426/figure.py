from channels import bound,thr,pi
from cap import cap
from pathlib import Path
import numpy as np
out=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="664" viewBox="0 0 1000 664" font-family="DejaVu Sans,sans-serif"><rect width="1000" height="664" fill="#f6f8fb"/>']
navy='#152d46'
grid='#d7dee6'
colors=['#007c70','#b74c18','#364ca4']
def txt(x,y,t,size=15,col=navy,weight=400,anchor="start"):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{col}">{t}</text>')
def line(x,y,X,Y,c=grid,w=1):
    out.append(f'<path d="M{x} {y}L{X} {Y}" stroke="{c}" stroke-width="{w}"/>')
def dot(x,y,c):
    out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5" stroke="white" stroke-width="1.4" fill="{c}"/>')
def plot(points,c):
    v=" ".join(f'{x:.2f},{y:.2f}' for x,y in points)
    out.append(f'<polyline points="{v}" stroke="{c}" stroke-width="3.3" stroke-linejoin="round" fill="none"/>')
txt(40,43,'How much coupling does one fresh bit need?',28,navy,700)
txt(40,73,'Exact optima in a two-sector quantum model. The active sector starts empty.',17)
for x,c,label in zip([45,325,661],colors,['Coherent readout','Separate sector readout','Return to empty']):
    line(x,108,x+32,108,c,4)
    txt(x+45,113,label,16,c,600)
txt(42,154,'Best probability of a correct guess',17,navy,600)
for y in range(6):
    Y=400-44*y
    line(100,Y,910,Y)
    txt(85,Y+5,str(50+10*y)+'%',14,anchor='end')
for x in [0,.5,1,1.5,2]:
    X=100+360*x
    line(X,180,X,400)
    txt(X,422,str(x),14,anchor='middle')
for c,k in zip(colors,thr):
    t=thr[k]
    plot([(100+360*s,400-440*(bound(k,s)-.5)) for s in np.linspace(0,t,160)],c)
    dot(100+360*t,180,c)
    txt(round(100+360*t),168,'%.3f'%t,15,c,700,'middle')
txt(500,448,'Integrated coupling S  (interaction strength × time in units of ℏ)',16,anchor='middle')
txt(42,486,'Keeping the active sector nearly empty slows a perfect transmission',17,navy,600)
for i,(label,r) in enumerate([('No extra cap',1.),('10% peak cap',.1),('1% peak cap',.01)]):
    txt(50,518+41*i,label,15)
    for j,k in enumerate(['record','return']):
        c=colors[1+j]
        y=506+41*i+16*j
        val=cap(k,r)
        x=210+78*val
        line(210,y,round(x,2),y,c,9)
        txt(round(x+8),y+5,'%.3f'%val,13,c,700)
txt(42,643,'Bars show the minimum S. The cap applies throughout the protocol, averaged over the two bit values.',15)
Path('channel.svg').write_text('\n'.join(out+['</svg>'])+'\n')
