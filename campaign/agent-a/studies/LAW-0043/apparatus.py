"""Magnetic basis simulation. No label or storage path enters reader()."""
from spin_ops import np,casimir,projector
from functools import lru_cache
import csv
TOL=1e-10
CUT=1e-9

def small(x):
    v=float(np.max(np.abs(x)))
    assert v<TOL,v
    return v

def P(n,sites,j):
    return projector(np.linalg.eigh(casimir([2]*n,sites)),j*(j+1))

def generators(n):
    raising=sum(np.kron(np.eye(2**i),np.kron(np.array([[0.,0.],[1.,0.]]),np.eye(2**(n-i-1)))) for i in range(n))
    return [(raising+raising.T)/2,(raising-raising.T)/(2j),
            np.diag([i.bit_count()-n/2 for i in range(2**n)])]

def perm(a,b):
    return np.eye(128).reshape([2]*7+[128]).swapaxes(a,b).reshape(128,128)

def save(path,data):
    with open(path,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n')
        w.writeheader()
        for row in data:
            w.writerow({k:('%.12f'%(0.0 if abs(v)<5e-13 else float(v)) if isinstance(v,(float,np.floating)) else v) for k,v in row.items()})

@lru_cache(None)
def reader(n,eta,flip):
    # Acts only on the n resident spins, with no route or outcome argument.
    ident=np.eye(2**n)
    j=1.5 if n==5 else 1
    sector=P(n,range(n),j)
    blocks=[sector@P(n,[0,1,2,k],2) for k in range(3,n)]
    inv=np.linalg.pinv(sum(blocks),hermitian=True,rcond=CUT)
    ops=[np.sqrt(eta)*b@inv for b in blocks]
    if n==5:ops.append(np.zeros_like(ident))
    residual=ident-sum(k.T@k for k in ops)
    val,u=np.linalg.eigh(residual)
    assert val.min()>-TOL
    val[np.abs(val)<CUT]=0
    idle=(u*np.sqrt(val))@u.T
    if flip:
        assert n==5
        idle=(ident-2*P(n,range(n),.5))@idle
    ops.append(idle)
    small(sum(k.T@k for k in ops)-ident)
    for g in generators(n):
        for k in ops:small(g@k-k@g)
    return [np.kron(k,np.eye(2**(7-n))) for k in ops]

# Construct storage from a symmetric triple plus its fourth partner at B4.
# First three outgoing spins factor out and never reenter the reader.
SOURCE=P(7,[0,1,2,4],2)
assert round(np.trace(SOURCE))==40
rho=SOURCE/40
IDENT=np.eye(128)
exchange=perm(3,4)
downstream=perm(3,5)
bad_socket=perm(5,6)
strokes={'short':10,'long':13}
modes=[('short',s+str(r)) for r in [2,3] for s in ['base','flip']]+[('long','linked'),('long','substitute')]
routes={'I':exchange,'S':IDENT,'D':downstream@exchange}
mass=5/16

def run():
    results=[];ledger=[];arms=[];details=[]
    for key,U in routes.items():
        for reach,policy in modes:
            for zero in [-1,0,1]:
                mark=strokes[reach]+zero
                n=6 if mark>=12 else 5
                assert (n==6)==(reach=='long')
                arms.append(dict(truth=key,policy=policy,reach=reach,zero=zero,reading=mark,sites=n))
            eta=int(policy[-1])/4 if n==5 else .5
            operators=reader(n,eta,policy.startswith('flip'))
            # Substitution acts on the presented socket, outside the reader.
            path=(bad_socket if policy=='substitute' else IDENT)@U
            state=path@rho@path.T
            probs=[];kept=[]
            for symbol,k in zip('ISD?',operators):
                back=path.T@k@state@k.T@path
                p=float(np.trace(back))
                r=float(np.sum(SOURCE*back))
                assert -TOL<=r<=p+TOL
                probs.append(p)
                kept.append(r)
                details.append(dict(truth=key,policy=policy,label=symbol,
                                conditional=p,joint_return=r,issued=mass*p,issued_return=mass*r))
            small(sum(probs)-1)
            # Flag isometry V stacks the four Kraus blocks. Undo V on its image.
            V=np.vstack(operators)
            clean=path.T@V.T@V@path
            small(clean-IDENT)
            small(clean@rho@clean.T-rho)
            row=dict(truth=key,reach=reach,policy=policy,**dict(zip(['I','S','D','abstain'],probs)),survival=sum(kept))
            results.append(row)
            for mode in ['retain','undo']:
                keep=mode=='retain'
                r=sum(kept) if keep else 1.
                t=row[key] if keep else 0.
                wrong=sum(row[l] for l in 'ISD' if l!=key) if keep else 0.
                decline=probs[-1] if keep else 0.
                used=12+mass*15
                ledger.append(dict(truth=key,policy=policy,mode=mode,reject=1-mass,
                      correct=mass*t,false_call=mass*wrong,abstain=mass*decline,unwritten=0. if keep else mass,
                      recovered=mass*r,failed=mass*(1-r),reserved=27,spent=used,unused=27-used,
                      blanks=mass if keep else 0.,storage_swaps=2*mass*{'I':4,'S':3,'D':5}[key]))
    save('results.csv',results);save('outcomes.csv',details)
    save('reach.csv',arms);save('issued.csv',ledger)
    print('18 settings, 72 outcome branches, 54 reach readings, 36 issued ledgers.')
    print('Completeness, spin symmetry, state restoration and normalization passed at 1e-10.')

if __name__=='__main__':run()
