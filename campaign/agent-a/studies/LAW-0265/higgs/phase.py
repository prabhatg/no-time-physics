from math import pi,sqrt,log,exp
from scipy.integrate import solve_ivp
from flint import arb as A,ctx
import z3 as z
ctx.prec=160
def out(label,*xs):print(label,*('%.9g'%float(x) for x in xs))
M=A('2.435e18');f=(M*A('.938272')).sqrt()
H=A('1555848.307')**2/(A(3).sqrt()*M)
a=A('.002030978105');S=3*H**2*a
goal=A('.000254')
T=A(45000)*5+600000
prod=A(45000)**5*300000**2
def scale(v,u,d,s):
    return (A(v)**27*(A(u)*A(d)*A(s)/prod)**2).root(19)
L=scale('.30','.00216','.00467','.093')
Llo=scale('.20','.0015','.003','.070')
Lhi=scale('.40','.003','.006','.120')
L13=(A('.3')**27/(prod*A('1.27')*A('4.18')*173)**2).root(7)
out('H TdS S L7 Llo Lhi L13',H,H/(2*A.pi()),S,L,Llo,Lhi,L13)
assert Llo>H and Lhi<A('.0015') and L13<H
mu2=A(125)**2/2;v2=A(246)**2
# Effective tachyonic coefficient at the origin ranges over xi = +/-1
for r in [-2,0,1]:
    d=(1+r)*mu2+12*H**2*A(0,1)
    k=r*mu2/f**2
    assert d<0 if r==-2 else d>0
    out('ratio kappa sign v/246 origin_curvature/H2',r,k,1 if d>0 else -1,(d/mu2).sqrt() if d>0 else 0,k*v2*d/(mu2*H**2) if d>0 else 0)
out('critical |kappa|, xi',mu2/f**2,mu2/(12*H**2))
# Z3 after rescaling all positive quantities
x=z.Reals('d q1 q2 q3 q4 u1 u2')
for test,limit,desired in [('all',z.RealVal('.7'),z.unsat),('larger',z.RealVal('.69'),z.sat)]:
    s=z.Solver();s.add(*[z.And(j>0,j<=z.RealVal('.1')) for j in x],sum(x)>limit)
    assert s.check()==desired
    print('sum test',test,s.check())
    if desired==z.sat:print(*[s.model()[j] for j in x])
for LL in (Llo,L,Lhi):
    K=S*f/(LL**3*T)
    xlim=A('.1')*LL*f/(K*300000)
    ru=H**2*f/(LL*600000)
    out('L Kneeded U_Xlimit freezeUbare freezeUfit freezeDpairfit',LL,K,xlim,ru,ru/K,ru/K*300/45)
    for X in [goal,a/4,a]:
        r7=A('.7')*LL**4/(X*S)
        fixed=xlim/X
        out('X, max_matching_fraction_at_C1: arbitrary, universal, mU/L_at_fit',X,r7,fixed,A('.1')/fixed)
        assert r7<1 and fixed<r7
        if LL is Lhi and X is goal:assert fixed*10<1 and r7*10>1
        if X==a/4:assert r7*10<1
    if LL is L:
        assert A(3195)<K<A(3196)
        assert xlim<goal
        out('minimum Lambda for .1 chiral at a, all, fixed', (a*S/A('.7')).root(4),(a*S*3000000/T).root(4))
# 2-loop beta and leading/two-loop mass in conventional log(mu)
def coeff(n):return 11-2*n/3,102-38*n/3
for n in (7,8,9,10,11,12,13):
    b,c=coeff(n)
    out('N b0 b1 alpha_star_or_zero',n,b,c,-4*pi*b/c if c<0 else 0)
def run(x3,cap,xi=False,step=.08,show=False):
    # Start from effective x3 at the Z scale in the cold vacuum, match UV before all seven cold masses
    y=(1/x3,0,0)
    for j,(u,v,n) in enumerate([(91.19,173,5),(173,45000,6),(45000,300000,11),(300000,173,13),(173,4.18,12),(4.18,1.27,11),(1.27,.093,10),(.093,.00467,9),(.00467,.00216,8),(.00216,float(H),7)]):
        if xi and j>=3:u,v,n=300000,float(H),13
        if j==3:y=(y[0],0,0)
        b,c=coeff(n)
        def fct(t,y):
            al=y[0];z=al/(4*pi)
            return (-2*al*z*(b+c*z),-8*z,-8*z-2*(202/3-20*n/9)*z*z)
        def stop(t,y):return cap-y[0]
        stop.terminal=True
        sol=solve_ivp(fct,[log(u),log(v)],y,method='DOP853',events=stop,rtol=1e-11,atol=2e-13,max_step=step)
        assert sol.success
        y=sol.y[:,-1]
        if show:out('segment n,u,v,alpha',n,u,exp(sol.t[-1]),y[0])
        if sol.status==1 or xi and j==3 or j==9:
            return (exp(sol.t[-1]),y[0],exp(y[1]),exp(y[2]))
for xi in (False,True):
    for x in (8.37,8.47,8.57):
        for cap in (.3,.5,1.):
            z1=run(x,cap,xi,show=(cap==1 and x==8.47))
            z2=run(x,cap,xi,.04)
            assert all(abs(i/j-1)<1.e-8 for i,j in zip(z1,z2))
            out('restored x3 cap stop alpha K1 K2',xi,x,cap,*z1)
# priors. Fixed discontinuous phase proxy and scale, alternative gamma windows
K=S*f/(L**3*T);r0=H**2*f/(L*600000)
for w in (A('1.27')/A('.093'),45000/L):
    out('lever gamma_needed K_at_.6',w,K.log()/w.log(),w**A('.6'))
    for p in ('.05','.5','.95'):
        k=w**A(p)
        out('gamma K slope_ratio freezeU chiralXlimit',p,k,k/K,r0/k,A('.1')*L*f/(k*300000))
    for msg,criterion in [('slope_at_least',K),('radius_at_least_stop',r0/goal),('chiral_at_a',A('.1')*L*f/(a*300000))]:
        edge=float(criterion.log()/w.log())
        p=max(0,min(1,edge))
        if msg=='slope_at_least':p=1-p
        out(msg+' conditional, joint',p,p*.5)
# Exploratory cold-subtracted tilt from the same portal. Here xi=0 and V_H lies in A^4
D=mu2*v2/4
pref=4*D/(M*A(6).sqrt()*S)
out('DeltaVEW restored, |Y slope|/S',D,pref)
for t in [-1,1]:
    r=(1-t/pref).sqrt()-1
    k=r*mu2/f**2
    U=k*v2*(1+r)/H**2
    out('Y derivative/S, ratio, kappa, curvature/H2',t,r,k,U)
    assert abs(U)<A('.0081')
    assert (pref*(1-(1+r)**2)).contains(t)
