"""Exact supporting hyperplanes. No floating point LP required to verify the gates."""
from pathlib import Path
import numpy as np
from itertools import product,permutations
import z3
import two
from explore import build
from fractions import Fraction as F

def read(line,n):
    v=np.zeros(n,dtype=np.int64)
    for s in line.split():
        i,t=map(int,s.split('='))
        assert 0<=i<n and v[i]==0
        v[i]=t
    assert abs(v).max()<10**7
    return v
def check(tag,target,*constraints):
    solver=z3.Solver()
    solver.add(*constraints)
    status=solver.check()
    print(tag,status)
    assert status==target
def pair(mode,own,file,bound):
    A,b=two.problem(mode,own)
    h,u=Path(file).read_text().splitlines()
    h,p=h.split(' ',1);h=int(h);p=read(p,A.shape[1])
    g,y=u.split(' ',1);g=int(g);y=read(y,len(b))
    c=np.r_[np.zeros(1024,dtype=int),-two.score().ravel()]
    slack=g*c-A.T@y
    assert min(p)>=0 and np.array_equal(A@p,h*b)
    assert min(slack)>=0 and F(-int(b@y),3*g)==F(-int(c@p),3*h)==bound
    print('pair',mode,'probability',bound,'integer rows',len(b))
    s=z3.Real('s')
    check(mode+' upper',z3.unsat,-3*g*s-int(b@y)>=0,s>z3.Q(bound.numerator,bound.denominator))
    check(mode+' witness',z3.sat,3*h*s==-int(c@p),s==z3.Q(bound.numerator,bound.denominator))
def dual(name,A,B,fixed,y,g,d,offset):
    # Prove y·prob/g = offset - d·edge with the indicated constant fixed moments.
    assert min(y)>=0 and max(y)<10**7 and A.shape[0]<6000 and abs(A).max()<100
    eq=y@A+g*(d@B)
    val=sum(F(fixed[j])*int(eq[j]) for j in fixed)
    assert val==offset*g and all(eq[j]==0 for j in range(len(eq)) if j not in fixed)
    print(name,A.shape,'weights',np.count_nonzero(y),'denominator',g)
    # Z3 tests the entire weighted contradiction using a real variable per
    # probability with positive weight, dropping zero-weight constraints.
    ix=np.flatnonzero(y)
    P=z3.RealVector('p',len(ix))
    s=z3.Real('s')
    b=z3.Q(offset.numerator,offset.denominator)
    check(name,z3.unsat,*[x>=0 for x in P],z3.Sum([int(y[i])*x for i,x in zip(ix,P)])==g*(b-s),s>b)
def triples():
    d=np.zeros(12,int)
    # U=100 wins B, 010 wins C, 001 wins A.
    d[[6,9,1]]=1
    A,B,fixed,O,C,g=build(d,'private')
    assert g==3
    lines=Path('three.cert').read_text().splitlines()
    y=np.zeros(len(O),int)
    key={o:i for i,o in enumerate(O)}
    for line in lines[1:]:
        a,b,c,w=map(int,line.split())
        y[key[(a,b,c)]]+=w
    dual('three primary',A,B,fixed,3*y,int(lines[0]),d,F(2))
    d=np.array([0,1,1,0]*3)
    A,B,fixed,O,C,g=build(d,'private')
    assert g==12
    h,w=Path('majority.cert').read_text().splitlines()
    dual('three majority',A,B,fixed,read(w,len(O)),int(h),d,F(11,5))
def lower():
    # First A reports 0. B copies X. C reports (1-X)*Y. Average cyclic
    # lab labels, and the orientation reversal together with input complement.
    U=two.U
    T=np.zeros((8,4),int)
    for r in range(3):
        for rev in (False,True):
            i,j,k=[(r+(-t if rev else t))%3 for t in range(3)]
            for l,u in enumerate(U):
                x,y=u[i]^rev,u[j]^rev
                a=j+1 if x else (k+1 if y else 0)
                T[l,a]+=1
    assert np.all(T.sum(0)==12)
    assert all(T[j,two.label(u)]==4 for j,u in enumerate(U) if sum(u) in [1,2])
    print('fixed order witness /6',T.tolist())
    check('primary saturation',z3.sat,z3.Real('p')*18==sum(int(T[j,two.label(u)]) for j,u in enumerate(U) if sum(u)==1),3*z3.Real('p')==2)
    return T
if __name__=='__main__':
    pair('term',False,'term0.cert',F(7,10))
    pair('prior',True,'prior.cert',F(2,3))
    triples()
    lower()
