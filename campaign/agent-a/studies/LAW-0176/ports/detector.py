from fractions import Fraction as Q
from collections import defaultdict
import z3 as z
S=(-2,-1,1,2)
def E(f):
    assert sum(i*i for i in f)%2==0
    return sum(i*i for i in f)//2
def div(a,b,c,d):
    return a+c,b-a,d-c,-b-d
def carrier(n,q,upper):
    u,v=(q,0) if upper else (0,q)
    return n+u,n+u,-n+v,-n+v
def run(q,L,s):
    c={n:(s if n>0 else 1) for n in S}
    p=[]
    for upper in (False,True):
        out={}
        work=0
        for n in S:
            f=carrier(n,q,upper)
            assert div(*f)==(q,0,0,-q)
            w=E(f)-2*n*n
            work+=w
            assert w==q*q+2*n*q*(1 if upper else -1)
            for b in range(100,100+L):
                assert b-w>=0 and b-w+E(f)==b+2*n*n
                out[f,b-w]=c[n]
        assert len(out)==4*L and work==4*q*q
        p.append(out)
    A,B=p
    amp=Q(sum(x*B.get(k,0) for k,x in A.items()),4*L)
    target=sum(c[n]*c.get(n+q,0)*Q(max(0,L-abs(2*q*(2*n+q))),4*L) for n in S)
    assert amp==target
    # memory states (1,0) vs (h,j), analyzer sees cos(qφ+θ)=r
    for h,j in [(1,0),(Q(3,5),Q(4,5)),(0,1)]:
        for r in [-1,0,1]:
            plus=sum(A.get(k,0)**2+B.get(k,0)**2+2*r*h*A.get(k,0)*B.get(k,0) for k in A.keys()|B.keys())
            prob=Q(plus,16*L)
            assert h*h+j*j==1 and 2*prob==1+r*h*amp and 0<=prob<=1
    return amp
print('battery L, s, real contrast after removing q times the common twist, q=0..5')
for L in [1,7,13,101]:
    for s in [1,-1]:
        print(L,s,*[run(q,L,s) for q in range(6)])
print('oriented AB test, q twist Re Im, ideal balanced plus with theta=pi/2')
for q in (1,2):
    for ph in [1j,-1j]:
        U=ph**q
        print(q,ph,int(U.real),int(U.imag),Q(int(1+(U*1j).real),2))
def check(label,*hypotheses,yes=False):
    t=z.SolverFor('QF_NRA')
    t.set(timeout=3000)
    t.add(*hypotheses)
    ans=t.check()
    print(label,ans)
    assert ans==(z.sat if yes else z.unsat)
x,y,u,v,p,q,E,h,r,s=z.Reals('x y u v p q E h r s')
check('unit contrast finite energy',E>=0,q>0,h>=1,2*E*(1-h*h)>=q*q*h*h)
check('initial energy five',E==5,q==2,h>=Q(17,20),2*E*(1-h*h)>=q*q*h*h)
check('zero shift',q==0,h==1,2*E*(1-h*h)>=q*q*h*h,yes=True)
check('phase pair',s*s==1,r*r==1,2+0*s==2+0*r,s!=r,yes=True)
check('two charges discriminate',s*s==1,r*r==1,s!=r,s/4==r/4)
check('outcome positivity',h*h<=1,r*r<=1,x*x<=1,1+h*r*x<0)
check('axial aliases',x==0,y==0,p>0,q!=p,p*(x*v-y*u)==q*(x*v-y*u),yes=True)
check('cone Jacobian',x>=0,y>=0,(x+y)*(x+y)<=1,1-2*(x*x+y*y)+(x*x-y*y)**2<0)
check('deficit tangent',0<=x,x<=1,2*(1-x*x*x)>3*(1-x*x))
check('tail ratio',x>=2,16*x*(x+1)<96)
check('battery overlap',q==2,x==-1,2*q*(2*x+q)!=0)
