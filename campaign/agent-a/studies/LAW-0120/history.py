"""History-conditioned filtering and adversarial controls after the primary sweep."""
from stations import *
from collections import defaultdict

def nextstates(rho,D):
    out=defaultdict(lambda:np.zeros_like(rho))
    for a,b,i,j,K in operators(D,0.,0.,0.):
        out[a,b]+=(K.conj()@(K@rho).T).T
    return out
def history():
    rows=[]
    for D in range(2,6):
        tree={():init(state(D))}
        for m in range(D):
            oldA=defaultdict(float)
            new={};weighted=unconditional=best=0.;res=0.
            for h,rho in tree.items():
                p=np.trace(rho).real
                branches=nextstates(rho,D)
                c=sum(a*b*np.trace(r).real for (a,b),r in branches.items())
                gain=mean(sum(branches.values()),D).sum()-mean(rho,D).sum()
                if abs(c)>gain+1e-10:raise AssertionError(h)
                weighted+=c*np.prod([a*b for a,b in h])
                best+=abs(c);unconditional+=c
                oldA[tuple(a for a,b in h)]+=c
                if m==D-1 and p>1e-12:
                    res=max(res,check(c/p,0),check(rho/p,np.diag(rho.diagonal())/p))
                if m<D-1:
                    for events,r in branches.items():new[h+(events,)]=r
            Aonly=sum(abs(c) for c in oldA.values())
            check(Aonly,unconditional);check(unconditional,closed(state(D),m)[0])
            if (D,m)==(3,1):check([weighted,unconditional],[3/8,sqrt(2)/4])
            rows.append(dict(D=D,m=m,branches=len(tree),fixed=unconditional,Aonly=Aonly,
                bothBest=best,oldParity=weighted,cutoffError=res))
            tree=new
    write('history',rows)
    print('D=3 prior=1',rows[3])

def paths(D,variant,kind='sine'):
    # Explicit path bookkeeping. Environment and spill are orthogonal output modes.
    weights=defaultdict(float);energies=defaultdict(float)
    for a,b in product([1,-1],repeat=2):
        terms=defaultdict(complex)
        for n,c in enumerate(state(D,kind)):
            for x in [0,1]:
                i,j=n+x,D-n-x
                if variant=='discharge':
                    l,r=max(0,i-1),max(0,j-1)
                else:l,r=min(D-1,i),min(D-1,j)
                mark=x if variant=='marker' else 0
                phase=-1 if x and (variant=='flip' or (variant=='middle' and i==2)) else 1
                terms[l,r,i-l,j-r,mark]+=c*(a if x else b)*phase/sqrt(8)
        for (l,r,u,v,_),z in terms.items():
            assert l+r+u+v==D
            weights[a,b]+=abs(z)**2
            energies[l,r]+=abs(z)**2
    check(sum(weights.values()),1)
    return sum(a*b*p for (a,b),p in weights.items()),energies
def attacks():
    rows=[]
    for D in [2,3,4,6,8]:
        C,P=paths(D,'base')
        for name in ['base','marker','flip','middle','discharge']:
            c,p=paths(D,name)
            if name!='discharge':
                for key in set(P)|set(p):check(P.get(key,0),p.get(key,0))
            if name=='flip':check(c,-C)
            if name=='marker':check(c,0)
            g=sum((l+r-D+1)*v for (l,r),v in p.items())
            if name=='discharge':
                check(c,C);assert g<0
            else:assert abs(c)<g+1e-10
            rows.append(dict(D=D,mode=name,C=c,change=g,outgoing=1-g))
    write('attacks',rows)

def guard():
    # Reversible control logic. A and B copy into blank record rails.
    rows=[]
    for mode in ['forward','suppressed','backwards','unguardedBackwards']:
        for A,B in product([0,1],repeat=2):
            ready=committed=actuated=copyA=copyB=0
            order='BA' if 'ackwards' in mode else 'AB'
            def gate(which):
                nonlocal ready,committed,actuated,copyA,copyB
                if which=='A':
                    committed^=1;copyA^=A
                    if mode!='suppressed':ready^=1
                elif ready or mode=='unguardedBackwards':
                    actuated^=1;copyB^=B
            for lab in order:gate(lab)
            assert committed and copyA==A and actuated==(mode in ['forward','unguardedBackwards'])
            assert copyB==B*actuated
            rows.append(dict(mode=mode,A=A,B=B,ready=ready,committed=committed,actuated=actuated))
            for lab in order[::-1]:gate(lab)
            assert not (ready|committed|actuated|copyA|copyB)
    write('gate',rows)
if __name__=='__main__':history();attacks();guard()
