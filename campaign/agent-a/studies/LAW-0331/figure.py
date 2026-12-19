"""The thermal switch as a function of inverse temperature."""
import numpy as np
from contact import read
from response import cell
data=[]
for b in np.linspace(.24,.31,36):
    k,v,z,_=read(cell(0,6,1.),b)
    l,w,r,_=read(cell(1,6,.75),b)
    data.append((b,1e3*(k+l),1e3*(k+l-b*(z-r)**2/(1/v+1/w))))
def x(b):return 100+(b-.24)*9000
def y(t):return 424-13*t
def line(x1,y1,x2,y2,col='#dbe1e6',more=''):
    print(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{col}" {more}/>')
def label(a,b,t,size=15,color='#193248',align='start'):
    print(f'<text x="{a:.2f}" y="{b:.2f}" font-size="{size}" text-anchor="{align}" fill="{color}">{t}</text>')
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 643" font-family="sans-serif"><rect width="840" height="643" fill="white"/>')
label(48,44,'Heat exchange can reverse the restoring force',27)
label(48,74,'Two six-site chains    /    U(1) mass 1    /    SU(2) mass 0.75    /    fixed total entropy',16)
cols=['#126951','#ae411e']
for i,t in enumerate(['Thermally isolated','Heat exchange allowed']):
    a=118+280*i;line(a,111,a+32,111,cols[i],'stroke-width="4"');label(a+44,117,t,16)
for t in range(-10,21,5):
    line(100,y(t),730,y(t),'#354c61' if not t else '#dee4e9')
    label(86,y(t)+5,str(t),15,align='end')
for j in range(24,32):
    a=x(j/100);line(a,146,a,554)
    label(a,580,f'{j/100:.2f}',15,align='middle')
for i,col in enumerate(cols):
    coords=' '.join(f'{x(row[0]):.2f},{y(row[1+i]):.2f}' for row in data)
    print(f'<polyline points="{coords}" stroke="{col}" fill="none" stroke-width="3.5"/>')
    for row in data:
        if min(abs(row[0]-p) for p in [.25,.30])<1e-8:
            print(f'<circle cx="{x(row[0]):.2f}" cy="{y(row[1+i]):.2f}" r="5" fill="{col}"/>')
line(x(.27834),424,x(.27834),511,'#ae411e','stroke-dasharray="4 4"')
label(x(.27834)+12,502,'Zero near 0.27834',16,cols[1])
label(415,619,'Inverse temperature β in model units',18,align='middle')
print('<g transform="translate(32 353) rotate(-90)">')
label(0,0,'Stiffness × 1,000',17,align='middle')
print('</g></svg>')
