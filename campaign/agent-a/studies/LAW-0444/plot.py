from pathlib import Path
import numpy as np
from math import log10
values=np.loadtxt('loops.csv',delimiter=',',skiprows=1)
points=[]
for line in Path('dynamics.log').read_text().splitlines():
    if not line.startswith('distorted '): continue
    N,t,b,goal,obs,res,exact,result=line.split()[-8:]
    if float(t)==.00005 and float(b)==1: points.append((int(N),abs(float(res))))
assert len(points)==5
plot=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 790 350" font-family="sans-serif" font-size="14" fill="#202f41"><title>Current slope and distorted waveform residual</title><rect width="790" height="350" fill="white"/>']
def label(x,y,msg,size=14,anchor='middle'):
    plot.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{msg}</text>')
label(193,28,'A. Loop orientation',18)
label(592,28,'B. Distorted loop, equal speeds',18)
label(193,54,'Normalized slope at 32 sites')
label(592,54,'Absolute error after calibration')
plot.append('<path d="M50 178H350" stroke="#6a768a"/>')
for i,(e,b,name) in enumerate([(1.,.64,'Forward'),(-1.,.64,'Reverse'),(1.,1.,'Equal')]):
    v=next(x[6] for x in values if tuple(x[:5])==(32.,1.,.5,e,b))
    if abs(v)<1e-6: v=0.
    x=94+100*i
    y=178-225*v
    col='#007674' if i<2 else '#505869'
    plot.append(f'<rect x="{x-24}" y="{min(y,178)}" width="48" height="{max(2,abs(y-178))}" fill="{col}"/>')
    label(x,y+(-10 if v>=0 else 19),f'{v:.2f}')
    label(x,307,name)
for power in range(1,6):
    y=80+47*(power-1)
    col='#b54313' if power==5 else '#d8e1eb'
    plot.append(f'<path d="M466 {y}H758" stroke="{col}"/>')
    label(450,y+5,f'1e−{power}',13,'end')
coords=[]
for i,(N,v) in enumerate(points):
    x=483+i*64
    y=80+47*(-log10(v)-1)
    coords.append(f'{x},{y:.2f}')
    plot.append(f'<circle cx="{x}" cy="{y:.2f}" r="4" fill="#154e86"/>')
    label(x,298,N)
plot.append('<polyline stroke="#154e86" stroke-width="2.5" fill="none" points="'+' '.join(coords)+'"/>')
label(604,258,'Preselected tolerance',13)
label(606,328,'Sites on the ring')
Path('trace.svg').write_text('\n'.join(plot+['</svg>','']))
