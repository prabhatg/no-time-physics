"""Sufficient condition for an adverse form value, with no scalar walls."""
from flint import arb as R, ctx
import kernel as k
import sympy as sy
ctx.prec=168
x=sy.Symbol('x')
p=x**2*(1-x)**2
assert [630*sy.integrate(sy.diff(p,x,i)**2,(x,0,1)) for i in range(3)]==[1,12,504]
def radial(h):
    k.prepare(h)
    return k.u*(k.x0+k.e*h)
def vary(h):
    u=radial(h)
    a,z,b=k.a[0],k.z[0],k.u
    vol=a*z*b*b
    g=[a,z,b,b]
    l=[s-1 for s in g]
    d=[1/s-1 for s in g]
    LL=k.H(4,k.rate[0])
    CL=max(abs(k.coeff(l,i,j,1,-1)).upper() for i in range(4) for j in range(i))
    CH=max(abs(k.coeff(d,i,j,0,-2)).upper() for i in range(4) for j in range(i))
    out=[]
    for j in range(3):
        mult=g[j]**2/vol
        leaf=k.direct(l,j,1,-1,LL)
        hub=k.direct(d,j,0,-2,k.hub)+k.dual(d,j,0,-2,k.hub)
        out.append((leaf-3*CL**2)*mult+hub-6*k.c*CH**2)
    assert z>0
    return u,k.e*z,out
def show(key,*row):print(key,*('%.10g'%float(a) for a in row))
def certify(n,restricted=False):
    start=R(60)/100
    stop=R(99)/100
    if restricted:start,stop=R(68)/100,R(90)/100
    u0,u1=map(radial,(start,stop))
    w=u1-u0
    dh=(stop-start)/n
    q=R(0)
    v=R(0)
    t0=R(0)
    for i in range(n):
        h=start+R(2*i+1,1)*dh/2
        u,jac,(D,G,A)=vary(h)
        if restricted: assert A>20, A
        t=(u-u0)/w
        y=t**2*(1-t)**2
        yp=2*t*(1-t)*(1-2*t)
        weight=630*dh*jac/w
        q+=weight*D*y**2
        v+=weight*G*(yp/w-y/u)**2
        t0+=weight*A*y**2/u**2
    show('N width mean time radial angular low high',n,w,q.lower(),q.upper(),v.lower(),v.upper(),t0.lower(),t0.upper())
    for l in [500,1000,1500,2000,2500,3000,4000,5000,10000]:
        L=R(l)*(l+1)
        rate=R(l)/10
        Q=v+q*rate**2+t0*L
        grad=12/w**2+L/u0**2+rate**2
        lap=(R(504).sqrt()/w**2+L/u0**2)**2
        if not restricted and l==2000:
            assert Q>107000000 and grad<5000000 and lap<32000000000000
            if n==512:assert Q>197000000
        if restricted and l==5000:assert Q>10*grad+lap/1000000
        show('l formLower gradCeil lapCeil',l,Q.lower(),grad.upper(),lap.upper())
    return u0,w,q,v,t0
if __name__=='__main__':
    for n in [128,256,512]:
        u0,w,q,v,t0=certify(n)
    print('restricted support')
    certify(512,True)
