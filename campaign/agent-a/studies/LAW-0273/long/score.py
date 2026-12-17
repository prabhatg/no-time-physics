import numpy as np
from flint import arb as A,ctx
ctx.prec=140
cut=A('.1745715662')
def row(tag,*x):print(tag,*(a.str(11) if isinstance(a,A) else a for a in x))
def mean(x):return sum(x)/len(x)
def load(name):
    a=[list(map(A,l.split())) for l in open(name+'.data').readlines()[1:]]
    assert len(a)==126 and all(r[0]==i*160 for i,r in enumerate(a))
    drift=max(abs(r[1]/a[0][1]-1) for r in a)
    UV=max(r[2] for r in a)
    assert drift<A('.01') and UV<A('.05')
    row(name+' energy UV',drift,UV)
    for j in [3,4]:
        z=[r[j] for r in a[30:]]
        y=mean(z[-5:])
        row('column mean mean_minus_cut nbelow min',j,y,y-cut,sum(x<cut for x in z),min(z))
    return a[30:]
a,b=load('bigger'),load('held')
for j in [3,4]:
    D=[abs(mean([r[j] for r in a[i:i+5]])-mean([r[j] for r in b[i:i+5]])) for i in range(0,len(a)-4,5)]
    row('max_block_gap',j,max(D))
    assert max(D)<A('.01')
def z(a):return np.array([[float(r[i]) for i in (0,4)] for r in a])
if __name__=='__main__':
    a,b=z(a),z(b)
    out=['<svg xmlns="http://www.w3.org/2000/svg" width="940" height="450" font-family="DejaVu Sans, sans-serif" fill="#192D45"><rect width="100%" height="100%" fill="#FBFAF6"/>']
    def label(x,y,t,s=16,c='#192D45'):out.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{s}">{t}</text>')
    def line(pts,c,width=1):
        out.append(f'<polyline fill="none" stroke="{c}" stroke-width="{width}" points="'+' '.join('%.2f,%.2f'%p for p in pts)+'"/>')
    def x(t):return 94+.1*(t-12000)
    def y(v):return 364-11250*(v-.171)
    label(32,37,'Replaying the radial-count forecast on a new seed',26)
    label(32,67,'64³ at mL = 36    /    Trailing five-record mean including the homogeneous mode',17)
    for i in range(172,196,4):
        Y=y(i/1000)
        label(30,Y+5,f'{i/1000:.3f}',14)
        line([(94,Y),(894,Y)],'#d9dce1')
    for t in range(12000,20001,2000):label(x(t)-20,386,str(t),15)
    label(410,420,'Evolution coordinate mt',15)
    for k,(u,c,l) in enumerate([(a,'#3879AC','Prior seed 268'),(b,'#C7551F','Held-out seed 269')]):
        line([(x(t),y(v)) for t,v in zip(u[4:,0],np.convolve(u[:,1],np.ones(5)/5,'valid')) if t>=12000],c,3)
        label(345+k*220,102,l,17,c)
    h=y(float(cut))
    out.append(f'<path d="M94 {h}H894" stroke="#8B2454" stroke-width="2" stroke-dasharray="6,5"/>')
    label(105,h-8,'Ceiling .17457',14,'#8B2454')
    open('result.svg','w').write(''.join(out)+'</svg>\n')
