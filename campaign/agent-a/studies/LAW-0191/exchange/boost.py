"""Curvature bounds for the moving Coulomb Hamiltonian, in coarse lattice units."""
import csv, math
from flint import arb as R, ctx
ctx.prec=160
def symbol(M,t,eta,d):
    # all d active coordinates equal t
    u=(2+t.cos())/3
    v=1/u**d
    k=2+M.cosh()+8*eta*d*(t/2).sin()**2
    C=k*v-2
    S=((C-1)*(C+1)).sqrt()
    e=C.acosh()
    L=t.sin()/(2+t.cos())
    h=(1+2*t.cos())/(2+t.cos())**2
    k1=4*eta*t.sin()
    j=v*(k1+k*L)
    g=j/S
    off=(v*(2*k1*L+k*L**2)-C*g*g)/S
    diag=v*(4*eta*t.cos()+k*h)/S
    return e,d*g*g,[diag+d*off]+[diag]*(d-1)+[v*(4*eta+k/3)/S]*(3-d)
def lower(x): return float(x.lower())
def upper(x): return float(x.upper())
def prove(M,eta,d):
    # Reduce each partition to 0..P_i by coordinate-wise monotonicity.
    # Show the Hessian is strictly positive throughout this box.
    n=4
    X=2*M/R(d).sqrt()
    while n<=2048:
        h=X/n
        def test():
            for j in range(n):
                x=h*(j+R(.5,.5))
                for k in range(n if d==2 else 1):
                    y=h*(k+R(.5,.5)) if d==2 else R(0)
                    vs=[x,y]
                    u=9/((2+x.cos())*(2+y.cos()))
                    a=2+M.cosh()+8*eta*sum((v/2).sin()**2 for v in vs)
                    C=a*u-2
                    # Use exact, positive-sum formula for C-1
                    w=R(2)/3
                    ax,ay=[w*(v/2).sin()**2 for v in vs]
                    p=2*(M/2).sinh()**2+8*eta*sum((v/2).sin()**2 for v in vs)
                    den=u*(p+3*(ax+ay-ax*ay))*(C+1)
                    if not den>0:return False
                    L=[v.sin()/(2+v.cos()) for v in vs]
                    D=[(1+2*v.cos())/(2+v.cos())**2 for v in vs]
                    F=[4*eta*v.sin() for v in vs]
                    def entry(i,j):
                        c=F[i]*L[j]+F[j]*L[i]+a*L[i]*L[j]
                        if i==j:c+=4*eta*vs[i].cos()+a*D[i]
                        return den*c-C*u*(F[i]+a*L[i])*(F[j]+a*L[j])
                    aa=entry(0,0)
                    if not aa>0:return False
                    if d==2 and not aa*entry(1,1)-entry(0,1)**2>0:return False
            return True
        if test():return n
        n*=2
    raise ValueError('convexity not resolved')
def temple(M,H):
    s=[M*x for x in H]
    lam=min(s,key=lower)
    assert all(x>=lam or x==lam or x.overlaps(lam) for x in s)
    # exact lower endpoint before taking min
    lam=min(x.lower() for x in s)
    a=sum(s)/3
    gap=1/a-1/(4*lam)
    assert lam>0
    lo=1/a; hi=1/lam
    if gap>0:
        v=R(2)/3*sum((x-a)**2 for x in s)/a**4/gap
        if lo+v<hi:hi=lo+v
    return lo,hi
def shape(m,eta,d,ratio):
    M=2*m.asinh()
    P=ratio*M
    gamma=(1+ratio**2/4).sqrt()
    e,v2,H=symbol(M,P/(2*R(d).sqrt()),eta,d)
    e0,v0,h0=symbol(M,R(0),eta,d)
    D=1-v2
    assert 0<D<1
    assert all(l>0 for l in H)
    full=[H[0]/D,H[1],H[2]]
    A=sum(full)/3
    l,u=temple(M,full)
    # B in units M alpha^2 /4
    L,U=l*D,u*D
    C,Q=temple(M,H)
    # Boosted trial, angular gain by Jensen
    C=max(C,L*(1+v2/3)**2)
    J=L*(1+2*v2**2/15/(1-4*v2/7)**2)**2
    W=min(Q,U*(1-2*v2/3)**3/D**2)
    K=1/(M*h0[0])
    L0,U0=L*gamma/K,U*gamma/K
    e1=symbol(M,P/R(d).sqrt(),eta,d)[0]
    particle=((e1**2-M**2)/P**2).sqrt()
    photon=4*(R(d).sqrt()*(P/(4*R(d).sqrt())).sin()).asinh()/P
    def vel(B,alpha):
        return ((4*(e*e-M*M)-alpha**2*M*(e*B-M*K))/P**2).sqrt()
    for alpha in [R(1)/32,R(1)/16,R(1)/8]:
        for ix,(a,b) in enumerate([(L,U),(C,Q),(J,W)]):
            assert a<=b or a.overlaps(b)
            bnd=(a*gamma/K,b*gamma/K)
            slo,shi=vel(b,alpha),vel(a,alpha)
            sp=max(upper(shi),upper(particle),1.,upper(photon))/min(lower(slo),lower(particle),1.,lower(photon))-1
            margin=min(lower(bnd[0])-0.99,1.01-upper(bnd[1]))
            # Arb endpoint comparisons for the actual gates
            ok=all(100*x<101*y for x in (shi,particle,R(1),photon) for y in (slo,particle,R(1),photon))
            gok=(100*bnd[0]>99 and 100*bnd[1]<101)
            assert ok==(sp<.01) and gok==(margin>0)
            yield [float(m),float(eta),d,float(ratio),float(alpha),ix,float(v2),float(K),float(K*alpha**2*M/4),float(a),float(b),float(bnd[0]),float(bnd[1]),float(slo),float(shi),float(particle),float(photon),sp,int(ok),int(gok)]
masses=['.1','.05','.025','.0125']
if __name__=='__main__':
    data=[]
    for eta in [R(0),R(1)/8]:
        for m in masses:
            M=2*R(m).asinh()
            n=[prove(M,eta,d) for d in (1,2)]
            print('tilt',float(eta),'m',m,'convex n',*n)
            for d in [1,2]:
                for ratio in [R('.5'),R(1),R(2)]:
                    data.extend(shape(R(m),eta,d,ratio))
    with open('finite.csv','w') as f:
        f.write('m,eta,ray,P_M,alpha,model,v2,K,Brest,BL,BU,ratioL,ratioU,vL,vU,vcharge,vphoton,spread,speedPass,bindingPass\n')
        for row in data:f.write(','.join('%.12g'%t for t in row)+'\n')
    for eta in (0,.125):
        for model in range(3):
            for p in (.5,1,2):
                w=[row for row in data if row[1]==eta and row[5]==model and row[3]==p]
                print('eta',eta,'model',model,'P/M',p,'range %.10f..%.10f minV %.9f maxV %.9f worstSpread %.9f'%(
                    min(v[11] for v in w),max(v[12] for v in w),min(v[13] for v in w),max(v[14] for v in w),max(v[17] for v in w)),
                        'pass speed,B',sum(v[-2] for v in w),sum(v[-1] for v in w),'of',len(w))
