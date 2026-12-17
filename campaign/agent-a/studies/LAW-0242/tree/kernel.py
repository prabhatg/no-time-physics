"""Local shell with non-unit time map.  Reusing LAW-0237/exterior/shell.py.
T is mean load. Primes on the solution are log-visible-radius derivatives.
"""
from flint import arb as R,arb_series as S,ctx
ctx.prec=168
ctx.cap=2
p=R('.0086543123993')
c=p/(1-2*p)
T=R(1000)
a=[R('.50490099'),R('1.03966985')]
A=R(1)
B=R(-1)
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
def H(idx,h):
    return {(i,j):(-1)**int(i>0)*(Q[idx+int(i>0)][0]+(Q[idx+int(i>0)][1]/h if j==1 else 0)) for i in range(4) for j in range(1,4)}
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

# Compressible density and its mass integral, in the taper
e=R(1)/100
x0=1-e
eps=R(1)/1000
def shape(h):return (1+2*h)*(1-h)**2
def dens(h):return (1-eps*(x0+e*h)**2)*shape(h)
def integ(h):
    def term(n):
        from math import comb
        return 3*e*sum(comb(n,i)*x0**(n-i)*e**i*cj*h**(i+j+1)/(i+j+1)
             for i in range(n+1) for j,cj in enumerate([1,0,-3,2]))
    return x0**3-3*eps*x0**5/5+term(2)-eps*term(4)
Tc=1000/integ(R(1))
def mean(h):return Tc*integ(h)/(x0+e*h)**3
def enclose(Tx):
    global T
    T=Tx
    u,v=R('.99051'),R('.99032')
    for _ in range(5):u,v=[x.mid() for x in step(u,v,inv(J(u,v)))]
    # Common box for the full background branch in 999..1017
    ub,vb=R('.99051','0.00006'),R('.99032','0.00006')
    nx,ny=step(u,v,inv(J(ub,vb)))
    assert ub.contains_interior(nx) and vb.contains_interior(ny)
    for _ in range(4):
        nx,ny=step(u,v,inv(J(nx.union(u),ny.union(v))))
    return nx,ny
def prepare(h):
    global T,u,v,du,dv,Q,rate,z,hub
    u,v=enclose(mean(h))
    q=bg(u,v,T)
    Tp=3*(Tc*dens(h)-T)
    du,dv=vec(inv(J(u,v)),[-Tp*(2*q[7]-q[6]),0])
    rate=[R(1),1+du/u-dv/v]
    z=[u+du,v+dv/rate[1]]
    assert min(*z,*rate,q[6],q[7],q[10],q[11])>0
    Q=bg(S([u,du]),S([v,dv]),S([T,Tp]))
    hub=H(2,1+du/u)
    return q[4]
