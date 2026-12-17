"""Local shell with non-unit time map.  Formulae adapted from LAW-0236/tide.
T is mean load. Primes on the solution are log-visible-radius derivatives.
"""
from flint import arb as R,arb_series as S,ctx
ctx.prec=168
ctx.cap=2
p=R('.0086543123993')
c=p/(1-2*p)
T=R(1000)
import sys
profile='--profile' in sys.argv
if profile:
    a=[R('.50490099'),R('1.03966985')]
    A=R(1)
    B=R(-1)
else:
    a=[R('.5'),R(1)]
    A=R('.25')
    B=R(-4)
C=1-A
E=1-2*A+B
def pot(t,d,A,B): return t+2*d+A*(2*t*d+d*d)+B*t*d*d
def mass(d,A,B):return d+A*d*d+B*d**3/3
def bg(u,v,T):
    b=[u,v]
    H=c*sum(mass(1/y-1,C,E) for y in b)
    P=c*sum(pot(1/q-1,1/y-1,C,E) for q,y in zip(a,b))
    out=[]
    for i,y in enumerate(b):
        t=a[i]-1
        d=y-1
        Z=(0 if i else T)+mass(d,A,B)
        J=1+2*A*d+B*d*d
        W=1+A*(t+d)+B*t*d
        V=pot(t,d,A,B)
        out.append([(2*W-J)*Z+J*(a[i]*y*(H-P)+V)-2*W*y*y*H,Z-V,Z,J,W])
    return [out[0][0],out[1][0],H-P,H,*out[0][1:],*out[1][1:]]
def J(u,v):
    return [[bg(S([u,1-i]),S([v,i]),S([T]))[j][1] for i in range(2)]for j in range(2)]
def inv(m):
    (a,b),(d,e)=m
    q=a*e-b*d
    return [[e/q,-b/q],[-d/q,a/q]]
def vec(M,v): return [sum(i*j for i,j in zip(row,v)) for row in M]
def step(u,v,m):
    s,t=vec(m,bg(u,v,T)[:2])
    return u-s,v-t
u,v=R('.99' if profile else '.75'),R(1)
for _ in range(10):u,v=[x.mid() for x in step(u,v,inv(J(u,v)))]
U,V=u+R(0,R('1e-35')),v+R(0,R('1e-35'))
m=J(U,V)
W=inv(m)
nx,ny=step(u,v,W)
assert U.contains_interior(nx) and V.contains_interior(ny)
u,v=U,V
print('interval Newton shell b_L, b_R',u,v)
q=bg(u,v,T)
F=2*q[7]-q[6]
du,dv=vec(W,[3*T*F,0])
rate=[R(1),1+du/u-dv/v]
z=[u+du,v+dv/rate[1]]
assert min(*z,*rate,q[6],q[7],q[10],q[11])>0
print('radial eigenvalues',*z)
print('J W',q[6],q[7],q[10],q[11])
print('slow and spatial response',q[4]/T,q[5]/T)
Q=bg(S([u,du]),S([v,dv]),S([T,-3*T]))
assert Q[0][1].contains(0) and Q[1][1].contains(0)
def H(idx,h):
    return {(i,j):(-1)**int(i>0)*(Q[idx+int(i>0)][0]+(Q[idx+int(i>0)][1]/h if j==1 else 0)) for i in range(4) for j in range(1,4)}
hub=H(2,1+du/u)
def coeff(l,i,j,A,B):
    if i==j:return 0
    x,y=[l[t] for t in range(4) if t not in (i,j)]
    return 1+A*(x+y)+B*x*y
def direct(l,j,A,B,H):
    return sum(h*(A+B*l[6-i-t-j])/4 for (i,t),h in H.items() if len({i,t,j})==3)
def dual(l,j,A,B,H):
    return -sum(h*coeff(l,i,t,A,B) for (i,t),h in H.items())/(4*(1+l[j]))
def source(l,j,A,B,r,w):
    return [r*coeff(l,i,j,A,B)+w*coeff(l,i,0,A,B) for i in range(4)]+[coeff(l,j,0,A,B)]
def exchange(x,y,r,w):
    return (sum(t*s for t,s in zip(x[:4],y[:4]))-sum(x[:4])*sum(y[:4])/2+2*w*r*x[4]*y[4])/(2*(r+w))
def response(j,w=0):
    D=[]
    for i,b in enumerate([u,v]):
        g=[a[i],z[i],b,b]
        l=[x-1 for x in g]
        d=[1/x-1 for x in g]
        H0=H(4+4*i,rate[i])
        r=g[j]**2
        k=a[i]**2*w
        L=source(l,j,A,B,r,k)
        V=source(d,j,C,E,1,w)
        diag=(exchange(L,L,r,k)+r*direct(l,j,A,B,H0)+k*direct(l,0,A,B,H0))/(a[i]*z[i]*b**2)
        for axis,fac in [(j,1),(0,w)]:
            diag+=fac*(direct(d,axis,C,E,hub)+dual(d,axis,C,E,hub))
        D.append((diag+c*exchange(V,V,1,w),V))
    (s,x),(t,y)=D
    b=c*exchange(x,y,1,w)
    return [s,b,t,s*t-b*b]
rad=response(1)
ang=response(2)
tim=response(0)
for label,row in zip(('radial','angular','time'),(rad,ang,tim)):print(label,'LL LR RR det',*row)
pred=[-(bj*bj*m[i][j]+(3*u*T*F if i+j==0 else 0))/(4*a[i]*bi**3) for i,bi in enumerate((u,v)) for j,bj in enumerate((u,v))]
print('radial flux comparison',*pred)
for x,y in zip(pred,[rad[0],rad[1],rad[1],rad[2]]):
    assert (x-y).contains(0) and abs(x-y)<R('1e-6')
if profile:
    assert rad[0]<-480 and rad[3]>360
    assert ang[0]>240 and ang[3]<-180
    assert tim[0]>0 and tim[3]<0
    assert response(1,10000)[3]>0
else:
    assert rad[0]<-1000 and rad[3]>900
    assert ang[0]>600 and ang[3]<-400
    assert tim[0]>1 and tim[3]<-1
lo,hi=R(0),R(1000000 if profile else 10000)
assert response(1,lo)[3]>0 and response(1,hi)[3]<0
for _ in range(40):
    mid=(lo+hi)/2
    r=response(1,mid)
    if r[3]>0:lo=mid
    elif r[3]<0:hi=mid
    else:raise ArithmeticError
print('radial growing ratio Im omega/q_hub',lo.sqrt(),hi.sqrt())
print('bracket signs',response(1,lo)[3],response(1,hi)[3])
assert response(1,lo)[3]>0 and response(1,hi)[3]<0
# Compare center with the same algebraic constraints and zero mean-density derivatives.
du=dv=R(0)
rate=[R(1),R(1)]
z=[u,v]
Q=bg(S([u]),S([v]),S([T]))
hub=H(2,1)
for j in [0,1]:
    row=response(j)
    print('isotropic center axis LL LR RR det',j,*row)
    if profile:assert row[0]<-480 and row[3]>360
    else:assert row[0]<-1000 and row[3]>950
if profile:
    # Visible areal coordinate x = r/Rstar = x0+e*h in taper
    e=R(1)/100
    x0=1-e
    def dens(h):return 1-3*h**2+2*h**3
    def integ(h):
        return x0**3+3*e*sum(bi*cj*h**(i+j+1)/(i+j+1) for i,bi in enumerate([x0*x0,2*x0*e,e*e]) for j,cj in enumerate([1,0,-3,2]))
    Tc=1000/integ(R(1))
    def mean(h):return Tc*integ(h)/(x0+e*h)**3
    assert mean(R(1)).contains(1000)
    print('compact core mean',Tc)
    def sample(h):
        global T,u,v,du,dv,Q,rate,z,hub
        T=mean(h)
        u,v=R('.99051'),R('.99032')
        for _ in range(5):u,v=[x.mid() for x in step(u,v,inv(J(u,v)))]
        # Inclusion in the common box also covers the isolated solutions.
        broad=(U.mid()+R(0,'0.00006'),V.mid()+R(0,'0.00006'))
        radii=['1e-34'] if h.rad()==0 else ['0.00003','0.00001','0.000005']
        for radius in radii:
            ub,vb=u+R(0,radius),v+R(0,radius)
            assert broad[0].contains_interior(ub) and broad[1].contains_interior(vb)
            W=inv(J(ub,vb))
            nx,ny=step(u,v,W)
            if ub.contains_interior(nx) and vb.contains_interior(ny):break
        else:raise ArithmeticError
        u,v=nx,ny
        q=bg(u,v,T)
        Tp=3*(Tc*dens(h)-T)
        du,dv=vec(inv(J(u,v)),[-Tp*(2*q[7]-q[6]),0])
        rate=[R(1),1+du/u-dv/v]
        z=[u+du,v+dv/rate[1]]
        assert min(*z,*rate,q[6],q[7],q[10],q[11])>0
        Q=bg(S([u,du]),S([v,dv]),S([T,Tp]))
        hub=H(2,1+du/u)
        return [response(j) for j in [0,1,2]]
    # One common interval Jacobian and uniform root inclusion for every T.
    T=R(1008,9)
    Bx,By=U.mid()+R(0,'0.00006'),V.mid()+R(0,'0.00006')
    assert Tc<1017
    px,py=step(U.mid(),V.mid(),inv(J(Bx,By)))
    print('uniform Newton image',px,py)
    assert Bx.contains_interior(px) and By.contains_interior(py)
    for i in range(100):
        sample(R(2*i+1,1)/200)
    print('positive eigenvalues of maps and J W on 100 taper boxes')
    for h0 in [str(i/100) for i in range(101)]+[".999"]:
        tim,rad,ang=sample(R(h0))
        print(h0,'time radial angular determinant',*[float(z[3]) for z in [tim,rad,ang]])
    for i in range(200):
        t,r,s=sample(R(2*i+1,1)/400)
        assert r[0]<0 and r[3]>0,i
        if i<140:assert t[0]<0 and t[3]>0,i
        if i<110:assert s[0]<0 and s[3]>0,i
    print('radial healthy all, temporal healthy through h=.7, angular through .55')
    for j,left,right in [(2,'.55','.7'),(0,'.99','.999')]:
        lo,hi=R(left),R(right)
        for _ in range(22):
            mid=(lo+hi)/2
            val=sample(mid)[j][3]
            if val>0:lo=mid
            elif val<0:hi=mid
            else:raise ArithmeticError
        assert sample(lo)[j][3]>0 and sample(hi)[j][3]<0
        print('sign bracket axis',j,lo,hi)
    t,r,s=sample(R('.7'))
    print('at h=.7',*t,*s)
    print('geometry at h=.7',u,z[0])
    assert t[0]<0 and t[3]>0 and s[3]<0
    lo,hi=R(0),R(10)
    assert response(2,lo)[3]<0 and response(2,hi)[3]>0
    for _ in range(40):
        mid=(lo+hi)/2
        val=response(2,mid)[3]
        if val>0:hi=mid
        elif val<0:lo=mid
        else:raise ArithmeticError
    assert response(2,lo)[3]<0 and response(2,hi)[3]>0
    print('angular growing ratio at h=.7',lo.sqrt(),hi.sqrt())
