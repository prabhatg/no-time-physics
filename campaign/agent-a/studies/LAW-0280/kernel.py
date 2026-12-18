"""Independent full 4D derivative method. Midpoint p, q=t n."""
import numpy as np
from math import pi
from pathlib import Path
x,y,z,w=np.eye(4)
P=lambda a:np.outer(a,a)
S=lambda a,b:np.outer(a,b)+np.outer(b,a)
v=x-y
cases=[(w,S(x,y)),(w,P(x)-P(y)),(x+y,S(v,z)),(x+y,P(v)-2*P(z)),
       (w,P(w)),(w,S(x,w)),(w,P(x)),(w,P(x)+P(w)),(x+y,P(x)+S(x,y)),
       (x+y,P(z)-P(w)),(z,S(x,y)),(w,0),(z,0),(w,3)]
def dot(a,b):return np.einsum('ij,ij->j',a,b)
def uniform(n,m):
    # Reduced by independent reflections of p3,p4 and simultaneous p1,p2.
    k=np.arange(n//2+1)
    W=np.array([1]+[2]*(len(k)-2)+[1])
    r=np.array(np.meshgrid(k,k,k,indexing='ij')).reshape(3,-1)
    wt=W[r].prod(axis=0)/n**4
    p=2*pi*r/n
    s0,c0=np.sin(p),np.cos(p)
    tot=np.zeros((len(cases),2))
    for b in range(0,n,2):
        a=2*pi*np.arange(b,b+2)/n
        s=np.vstack((np.repeat(np.sin(a),len(wt)),np.tile(s0,2)))
        c=np.vstack((np.repeat(np.cos(a),len(wt)),np.tile(c0,2)))
        M=m+4-c.sum(0)
        den=M*M+dot(s,s)
        G=np.vstack((M,s))/den
        weights=np.tile(wt,2)
        grad={}
        for i,(d,h) in enumerate(cases):
            if tuple(d) not in grad:
                der=np.vstack((d@s,c*d[:,None]))
                D=(der-2*G*dot(G,der)*den)/den
                r2=np.vstack((d**2@c,-s*d[:,None]**2))
                T=(r2-4*D*(dot(G,der)*den)-2*G*(dot(der,der)+dot(G,r2)*den))/den
                grad[tuple(d)]=(D,T,dot(D,D)-dot(G,T))
            D,T,d2=grad[tuple(d)]
            if isinstance(h,int):
                f=s[h]
                a=D[0]*f+D[h+1]*c[h]
                t=G[0]*f+G[h+1]*c[h]
                L=d2+2*(t*(T[0]*f+T[h+1]*c[h])-a*a)
                K=4*(2*t*t-1/den-G[0]*c[h]+G[h+1]*s[h])
                norm=1
            else:
                V=h@s
                V2=h@(s*d[:,None]**2)
                Vsq=dot(V,V)
                t=dot(G[1:],V)
                L=d2*Vsq+2*(t*dot(T[1:],V)-dot(D[1:],V)**2)
                L+=dot(V,V2)/den-2*t*dot(G[1:],V2)
                K=4*(2*t*t-Vsq/den)
                norm=(d@d)*(h*h).sum()
            tot[i]+=[weights@K,weights@L/norm]
    return tot
def basis(n,h):
    q=n@n;t=h.trace();d=h@n;p=h.diagonal();f=(h*h).sum()
    return np.array([q*f,q*t*t,d@d,t*(n@d),q*(p@p),t*(p@n**2),
                     ((n[:,None]*h)**2).sum(),(n*p)@d,(n*p)@(n*p)])/(q*f)
def direct():
    p=np.indices((4,)*4).reshape(4,-1)*pi/2
    def propagator(k):
        M=.25+4-np.cos(k).sum(0)
        g=np.vstack((M,np.sin(k)))
        return g/dot(g,g)
    G=propagator(p)
    for line in Path('direct/determinant.log').read_text().splitlines()[1:]:
        name,j,*vals=line.split()
        d,h=cases[dict(A1=11,A4=13,xy=0,diag=1,oblique=2)[name]]
        q=d[:,None]*int(j)*pi/2
        B=propagator(p+q)
        V=np.zeros_like(B)
        contact=0
        if type(h)==int:
            V[0]=np.sin((p+q/2)[h])
            V[h+1]=np.cos((p+q/2)[h])
            contact=G[0]*np.cos(p[h])-G[h+1]*np.sin(p[h])
        else:V[1:]=h@((np.sin(p)+np.sin(p+q))/2)
        val=4*(2*dot(G,V)*dot(B,V)-dot(G,B)*dot(V,V)-contact).mean()
        print('finite',name,j,'%.10f'% (0 if abs(val)<1e-13 else val))
        assert abs(val-float(vals[-1]))<1e-7
direct()
def fmt(v):return ' '.join('%.10f'%(x if abs(x)>5.e-12 else 0) for x in v)
U=np.array([basis(*r) for r in cases[:9]])
assert abs(np.linalg.det(U)-1/384)<1.e-12 or abs(np.linalg.det(U)+1/384)<1.e-12
for n in [16,32,48,64,80]:
    K,L=uniform(n,.25).T
    print('N',n,'raw K0',fmt(K))
    print('normalized gradients',fmt(L))
    print('reconstructed',fmt(np.linalg.solve(U,L[:9])))
    print('projected oblique speeds',fmt(np.sqrt(L[2:4]/[L[0],.25*L[0]+.75*L[1]])))
    assert abs(L[0]-L[10])+abs(L[11]-L[12])<1.e-11
    if n==80:
        assert np.max(abs(L-prev))<1.e-6
        assert max(abs(2*L[0]-.01163727106),abs(2*L[1]-.01385541567),abs(L[11]-.02349989517))<1.e-6
    prev=L
