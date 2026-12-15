"""Independent Taylor enclosure of the scalar optics at the three nominated frequencies."""
import math as m
from flint import arb as A,ctx
ctx.prec=160
N=20
pi=A.pi()
C=299792458

def response(x,d):
    assert 0<x<1.64 and 0<=d<=A('0.30001')
    # The farthest arm samples are at most sqrt(2)+d apart.
    assert (A(2).sqrt()+d)*A(3).sqrt()*x<5
    # cos integrated against r^j via the beta integral.
    def moment(j):
        terms=[(-x*x)**k*m.factorial(j)/m.factorial(j+2*k+1) for k in range(N+1)]
        return sum(terms)+A(0,2**(2*N+2)/A(m.factorial(2*N+2)))
    M=[moment(j) for j in range(2*N+1)]
    def pair(a,b):
        # d along arm zero, t=(r,u), integrate Q(t)^k against two cos factors
        Q={(0,0):d*d,(1,0):2*d*(a==0),(0,1):-2*d*(b==0),
           (1,1):-2*int(a==b),(2,0):1,(0,2):1}
        Q={i:w for i,w in Q.items() if w!=0}
        pol={(0,0):A(1)}
        total=A(0)
        for k in range(N+1):
            total+=(-3*x*x)**k/m.factorial(2*k+1)*sum(w*M[i]*M[j] for (i,j),w in pol.items())
            nex={}
            for (p,q),w in Q.items():
                for (i,j),v in pol.items():
                    t=(p+i,q+j)
                    nex[t]=nex.get(t,0)+w*v
            pol=nex
        return total+A(0,5**(2*N+2)/A(m.factorial(2*N+3)))
    return pair(0,0)+pair(1,1)-pair(0,1)-pair(1,0)

P=A('8.10e-35')/(8*pi**2*C)
peak=response(2*pi*78000000/C,A(0))
for L,f,d in [(4000,100,0),(39,2000000,'0.9'),(5,15600000,'1.5')]:
    x=2*pi*f*L/C
    R=response(x,A(0))
    g=response(x,A(d)/L)/R
    ASD=(P*R/peak).sqrt()
    assert R>0 and g>0
    print('VERIFIED Arb L=%d R %s, g_arm %s, ASD %s, CSD_arm %s'%(
        L,*[v.str(12) for v in (R,g,ASD,g*(L*ASD)**2)]))
