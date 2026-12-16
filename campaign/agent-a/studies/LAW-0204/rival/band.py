from fractions import Fraction as R
from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
from math import comb
ctx.prec=220
mass=[R(1,2),1,2,4,8]
rows=list(zip(mass,[64,0,84,0,2],[0,64,0,11,0],[R(1,24),0,R(-5,126),0,R(1,3)]))
def ar(x):return x if isinstance(x,A) else A(str(x))
norm=8*A(2).log()/3
M=(norm/(2*A.pi())).sqrt()
def waves(q,split=False):
    q=ar(q)
    if q==0:return A(0),A(0)
    f=h=A(0)
    for x,S,D,p in rows:
        x,p=ar(x),ar(p)
        z=q/(4*x)
        J=(z/(1+z)).sqrt().atanh()/(z*(1+z)).sqrt()
        L=[]
        for j in (1,3,5):
            J=((1+z)*J-1/A(j))/z
            L.append(2*z*J/j)
        g=[x*((1+z)*L[r]-z*L[r+1]-z*2/((2*r+1)*(2*r+3))) for r in (0,1)]
        f+=D*g[0]+(S-2*D)*g[1]
        h+=S*p*g[0]+(D-A(S)/2)*g[1]-S*(p*p+int(split and S==64))*q*L[0]/4
    return f/norm,h/norm
def tick(x,n=16):return int((x*10**n).floor().unique_fmpz())
def point(k,split=False,local=False):
    q=ar(k)**2
    f,h=waves(q,split)
    if local:f-=8*q*q*(q-1/A(4))*(q-1)
    return f,h
def pair(k,split=False,local=False):
    return tuple(v-4*u for u,v in zip(point(k,split,local),point(2*k,split,local)))
def solve(k,split=False,local=False):
    # Scale free slopes by k² and 10^16.
    out=[]
    for outer in (False,True):
        z=Solver()
        a,b=Reals("a b")
        for j in (1,2):
            f,h=point(j*k,split,local)
            u,v=[10**16+tick(w) for w in (f,h)]
            l,r=(1,0) if outer else (0,1)
            xl,xr=u+l+j*j*a,u+r+j*j*a
            yl,yr=v+l+j*j*b,v+r+j*j*b
            z.add(xl>=99*10**14,xr<=101*10**14,yl>=99*10**14,yr<=101*10**14,
                  100*yl>=99*xr,100*yr<=101*xl)
        test=z.check()
        assert test in (sat,unsat)
        out.append(test)
    assert out[0]==out[1]
    print("pair",k,"split",split,"contact",local,*map(tick,pair(k,split,local)),out[0])
    return out[0]
# Independent Taylor certificate over 0 ≤ Q ≤ 9/25. All errors include normalization.
N=24
def mom(r,n):
    m=R(1,2*r+1)
    for j in range(1,n+1):m*=R(2*j,2*j+2*r+1)
    return m
f=[A(0),A(0)]; h=f.copy()
for n in range(2,N+1):
    m0,m1,m2=mom(0,n),mom(1,n),mom(0,n-1)
    u=v=0
    for x,S,D,p in rows:
        c=R((-1)**n,n*(n-1))*x/(4*x)**n
        u+=c*(D*m0+(S-2*D)*m1)
        v+=c*(S*p*m0+(D-R(S,2))*m1-S*p*p*n*m2)
    f.append(ar(u)/norm)
    h.append(ar(v)/norm)
Tmax=ar(R(9,25))
r=Tmax/2
err=225*(8*r**(N+1)+Tmax*r**N/4)/(1-r)/norm
assert err<ar("1e-14")
# Second derivative error for F, H or (1±e)F−H. First omitted index N+1.
assert r*(N+2)/N<ar("0.2")
err2=225*17*(N+1)*N*r**(N+1)/Tmax**2/norm/ar("0.8")
assert err2<ar("1e-9")
def value(c,q):
    s=0
    for b in reversed(c):s=s*q+b
    return s
def derivative(c):return [j*x for j,x in enumerate(c)][1:]
def convex(c):
    d=derivative(derivative(c))
    m=len(d)-1
    low=min(sum(d[j]*Tmax**j*comb(i,j)/comb(m,j) for j in range(i+1)) for i in range(m+1))
    assert low>err2
    return tick(low,8)
def stationary(c,T):
    d=derivative(c)
    if value(d,T)<0:return T
    if d[0]>0:return A(0)
    l=A(0); u=T
    for _ in range(49):
        q=(l+u)/2
        if value(d,q)>0:u=q
        else:l=q
    return (l+u)/2
def lower(c,T):
    q=stationary(c,T)
    m=value(c,q)
    if q>0 and q<T:m-=T*abs(value(derivative(c),q))
    return m
e=ar("0.01")
def margin(K):
    T=ar(K)**2
    F,H=waves(T)
    assert abs(F-value(f,T))<err and abs(H-value(h,T))<err
    a=(e-F)/T
    c=[e,a]+f[2:]
    q=stationary(c,T)
    v,w=waves(q)
    assert abs(v-value(f,q))<err and abs(w-value(h,q))<err
    return e+v+a*q,q
def locate(start,end,gap):
    n=10**9
    l,u=int(n*start),int(n*end)
    while u-l>1:
        p=(u+l)//2
        if gap(R(p,n))>0:l=p
        else:u=p
    l,u=R(l,n),R(u,n)
    assert gap(l)>0 and gap(u)<0
    print("bracket ticks 1e-9",l*n,u*n,"in M ticks (lower,upper)",tick(ar(l)/M,9),tick(ar(u)/M,9)+1)
    return l,u
if __name__=="__main__":
    print("Bernstein lower ticks 1e-8",*(convex(c) for c in [f,h]+[[i*t-v for t,v in zip(f,h)] for i in [1-e,1+e]]))
    print("pair columns k split contact shear and minus-mixed differences in 1e-16 status")
    assert solve(R(1,4))==sat and solve(R(1,2))==unsat
    assert abs(pair(R(1,2))[0]-ar("0.443923313482"))<ar("1e-11")
    print("pair onset")
    l,u=locate(R(1,4),R(1,2),lambda k:5*e-pair(k)[0])
    assert solve(l)==unsat and solve(u)==unsat
    print("MISSED joint feasibility just below shear boundary")
    assert pair(R(3,10))[1]<ar("0.03")
    assert pair(R(3,10))[0]>ar("0.05")
    print("joint pair obstruction")
    def joint(k):
        p,r=pair(k)
        return 5*e+2*e**2+r-(1+e)*p
    jl,ju=locate(R(1,4),R(3,10),joint)
    assert solve(jl)==sat and solve(ju)==unsat
    print("band onset")
    L,U=locate(R(1,2),R(3,5),lambda k:margin(k)[0])
    assert U<2*l
    T=ar(L)**2
    F,H=waves(T)
    a=tick((e-F)/T,14); b=tick((-(e**2)-H)/T,14)+1
    print("witness a b ticks 1e-14",a,b)
    X=[A(1),A(a)/10**14]+f[2:]
    Y=[A(1),A(b)/10**14]+h[2:]
    D=[[i*t-v for t,v in zip(X,Y)] for i in (1+e,1-e)]
    m=[lower(c,T)-(1-e)-err for c in (X,Y)]+[lower(D[0],T)-3*err]
    for q in (A(0),T):
        m.extend([1+e-value(c,q)-err for c in (X,Y)]+[-value(D[1],q)-3*err])
    print("band min slack ticks 1e-18",tick(min(m),18))
    assert min(m)>0
    m,q=margin(U)
    print("infeasibility witness Q ticks 1e-14 and deficit ticks 1e-18",tick(q,14),tick(-m,18))
    assert m<0
    assert solve(R(1,4),split=True)==unsat
    assert pair(R(1,4),split=True)[1]<-5*e
    assert pair(R(1,4),local=True)[0]>5*e
    assert solve(R(1,4),local=True)==unsat
    assert solve(R(1,2),local=True)==unsat
    print("fifth difference 1e-16 on Q=i/5")
    for local in (False,True):
        z=0
        for i,w in enumerate([-1,5,-10,10,-5,1]):
            q=ar(i)/5
            F,_=waves(q)
            if local:F-=8*q*q*(q-1/A(4))*(q-1)
            z+=w*F
        print(local,tick(z))
        assert z<0
