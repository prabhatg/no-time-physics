"""Retrospective sharp bound, energy-shell comparison, operational and physical controls."""
from math import exp,log,sqrt,pi,prod
from ast import literal_eval
import numpy as np
from sympy import Poly, symbols, Rational
from flint import arb,ctx
from junction import cover,bits,ratio,odd,reduced,Q
ctx.prec=144
z=symbols('z')
data=literal_eval(open('spectrum.log').read().splitlines()[3].split('factors ')[1])
width=[arb(0),arb(0)]
for mult,factors in data:
    assert len(factors)==1 and mult!=0
    f=Poly.from_list(factors[0],gens=z)
    roots=f.intervals(eps=Rational(1,10**30))
    assert len(roots)==f.degree()
    for (a,b),m in roots:
        lo,hi=[arb(int(x.p))/int(x.q) for x in (a,b)]
        width[int(mult>0)]+=2*abs(mult)*lo.union(hi).sqrt()
print('flat L0 aggregate spans negative positive',*[x.str(17) for x in width])
def shell(L,E,V,power,field):
    return [Q(E-V*sum(B))**power/(reduced(L,B,Q(0),Q(1),0) if field else 1) for B in bits]
for L in (0,1,2,8):
    N=6*L+8
    target=ratio([reduced(L,b,Q(0),Q(1),0) for b in bits])
    for v in (0,1):
        a=odd(shell(L,8,v,2*N-1,True));b=odd(shell(L,8,v,2*N-1,False))
        c=odd(shell(L,8,v,2*N,False))
        assert a/b==target and (a/c==target)==(v==0)
        print('L V raw matched wrong reference',L,v,'%.10g %.10g %.10g'%(a,a/b,a/c))
    for B in bits:
        n,E,_,_=cover(L,B)
        A=np.zeros((n,n));length=[0]*n
        for u,w in E:
            A[u,u]+=1;A[w,w]+=1;A[u,w]=A[w,u]=-1
            length[w]=max(length[w],length[u]+1)
        dist=np.linalg.inv(A[1:,1:])[-1,-1]
        assert abs(dist-1/sum(1/(2*L+3-2*b) for b in B))<1e-10
        A[0,0]+=1;om=np.sqrt(np.linalg.eigvalsh(A))
        assert np.allclose(np.sqrt(np.linalg.eigvalsh(A/4)),om/2)
        if B in [(0,0,0),(1,0,0),(1,1,1)]:
            print('L B height resistance firstTwoPeriods',L,B,length[-1],'%.8f %.8f %.8f'%(dist,2*pi/om[0],2*pi/om[1]))
for N in [1,100,120]:
    print('species',N,'energy and 90% power screens GeV',' '.join('%.5g'%(m*N**(-4/11)) for m in [17.67144,29.16,8.208032,9.727712]))
for x in [52.211,52.9204,53.645]:
    for y0,y1 in [(.419,.300),(.494,.350)]:
        u=log(x/50)/log(56/50)
        limit=exp((1-u)*log(y0)+u*log(y1))
        print('legacy range upper50 interpolated improvedFractionToTestThird',x,y0,'%.8g %.5g'%(limit,1-1/(3*limit)))
