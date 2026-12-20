"""Positive-real-axis enclosure for the specified BD contact-subtracted moment.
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
    fl,fh=-(1-l).log(),-(1-h).log()
    if i==zl:small_upper=x(i)*(1+fh)
    if zl<=i<zh:
        lo+=x(i)*(r-1)*((1+r/2)*fl-r*previous_upper/2)
    if i>zl:
        hi+=x(i-1)*(r-1)*(previous_upper+fh)/2
    previous_upper=fh
R=x(zh)
assert 8*A.pi()<R**2
large_upper=8*A.pi()/R/(1-8*A.pi()/R**2)
show('near zero contribution',A(0),small_upper)
show('finite grid contribution',lo,hi)
show('far tail contribution',A(0),large_upper)
hi+=small_upper+large_upper
show('M',lo,hi)
assert lo>0 and hi-lo<A('.12')
