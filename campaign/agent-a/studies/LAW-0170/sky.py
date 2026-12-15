"""Fixed-volume de Sitter test. Natural units except displayed instrument rates."""
from flint import ctx,arb as A,acb as C
ctx.prec=500
pi=A.pi()
def show(label,*xs):print(label,*[A(x).str(10) for x in xs])
M=A('2.435e27');h=A('6.582119569e-16');c=A(299792458)
rho=A('2.5e-11')/A('.69991')
H=(rho/3).sqrt()/M/h
x=A('.12911')
def F(u):
 e=(-u).exp()
 return u-A(11)/6+3*e-3*e*e/2+e**3/3
a=A(0);b=A(1)
for _ in range(430):
 m=(a+b)/2
 if 4*pi*F(m)<3*x:a=m
 else:assert 4*pi*F(m)>3*x;b=m
U=a.union(b)
assert U<1
s=1/(3*x.sqrt())
N=x*(M/(h*H))**4
show('U H/s rms xi/rho count',U,H,s,N)
# integral of u^n exp(zu) on [0,U] by parts, including z=0
def J(z,n):
 if z==0:return C(U**(n+1)/(n+1))
 if n==0:return ((z*U).exp()-1)/z
 return (U**n*(z*U).exp()-n*J(z,n-1))/z
def R(z,n=0):
 z=C(z)
 return ((U-A(11)/6)*J(z,n)-J(z,n+1)+sum(d*(-i*U).exp()*J(z+i,n) for i,d in [(1,3),(2,-A(3)/2),(3,A(1)/3)]))/F(U)
def I(w):return R(C(0,w)).real
B=4*R(-4).real
Q=I(0)
assert 0<B<1
rmsA=H**2*s*(4-3*B).sqrt()
show('r integral B rms density, radiation residual, dH/H, dA SI',Q,B,s*B.sqrt(),s*(1-B).sqrt(),s*B.sqrt()/2,rmsA)
assert s*B.sqrt()/2>A('.1')
show('P density perturbation < -1 Gaussian', (1/(2*s*s*B).sqrt()).erfc()/2)
rate=2*H**3*s**2*Q
show('axis Dv(L=1m,AU); Hubble-coherent scale H^3',rate,rate*149597870700**2,H**3)
def ASD(f):
 w=2*pi*f/H
 G=4*(w*w+4)/(w*w+16)
 return (4*s*s*H**3*I(w)*G).sqrt()
wf=2*pi*17845000;wm=2*pi*10000;wz=2*pi*675000
L=A('.376');ke=4*pi/A('780e-9')
def outputs(sig):
 return [L*sig,ke*10*sig,sig/(2*c*c),sig/(wf*(wf-wm)),sig/(2*wz**2),3*sig]
show('rms LPF atom(clock T=1) clock cycl axial squaredSum',*outputs(rmsA))
for f in (A('.001'),A('.003')):
 z=ASD(f)
 vals=outputs(z)
 vals[1]*=((pi*f).sin()/(pi*f))**2
 show('ASD f,A,LPF,atom,clock,cycl,axial,squaredSum',f,z,*vals)
 assert vals[0]<A('1e-15')
show('LPF comparison 3mHz',L*ASD(A('.003'))/A('1.74e-15'))
# Necessary positivity test of the external trace-driven scale factor.
for D in (A(1),A(2)):
 z=C(0,2*pi/D)
 # autocorrelation of (1-cos(2pi t/D))/D on its compact support
 part=D*Q-R(0,1).real+(D*R(z).real-R(z,1).real)/2+3*R(z).imag/(2*z.imag)
 sd=(2*part).sqrt()*s/D
 limit=1+pi**2/(4*D*D)
 tail=(limit/(sd*A(2).sqrt())).erfc()/2
 BE=M**4/(N*rho*sd)
 show('duration,sd,threshold,tail,BE',D,sd,limit,tail,BE)
 assert 0<BE<A('1e-118') and tail>BE
