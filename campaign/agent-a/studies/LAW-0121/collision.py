"""Construct each elementary scattering matrix, trace its environment, then compose."""
from itertools import product
from math import sqrt, pi, cos, sin, comb, log
from functools import lru_cache
import numpy as np
import csv, gzip, io

def check(a,b=0.,eps=1e-10):
    err=float(np.max(abs(np.asarray(a)-np.asarray(b))))
    if not err<eps:raise AssertionError((a,b,err))
    return err
def write(name,rows,compress=False):
    f=io.StringIO()
    w=csv.DictWriter(f,rows[0],lineterminator='\n')
    w.writeheader();w.writerows(rows)
    if compress:
        with gzip.GzipFile(name+'.csv.gz','wb',mtime=0) as out:out.write(f.getvalue().encode())
    else:
        with open(name+'.csv','w') as out:out.write(f.getvalue())
def gibbs(R):
    return np.diag([1.,R,R])/(1+2*R)
def bright(chi,b):
    a=np.arcsin(chi)/2
    return np.array([np.cos(a),np.sin(a)])[::1-2*b]
@lru_cache(None)
def scattering(L,t,chi,phi,b):
    # Columns are inputs. Exponentiate in the local bright/dark eigenbasis.
    S=np.eye(3*(L+1),dtype=complex)
    v=bright(chi,b);w=np.array([-v[1],v[0]])
    basis=np.array([[1,0,0],[0,v[0],w[0]],[0,v[1],w[1]]])
    from scipy.linalg import expm
    angle=np.arcsin(sqrt(t))
    block=basis@expm(-1j*np.array([[0.,angle,0],[angle,0.,0],[0,0,-phi]]))@basis.T
    for j in range(L):
        ix=[3*j,3*j+4,3*j+5]
        S[np.ix_(ix,ix)]=block
    H=np.array([6*(L-i)+q for i in range(L+1) for q in (0,6,6)])
    check(S.conj().T@S,np.eye(len(S)))
    check(S*H,S*H[:,None])
    return S
def blocks(L,t,chi,phi,j,k):
    return [scattering(L,t,chi,phi[b] if isinstance(phi,tuple) else phi,b)[3*k:3*k+3,3*j:3*j+3] for b in [0,1]]
def gram(M,rho):
    return np.array([[np.trace(m@rho@n.conj().T) for n in M] for m in M])
def direct(L,t,chi,phi,rho,N):
    # Internal branches are expressed before conjugation by the position-dependent
    # comparison basis. A has been copied on forward entry. No operation reads b.
    transfer={(j,k):gram(blocks(L,t,chi,phi,j,k),rho)
        for j in range(L) for k in range(max(0,j-1),j+2)}
    state={0:np.ones((2,2),complex)}
    hit=np.zeros((2,2),complex);rev=0.;fail=0.;out=[]
    for i in range(1,N+1):
        new={};exitNow=backNow=0.
        for j,val in state.items():
            for k in range(max(0,j-1),j+2):
                term=val*transfer[j,k]
                weight=term[0,0].real
                if k==L: hit+=term;exitNow+=weight
                elif not k:
                    if i==1:fail+=weight
                    else:rev+=weight;backNow+=weight
                else:new[k]=new.get(k,0)+term
        state=new
        pending=sum(x[0,0].real for x in state.values())
        stored=sum(j*x[0,0].real for j,x in state.items())
        p=hit[0,0].real
        check(p+rev+fail+pending,1)
        check(hit[1,1],p)
        out.append(dict(n=i,noStart=fail,hitNow=exitNow,returnNow=backNow,success=p,
            revoked=rev,pending=pending,cellEnergy=6*(L*p+stored),coherence=hit[0,1].real,imag=hit[0,1].imag))
    return out

def local(n,b,a):
    f=min(3,n+b)
    return (f,n+b-f),a**b/sqrt(2)
@lru_cache(None)
def comparator(lam,gap):
    # Sum indistinguishable paths, including overflow states and sign labels.
    c=np.sin(pi*np.arange(1,5)/5)*sqrt(2/5)
    entries=[]
    for a,r in product([1,-1],repeat=2):
        paths={}
        for n,x in product(range(4),range(2)):
            b=1-x
            A,f=local(n,x,a);B,g=local(3-n,b,r)
            check(gap*sum(A+B),4*gap)
            paths.setdefault(A+B,np.zeros(2))[b]+=f*g*c[n]*sqrt(lam if x else 1-lam)
        entries.append((a*r,sum(np.outer(w,w) for w in paths.values())))
    check(sum(H for _,H in entries),np.diag([lam,1-lam]))
    return entries
def scored(row,lam,gap=1.):
    p=row['success'];k=row['coherence']
    hit=np.array([[p,k],[k,p]])
    return sum(sign*np.sum(H*hit) for sign,H in comparator(lam,gap))
