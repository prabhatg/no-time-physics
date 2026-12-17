from mpmath import mp
import z3
from flint import arb,ctx
from fractions import Fraction
def say(*v):print(*[mp.nstr(x,14) if isinstance(x,mp.mpf) else x for x in v])
def spin(S,F,V=12):
    return (S,F,V,S+F-4*V,Fraction(S+3*F+12*V,120),Fraction(2*S+11*F+124*V,720))
mp.dps=60
ctx.prec=175
M=mp.mpf('2.435e18')
Z=mp.mpf('91.1876')
L=mp.log(M/Z)/(2*mp.pi)
R=24*mp.pi
B=[mp.mpf(41)/6,-mp.mpf(19)/6,mp.mpf(-7)]
T=list(map(mp.mpf,['98.4','29.6','8.5']))
say('L, W, required bY',L,R,T[0]/L)
say('SM alphas inverse',*[b*L for b in B])
say('SM spin',*spin(4,45))
say('25 neutral chiral spin',*spin(54,70))
# One SM family in units six Y. Nonabelian chirality signs checked separately.
def anomaly(q,u,d,l,e):
    n=(q,u,d,l,e)
    return [2*q+u+d,3*q+l]+[sum(m*y**p for m,y in zip((6,3,3,2,1),n)) for p in [1,3]]
sm=anomaly(1,-4,2,-3,6)
print('SM mixed color, weak, gravity and cubic',sm)
assert sm==[0]*4
for y in (1,2,3):
    assert all((6*y)**p+(-6*y)**p==0 for p in (1,3))
# Rigorously enclose both constants for the integer screen.
la=(arb('2.435e18')/arb('91.1876')).log()/(2*arb.pi())
wa=24*arb.pi()
assert arb('6.01980')<la<arb('6.01981')
assert arb('75.39822')<wa<arb('75.39823')
print('Z3',z3.get_version_string())
def test(name,result,*conds):
    s=z3.SolverFor("QF_LIA")
    s.set(timeout=10000)
    s.add(*conds)
    r=s.check()
    print(name,r)
    assert result==r
    if r==z3.sat:print('witness',*[s.model().eval(x) for x in (W,D1,D2,D3,C1,C2,C3,S,F)])
W,D1,D2,D3,C1,C2,C3,S,F=z3.Ints('W D1 D2 D3 C1 C2 C3 S F')
def lo(w):return 100000*w*100>=7539822*99
def hi(w):return 100000*w*100<=7539823*101
p=[D1,D2,D3,C1,C2,C3]
b6=41+8*(D1+4*D2+9*D3)+2*(C1+4*C2+9*C3)
family=[x>=0 for x in p+[S,F]]+[W==1+2*sum(p)+S+F,lo(W),hi(W)]
def yband(d):return [601981*b6*d>=9840*6*1000*(d-1),601980*b6*d<=9840*6*1000*(d+1)]
test('exact W',z3.unsat,100000*W>=7539822,100000*W<=7539823)
test('W other',z3.unsat,lo(W),hi(W),W!=75,W!=76)
test('Y precision one per mille',z3.unsat,*family,*yband(1000))
test('Y other one percent',z3.unsat,*family,*yband(100),b6!=99)
test('Dirac only',z3.unsat,*family,*yband(100),C1+C2+C3==0)
for i,(pd,ns,nf) in enumerate([([1,1,0,0,0,1],46,23),([0,1,0,0,1,1],44,25)]):
    test('near '+str(i),z3.sat,*family,*yband(100),S==ns,F==nf,*[x==n for x,n in zip(p,pd)])
    by=(41+8*sum(n*y*y for n,y in zip(pd[:3],[1,2,3]))+2*sum(n*y*y for n,y in zip(pd[3:],[1,2,3])))/mp.mpf(6)
    sp=spin(4+2*sum(pd[3:])+ns,45+2*sum(pd[:3])+nf)
    say('near spin / bY / Y / W,Y percent',*sp,by,by*L,100*(sp[3]/R-1),100*(by*L/T[0]-1))
    assert abs(sp[3]/R-1)<.01 and abs(by*L/T[0]-1)<.01
# Each colored Weyl triplet costs three W, complex triplet six. X counts
# three times the hidden screening contribution if half-integral scalars
# allowed via twice X. Use a relaxation 9*Delta_b <= W-1 directly.
test('fundamental color one percent',z3.unsat,hi(W),601981*(W-1-63)*100>=850000*9*99)
def heat(m):
    x=(m/M)**2/(4*mp.pi)
    return mp.exp(-x)-x*mp.e1(x)
def fit():
    inc=[mp.mpf(32)/3,mp.mpf(28)/3,mp.mpf(10)]
    cost=[4,21,40]
    masses=[]
    for label,b,t,db in zip(['Y','weak','color'],B,T,inc):
        m=M*mp.exp(-2*mp.pi*(t-b*L)/db)
        g=lambda u:b*L+db*mp.log(M/u)/(2*mp.pi)
        say(label,'delta b,m GeV,inverse,deleted,m/2,2m',db,m,g(m),b*L,g(m/2),g(2*m))
        assert Z<m<M and b+db>0 and abs(g(m)-t)<1e-8
        masses.append(m)
    W0=1+sum(n*heat(m) for n,m in zip(cost,masses))
    l,h=Z,M
    for i in range(140):
        u=(l+h)/2
        if W0+10*heat(u)>R:l=u
        else:h=u
    Wfit=W0+10*heat(u)
    say('neutral mass GeV, ratio, W',u,u/M,Wfit)
    assert Z<u<M and abs(Wfit-R)<1e-8
    for s in [10,0]:say('full UV inventory',*spin(4+s,45+sum(cost)+10-s))
    return u
a=fit()
mp.dps=45
b=fit()
assert abs(a/b-1)<1e-30
