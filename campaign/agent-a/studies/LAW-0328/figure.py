import numpy as np
print('<svg xmlns="http://www.w3.org/2000/svg" width="980" height="445" viewBox="0 0 980 445" font-family="sans-serif" fill="#102d46">')
print('<rect width="980" height="445" fill="#f4f8fa"/>')
def text(x,y,v,size=16,color='#102d46',bold=0):
    print(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{v}</text>')
def line(x,y,u,v,c='#b9cbd2',w=1):
    print(f'<path d="M{x},{y} L{u},{v}" stroke="{c}" stroke-width="{w}"/>')
text(32,40,'Equal exterior mass, different interior light travel times',26,bold=1)
text(32,70,'Surface clock, diameter crossing  /  128 paired graphs  /  synthetic data',16)
text(32,124,'Radial pressure',16,bold=1)
text(238,124,'Extra delay in thousandths of a mass unit',16,bold=1)
for i in range(6):
    x=240+i*115
    line(x,144,x,340)
    text(x-6,365,i*10)
A=np.loadtxt('delay256.dat')
for i,(name,c) in enumerate([('None','#627e8d'),('60% profile','#007d78'),('Full profile','#204f99')]):
    y=175+i*70
    text(32,y+6,name,18,c,1)
    B=1000*(A[:,i+1]-A[:,1])
    x=240+11.5*B.mean()
    line(240,y,max(242,x),y,c,24)
    e=11.5*B.std(ddof=1)/np.sqrt(len(B))*2
    line(x-e,y,x+e,y,'#102d46',5)
    text(round(x+14),y+6,'%.3f ± %.3f'%(B.mean(),2*e/11.5),16,c,1)
text(32,411,'256 intervals  •  Mean ± two standard errors  •  Clock and spatial sampling scales supplied',16)
print('</svg>')
