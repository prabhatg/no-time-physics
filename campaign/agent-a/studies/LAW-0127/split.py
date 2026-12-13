"""Exact cyclicity certificate and order of limits for the junction shift."""
from model import *
def cyclic(H,i,prime):
    B=np.rint(-2*H).astype(np.int64);ck(-2*H,B)
    n=len(H)
    assert all(prime%j for j in range(2,int(sqrt(prime))+1))
    assert n*prime**2<2**63
    G=np.zeros((n,n),np.int64);G[0,i]=1
    for j in range(1,n):G[j]=B@G[j-1]%prime
    n=n-2  # two explicit dark modes at ±sqrt(5)/2
    G=(G[:n]@G[:n].T)%prime
    det=1
    for j in range(n):
        nz=np.flatnonzero(G[j:,j])
        if not len(nz):print("first zero",j);return 0
        l=j+nz[0]
        if l!=j:
            det=-det
            G[[j,l]]=G[[l,j]]
        pivot=int(G[j,j]);det=(det*pivot)%prime
        mult=(G[j+1:,j]*pow(pivot,-1,prime))%prime
        G[j+1:]=(G[j+1:]-mult[:,None]*G[j])%prime
    return det

def run():
    H,R,S,m=build()
    prime=1000003
    det=cyclic(H,S[0],prime)
    print('Krylov Gram lower bound',len(H)-2 if det else 'deficient mod prime','det mod',prime,det)
    assert det
    def sector(shift):
        h=H.copy();h[S[0],S[0]]+=shift
        E,V=eigh(h)
        w=(V**2)@(V[0]**2)
        return w[S[m:]].sum(),w[R[m:]].sum(),E,V
    F,G,e,V=sector(0)
    rows=[]
    with open('defect.csv') as f:data=list(csv.DictReader(f))
    for delta in (.5,.01,.0001,1e-7,0.):
        f,g,e2,V2=sector(delta)
        gap=np.min(abs(e[abs(abs(e)-sqrt(5)/2)>1e-8,None]-e2[None,abs(abs(e2)-sqrt(5)/2)>1e-8]))
        for q in (.25,.75):
            sf=(1-q)*F+q*f;rg=(1-q)*G+q*g
            D=q*f/sf
            leak=q*(1-q)*(G+g)/rg
            if delta==.5:
                for leg,h,d in [('S',sf,D),('R',rg,leak)]:
                    ref=next(row for row in data if float(row['q'])==q and row['leg']==leg)
                    ck(float(ref['weight']),h,1e-7);ck(float(ref['dump']),d,1e-7)
            # nonzero arbitrarily small shifts pinch separately, even below numerical resolution
            for tau in [48,96]:
                r0=V[R[m:]]@(V[0]*np.exp(-1j*tau*e))
                r1=V2[R[m:]]@(V2[0]*np.exp(-1j*tau*e2))
                c=np.vdot(r0,r1).real
                a,b=np.vdot(r0,r0).real,np.vdot(r1,r1).real
                prob=q*(1-q)*(a+b-1.2*c)/((1-q)*a+q*b)
                if delta==0:ck(prob,.15)
                rows.append(dict(delta=delta,q=q,minComputedGap=gap,meanS=sf,meanR=rg,dumpS=D,
                    pinchedDumpR=leak if delta else .15,tau=tau,finiteDumpR=prob))
    save('splitting',rows)
    print(rows[-5])
if __name__=='__main__':run()
