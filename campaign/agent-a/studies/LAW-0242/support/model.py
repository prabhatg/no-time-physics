"""Elastic support for the homogeneous conformal radar and count test."""
import mpmath as mp
import sympy as sy
import z3
mp.mp.dps=72
M=mp.mpf
B=M(1)/3
def row(label,*args):
    print(label,*[mp.nstr(M(a),10) for a in args])
def check(label,*cs,want=z3.unsat):
    s=z3.SolverFor('QF_NRA')
    s.add(*cs)
    val=s.check()
    print(label,val)
    assert val==want
C,b,r,s,d,v,t,p=z3.Reals('C b r s d v t p')
check('passive support',C>0,C<=1,b>=0,16*C*r==-5*(C+2+6*b),16*r>-15)
check('two matched supports',C>0,16*C*r==-5*(C+2),16*C*s==-5*(C+4),16*(2*r-s)!=-5)
check('one percent criterion violated',C>0,16*C*r==-5*(C+2),16*C*s==-5*(C+4+2*d),200*d>C,16*(2*r-s)+5<=z3.Q(1,20))
check('same static width and different motion',C==z3.Q(1,4),v==z3.Q(1,8),16*C*r==-5*(C+4),16*v*s==-5*(v+2),r==s,want=z3.sat)
check('thinning rival',s>0,p>0,p<=1,v>0,v<=1,s!=1,p==s*v,want=z3.sat)
x,a,b,z=sy.symbols('x a b z', real=True)
X=-sy.sin(z*x)/(z*(sy.cos(z)-b*z*sy.sin(z)))
assert sy.simplify(sy.diff(X,x,2)+z**2*X)==0
assert X.subs(x,0)==0
assert sy.simplify((sy.diff(X,x)-b*z**2*X).subs(x,1)+1)==0
Y=sy.sin(a*z)/(a*z)+X.subs(x,1)
p=sy.series(Y,z,0,6).removeO().expand()
assert sy.expand(p.coeff(z,2)+a*a/6+b+sy.Rational(1,3))==0
assert sy.expand(p.coeff(z,4)-a**4/120+sy.Rational(2,15)+2*b/3+b**2)==0
print('series for 2 Y0 - Y1/3',sy.expand(2*p.subs(b,0)-p.subs(b,sy.Rational(1,3))))
def N(w):
    return 4*(12/w**2-24*(1-mp.cos(w))/w**4-mp.sinc(w))
def Y(c,z,b):
    return mp.sinc(c*z)-mp.sin(z)/(z*(mp.cos(z)-b*z*mp.sin(z)))
def ratio(c,z,d=0):
    return (2*Y(c,z,0)-Y(c,z,B*(1+d)))/N(c*z)
def passflag(v):return int(abs(v*16/5+1)<M('.01'))
print('c z w countSlope R0 Rloaded Rcombined pass Rmis pass')
for c in map(M,('1','.5','.1','.00001')):
    for z in map(M,('.01','.1','.5','1.4','2')):
        n=N(c*z)
        y=ratio(c,z)
        ym=ratio(c,z,M('1e-4'))
        row('case',c,z,c*z,n,Y(c,z,0)/n,Y(c,z,B)/n,y,passflag(y),ym,passflag(ym))
# Independent centered-mass discretization of the rod and proper-time evaluation
def fd(z,b,n):
    h=M(1)/n
    u,v=M(0),h
    for i in range(1,n):
        u,v=v,(2-(z*h)**2)*v-u
    return -v/((v-u)/h-z**2*(h/2+b)*v)
def travel(c,z,A):
    w=c*z
    def rt(e):
        # mirror at the crest by symmetry. Numerically integrate both null legs
        t=1+e*A
        return mp.quad(lambda u:1+e*mp.cos(w*u),[-t,0,t])/2
    e=M('1e-7')
    return (rt(e)-rt(-e))/(2*e)
c=M('.5')
for z in map(M,('.01','.1','.5')):
    for b in [M(0),B]:
        errors=[abs(travel(c,z,fd(z,b,n))-Y(c,z,b)) for n in (128,256)]
        row('FD absolute errors z b n128 n256',z,b,*errors)
        assert max(errors)<M('1e-5') and errors[1]<errors[0]/3
# Separate withheld time and distance in the linear model
w=M('.25')
amp=M('1e-4')
unknown=w*3/2
def sky(T):return T**4*(1+amp*N(T))
observed=sky(unknown)
inferred=(sky(w)/w**4-1)/N(w)
f=lambda T:T**4*(1+inferred*N(T))-observed
hold=mp.findroot(f,w*1.45)
assert abs(hold-unknown)<M('1e-35')
row('holdout time nominal flat corrected',unknown,observed**M('.25'),hold)
rival=c/mp.sqrt(2)
row('same leading, arm at w=.25, loaded and light rival',Y(c,w/c,B),Y(rival,w/rival,0))
assert abs(Y(c,w/c,B)-Y(rival,w/rival,0))>M('1e-4')
# In the dark benchmark mT=.25 at the horizon budget
R,m,Mpl=M('3.332911873e-10'),M('.02'),M('2.435e27')
amp0=mp.sqrt(M('9.7125e-12')/(3*Mpl**2*m**2))
n=2*mp.pi/3*R*(w/m)**4
row('nominal count, P empty, cold count SNR and cold loaded fractional return',n,mp.exp(-n),amp0*N(w)*mp.sqrt(n),amp0*Y(c,w/c,B))
# Analytical bounds on what a weak displacement could require
for z in [M('.01'),M('.5')]:
    C=M('1e-5')
    row('slow c=1e-5 z, L(m), 1pct asymptotic max mass miscal, required sound crossing seconds',z,z*C/m*M('1.973269804593025e-7'),C*C/200,z/m*M('6.582119569e-16'))
# Finite causal onset. t in inverse m, c=.5, z=1, w=.5, no prior support wave.
def onset(t):
    u=t+2
    if u<=0:return M(0)
    if u>=1:return M(1)
    return u**3*(10-15*u+6*u**2)
integral=mp.quad(lambda t:mp.cos(t)*onset(t),[-2,-1,0])
y1=mp.sinc(M('.5'))-integral
row('same gated geometry, unloaded finite vs steady Y',y1,Y(M('.5'),M(1),M(0)))
assert abs(y1-Y(M('.5'),M(1),M(0)))>M('.1')
