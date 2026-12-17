from flint import arb as A,ctx
ctx.prec=128
p=A('0.0086543123993')
c=p/(1-2*p)
v0=A('1.003')
x0=c*(v0**3-1)
l0=x0/(v0**2*(x0+3*v0*(v0-1)))
def geometry(d,l):
    v=1+d
    def root(z,d):
        v,u=1+d,1+d*z
        xb=c*(z*(1+u+u**2)+1+v+v**2)
        return xb*(u*u-l*v*v)+3*(u**3*z-l*v**3)
    # Bracket z(d) by two strict interval signs.
    lo,hi=-.5,1.5
    t=float(d.mid())
    for _ in range(44):
        mid=(lo+hi)/2
        u,vv=1+t*mid,1+t
        f=float(c)*(mid*(1+u+u*u)+1+vv+vv*vv)*(u*u-float(l)*vv**2)+3*(u**3*mid-float(l)*vv**3)
        if f<0: lo=mid
        else: hi=mid
    mid=A(mid)
    dz=abs(root(mid,d)).upper()/(3*(1+mid*d)**2*(1+4*mid*d)).mid()+A('1e-15')
    for _ in range(24):
        lower,upper=mid-dz,mid+dz
        if not 1+d*lower>A('.8'):return None
        if root(lower,d)<0 and root(upper,d)>0:break
        dz*=2
    else:return None
    z=lower.union(upper)
    u=1+z*d
    y=[u,v]
    xb=c*(z*(1+u+u*u)+1+v+v*v)
    load=(1+l)*v*v*d*(xb+3*v)
    t=[xb+3*u*z,xb+3*v]
    x=xb*d
    # Work with Uᵢ = −yᵢ′/d. Jᵢ Uᵢ + Σ Bⱼ Uⱼ =4 tᵢ
    j,k=[6*a-3+2*d*b/a for a,b in zip(y,t)]
    a,b=3*c*u*u,3*c*v*v
    det=j*k+j*b+k*a
    U,V=4*(t[0]*(k+b)-t[1]*b)/det,4*(t[1]*(j+a)-t[0]*a)/det
    D=d*(a*U+b*V)/2-x
    w=[(3+2*D/u)/j,(3+2*D/v)/k]
    L=[3*q/xb for q in t]
    if not all(i>0 for i in [j,k,det,xb,V]+w+L):return None
    return y,w,D,x,L,load
def mats(g):
    y,w,D,x,L,load=g
    K=[3+2*D/a for a in y]
    R=[4*z/(a*a*(b+2*l)) for a,b,l,z in zip(y,K,L,w)]
    o=[a*a*b for a,b in zip(y,R)]
    h=3*c/(4+3*c*sum(a*a*b for a,b in zip(y,o)))
    b=[a*l for a,l in zip(y,L)]
    # C^-1
    C=[r-h*f*f for r,f in zip(R,o)]+[-h*o[0]*o[1]]
    # Diagonal cancellation 2(1+w)/y−2 y L R = 2/y[1+w(κ−2L)/(κ+2L)]
    S1=[2/a*(1+z*(k-2*l)/(k+2*l))+2*h*f*f*t for a,z,k,l,f,t in zip(y,w,K,L,o,b)]+[-sum(b)*C[2]]
    S0=[z*(9+2*D/a*(3-2*l))/(k+2*l)+3*c*a*a-h*(t*f)**2 for a,z,l,k,t,f in zip(y,w,L,K,b,o)]+[3*c*y[0]*y[1]+b[0]*b[1]*C[2]]
    return K,S0,S1,C
def pd(M):return M[0]>0 and M[0]*M[1]-M[2]**2>0
def evalq(m,t):
    _,X,Y,Z=m
    return [a+t*(b+t*c) for a,b,c in zip(X,Y,Z)]
