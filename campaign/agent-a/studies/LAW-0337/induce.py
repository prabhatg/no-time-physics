"""Massless ensembles and source susceptibility. Usage in induce.md."""
from itertools import permutations
from math import log, pi
from pathlib import Path
from collections import defaultdict
import numpy as np
from scipy.sparse.csgraph import connected_components
from scipy.special import i0e, softmax
from scipy.stats import t
from flint import arb, ctx, fmpz_mat

ctx.prec=120
g=log(i0e(1.))
central=.975
cs=[central,central-1.96*.111,central+1.96*.111,1.,2*central]
names='base retarded scalar U1 both two L Llo Lhi L1 L2'.split()

def records(p):
    n=len(p)
    assert n%2==0 and sorted(p)==list(range(n))
    y=np.array(p)
    k=int(np.sum(y[:n//2]<n//2))
    x=4/pi**2*log((k+.5)/(n//2-k+.5))
    past=np.tril(y[None,:]<y[:,None]).astype(int)
    intervals=past@past
    # The normalized local massless retarded layer operator.
    R=np.eye(n,dtype=int)-2*past*((intervals==0)-2*(intervals==1)+(intervals==2))
    assert not np.triu(R,1).any() and np.all(np.diag(R)==1)
    A=past*(intervals==0)
    E=int(A.sum())
    A=A+A.T
    c,comp=connected_components(A,directed=False)
    root=np.unique(comp,return_index=True)[1]
    use=np.ones(n,dtype=bool)
    use[root]=False
    M=(np.diag(A.sum(axis=0))-A)[np.ix_(use,use)]
    trees=int(fmpz_mat(M.tolist()).det()) if M.size else 1
    assert trees>0
    S=-.5*log(trees)
    U=g*(E-n+c)
    return k,x,E,c,trees,S,U,R

def controls():
    for p in ([0,2,1,3], [0,1,2,3]):
        k,x,E,c,T,S,U,R=records(p)
        assert abs(S+(log(2) if E==4 else 0.))<1e-10
        assert abs(U-(g if E==4 else 0.))<1e-10
        assert int(fmpz_mat((R.T@R).tolist()).det())==1
        print('control',p,'log scalar,U1,ret',S,U,0)
    phase=np.arange(4.)**2
    a,b,c,d=phase
    assert abs(np.exp(1j*((b-a)+(d-b)-(d-c)-(c-a)))-1)<1e-12
    theta=2*pi*np.arange(100)/100
    assert abs(log(np.exp(np.cos(theta)-1).mean())-g)<1e-12
    # Same x and connectivity. Prefer a pair also sharing edge count for scalar.
    seen={}
    full=[]
    for p in permutations(range(6)):
        k,x,E,c,T,S,U,_=records(p)
        full.append((x,S,U))
        if c!=1: continue
        seen.setdefault((k,E,T),p)
    for label,pred in [('both',lambda a,b: a[1]!=b[1] and a[2]!=b[2]),
                       ('same cycles',lambda a,b: a[1]==b[1] and a[2]!=b[2])]:
        pair=next(((a,b) for a in seen for b in seen if a[0]==b[0] and pred(a,b)),None)
        if pair:
            for v in pair: print(label,seen[v],'k E trees',*v)
        else: print(label,'no six-event witness')
    print('uniform 6, full enumeration n snapshots',len(full))
    print('rule mean_x chi shift')
    Y=all_rules(full)
    for name,row in zip(names,Y):
        print(name,*[f'{v:.10g}' for v in [row[0],row[1],row[1]-Y[0,1]]])
    for val in ['0.975','0.75744','1.19256','1']:
        c=arb(val)
        print('c, c/(96pi), c*pi/12',val,c/(96*arb.pi()),c*arb.pi()/12)

def moments(x,logw):
    w=softmax(logw)
    mean=x@w
    chi=(x-mean)**2@w
    h=.001
    fd=x@(softmax(logw+h*x)-softmax(logw-h*x))/(2*h)
    return mean,chi,1/(w@w),w.max(),abs(fd-chi)

def all_rules(rows):
    x,S,U=np.array(rows).T
    z=np.zeros_like(x)
    L=[c*pi/12*x*x for c in cs]
    return np.array([moments(x,w) for w in [z,z,S,U,S+U,2*S,*L]])

def run():
    controls()
    d=defaultdict(lambda:defaultdict(list))
    with open('induce.dat','w') as raw:
        for line in Path('orders.dat').read_text().splitlines():
            if not line.strip() or line.lstrip().startswith('#'): continue
            N,b,e,ch,sid,*perm=line.split()
            n=int(N)
            assert n==len(perm)
            k,x,E,c,T,S,U,_=records(list(map(int,perm)))
            print(N,b,e,ch,sid,k,f'{x:.14g}',E,c,T,f'{S:.14g}',f'{U:.14g}',file=raw)
            d[n,float(b),float(e)][ch].append((x,S,U))
    with open('induce_chain.dat','w') as out:
        for key,group in sorted(d.items()):
            Y=[]
            for chain,rows in sorted(group.items()):
                stats=all_rules(rows)
                Y.append(stats)
                for name,row in zip(names,stats):
                    print(*key,chain,len(rows),name,*[f'{r:.12g}' for r in row],file=out)
            Y=np.array(Y)
            N=len(Y)
            assert N>=3 and Y[:,:,4].max()<1e-6
            def ci(a):
                return a.mean(),t.ppf(.975,N-1)*np.std(a,ddof=1)/np.sqrt(N)
            print('n beta eps chains',*key,N,'max fd error %.3g'%Y[:,:,4].max())
            print('rule mean_x chi hw shift hw paired_resid hw min_support max_weight')
            for j,name in enumerate(names):
                reference=6 if j in [1,2,4] else 0
                if j==5:
                    reference_chi=Y[:,10,1]
                else: reference_chi=Y[:,reference,1]
                vals=[Y[:,j,0].mean(),*ci(Y[:,j,1]),*ci(Y[:,j,1]-Y[:,0,1]),
                      *ci(Y[:,j,1]-reference_chi),Y[:,j,2].min(),Y[:,j,3].max()]
                print(name,*[f'{v:.9g}' for v in vals])
            print('scalar minus Llo,Lhi,L1 paired intervals')
            for j in [7,8,9]:
                print(names[j],*[f'{v:.9g}' for v in ci(Y[:,2,1]-Y[:,j,1])])

if __name__=='__main__':
    run()
