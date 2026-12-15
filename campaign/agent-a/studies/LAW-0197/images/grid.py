"""Directed mesh for independent frequency sums and the radial integral."""
from flint import arb as A,ctx
import sys
ctx.prec=156
pi=A.pi()
a=pi/4
C=3*(a.cosh()+2)
def send(*vals):
    out=[]
    for x in vals:
        k=round(float(x)*1e14)
        assert abs(k)<2**53 and abs(x*10**14-k)<1
        out.append(k)
    print(*out)
def axis(t,r):
    h=2*(t/2).sin()
    k=h/r
    o=(9/(2+t.cos())-2).acosh()/r if t!=0 else A(0)
    arr=[k*k,o*o]
    for p in [A(0),a,-a]:
        w=(C/(2+p.cos())-2).acosh()
        de=w-(C/(2+(p-t).cos())-2).acosh()
        j=de/h if t!=0 else (2+w.cosh())*p.sin()/((2+p.cos())*w.sinh())
        arr.extend([j*j,de/r])
    send(*arr)
L=int(sys.argv[1])
print(L)
if L:
    send(1/(8*a))
    for j in range(L//2+1):axis(2*pi*j/L,A(1))
else:
    n=344
    print(n)
    send(1/(8*a*pi*pi))
    q=[]
    for i in range(n):
        x,w=A.legendre_p_root(n,i,weight=True)
        q.append((x+1)/2)
        send(w/2)
    for x in q:
        r=x*pi
        axis(r,r)
        for s in q:axis(r*s,r)
