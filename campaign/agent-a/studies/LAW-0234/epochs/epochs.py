from mpmath import mp as m
m.dps=48
p=m.mpf('.0086543123993')
r=1-2*p
c=p/r
v0=m.mpf('1.003')
x0=c*(v0**3-1)
rat=x0/(v0**2*(x0+3*v0*(v0-1)))
M=m.mpf('2.435e27')
hb=m.mpf('6.582119569e-16')
hc=hb*299792458
au=149597870700
H0=m.mpf('67400')*hb/m.mpf('3.0856775814913673e22')
Hls=H0*m.sqrt(m.mpf('.315')*1091**3*(1+m.mpf(1091)/3401))
Hb=m.pi*m.sqrt(m.mpf('10.75')/90)*10**12/M
GW=m.mpf('1.92e-23')
IP=m.mpf('1.01e-24')
def out(*a):print(' '.join(x if isinstance(x,str) else m.nstr(x,8) for x in a))
def state(t,l):
    b=l/(1+t)
    a=t*b
    def hub(u,v):return c*(u**3+v**3-2)
    def eq(u,v):return (u**2*(hub(u,v)+3*u*(u-1))-a,v**2*(hub(u,v)+3*v*(v-1))-b)
    u,v=m.findroot(eq,(1,(1+b/3)**m.mpf('.25')))
    x=hub(u,v)
    assert min(x,u,v)>0 and max(map(abs,eq(u,v)))<m.mpf('1e-33')
    return u,v,x
def calc(t,l):
    u,v,x=state(t,l)
    P=l*t/((1+t)*u*u)
    Q=l/((1+t)*v*v)
    j,k=6*u-3+2*P/u,6*v-3+2*Q/v
    s,h=3*c*u*u/j,3*c*v*v/k
    xp=-4*(s*P+h*Q)/(1+s+h)
    a,b=u+(-4*P-xp)/j,v+(-4*Q-xp)/k
    assert min(a,b,j,k)>0
    C=2+(2+xp/x)*u/a
    def vary(d):
        y,z,X=state(t,l*m.exp(-4*d))
        return d+m.log(y),m.log(X/y**2)
    d=m.mpf('1e-7')
    L,R=vary(-d),vary(d)
    assert abs(C-4-(R[1]-L[1])/(R[0]-L[0]))<m.mpf('1e-9')
    return u,v,x,C,t*(v/u)**4,x/P
def Y(w):return (1+w)*m.exp(-w)
def force(z):
    return (3*p+2*(Y(z)+r*Y(z/m.sqrt(r))))/(4-p)
# GGW and slow-force Yukawa curvature
assert p+m.mpf('.5')+r/2==1
assert abs(m.diff(force,0,2)+4/(4-p))<m.mpf('1e-40')
assert abs(force(0)-1)<m.mpf('1e-40')
gamma=(2+p)/(4-p)
out('rates BBN,LS,H0 [eV]',Hb,Hls,H0)
out('tensor fractions',p,m.mpf('.5'),r/2)
out('mY/m, gamma, INPOP lengths km from hbar and h',m.sqrt(4/(4-p)),gamma,hc/IP/1000,2*m.pi*hc/IP/1000)
cases=[('.5','1.18'),(m.mpf(5)/27,'2.19'),('.03','5.46'),(rat,'10.33'),('.001','35.33'),('.0001','1305.3')]
for t,l in cases:
    t,l=m.mpf(t),m.mpf(l)
    u,v,x,C,ratio,V=calc(t,l)
    inv=u*m.sqrt(3/x)
    out('eL/eR, E/p, yL, yR, H/m, m/H_L',t,l,u,v,m.sqrt(x/3),inv)
    out('C_L, wtot, rhoL/rhoR proper, V, wresidual',C,(1-C)/3,ratio,V,(1-C*V/(V-1))/3)
    for label,rate in [('BBN',Hb),('LS',Hls),('now',H0)]:
        mass=rate*inv
        z=mass*au/hc
        out(label,'m, m/GW, mY/IP, m*AU, force(AU)/force(0)-1, Lambda3',mass,mass/GW,mass*m.sqrt(4/(4-p))/IP,z,force(z)-1,(mass**2*M)**(m.mpf(1)/3))
def signs(t,l):
    u,v,x,C,ratio,V=calc(t,l)
    P=[x+3*y*(y-1) for y in [u,v]]
    D=x*((2*sum(3*c*y**2*e/(6*y-3+2*e/y) for y,e in zip([u,v],P)))/(x*(1+sum(3*c*y**2/(6*y-3+2*e/y) for y,e in zip([u,v],P))))-1)
    K,G,T,A,b,matter=[m.zeros(2) for _ in range(6)]
    W=[(3+2*D/y)/(6*y-3+2*e/y) for y,e in zip([u,v],P)]
    for i,(y,w,e) in enumerate(zip([u,v],W,P)):
        L=3*e/x
        K[i,i]=y**2*(3+2*D/y)/w
        G[i,i]=y**2*w*(3-(4*x-2*D/w)/(3*y))
        T[i,i]=2*(1+w)/y
        A[i,i]=w*(2*L-3)
        b[i,i]=y*L
        matter[i,i]=y*y*L/(2*w)
        for j,z in enumerate([u,v]):
            K[i,j]+=3*c*y*y*z*z
            G[i,j]+=c*y*y*z*z*(2*w+2*W[j]-1)
            A[i,j]-=3*c*y*z
    R=(K/4+matter)**-1
    return [m.eigsy(g,eigvals_only=True)[0] for g in [K,G,b*R*b-A,T-b*R-R*b]]
out('pointwise minimum eigenvalues K,G,S0,S1')
for t,l in cases:
    out(t,*signs(m.mpf(t),m.mpf(l)))
def coincident(v):
    x=c*(v**3-1)
    a=x
    b=v**2*(x+3*v*(v-1))
    return a/b,a+b
def dC(v):
    t,l=coincident(v)
    return m.diff(lambda z:calc(t,l*m.exp(z))[3],0)
v=m.findroot(dC,(1.6,2.1))
t,l=coincident(v)
out('coincident t,load,yR',t,l,v)
out('C,proper ratio,V',*calc(t,l)[3:])
out('signs',*signs(t,l))
out('second derivative in ln load',m.diff(lambda z:calc(t,l*m.exp(z))[3],0,2))
for a in [m.mpf('.5'),m.mpf('2')]:
    z=m.findroot(lambda z:state(t,l*m.exp(-4*z))[0]*m.exp(z)-a,m.log(a))
    load=l*m.exp(-4*z)
    out('relative left scale,load,C,proper ratio,V',a,load,*calc(t,load)[3:])
assert abs(calc(t,l)[5]-1)<m.mpf('1e-40')
assert m.diff(lambda z:calc(t,l*m.exp(z))[3],0,2)<0
assert min(signs(t,l))>0
out('tuned m/H_L, BBN, LS, now',*[rate*m.sqrt(3/(c*(v**3-1))) for rate in [1,Hb,Hls,H0]])
for t,l in cases:
    u,v,x,C,Q,V=calc(m.mpf(t),m.mpf(l))
    out('fixed visible BBN 1 MeV m, m/eV',Hb*m.sqrt(3*V/x)*u)
