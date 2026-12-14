"""Algebra after the public forecast. Includes the redshift follow-up."""
from boxes import *
import sympy as s
import re
def emit(label,x,n=9):print(label,box(x).show(n))
P=16*pi*pi
M=511000;rho=Q('2.5e-11')
Ke=M**4/(32*137*pi*pi*pi)
emit('electron one loop reference eV4',3*M**4/(2*P))
emit('electron two loop eV4',Ke)
emit('fixed-pole electron slope / rho at old benchmark',Ke*Q('1.6e-5')/rho)
e,l,j=s.symbols('e l j')
R=2+12*j-6*j*j
assert ((e+4*l)*R+2*l*s.diff(R,j)).subs(j,0)==2*e+32*l
X=10**48;S=10**24
u=Q(S,X)
log=Box(u-u*u/2,u-u*u/2+u**3/3)
C=3*X**2/P*((1+u)**2*log-u-u*u/2)
emit('split color eV4',C)
emit('split color aligned slope / rho',-3*137*Q('1.6e-5')*X*(X+S)*log/(4*pi*rho))
assert C.lo>0
def read(name):
 line=next(t for t in open('roll.log').read().split('cells,iterations')[-1].splitlines() if t.startswith(name+' ['))
 a,b,k=map(int,re.findall(r'\[(-?\d+),(-?\d+)\]e-(\d+)',line)[0])
 return Box(Q(a,10**k),Q(b,10**k))
b=read('beta degrees z=1099')
p=read('P')
emit('offset-immune early ratio (1099-7)/(1099-1)',read('early degrees z=7')/read('early degrees z=1'))
emit('spin splitting over H0 per |C| at speed .001',p/1000,12)
emit('spin Hz per |C| at speed .001 H0=7e-11/y',p*Q('7e-11')/(1000*31557600*2*pi),30)
emit('alternative calibration signed residual nominal errors', (b-Q('.05'))/Q('.12'))
emit('coefficient for 0.07',Q('.07')/b)
emit('maximum rotation degrees per well',Q(90,137)/pi)
emit('today m^2/H0^2',Q('2.1')*(1-(Q('.69991')-read('offset fraction')-read('kinetic'))/Q('.7')))
# kinematic HT commutator illustrated in a chosen cell with V0=H0^-3
H2=rho/(3*Q('.69991')*Q('2.435e27')**2)
emit('conditional uncertainty benchmark (H0^4/2rho)/U',H2*H2/(2*rho*read('T H0/V0')),130)
# rigor of weighted contraction
m=Q('.3'); a=Q('.853')
assert Q('2.1')**2 < (a*Q('4.5'))**2*m and a*a < 3*Q('.25')
assert a*a<(3*Q('.52'))**2*m
assert 2*a/3<Q('.57')
assert (1+a*Q('.285'))**2<(3*Q('.758'))**2*m
assert a*(Q('.285')+Q('.52')*Q('.758'))<Q('.58')
print('weighted contraction < .58')
x,b0,c,k,g,h,r,t,v,u,f,j,o,w=z.Reals('x b0 c k g h r t v u f j o w')
def check(label,goal,*conds,want=z.unsat):
 a=z.SolverFor('QF_NRA')
 a.add(*conds,goal)
 assert a.check()==want
 print(label,want)
check('HT constant leaves force',(x+c)-(b0+c)!=x-b0)
check('one-loop phase removes no curvature',r+x*x*k+c-(r+c)!=x*x*k)
check('offset removal',(x+o)-(b0+o)!=x-b0)
check('single rolling source',(g*x)**2*t**2!=(g*t)**2*x**2)
check('second rolling field inertia control',g*g*x*x*(t*t+u*u)!=g*g*t*t*(x*x+v*v),x==1,t==1,g==1,v==0,u==1,want=z.sat)
check('different plasma offsets',(x+o)-(b0+w)!=x-b0,o!=w,want=z.sat)
check('cosine recurrence', (f*c-j*h)+(f*c+j*h)!=2*c*f)
check('second harmonic rejection', (f*c-j*h)+(f*c+j*h)+2*r*(2*c*c-1)==2*c*(f+r),c==0,r!=0)
check('wind normalization', (g*x)**2*(v*u)**2!=(v*u*x)**2*g**2)
check('dark positive',k<0,k==v*v)
check('reverse handedness',(-g)*x!=-(g*x))
check('null scalar force',x*(t-u)!=0,t==0,u==0)
check('loop offset cannot remove two values',(x+c==0),b0+c==0,x!=b0)
check('branch positive',t<=0,t==v*u,v>0,u>0)
# exact analytic impulse bound for beta in an autonomous well
check('no barrier crossing',k+2*r<=r,k>=0,r>0)
def Z(x):return z.RealVal(str(x))
check('frozen angle screen impossible',x>=Z('.07'),x<=Z(b.hi),x>=Z(b.lo))
check('integer coefficient to central 1sigma needs at least 23',r*x>=Z('.21'),x<=Z(b.hi),x>=Z(b.lo),r>=0,r<=22)
check('stationarity at two-loop term is not generic',j*t+4*j*u+2*u*(12-12*v)==0,v==0,j==2,t!=0,u==0)
check('counterterm can restore stationarity',g*x+t==0,g!=0,x!=0,want=z.sat)
check('kinetic estimate below 0.14 excluded in frozen model',k<=Z('.14'),3*Z('.69991')*k==v*v,v>=Z(p.lo),v<=Z(p.hi))
check('spin-gradient boost transfer',x*g!=c*h,x==c*u,g*u==h)
check('slope survives arbitrary projected trace',x==b0,x==g*u+c,b0==g*v+c,u!=v,g!=0)
check('Cauchy integrated energy inequality',(x*u+v*t)**2>(x*x+v*v)*(u*u+t*t))
check('tomography with energy reconstruction', r*r*t*t!=f*f*v*v,2*r==g*v,2*f==g*t)
check('initial kinetic energy allows winding',k+2*r<=r+j,k>=0,r>0,j>0,want=z.sat)
print('stationary release bound degrees', (Q(45,137)/pi).show(11))
