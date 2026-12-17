"""Exact one-loop projections. Decimal inputs are conventions, not observations."""
from flint import arb as A, ctx
from fractions import Fraction as F
from z3 import Reals, Solver, unsat, sat, RealVal
ctx.prec=170
p=2*A.pi()
mz=A('91.19')
def show(label,*v):
    print(label,*(x.str(11) if isinstance(x,A) else x for x in v))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def ball(f):
    f=F(f)
    return A(f.numerator)/f.denominator
def vec(l):return tuple(map(F,l.split()))
def z(f):return RealVal(str(f))
# SM additions Q,U,D,L,E,H',higgsinos,wino,gluino. First five include all families.
d=list(map(vec,['1/10 3/2 1','4/5 0 1/2','1/5 0 1/2','3/10 1/2 0','3/5 0 0','1/10 1/6 0','2/5 2/3 0','0 4/3 0','0 0 2']))
b=vec('87/10 23/6 0')
full=tuple(a+sum(c) for a,c in zip(b,zip(*d)))
assert full==vec('56/5 8 4')
extra=list(map(vec,['2/5 0 1','16/5 0 2','2/5 6 4','3/5 1 0']))
lag=[(A(v)/mz).log() for v in [100000,100000,30000,1100]]
q=[ball(x)+dot(lag,map(ball,e))/p for x,e in zip(vec('59 2957/100 847/100'),zip(*extra))]
show('q',*q)
def coeff(w):return [dot(w,m) for m in d]
def vals(w):
    v=list(map(ball,w))
    return dot(v,q),dot(map(abs,v),map(ball,vec('1/20 1/20 1/10')))
def pos(a):return sum(t for t in a if t>0)
def neg(a):return sum(t for t in a if t<0)
w=vec('115/146 -261/146 1')
assert dot(w,b)==0 and sum(w)==0
k=coeff(w)
G,E=vals(w)
assert sum(k)<0 and G-E>1.91
show('gap H error robust ksum kplus',G,E,G-E,str(sum(k)),str(pos(k)))
for g in [G,G-E]:
    show('spread_inf',((g-ball('1/4'))*p/ball(pos(k))).exp())
def cut(w,eps=False,low=0):
    assert dot(w,full)==0 and w[2]>=0 and w[0]+w[1]>=0
    a=coeff(w)
    y,err=vals(w)
    bound=(p*(ball(sum(w)*5)-y-(err if eps else 0))-ball(neg(a))*low)/ball(pos(a))
    return mz*bound.exp()
v=vec('-10 12 4')
weak=vec('-5 7 0')
assert coeff(v)==[21,-6,0,3,-6,1,4,16,8]
for a in (v,weak):
    print('weights',*map(str,coeff(a)))
    show('max_partner nominal robust low1100 low100000',cut(a),cut(a,True),cut(a,False,lag[3]),cut(a,False,lag[0]))
# Constructive solutions. s_i=t-u_i >=0. t=ln(mu/mz).
def check(s):
    B=list(map(ball,b))
    r=[x-dot(s,map(ball,c))/p for x,c in zip(q,zip(*d))]
    t=(r[0]-r[1])*p/(B[0]-B[1])
    mu=mz*t.exp()
    x=[u-t*a/p for u,a in zip(r,B)]
    assert x[0].overlaps(x[1]) and abs(x[2]-x[0])<ball('1/4') and min(x)>5
    assert A('1e31')<mu**2 and mu<A('2.435e18') and min(t-j for j in s)>0
    show('mu x gap',mu,x[0],x[2]-x[0])
    show('MSSM masses',*(mz*(t-j).exp() for j in s))
# Avoid equality at the gap boundary. Compare minimal splitting and exact crossing.
for target in ['.249999','0']:
    g=(G-A(target))*p/ball(pos(k))
    check([g if j>0 else A(0) for j in k])
# Sharp maximum-mass infimum. Force equal x_i=5+eps; U,E at low; D free.
# Solve 3x3 using Arb, unknowns t, Umax, uD (u_i=ln(M_i/mz)).
from flint import arb_mat
for low in [A('.0000001'),lag[3],lag[0]]:
    rhs=[];M=[]
    for i,c in enumerate(zip(*d)):
        cold=c[1]+c[4]; hot=sum(c)-cold-c[2]
        rhs.append([p*(A('5.0000001')-q[i])-low*ball(cold)])
        M.append([-ball(full[i]),ball(hot),ball(c[2])])
    sol=arb_mat(M).solve(arb_mat(rhs))
    t,h,u=[sol[j,0] for j in range(3)]
    assert low<u<h<t and 1<mz*h.exp()/cut(v,False,low)<A('1.000001')
    check([t-a for a in [h,low,u,h,low,h,h,h,h]])
# Rational Z3 implications with arbitrary integrated lags; no decimal approximation.
T,H,S,Y=Reals('T H S Y')
r=Reals('r0 r1 r2 r3 r4 r5 r6 r7 r8')
def query(label,expected,*args):
    a=Solver();a.add(*args)
    assert a.check()==expected
    print(label,expected)
for label,a in [('all',v),('weak',weak)]:
    c=coeff(a)
    query(label,unsat,*[i<=H for i in r],*[i>=S for i in r],
          dot(map(z,c),r)>Y,z(pos(c))*H+z(neg(c))*S<=Y)
query('common',unsat,T>=0,H>0,H-z(sum(k))*T<=0)
query('spread',unsat,*[i>=S for i in r],*[i<=S+H for i in r],S>=0,dot(map(z,k),r)>z(pos(k))*H)
query('split',sat,*[i>=0 for i in r],*[i<=1 for i in r],dot(map(z,k),r)==z(pos(k)))
# Restrict the gauginos only.  w x=12 x3+4 Delta >59.
wg=vec('-10 6 16')
assert dot(wg,b)==-64 and coeff(wg)==[24,0,6,0,-6,0,0,8,32]
tm=(A('2.435e18')/mz).log()
Y0,Yerr=vals(wg)
def gaugino(err,low):
    return mz*((p*(59-Y0-err)-30*tm+6*low)/40).exp()
show('max_wino_gluino nominal robust low1100',gaugino(0,0),gaugino(Yerr,0),gaugino(0,lag[3]))
query('gaugino',unsat,S>=0,T>=H,*[i>=0 for i in r],r[4]<=T-S,
      r[7]>=T-H,r[8]>=T-H,64*T-dot(map(z,coeff(wg)),r)>30*T+40*H-6*S)
# Approach the gaugino lower bound from the physical side.
tt=tm-A('1e-7')
xx=[A('5.25'),A('5.25'),A('5.0000001')]
for lo in (A('1e-7'),lag[3]):
    mat=[];rhs=[]
    for i,c in enumerate(zip(*d)):
        mat.append(list(map(ball,[c[1],c[6],c[7]+c[8]])))
        rhs.append([p*(q[i]-xx[i])-ball(b[i])*tt-ball(c[4])*(tt-lo)])
    sol=arb_mat(mat).solve(arb_mat(rhs))
    U,Hf,W=[sol[j,0] for j in range(3)]
    assert 0<U<tt-lo and 0<Hf<tt-lo and 0<W<tt-lo
    assert 1<mz*(tt-W).exp()/gaugino(0,lo)<A('1.000001')
    check([A(0),U,A(0),A(0),tt-lo,A(0),Hf,W,W])
