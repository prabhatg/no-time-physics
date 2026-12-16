from shared import get
from math import comb
from flint import arb as A,ctx
from fractions import Fraction as F
from collections import Counter
from z3 import Reals,SolverFor,sat,unsat
import numpy as np
ctx.prec=134
def tick(v):return int((v*10**9).floor().unique_fmpz())
def check(name,*args,goal=unsat):
 s=SolverFor("QF_NRA");s.add(*args);assert s.check()==goal
 print(name,goal)
a,b,c,d,e,f=Reals("a b c d e f")
check('midpoint', (a+b)**2-(a-b)**2!=4*a*b)
check('narrow ambiguity', a==2,b==1,c==1,d==2,a*b==c*d,goal=sat)
check('disjoint count errors',a>=.98,a<=1.02,b>=.98,b<=1.02,
      c>=.98,c<=1.02,d>=.98,d<=1.02,e>=1,e<=2,f>=0,
      f*f==c/d, a/b<.9*f)
check('disjoint count errors upper',a>=.98,a<=1.02,b>=.98,b<=1.02,
      c>=.98,c<=1.02,d>=.98,d<=1.02,f>=0,
      f*f==c/d,a/b>1.1*f)
r=A(15).sqrt()
# Worst spatial corner in Rindler masks
assert A(5)/(4*r)+((5/r-A(3)/4)**2+A(1)/8).sqrt()<1
eta=(A(1)/4).atanh()
print('rapidity half-width, proper over chord',tick(eta),tick(eta*r))
def bath(z):
 off=comb(1000,250);on=comb(1000,250-z)
 if z==1:assert F(on,off)==F(250,751)
 if z==2:assert F(on,off)==F(250*249,751*752)
 p=A(on)/(off+on)
 def beta(x):return ((1-x)/x).log()
 q=p+A(0,1)/400
 print('bath',z,'p, inverse proper T in gap units',tick(p),tick(beta(p)))
 return beta(p),beta(q)
B,B1=bath(1);C,C1=bath(2)
th=C/B
assert abs(th-2)<A(1)/100
assert abs(C1/B1-2)<A(1)/10
err=4*(-A(2)*1000000/400**2).exp()
assert err<A(1)/20
print('thermal lapse lower ticks, 1e-9',tick(th),tick((C1/B1).lower()),tick((C1/B1).upper()),tick(err))
def good(x):
 v=abs(x-1)
 assert v<A(1)/10 or v>A(1)/10
 return int(v<A(1)/10)
def score(n,m,p,q,d,factor):
 # far-to-near volume, duration and width. No event -> inconclusive.
 if n*m:
    volume=A(m)/n
    lapse=volume/factor
    flags=[good(lapse/2),good(lapse/th)]
 else:flags=[-1,-1]
 if p*q:
    duration=(A(q)/p).root(d)
    flags.extend([good(duration/2),good(lapse/duration) if n*m else -1])
 else:flags.extend([-1,-1])
 return flags+[min(flags)]
def flags(P,dim,n):
 V=10**7
 # exact dyadic-independent gate for radial square
 p=np.rint(P*V).astype(np.int64)
 t=p[:,0]-V;u=p[:,1]+3*V//4
 qq=u*u-t*t
 mask=(4*abs(t)<u)&(abs(p[:,2:])<V//4).all(1)
 def counts(lo,hi):
    return int((mask&((lo*V//8)**2<qq)&(qq<(hi*V//8)**2)).sum())
 def interval(s):
    ret=0
    for ii,tt in enumerate(t):
        T=A(int(tt))/V;U=A(int(u[ii]))/V
        H=sum(int(v)**2 for v in p[ii,2:])
        b=(s/r-abs(T))
        c=b*b-(U-4*s/r)**2-A(H)/V**2
        assert abs(b)>0 and abs(c)>0
        if b>0 and c>0:ret+=1
    return ret
 return counts(2,6),counts(6,10),counts(7,9),interval(A(1)/2),interval(A(1))
tot=Counter()
for dim in [2,4]:
    full=A(2) if dim==2 else 2*A.pi()/3
    minvol=min(eta/(2**(dim-1)*full),(1/(2*r))**dim)
    N=int((A(7500)*(A(40*5*8)).log()/minvol).ceil().unique_fmpz())+1
    assert 2*40*(-minvol*N/7500).exp()<A('.05')
    print('sufficient events per history',dim,N)
    for n in [128,256,512,1024]:
        P,R=get(dim,n,0)
        i,j,k,l,t=flags(P,dim,n)
        print('readings',dim,n,i,j,k,l,t)
        for label,m,factor in [('full',j,A(1)),('narrow',k,A(1)/2),('ignore',k,A(1))]:
            z=score(i,m,l,t,dim,factor)
            print('   ',label,*z)
            for h,v in enumerate(z):tot[label,h,v]+=1
for label in ['full','narrow','ignore']:
 print('pass,fail,empty',label,*[tuple(tot[label,h,v] for v in [1,0,-1]) for h in range(5)])
