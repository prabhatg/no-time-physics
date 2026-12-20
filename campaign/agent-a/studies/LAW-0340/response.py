"""Test the actual inverse and the bank uncertainty witnesses. Positions are sorted in the first null rank."""
from scipy.linalg import solve_triangular,svdvals
from scipy.special import j0
from scipy.stats import t
import numpy as np
def experiment(U,e,m):
    n=len(U)-2;r=e*n;b=(r+m)/n
    mask=np.tril(U[:,1,None]>U[None,:,1],-1)
    L=mask.astype(float)
    K=L@L
    j=np.arange(n+1);a=e/(1-e)
    C=2*e/(1+m/r)*(1-e)**j*(1-2*j*a+.5*j*(j-1)*a*a)
    D=np.eye(n+2)-L*C[K.astype(int)]
    G=solve_triangular(D,np.eye(n+2),lower=True,unit_diagonal=True)
    assert np.all(G[~mask]==np.eye(n+2)[~mask])
    endpoint=G[-1,0]/b
    G=G[1:-1,1:-1];D=D[1:-1,1:-1]
    E=(G-np.eye(n))/b; u,v=U[1:-1].T
    area=(u[:,None]-u)*(v[:,None]-v)
    target=mask[1:-1,1:-1]*j0(2*np.sqrt(np.maximum(0,m*area)))
    norm=np.linalg.norm;f=1+m*u*v
    return [norm(E-target)/norm(target),svdvals(E)[0]/n,endpoint,norm(G@f/(r+m)-u*v)/norm(u*v),norm(D@G-np.eye(n))/np.sqrt(n)],G,b
def scores(Y,G,b,m,mode):
    n=len(G);U=Y if mode==0 else (Y.argsort(0).argsort(0)+.5)/n
    u,v=U.T;A=u*(1-u);B=v*(1-v)
    f=(1-2*u)*(1-2*v)+m*A*B;g=(2*u-1)*f+2*A*(1-2*v)
    F=np.stack([f,g],axis=1);H=G.T@F
    d=(f*H[:,1]-g*H[:,0])/(2*b*n*n)
    banks=np.array([sum(d[v<.5]),sum(d[v>=.5])])
    bound=sum(abs(banks))/2
    single=sum(abs(d))/2;floor=abs(sum(banks))/2
    M=(G.T-G)/(2*b)
    # square root using singular values of the real antisymmetric commutator
    from scipy.linalg import svd
    V,w,_=svd(M,full_matrices=False)
    SJ=((V.T@F)**2).T@w/(2*n*n)
    bare=np.sum(H**2+F**2,axis=0)/(4*b*n*n)
    z=(H**2).sum(0);y=(F**2).sum(0)
    # product of SD, optimize a common pure diagonal squeeze.
    opt=(np.sqrt(z[0]*y[1])+np.sqrt(z[1]*y[0]))/(4*b*n*n)
    sj=np.sqrt(SJ.prod());ind=np.sqrt(bare.prod())
    assert sj+1e-10>=floor and ind+1e-10>=opt and opt+1e-10>=single and single+1e-10>=bound
    return [*banks,bound,single,floor,*SJ,sj,ind,opt,float(sj<bound),float(floor+1e-12<bound)]
def summary(key,M):
    M=np.array(M);w=t.ppf(.975,len(M)-1)*np.std(M,0,ddof=1)/np.sqrt(len(M))
    print(*key,' '.join('%.7g'%x for x in np.mean(M,0)),'half',' '.join('%.6g'%x for x in w))
def main():
    rng=np.random.default_rng(34001)
    with open('response.dat','w') as out:
        for n in (64,128,256,512,1024):
            samples=[]
            for j in range(12):
                U=rng.random((n,2));samples.append(U[np.argsort(U[:,0])])
            for name,e in [('run',n**(-.75)),('fixed',.5)]:
                if name=='fixed' and n>256:continue
                for m in (0,1):
                    rows=[];S={}
                    for j,U in enumerate(samples):
                        row,G,b=experiment(np.vstack([[0,0],U,[1,1]]),e,m)
                        rows.append(row)
                        print('prop',n,name,m,j,*['%.10g'%t for t in row],file=out)
                        if name=='run':
                            for mode in [0,1,2]:
                                if mode==2 and m:continue
                                if mode==2:
                                    P=np.tril(U[:,1,None]>U[None,:,1],-1).astype(float)
                                    P+=np.eye(n)
                                x=scores(U,P if mode==2 else G,1 if mode==2 else b,m,mode%2)
                                S.setdefault(mode,[]).append(x)
                                print('split',n,m,mode,j,*['%.10g'%t for t in x],file=out)
                    summary(['prop',n,name,m],rows)
                    for mode,T in S.items():summary(['split',n,m,mode],T)
if __name__=='__main__':main()
