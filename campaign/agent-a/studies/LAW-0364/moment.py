"""Interval engine adapted from LAW-0361 moment.py for spin resolution.
Arb elementary functions and exact integer convolutions. No fitted values.
"""
from flint import arb as A, ctx
ctx.prec=224
n=400
D=2**110
bytes_per=32
c=A.pi()/24
r=A(10)**(A(1)/n)
def x(i): return r**i
def down(t):return int(t.lower().floor().unique_fmpz())
def up(t):return int(t.upper().ceil().unique_fmpz())
def enc(t,limit=1):
    l=max(0,down(t*D))
    h=min(limit*D,up(t*D))
    assert 0<=l<=h<=limit*D
    return l,h
def show(label,l,h,digits=9):
    base=10**digits
    a,b=down(l*base),up(h*base)
    def num(t):return str(t//base)+'.'+str(t%base).zfill(digits)
    print(label,'[',num(a),',',num(b),']')
yl,yh=-9*n,2*n
zl,zh=-6*n,6*n
print('precision bits, grid per decade, y and z log10 endpoints',ctx.prec,n,yl//n,yh//n,zl//n,zh//n)
# Include previous z for extrapolation, previous y and next y for kernel.
start=zl-1+yl-1
end=zh+yh
ks=[]
for i in range(start,end+1):
    t=x(i)
    ks.append(enc(t*t.sqrt().bessel_k(2)/2))
def at(y):
    return (-c*y*y).exp(),(c.sqrt()*y).erf()*A.pi().sqrt()/(2*c.sqrt())
p,q=at(x(yl))
small=1-p
mass,wt,rt=[],[],[]
for j in range(yl,yh):
    y=x(j)
    u,v=at(x(j+1))
    m=p-u
    w=(v-q)/(y*(r-1))-u
    mass.append(enc(m))
    wt.append(enc(w))
    rt.append(enc(r*w,2))
    p,q=u,v
outside=up((small+p)*D)
assert 2*D**2*len(mass)<256**bytes_per
def pack(seq):
    return int.from_bytes(b''.join(i.to_bytes(bytes_per,'little') for i in seq),'little')
def conv(P,Q):
    num=P*Q
    return num.to_bytes((len(ks)+len(mass))*bytes_per,'little')
def row(v,k):
    u=bytes_per*(len(mass)-1+k-start+yl)
    return int.from_bytes(v[u:u+bytes_per],'little')
kl,kh=[pack(b[a] for b in ks) for a in (0,1)]
def weights(W,a): return pack(v[a] for v in reversed(W))
# Upper coefficients m-w, w. Lower coefficients m+rw, -rw.
a=conv(kh,pack(max(0,m[1]-w[0]) for m,w in zip(reversed(mass),reversed(wt))))
b=conv(kh,weights(wt,1))
d=conv(kl,pack(m[0]+w[0] for m,w in zip(reversed(mass),reversed(rt))))
e=conv(kh,weights(rt,1))
assert 3*D**2*len(mass)<256**bytes_per
lo=hi=A(0)
samples=[]
for i in range(zl-1,zh+1):
    L=max(0,row(d,i)-row(e,i-1))
    U=row(a,i)+row(b,i+1)+outside*D
    assert 0<=L<=U<D**2
    if i in (zl,-n,0,n,zh):
        # Check byte extraction and convolution shifts by direct sums.
        k=i+yl-start
        checkD=sum((m[0]+w[0])*ks[k+j][0]-w[1]*ks[k+j-1][1] for j,(m,w) in enumerate(zip(mass,rt)))
        checkU=sum(max(0,m[1]-w[0])*ks[k+j][1]+w[1]*ks[k+j+1][1] for j,(m,w) in enumerate(zip(mass,wt)))
        assert L==max(0,checkD) and U==checkU+outside*D
    l=A(L)/D**2
    h=A(U)/D**2
    if i in (-n,0,n):
        show('J(10^%d)'%(i//n),l,h)
        show('F(10^%d)'%(i//n),4*(1-h)/A(6).sqrt(),4*(1-l)/A(6).sqrt())
    samples.append((l,h))
pi=A.pi()
def bracket(v):
    return v.lower(),v.upper()
def report(label,val,digits=6):
    base=10**digits
    a,b=down(val*base),up(val*base)
    print(label,'[%.6f,%.6f]'%(a/base,b/base))
def integrals(k):
    # integral of J^k with respect to dz, z dz. Positive monotone convex powers.
    b=x(zl); R=x(zh)
    la=lb=A(0)
    ha=b+(8*pi)**k/R**(2*k-1)/(2*k-1)
    hb=b*b/2+(8*pi)**k/R**(2*k-2)/(2*k-2)
    prev=samples[0][1]**k
    u,v=samples[1]
    l,h=u**k,v**k
    for i in range(zl,zh):
        z=x(i); q=z*(r-1)
        u,v=samples[i-zl+2]
        t=v**k
        la+=q*(l+r*(l-prev)/2)
        lb+=q*(l*(z+q/2)+r*(l-prev)*(z/2+q/3))
        ha+=q*(h+t)/2
        hb+=q*(h*(z+q/2)+(t-h)*(z/2+q/3))
        prev,l,h=h,u**k,t
    ia=la.union(ha)
    ib=lb.union(hb)
    assert la>0 and lb>0 and ha>la and hb>lb
    return ia,ib
def value(arg):
    # grid monotonicity, enclosing nearby point values without interpolation
    import math
    i=math.floor(math.log10(float(arg.lower()))*n)
    j=math.ceil(math.log10(float(arg.upper()))*n)
    assert x(i)<arg and x(j)>arg
    return samples[j-zl+1][0].union(samples[i-zl+1][1])
if __name__=='__main__':
    results={}
    for k in range(2,101):
        ia,ib=integrals(k)
        scale=ib.sqrt()/(4*pi)
        mom=ia/scale
        bound=4*pi/(k*A(6).sqrt()/4*ib.sqrt())
        results[k]=(ia,ib,scale,mom)
        print('k',k,'A B scale M Jensen')
        for lab,num in zip(['A','B','b','M','lower'],[ia,ib,scale,mom,bound]):report(lab,num)
        if k>2:
            assert mom>results[2][3]
            if bound>results[2][3]:break
    print('Jensen cutoff',k)
    for j in (2,4):
        a,b,s,m=results[j]
        for t in (1,10,100):
            report('f%d(%d)'%(j,t),value(t*s)**j)
    f=results[2][3];v=results[4][3]
    report('signed conformal moment',48*(f-v))
    report('signed layer coupling',40*f-48*v)
    report('signed minimal coupling',52*f-48*v)
    report('common argument signed',(results[2][0]-results[4][0])*48/results[2][2])
    report('common argument vector mode fraction',results[4][1]/results[2][1])
    report('additional Weyls at equality',48*(v/f-1))
    report('required relative vector stretch',v/f)
    assert 48*(f-v)<0
