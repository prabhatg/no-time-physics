import sympy as S
from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
ctx.prec=160
s,c=S.symbols('s c')
p1=S.Matrix([1,s,0,c]);p2=S.Matrix([1,-s,0,-c])
k1=S.Matrix([1,0,0,1]);k2=S.Matrix([1,0,0,-1]);eta=S.diag(1,-1,-1,-1)
def v(p,k,e):return S.Matrix([S.Matrix.hstack(p,k,e,S.eye(4)[:,j]).det() for j in range(4)])
for x in [1,2]:
    for y in [1,2]:
        def diagram(p,q,t):
            return S.factor((v(p,k1,S.eye(4)[:,x]).T*eta*v(q,k2,S.eye(4)[:,y]))[0].subs(s*s,1-c*c)/t)
        a=diagram(p1,p2,2*(c-1));b=diagram(p2,p1,-2*(c+1))
        assert S.factor(a+b)=={(1,1):-1,(2,2):-3}.get((x,y),0)
        print('pol',x,y,a,b,S.factor(a+b))
r,j=S.symbols('r j',real=True)
assert S.expand((r-1)**2+(r-3)**2+2*j*j-2*(r-2)**2-2*j*j)==2
z,w,b=S.symbols('z w b',positive=True)
# Fiber Gram determinant of J=ubar slash(p1) v and scalar S.
jj=z**2*(1-b**2*c**2)/2
ss=2*z*b**2
js=2*w*z*b*c
assert S.factor(jj-(js**2/ss).subs(w*w,z*(1-b*b)/4)-z**2*(1-c**2)/2)==0
assert S.integrate(8*c*c*(1-c*c),(c,-1,1))==S.Rational(32,15)
print('scalar response projected away')
M=A('2.435e18');G=A('1555848.307');p=A('9059.32')/2
pi=A.pi();f=(A('.938272')*M).sqrt();al=A('.06');d=al/(2*pi*f)
m=A(1100);ma=A('3.72875e-12');ga=A('5.74e-13')
def show(tag,*vals):print(tag,*[A(a).str(10) for a in vals])
show('p f d y',p,f,d,m/f)
# Per incoming particle. Uniform individual shell centers, random directions.
qg=5*d**4*p*p/(12*pi)
lf=(1-2*m*m/p**2)**A('1.5')*(m/f)**4/(30*pi*p*p)
ag=6*al*d*d/24
aq=al*d*d/6*(2*A(3).log()-A('.75'))
show('cross sections vavg gauge Lfloor ag aq',qg,lf,ag,aq)
for e,h in [('1','1'),('.5','1'),('.5','.01')]:
    e,h=A(e),A(h)
    rho=e*G**4;H=(rho/3).sqrt()/M;n=rho*h/p
    show('linear_rms_theta', (rho*h).sqrt()/(p*f))
    phase=6*pi*pi*n/(2*p)**3
    rate=lambda sigma:n*sigma/H
    A1,B1=rate(ag),rate(aq)
    growth=((A1**2+8*A1*B1).sqrt()-A1)/2
    capL=8*(2*p)**3/(6*pi*pi*n)
    capG=16/phase
    show('e h H phase Gamma_gg/H Gamma_Lfloor/H',e,h,H,phase,rate(qg),rate(lf))
    show('ag aq eigenvalue/H time_to_count_factor_1e4_H',A1,B1,growth,A(10000).log()/growth)
    show('cap_L ratio capG_f1 ratio capL_over_rate_H unitDecay/H',capL,capG,capL/rate(lf),ma**4*ga**2/(64*pi*p*H))
    if h>A('.5') and e<A('.9'):
        assert rate(lf)>A('1.91e-7') and capL/rate(lf)<A('.002')
        assert rate(qg)<A('7e-12') and growth>900
        assert 2*p<30000
        for g in [A('106.75'),A('187.25')]:
            T=(30*rho/(pi*pi*g)).root(4)
            dilution=(2*pi*pi/45)*g*T**3
            show('g T_eq Y_if_all_conserved min_late_visible_F',g,T,n/dilution,1/(1+A('.226')*7/43*(g/A('10.75')).root(3)))
            need=A('.00151')*A('4.4e-10')/ma
            l=A(0);u=A('.1')
            for _ in range(80):
                mid=(l+u)/2
                Ymid=mid*n/dilution/(1-mid)**A('.75')
                if Ymid<need:l=mid
                else:
                    assert Ymid>need
                    u=mid
            show('fraction_at_.151percent',l.union(u))
            for r0 in [A('.01'),A('.05'),A('.10')]:
                Tvis=T*(1-r0).root(4)
                entropy=2*pi*pi/45*g*Tvis**3
                Y=r0*n/entropy
                pnu=p/Tvis*(A('10.75')/g).root(3)
                Tnr=ma*A('1e9')/pnu
                ratio=A('.18')/Tnr
                show('p/Tnu Tnr_eV w_at_Tnu=.18eV',pnu,Tnr,ratio**2/(3*(1+ratio**2)))
                show('r remnant Y relativistic_DeltaN cold_proxy',r0,Y,A(43)/7*(A('10.75')/g).root(3)*r0/(1-r0),Y*ma/A('4.4e-10'))
# Exact reduced checks
def test(name,exp,*args):
    sl=Solver()
    sl.add(*args)
    assert sl.check()==exp
    print(name,exp)
x,y,z,u,v,w,g=Reals('x y z u v w g')
sq=x*x+y*y+z*z+2*(u*u+v*v+w*w)
test('isotropic_minimum',unsat,x+y+z==1,3*sq<1)
test('rest_upper',unsat,x+y+z==1,u*u<=x*y,v*v<=y*z,w*w<=x*z,sq>1)
test('same_pressure_different_seed',sat,x==1,y==0,z==0,u==0,v==0,w==0,g==1,1+sq-2*g*g==0)
test('pure_scalar_interference',unsat,(x-1)**2+(x-3)**2+2*y*y<2)
