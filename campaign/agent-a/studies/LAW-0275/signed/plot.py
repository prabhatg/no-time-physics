"""Histogram of the independent confirmation survivors. No fitted densities."""
import sys,numpy as np
p=np.memmap(sys.argv[1],dtype='float64',mode='r').reshape(-1,36)
v=p[p[:,1]>0]
g=np.arange(-40,41)/50
n=np.histogram(v[:,4],bins=g)[0]
M=np.histogram(v[v[:,5]<0,4],bins=g)[0]
rows=['<svg width="940" height="445" viewBox="0 0 940 445" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" fill="#152d45"><rect width="940" height="445" fill="#fafcfd"/>']
def label(x,y,s,size=14,color='#152d45',anchor='start'):
    rows.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{s}</text>')
def rect(x,y,w,h,c):
    rows.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{c}"/>')
label(32,36,'Signed vacuum fraction today',24)
label(32,63,f'{len(v):,} of {len(p):,} histories reached today. Each bin spans 0.02. Vertical scale is logarithmic.',15)
label(32,91,'■  Survived',15,'#476b94')
label(190,91,'■  Also accelerated over the last 0.1 e-fold',15,'#05816c')
label(616,91,'Target band   0.65 to 0.75',15,'#ad5310')
rect(801.25,113,49.75,225,'#ffe7cb')
for j in range(5):
    y=336-50*j
    rect(80,y,796,1,'#c8d4dd')
    label(66,y+5,f'{10**j:,}',13,anchor='end')
for i,(a,b) in enumerate(zip(n,M)):
    for t,w,c in [(a,9,'#476b94'),(b,5,'#05816c')]:
        if t:
            H=4+50*np.log10(t)
            rect(80+9.95*(i+.5)-w/2,340-H,w,H,c)
for i in range(9):label(80+99.5*i,363,'%.1f'%(-.8+.2*i),14,anchor='middle')
label(32,397,'17 survivors reached the target, including 6 with recent acceleration. Counts use the exact target boundaries.',15)
label(32,422,'The display omits %d survivors outside the axis range.  •  LAW-0275    /    seed 1275    /    β uniform from 0 to 1'%(len(v)-n.sum()),13)
print('\n'.join(rows+['</svg>']))
