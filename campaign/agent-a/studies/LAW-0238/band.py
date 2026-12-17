"""Arb coefficient bounds for a finite-angular-momentum test, using the fluid equilibrium.
Signs are those of the stationary imaginary-frequency action (negative is healthy).
"""
from flint import arb as R,ctx
from fluid import kernel as k
from itertools import permutations
ctx.prec=168
b0=R(69)/100
b1=R(71)/100
def terms(l,A,B,H,index):
    # For each gradient axis, vary the complementary minor of the stress.
    result=R(0)
    for i,j,r in permutations([q for q in range(4) if q!=index]):
        if j:result+=H[i,j]*(A+B*l[r])
    return result/4
def delta(l,A,B):
    return max(abs(A*(l[x]+l[y])+B*l[x]*l[y]).upper() for x in range(4) for y in range(x))
def row(h,side):
    b=[k.u,k.v][side]
    a,z=k.a[side],k.z[side]
    vol=a*z*b**2
    g=[a,z,b,b]
    l=[x-1 for x in g]
    d=[1/x-1 for x in g]
    H=k.H(4+4*side,k.rate[side])
    leaf=delta(l,1,-1)
    back=delta(d,0,-2)
    # Absolute operator bound on leaf L. Perturb around the conformal response on leaf R.
    if side:assert leaf<R(".031")
    corr=3*(1+leaf)**2 if not side else -R(3)/4+R(18).sqrt()*R(".031")+3*R(".031")**2
    commons=6*k.c*(1+back)**2
    upper=[]
    lower=[]
    direct=[]
    for j in range(3):
        geom=g[j]**2/vol
        ld=terms(l,1,-1,H,j)
        hd=terms(d,0,-2,k.hub,j)+k.dual(d,j,0,-2,k.hub)
        assert (ld-k.direct(l,j,1,-1,H)).contains(0)
        D=ld*geom+hd
        direct.append(D)
        lower.append(D-3*(1+leaf)**2*geom-commons)
        upper.append(D+corr*geom+commons)
    return lower,upper,direct
def certify(n):
    rows=[]
    for i in range(n):
        h=b0+(b1-b0)*R(2*i+1,1)/(2*n)
        k.prepare(h)
        # Check scaled radius r and dr/dx and local-to-mean ratio
        x=k.x0+k.e*h
        r=x*k.u
        assert r>R('.987') and r<R('.989') and k.z[0]>R('.99')
        assert R('.18')<k.Tc*k.dens(h)/k.T<R('.25')
        rows.append([row(h,j) for j in range(2)])
    for j in [0,1]:
        L=[min(x[j][0][i].lower() for x in rows) for i in range(3)]
        U=[max(x[j][1][i].upper() for x in rows) for i in range(3)]
        print(n,j,'lower/upper (time, radial, angular)',*[round(float(t),6) for t in L+U])
        if j==0:
            assert L[0]>-210 and L[1]>-530 and L[2]>60
            assert U[0]<-140 and U[1]<-450 and U[2]<110
        else:assert max(U)<-R('.4')
if __name__=='__main__':
    for n in [100,200]:certify(n)
    print('ell, lower trial / ell^2, upper L at high endpoint / ell^2')
    assert (R.pi()/(R('.000198')))**2*(R('.989')/R('.987'))**2<260000000
    for l in [10000,100000,200000,1000000]:
        lower=60-R(210)/4-R(530)*260000000/(l*l)
        upper=110*R('1.03')-140*4
        print(l,float(lower),float(upper))
        if l>=200000:
            assert lower>4 and upper<-400 and R(l+1)/l/R('.987')**2<R('1.03')
        else:
            assert lower<0
    # Fixed-radius tilt example f in [.05,.07].
    for h in ['.7','.85','.86']:
        k.prepare(R(h))
        print('h, local/mean, angular LL, time LL',h,*[float(x) for x in [k.Tc*k.dens(R(h))/k.T,k.response(2)[0],k.response(0)[0]]])
