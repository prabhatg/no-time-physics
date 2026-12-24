"""Direct tests with neither symmetry reduction nor Walsh variables."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import numpy as np
from causal import U,vertices
from scipy.optimize import linprog
import z3
def load():
    den,*a=map(int,Path('alternate.cert').read_text().split())
    W=np.array(a,dtype=np.int64).reshape(8,8,8,4,4,4)
    assert den==120 and W.min()>=0 and (W.sum((3,4,5))==den).all()
    for i,j in [(0,1),(0,2)]:
        assert np.array_equal(W,W.swapaxes(i,j).swapaxes(i+3,j+3))
    return W
def check_basis(W,s):
    # s slots to terminate. For each site the local response maps s flag
    # bits to s output settings. Test the constant zero map and all its
    # one-entry changes. Retained words and flags are untouched.
    q=2**s
    fl=np.array([(0,0,0),(1,0,0),(0,1,0),(0,0,1)])
    M=np.zeros((q*q,)*3+(8,)*(3-s)+(4,)*(3-s),dtype=np.int64)
    ix=np.arange(8**s)
    js=np.arange(4**s)
    cat=lambda x,radix:np.stack(np.unravel_index(x,(radix,)*s),1)
    x=np.array(U)[cat(ix,8)]
    f=fl[cat(js,4)]
    wt=2**np.arange(s-1,-1,-1)
    addr=(x*wt[:,None]).sum(1)[:,None,:]+q*(f*wt[:,None]).sum(1)[None,:,:]
    reshaped=W.transpose(list(range(s))+list(range(3,3+s))+list(range(s,3))+list(range(3+s,6)))
    M[tuple(addr.transpose(2,0,1))]=reshaped.reshape((len(ix),len(js))+M.shape[3:])
    L=np.zeros((1+q*(q-1),q*q),np.int64)
    L[:,::q]=1
    for i in range(q):
        for j in range(1,q):
            h=i*(q-1)+j
            L[h,i*q]=0;L[h,i*q+j]=1
    for _ in range(3):M=np.tensordot(M,L.T,axes=([0],[0]))
    assert (M==M[...,0:1,0:1,0:1]).all()
    if s==3:assert M.min()==M.max()==120
    print('terminated',s,'basis triples',len(L)**3,'entries',M.size)
    return M[...,0,0,0]
def check_marginal(Q):
    assert np.array_equal(Q.sum(0),np.full(4,240))
    assert all(Q[u,i+1]==Q[u^(4>>i),i+1] for i in range(3) for u in range(8))
    assert sum(Q[j,i+1] for j,u in enumerate(U) if sum(u) in (1,2)
               for i in range(3) if u[i-1]!=u[i-2])==528
    print('marginal /120',Q.tolist(),'mixed success',F(528,720))
def simulate(Q):
    # Fixed order, output allowed to use current local input.
    V=vertices(False)
    H=np.eye(4)[np.array(V)].reshape(len(V),32).T
    fn=Path('mimic.cert')
    if not fn.exists():
        r=linprog(np.zeros(len(V)),A_eq=H,b_eq=Q.ravel()/120)
        assert r.success
        fn.write_text(''.join(str(i)+' '+str(F(float(r.x[i])).limit_denominator(100000))+'\n' for i in np.flatnonzero(r.x>1e-8)))
    p={int(i):F(w) for i,w in map(str.split,fn.read_text().splitlines())}
    assert min(p.values())>0 and sum(p.values())==1
    for k,t in enumerate(Q.ravel()):
        assert sum(p[i] for i in p if V[i][k//4]==k%4)==F(int(t),120)
    print('fixed-order delayed flags',len(p),'terms')
def bound():
    # A is first. Second identity chosen adaptively via X, before its own bit.
    # Enumerate the last flag too. No double flags.
    A=z3.Bool('first')
    B=z3.Bools('next0 next1')
    C=z3.Bools('last00 last01 last10 last11')
    O=z3.Bools('order0 order1')
    solver=z3.Solver()
    terms=[]
    for u in U:
        x,y,z=u
        B1=z3.If(O[x],B[x],C[2*x+z])
        C1=z3.If(O[x],C[2*x+y],B[x])
        solver.add(z3.AtMost(A,B1,C1,1))
        if sum(u) in (1,2):
            terms.append(z3.If(z3.Or(*[v for i,v in enumerate((A,B1,C1)) if u[i-1]!=u[i-2]]),1,0))
    for k,expected in ((5,z3.unsat),(4,z3.sat)):
        solver.push();solver.add(z3.Sum(terms)>=k)
        assert solver.check()==expected
        print('before-choice flags at least',k,expected);solver.pop()
if __name__=='__main__':
    W=load()
    for s in [1,2,3]:
        Q=check_basis(W,s)
        if s==2:
            check_marginal(Q)
            simulate(Q)
    bound()
