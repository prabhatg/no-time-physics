"""Direct finite instrument vs independent binomial survival and energy formulas."""
import csv
from math import comb, pi, cos, sqrt
from functools import lru_cache
import numpy as np
from scipy.sparse import csr_matrix, kron
from itertools import product

def write(name,rows):
    with open(name+'.csv','w') as f:
        w=csv.DictWriter(f,rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def check(x,y,tol=1e-10):
    err=np.max(np.abs(np.asarray(x)-np.asarray(y)))
    if not err<tol:raise AssertionError((x,y,err))
    return float(err)
def state(D,kind='sine'):
    if kind=='sine': c=np.sin(pi*np.arange(1,D+1)/(D+1))
    elif kind=='flat':c=np.ones(D)
    else:c=np.sqrt([float(comb(D-1,n)) for n in range(D)])
    return c/np.linalg.norm(c)
def init(c):
    D=len(c)
    v=np.zeros((D,D),complex)
    np.fill_diagonal(np.fliplr(v),c)
    return np.outer(v.ravel(),v.ravel().conj())
def local(D,b,r,overflow,phase):
    mat=np.zeros((D,D),complex)
    for n in range(D):
        f=min(n+b,D-1)
        if n+b-f==overflow:mat[f,n]=(r*np.exp(1j*phase))**b/sqrt(2)
    return csr_matrix(mat)
@lru_cache(None)
def operators(D,delta,alpha,beta):
    result=[]
    for a,b,i,j in product([1,-1],[1,-1],[0,1],[0,1]):
        def path(x,y):return kron(local(D,x,a,i,alpha),local(D,y,b,j,beta),format='csr')
        K=(path(1,0)+np.exp(1j*delta)*path(0,1))/sqrt(2)
        if K.nnz:result.append((a,b,i,j,K))
    check(sum(K.getH()@K for *_,K in result).toarray(),np.eye(D*D))
    return result
def measure(rho,D,delta=0.,alpha=0.,beta=0.):
    out=np.zeros_like(rho)
    avg=np.zeros(6)
    for a,b,i,j,K in operators(D,delta,alpha,beta):
        branch=(K.conj()@(K@rho).T).T
        p=np.trace(branch).real
        out+=branch
        avg+=p*np.array([1,a,b,a*b,i,j])
    check(avg[:3],[1,0,0])
    return out,*avg[3:]
def closed(c,m):
    D=len(c);d=D-1
    C=EA=EB=0.
    for k in range(m+1):
        p=comb(m,k)*2.**(-m)
        C+=p*sum(c[n]*c[n+1] for n in range(m-k,d-k))
        EA+=p*sum(c[n]**2*min(d,n+k) for n in range(D))
        EB+=p*sum(c[n]**2*min(d,d-n+m-k) for n in range(D))
    return C,EA,EB
def mean(rho,D):
    p=rho.diagonal().real.reshape(D,D)
    return np.array([p.sum(axis=1)@np.arange(D),p.sum(axis=0)@np.arange(D)])
def sweep():
    rows=[];tests=[];bells=[];rivals=[]
    for D in [1,2,3,4,6,8]:
        for kind in ['sine','flat']:
            c=state(D,kind);base=init(c);rho=base.copy()
            V=closed(c,0)[0]
            if kind=='sine':check(V,cos(pi/(D+1)))
            for m in range(D+1):
                V0,A0,B0=closed(c,m)
                _,A1,B1=closed(c,m+1)
                check(mean(rho,D),[A0,B0])
                after,C,u,v=measure(rho,D)
                check(C,V0)
                check(mean(after,D),[A1,B1])
                check([A1-A0+u,B1-B0+v],[.5,.5])
                if m>=D-1:check(C,0)
                for gap in [1.,1.7]:
                    closure=check(gap*((A1+B1)-(A0+B0)+u+v),gap)
                    rows.append(dict(D=D,kind=kind,prior=m,gap=gap,visibility=C,formula=V0,
                        success=(1+C)/2,storedA=gap*A1,storedB=gap*B1,gain=gap*(A1+B1-A0-B0),
                        spillA=gap*u,spillB=gap*v,closure=closure))
                if m==1:
                    # Energy-diagonal intervention on A. Same energy statistics, opposite phase.
                    signs=(-1.)**np.repeat(np.arange(D),D)
                    kicked=rho*np.outer(signs,signs)
                    other,flip,i,j=measure(kicked,D)
                    check(flip,-C);check([i,j],[u,v]);check(other.diagonal(),after.diagonal())
                    rivals.append(dict(D=D,kind=kind,normal=C,phaseKick=flip,reset=V,overflow=u+v))
                rho=after
            for delta in [0.,pi/3,pi/2,pi]:
                _,C,*_=measure(base,D,delta)
                _,shift,*_=measure(base,D,delta,.48,.48)
                _,back,*_=measure(base,D,-delta)
                _,deph,*_=measure(np.diag(base.diagonal()),D,delta)
                check([C,shift,back,deph],[V*cos(delta)]*3+[0])
                # Independent herald and detector erasures. A missing target remains unscored.
                both=.95*.9*.8
                tests.append(dict(D=D,kind=kind,delta=delta,C=C,commonShift=shift,swapped=back,
                    dephased=deph,correct=both*(1+C)/2,wrong=both*(1-C)/2,
                    pending=.05,noForecast=.95*.1,noScore=.95*.9*.2))
            terms=[measure(base,D,0.,a,b)[1] for a in [0.,pi/2] for b in [pi/4,-pi/4]]
            S=sum(terms[:3])-terms[3]
            check(S,2*sqrt(2)*V)
            observed=.95*(.9*.8*S+2*.1*.2)+.05*2
            if kind=='sine':assert (S>2+1e-10)==(D>=4)
            bells.append(dict(D=D,kind=kind,E00=terms[0],E01=terms[1],E10=terms[2],E11=terms[3],
                ideal=S,allAttempts=observed))
    for n,arr in [('reuse',rows),('phase',tests),('bell',bells),('rivals',rivals)]:write(n,arr)
    print(len(rows),'energy and visibility rows, max closure',max(r['closure'] for r in rows))
    for r in bells:
        if r['kind']=='sine':print('D, ideal S, assigned S',r['D'],r['ideal'],r['allAttempts'])

def cursor():
    # Station basis ordered by ladder, signal, record. Supply an explicit unitary extension:
    # controlled sign basis, then invertible permutation inside each fixed-charge block.
    def U(D,angle):
        H=np.array([[1.,1.],[1.,-1.]])/sqrt(2)
        out=np.zeros((4*D,4*D),complex)
        for n,b,l in product(range(D),range(2),range(2)):
            k=n+b
            # Copy old b to computational latch when l=0; store l as the
            # outgoing qubit in a two-dimensional charge sector.
            q=l if 0<k<D else b
            out[(2*(k-q)+q)*2:(2*(k-q)+q)*2+2,(2*n+b)*2+l]=H[:,b^l if k in (0,D) else b]*np.exp(1j*angle*b)
        check(out.conj().T@out,np.eye(4*D))
        charges=np.repeat([n+b for n in range(D) for b in range(2)],2)
        check(out*charges,out*charges[:,None])
        return out
    D=4
    A,B=U(D,0),U(D,pi/3)
    charges=np.repeat([n+b for n in range(D) for b in range(2)],2)
    a=np.kron(A,np.eye(len(B)));b=np.kron(np.eye(len(A)),B)
    check(a@b,b@a)
    z=np.zeros(len(a),complex)
    for n,c in enumerate(state(D)):
        for x in [0,1]:z[(4*n+2*x)*len(A)+4*(D-1-n)+2*(1-x)]=c/sqrt(2)
    target=b@a@z
    signs=np.kron((-1.)**np.arange(len(A)),(-1.)**np.arange(len(A)))
    check(abs(target)**2@signs,closed(state(D),0)[0]*cos(pi/3))
    E=np.add.outer(charges,charges).ravel()
    check(E*z,D*z)
    # Absence of separate copy rails here is harmless for the forward probabilities.
    rows=[]
    for k in [.21,.77,1.43,2.77]:
        I=np.eye(len(a));links=[I,a,I,b,I]
        prefix=[z]
        for g in links:prefix.append(g@prefix[-1])
        psi=[np.exp(1j*k*i)*p for i,p in enumerate(prefix)]
        res=max(check(E*psi[i]-links[i-1]@psi[i-1]-links[i].conj().T@psi[i+1],
            (D-2*cos(k))*psi[i]) for i in range(1,len(links)))
        rows.append(dict(k=k,stationary=res,reverse=check(a.conj().T@b.conj().T@target,z),
            permutation=check(a@b@z,target)))
    write('cursor',rows)
    print('stationary residual',max(r['stationary'] for r in rows))

if __name__=='__main__':sweep();cursor()
