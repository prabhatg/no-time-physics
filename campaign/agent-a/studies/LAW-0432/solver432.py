"""Counterexample certificates. Gaussian integers and exact reals only."""
from z3 import *
from itertools import product
U=S=0
def chk(name,*args,expected=unsat):
    global U,S
    z=Solver()
    z.add(*args)
    r=z.check();print(name,r)
    assert r==expected
    U+=int(r==unsat);S+=int(r==sat)
x,y,z,n,p,q,a,b,c,d,e,r,m,h=Reals('x y z n p q a b c d e r m h')
chk('alternating signal outside',n>0,3*n*n<=n*n)
chk('two-hop detectable',p*3==1,q==0,(1+p-q)/2<=Q(1,2))
chk('strict cone impossible',p>0,p<1,Or(p*p<=0,p*p>1))
# All possible two-step count vectors.
j=Int('j')
def reach(i):
    return And(j>=0,j<4,j!=i,*[If(i==k,1,0)+If(j==k,1,0)==(1 if k<2 else 0) for k in range(4)])
chk('sender chooses first port 0',reach(0),expected=sat)
chk('only successor 1',reach(0),j!=1)
chk('sender chooses first port 2',reach(2))
# Cube roots (x,y) and (x,-y). Same side packet, normalized by sqrt(3).
root=And(2*x==-1,4*y*y==3)
chk('two-body phase unit',root,x*x+y*y!=1)
chk('empty signal output',root,(1+2*x)**2!=0)
chk('occupied signal output',root,(1+2*(x*x+y*y))**2!=9)
chk('complementary output',root,1+2*x==0,1+2*(x*x+y*y)==3,expected=sat)
chk('inductive response',(1-p)*a+p*b-((1-q)*a+q*b)!=(p-q)*(b-a))
chk('perfect bit propagation',Or(p==0,p==1),a==0,b==1,(1-p)*a+p*b!=p)
chk('tag erases contrast',a==b,(1-p)*a+p*b!=(1-q)*a+q*b)
chk('overlap bound',x>=-1,x<=1,9*e*e==9-(1+2*x)**2,e>1)
chk('zero side packet bound',n>0,r>=0,m==0,n*r<=m,r>0)
chk('expected cost bound',n>0,n*r<=m,m<n,r==1)
chk('product interval',r>=0,10*((r+2)**4-8)<=8*(r+1)**4)
chk('velocity convexity',3*(3-x*x-y*y-z*z)>9-(x+y+z)**2)
chk('selected average',Or(a<0,a>1),a*3==1)
chk('multiroute control',x==0,y==1,z==0,x+y+z==1,expected=sat)
chk('midpoint shift',(x+b-b/2)-(x-a/2)!=(a+b)/2)
chk('tilt pairing',a*b==1,a*a+b*b==2*q,(a-b)**2!=2*(q-1))
chk('detuning',9*e*e==9-(1+2*x)**2,9*e*e!=4*(1-x)*(2+x))
print('UNSAT',U,'SAT',S)
