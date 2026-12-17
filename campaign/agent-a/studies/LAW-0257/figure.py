import numpy as np
data=np.loadtxt('windows.log',skiprows=1)
a=data[(data[:,0]==40)&(data[:,2]==5)]
navy='#132d46';red='#b63f2e';blue='#087d79';pale='#d4dee5'
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 505" font-family="DejaVu Sans,sans-serif"><rect width="920" height="505" fill="white"/>')
def text(x,y,s,size=15,c=navy):
 print(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}">{s}</text>')
def dot(x,y,c,r=5):
 print(f'<circle cx="{x:.2f}" cy="{y}" r="{r}" fill="{c}"/>')
def line(x,y,w,z,c=pale):
 print(f'<path d="M{x:.2f} {y} L{w:.2f} {z}" stroke="{c}" stroke-width="1.4"/>')
text(26,34,'How much of the initial field predicts the mean pressure?',23)
text(26,63,'Eight pulse trains   /   window 5–25 in inverse inflaton masses   /   pitch 9   /   amplitude 0.22',16)
text(26,102,'Occupied slots')
for x,c,t in [(337,red,'Pairs'),(480,blue,'Triples'),(630,navy,'Direct and six-point')]:
 dot(x,97,c);text(x+14,102,t)
def loc(v):return 323+(v+.88)*2450
for v in np.arange(-.88,-.64,.04):
 x=loc(v);line(x,124,x,444);text(x-20,464,f'{v:.2f}',14)
for i,row in enumerate(a):
 y=144+39*i;text(25,y+5,['X','Y'][i] if i<2 else str(i-1))
 for j in range(12 if i<2 else 24):dot(55+10*j,y,navy if int(row[3])>>j&1 else pale,4)
 v=row[[7,8,5]];line(loc(min(v)),y,loc(max(v)),y)
 for k,c in enumerate([red,blue,navy]):dot(loc(v[k]),y+(k-1)*7,c,4.7)
text(305,492,'Mean pressure / energy density     →',16)
print('</svg>')
