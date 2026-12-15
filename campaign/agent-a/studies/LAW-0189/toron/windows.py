"""Separate measurement-protocol match in the principal branch."""
from flat import *
def leg(k,T,u,lam):
    a,d=line(k)
    a=np.arccosh(np.cosh(a)+4*lam*np.sum(np.sin(k/2)**2,axis=1)/d)
    t=np.arange(5)
    h=np.exp(-a[:,None]*t)
    v=np.exp(-a[:,None]*(T-t))
    r=np.exp(-T*a[:,None])
    scale=d*np.sinh(a)
    return a,scale,h-r*v,v-r*h,den(a,T,u)

def corr(W,u,A,B):
    a,F,h,v,x=A
    b,G,j,w,y=B
    cos=np.cos(u)
    r=W/x
    single=(r.sum(1)/F)@h+((r@cos)/F)@v
    r=r/y
    pair=(r.sum(1)/(F*G))@(h*j+v*w)+((r@cos)/(F*G))@(h*w+v*j)
    return single,pair

def slope(c):
    return np.log(c[...,2:4]/c[...,3:5])
def velocity(X,z,p):
    return np.sqrt(X**2-z**2)/p
def printer(*items):print(*[f'{x:.8f}' if isinstance(x,(float,np.floating)) else x for x in items])
def run(L,J,nt,lam,mult=1):
    T=16
    theta,v,u,W,Z,C=scan(L,T,J,nt)
    T*=mult
    u=u*mult
    samples=[]
    def A(s):return leg((theta+s)/L,T,u,lam)
    z=A(0)
    s0,p0=corr(W,u,z,z)
    samples.append([*s0,*p0])
    for n in rays[1:]:
        b=np.array(n)*pi
        p=np.linalg.norm(b)/L
        a=A(b)
        single,pair=corr(W,u,a,A(-b))
        if not lam and mult==1:
            assert np.max(abs(pair/C[rays.index(n)]-1))<1e-10
        photon=4*np.arcsinh(np.linalg.norm(np.sin(b/L/4)))/p
        V=velocity(slope(single),slope(s0),p)
        U=velocity(slope(pair),slope(p0),2*p)
        # Drift of log C_pair/C_single^2, in effective-energy sign.
        D=slope(pair)-2*slope(single)
        samples.append([*single,*pair])
        if J==16:
            printer(L,lam,mult,code(n),'slopes',*slope(single),*slope(pair),*D)
            printer(L,lam,mult,code(n),'speed',photon,*V,*U,*(U/V),*(U/photon))
        if max(n)==1:
            # Same total P, endpoint partition or reselect canonical labels
            # after a common valence twist.
            _,raw=corr(W,u,A(2*b),z)
            x=principal(theta+b)
            _,reb=corr(W,u,leg((x+b)/L,T,u,lam),leg((x-b)/L,T,u,lam))
            samples.append([*raw,*reb])
            if J==16:printer(L,lam,mult,code(n),'odd',*slope(pair),*slope(raw),*slope(reb))
    if J==16:printer(L,lam,mult,'rest',*slope(s0),*slope(p0),*(slope(p0)-2*slope(s0)))
    return np.array(samples)
if __name__=='__main__':
    for L in [4,6,8]:
        for lam,mult in [(0,1),(0,2),(.125,1)]:
            c=run(L,12,16,lam,mult)
            x=run(L,16,24,lam,mult)
            printer('refinement',L,lam,np.max(abs(c/x-1)))
