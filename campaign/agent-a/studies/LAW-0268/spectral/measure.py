from flint import arb as A, ctx
ctx.prec=240
pi=A.pi()
G=A('1555848.307')
M=A('2.435e18')
f=(A('.938272')*M).sqrt()
m=A(32).sqrt()*G**2/f
H=G**2/(A(3).sqrt()*M)
x=A('.0755')**2/(f*m)
r=A('.1496283575')
g=A(10); L=A(100); d=A('.0001')
C=g*L*L/(L+d)
hc=A('6.62607015e-34')*299792458*A('1e-3')/(2*pi*A('1.602176634e-19'))
def show(n,*a):print(n,*[A(t).str(12) for t in a])
def inv(z):
    b=(z+d*d).sqrt()
    return 1+z+C-g*L*L/(L+b)
def slope(z):
    b=(z+d*d).sqrt()
    return 1+g*L*L/(2*b*(L+b)**2)
show('m x contact mGap inverseSlopeAt0',m,x,C,d*m,slope(0))
floor=1-d*d+C-g*L
assert floor>0
# y = s/x², sign above light tree mass and monotonicity exclude more roots
def norm(y):return 1-y-r*r/inv(-x*x*y)
l,h=A(0),A(1)
for j in range(175):
    mid=(l+h)/2
    if norm(mid)>0:l=mid
    else:
        assert norm(mid)<0
        h=mid
y=l.union(h)
z=-x*x*y
Z=1/(1+r*r*x*x*slope(z)/inv(z)**2)
R=Z*r*r*x*x/inv(z)**2
show('thresholdFloor y deltaY mass_meV range_um 1-Z Zradial',floor,y,y-(1-r*r),x*m*y.sqrt()*A('1e12'),hc/(x*m*y.sqrt()),1-Z,R)
assert 1-Z<A('3e-28') and y<1-r*r
# How much would a relative error in the contact move the local light range?
show('contact deficit stability ceiling abs fraction',(1-r*r)/C)
# response at spacelike |p|=x*m
show('static shift radial at spacelike x',inv(x*x)-1-x*x)
# Gapless angular fractional width near peak in small x approximation
show('gapless angular relative width',g*r*r*x/(1-r*r).sqrt())
# z=-1-i0. imaginary part of propagator and band stress
def rg(t):
    s=t*t
    b=(s-d*d).sqrt()
    X=1-s+C-g*L**3/(L*L+b*b)-r*r*x*x/(x*x-s)
    Y=g*L*L*b/(L*L+b*b)
    return Y/(X*X+Y*Y)/pi
for w in ['.05','.1','.2','.5','1','1.5','2','10','50']:
    t=A(w)
    show('frequency rho 2omegaRho',t,rg(t),2*t*rg(t))
def band(l,h,n):
    width=(h-l)/n
    # upper/lower Riemann enclosures of radial spectral mass
    v=A(0)
    for i in range(n):
        t=(l+i*width).union(l+(i+1)*width)
        v+=2*t*rg(t)*width
    return v
B=band(A('.5'),A('1.5'),8192)
show('band',B)
assert B<A('.065')
# stability of the nonlinear active trajectory
t=A('.3'); v=(1-(1-A('.99')**4)**2).sqrt()/4
eps=g*L-C+g*L*d*t
a=(100-A(6000).sqrt())/2;b=100-a
K=(b*(-a*t).exp()-a*(-b*t).exp())/(b-a)
J=(b*(1-(-a*t).exp())/a-a*(1-(-b*t).exp())/b)/(b-a)
dv=(A('.025')+eps*t/4)/10
vmin=v*K-dv
vmax=v*K+dv
umin=A('.99')+J*v-t*dv
umax=A('.99')+J*v+t*dv
e=1-16*vmax**2-(1-umax**4)**2
show('eps dv v_lo hi u_lo hi bath_min',eps,dv,vmin,vmax,umin,umax,e)
assert vmin>0 and umin>1 and umax<A('1.02') and e>A('.99')
assert A('1.02')**3*(A('1.02')**4-1)/4<A('.025')
# universal contact and heavy weight constraint under same active conditions
alpha=(A('.05').sqrt()/4+t*A('.055'))/v
cap=(alpha+1)/(1+(A('1.5')*t).cos())
amin=alpha.acos()**2/t**2-1
show('maximum K bandWeight contactFloor',alpha,cap,amin)
assert cap<A('.68') and amin>16
show('homogeneous quadratic pressure bound over H^-1 in Minkowski',H/(m*x*y.sqrt()),H/(m*d))
# Finite discretization, global quadratic matter history with the light field retained
U=A(2000000); spacing=A('.01')
tail=2*g*L**2/(pi*U)
mis=eps+tail+C*t*t*spacing**2/8
v0=(1/A(16)-A('.01')**2).sqrt()
# Same nonlinear strip and the quadratic surrogate, allowing small FRW work
res=A('.025')+mis*t/4
loss=6*t*H/m
for k in [v0,v]:
    p=k*K-res/10
    q=k*K+res/10
    ul=A('.99')+J*k-t*res/10
    uh=A('.99')+J*k+t*res/10
    Amax=(t/4)**2*x*x+2*r*x*(uh-1)*t/4
    Adot=t*(x*x*t/4+r*x*A('.02'))
    e=1-16*q*q-(1-uh**4)**2-16*(Amax+Adot**2)-loss
    show('finite kernel error, vmin, uLo, uHi, EbathMin',mis,p,ul,uh,e)
    assert p>0 and ul>1 and uh<A('1.02') and e>A('.99')
assert A('.02')+r*x*t/4+3*H/(4*m)*(1+t*C.sqrt())<A('.025')
assert A('1.02')**3*(A('1.02')**4-1)/4+3*H/(4*m)*(1+t*(g*L).sqrt())<A('.025')
# A finite Hamiltonian with one light pole and all other frequencies at least d/2.
I=slope(0)-1
lb=1-(d/2)**2*(1+4*I/3)
assert lb>A('.9998')
Zr=(r*x/lb)**2
light=16*Zr*(v0**2+A('.01')**2*x**2*(1+4*I/3)**2)
show('modes, highest mass, tail, radial floor, light energy',U/spacing,m*(U+d),tail,lb,light)
assert light<A('4e-33')
j=H/(m*d/2)
for N in [A('6.14021'),A('6.14024')]:
    drift=4*(1+3*j/2).log()+9*j*N/4
    lo=(1-light)*(-3*N-drift).exp()
    hi=light+(-3*N+drift).exp()
    show('N drift lower upper, extra',N,drift,lo,hi,N-A(10**8).log()/4)
    if N<A('6.14022'):assert lo>A('1e-8')
    else:assert hi<A('1e-8')
# Analytic continuation in w = sqrt(z+d²). Full mixed denominator of degree five.
def poly(w):
    z=w*w-d*d
    return ((1+z+C)*(L+w)-g*L*L)*(x*x+z)-r*r*x*x*(L+w)
for l,h in [(-100,-50),(-50,-1),(-1,-.01),(-.001,0),(0,.001)]:
    l,h=A(str(l)),A(str(h))
    assert poly(l)*poly(h)<0
    for j in range(135):
        mid=(l+h)/2
        if poly(l)*poly(mid)<0:h=mid
        else:
            assert poly(mid)*poly(h)<0
            l=mid
    root=l.union(h)
    z=root**2-d**2
    if root < -d:
        show('second sheet w, relaxation rate',root,z.sqrt())
    else:
        show('near-light w, frequency',root,(-z).sqrt())
