"""Staggered gauge theory ED. States labelled by occupation mask and boundary winding."""
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
from scipy.special import k0
from model import log
def sector(n,particles,first=0):
    bits=1<<np.arange(n)
    masks=np.arange(2**n)
    masks=masks[np.array([i.bit_count()==particles for i in range(2**n)])]
    occ=(masks[:,None]&bits!=0).astype(int)
    sign=(-1)**(np.arange(n)+first)
    sea=(1-sign)//2
    return bits,masks,np.cumsum(occ-sea,axis=1),(occ-sea)@sign
def graph(n,q,cut,first=0,charge=0):
    bits,masks,L,mass=sector(n,n//2+charge,first)
    if cut:
        choose=np.arange(-cut-n//2-1,cut+n//2+2)
        j,k=np.where(abs(L.sum(1)[:,None]+n*(choose[None,:]+q))<=cut*n)
        w=choose[k];L=L[j]+w[:,None];masks=masks[j];mass=mass[j]
        assert (L[:,-1]==w).all()
    else:
        w=np.zeros_like(masks);L=L[:,:-1]
    code=masks+w*2**n
    a=np.argsort(code);tab=code[a]
    r=[];s=[]
    for i in range(n if cut else n-1):
        l=(i+1)%n
        # hop i to l, L_i decreases by one, number unchanged
        u=np.flatnonzero((masks&bits[i]!=0)&(masks&bits[l]==0))
        dest=(masks[u]^bits[i]^bits[l])+(w[u]-int(l==0))*2**n
        h=np.searchsorted(tab,dest).clip(max=len(tab)-1)
        ok=(tab[h]==dest)
        v=a[h[ok]];u=u[ok]
        assert (L[u,i]-L[v,i]==1).all()
        assert (np.abs(L[u]-L[v]).sum(1)==1).all()
        r.append(u);s.append(v)
    r=np.concatenate(r);s=np.concatenate(s)
    T=coo_matrix((np.ones(len(r)),(r,s)),shape=(len(code),len(code))).tocsr()
    return T+T.T,L,mass
def ground(T,L,mass,a,m,background):
    fld=L+background
    diag=m*mass+a/2*(fld**2).sum(1)
    H=diags(diag)-T*(.5/a)
    # Start with both the electric minimum and an extended vector.
    u=np.ones(len(diag))/np.sqrt(len(diag));u[diag.argmin()]+=1
    d,b=eigsh(H,k=1,v0=u,which='SA',tol=1e-12,maxiter=5000)
    B=b[:,0]
    assert np.linalg.norm(H@B-d[0]*B)<1e-8
    return d[0],B**2
def circle(n,q,cut=3):
    a=8/n
    T,L,mass=graph(n,q,cut)
    e,b=ground(T,L,mass,a,-a/8,q)
    f,_=ground(T,L,mass,a,.02-a/8,q)
    return e/8,f/8,(n/2-b@mass)/8
if __name__=="__main__":
    S=np.exp(np.euler_gamma)/(2*np.pi**1.5)
    SL=S*np.exp(-2*k0(np.arange(1,100)*8/np.sqrt(np.pi)).sum())
    log('targets',S,SL)
    x=[];y=[]
    for n in [6,8,10,12,14]:
        for q in [0,.25,.5,1]:
            e,f,c=circle(n,q)
            if q==0:e0,f0,c0=e,f,c
            if q==1:assert max(abs(f-f0),abs(e-e0),abs(c-c0))<1e-9
            coeff=c0-c
            target=S*(1-np.cos(2*np.pi*q))
            log('ring n q E0 E02 condensate d0 d02 subtracted derivative target',n,q,e,f,c,e-e0,f-f0,(f-f0)-(e-e0),coeff,target)
            if n==14 and q!=1:
                log('pass condensate and derivative',q,int(abs(c0/S-1)<.10),int(abs(coeff-target)<.15*S*max(1,1-np.cos(2*np.pi*q))))
        x.append((8/n)**2);y.append(c0)
    log('three point intercept',np.polyfit(x[-3:],y[-3:],1)[1])
    for cut in [2,3,4]:
        log('cutoff n10 q0',cut,*circle(10,0,cut))
    n=16;T,L,mass=graph(n,0,0)
    for m in [1,2,4]:
        vac,b=ground(T,L,mass,1,m,0)
        # one pinned incoming unit left at an odd end, zero outgoing
        one=graph(n,0,0,1,-1);neutral=graph(n,0,0,1,0)
        wall=ground(*one,1,m,1)[0]-ground(*neutral,1,m,0)[0]
        log('single m energy twice predicted-crossing',m,wall,2*wall,4*wall)
        curve=[]
        for R in range(1,15,2):
            j=min([i for i in range(1,n-R,2)],key=lambda i:abs(i+R/2-(n-1)/2))
            h=np.zeros(n-1);h[j:j+R]=1
            e,p=ground(T,L,mass,1,m,h)
            flux=p@(L+h)[:,j:j+R].mean(1)
            curve.append((R,flux))
            log('external m R start E flux dm',m,R,j,e-vac,flux,(p-b)@mass)
        high=[R for R,f in curve if f<.5]
        if high:log('bracket',m,min(high)-2,min(high),int(min(high)-2<=4*m<=min(high)))
        else:log('not crossed',m)
