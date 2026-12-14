"""Universal discriminant and exceptional strata for a nonzero odd linear coefficient."""
import sympy as s
import z3
p,c,z,w=s.symbols('p c z w')
F=z**4+2*p*z**2+54*z+c
der=F.diff(z)
disc=s.discriminant(F,z)
print('discriminant',disc)
assert disc==s.resultant(F,der,z)
assert disc==256*c**3-512*p*p*c*c+288*p*54**2*c-27*54**4+256*p**4*c-32*54**2*p**3
assert s.expand(F-z*der/2)==c-z**4+27*z
point={p:-w*w-27/(2*w),c:w**4-27*w,z:w}
for g in (F,der,disc):assert s.cancel(g.xreplace(point))==0
print('second derivative',s.factor(der.diff(z).xreplace(point)))
assert s.cancel(der.diff(z).xreplace(point)-2*(4*w**3-27)/w)==0
assert der.diff(z,2).subs(z,w)==24*w
print('critical cubic discriminant',s.discriminant(der/4,z))
print('univariate exceptional resultant',s.factor(s.resultant(disc,disc.diff(c),c)))
assert s.expand(disc.subs({c:0,p:0}))/3**7==-104976
def check(label,expected,*eqs):
 q=z3.SolverFor('QF_NRA')
 q.set(timeout=15000)
 q.add(*eqs)
 result=q.check()
 print(label,result)
 assert result==expected
P,C,Z,B,N,Q=z3.Reals('p c z B N q')
a=Z**4+2*P*Z**2+54*Z+C
b=4*Z**3+4*P*Z+54
check('origin multiple root',z3.unsat,a==0,b==0,P==0,C==0)
check('unfixed constant',z3.sat,a==0,b==0,P==0)
check('critical root zero',z3.unsat,b==0,Z==0)
check('double formula',z3.unsat,a==0,b==0,C!=Z**4-27*Z)
check('triple formula',z3.unsat,a==0,b==0,12*Z**2+4*P==0,4*Z**3!=27)
check('triple example in coefficient space',z3.sat,a==0,b==0,12*Z**2+4*P==0)
check('fourfold root',z3.unsat,b==0,12*Z**2+4*P==0,24*Z==0)
r=[-273*B+222*N+1614*Q==0,37*B-18*N-116*Q==0]
check('transverse elimination',z3.unsat,*r,z3.Or(B!=-Q,2*N!=-17*Q))
check('shape test',z3.unsat,*r,-31*B+24*N+239*Q==0,Q!=0)
check('omit shape row',z3.sat,*r,Q!=0)

# Pull back the discriminant to the actual charts.
t=s.Symbol('t')
def reduce_t(h):return s.rem(s.expand(h),t**3-s.Rational(27,4),t)
assert reduce_t(disc.subs(p,-3*t*t)-256*(c+3*t**4)**2*(c-24*t**4))==0
assert reduce_t(F.subs({p:-3*t**2,c:-3*t**4})-(z-t)**3*(z+3*t))==0
assert reduce_t(F.subs({p:-3*t**2,c:24*t**4})-(z+2*t)**2*(z*z-4*t*z+6*t*t))==0
for title,pp,cc in [('double',-s.Rational(29,2),-26),('triple',-3*t*t,-3*t**4),('other double',-3*t*t,24*t**4)]:
    # x=y=r=u8=1, k=u6=0. Nonzero v is required.
    A=18*pp/23
    vcube=reduce_t(27*(pp**2-cc-16*A-6)/8)
    assert s.gcd(vcube,t**3-s.Rational(27,4))==1
    assert reduce_t(pp**2-16*A-8*vcube/27-6-cc)==0
    assert reduce_t(disc.subs({p:pp,c:cc}))==0
    print(title,'Wv',A,'v^3',vcube,'direct projection',reduce_t(-8*vcube/27))
R,V=z3.Reals('R V')
check('mass domain',z3.unsat,R!=0,V!=0,R*V**3==0)
check('closed chart xy nonzero',z3.unsat,R*V**3==0,z3.Implies(R==0,V==0),V!=0)
check('remove r=0 protection',z3.sat,R*V**3==0,V!=0)
check('remove v=0 protection',z3.sat,R*V**3==0,z3.Implies(R==0,V==0))
A,V=z3.Reals('A V')
check('scalar false positive',z3.sat,b==0,a==0,Z==1,18*P==23*A,
      27*(C-P**2+16*A+6)==-8*V**3,V!=0)
