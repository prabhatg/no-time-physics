from flint import arb as A,ctx
import z3 as Z
ctx.prec=320
pi=A.pi(); B=16*pi*pi
M=A("2.435e18"); f=(M*A(".938272")).sqrt()
v=A(246); h=A(125); G=A('1555848.307'); H2=G**4/(3*M*M)
a=A('.002030978105')
S=3*a*H2; D=h*h*v*v/8
zeta=(1+S*M*A(6).sqrt()/(4*D)).sqrt()-1
K=zeta*h*h/(2*f*f)
m=A("9059.32"); mu=2*K*v*f
def show(k,*vs):
    print(k,*[A(j).str(12) for j in vs])
show('zeta kappa f^2*kappa treeMixingGeV2',zeta,K,K*f*f,mu)
gap=m*m-h*h
split=(gap*gap+4*mu**2).sqrt()
sin2=2*mu**2/(split*(split+gap))
show('mixingMagnitude residue massSquaredShift',sin2.sqrt(),sin2,(split-gap)/2)
assert sin2<A("1.6e-31")
hAA=sin2*h**3/(32*pi*f**2)
w=A('.00407')
br=hAA/(w+hAA)
show('Higgs-AA width BR N95',hAA,br,A('0.05').log()/(1-br).log())
show('range_m Higgs,sigma,phase',A('1.973269804e-16')/h,A('1.973269804e-16')/m,A('1.973269804e-16')/A('3.77e-12'))
show('QGeV dInversePropagator dAfterKineticRemoval')
for u in (0,1,125,250,1000):
    q=A(u)**2
    show('Q',u,mu**2*q/(h*h*(h*h+q)),-mu**2*q*q/(h**4*(h*h+q)))
for t in [240,250,300,1000,m]:
    x=A(t)**2
    if x<=4*h*h:
        show('hh tree cut',t,0)
        continue
    g=2*K*f*(1+3*h*h/(x-h*h))
    im=g*g*(1-4*h*h/x).sqrt()/(32*pi)
    show('hh tree cut',t,im)
gs=im/m
gA=m**3/(32*pi*f**2)
show('sigma AA hh ratio',gA,gs,gs/gA)
l=A(1100); N=A(10000); y=A('.02549897756')
for p in [0,1,2]:
    show('pL GammaL/GammaAA',p,8*p*p*(l/m)**2*(1-4*(l/m)**2)**A('1.5'))
s=y*y*v*v/2
r=(l/N)**2
fac=2*y*y*l*l/B
def leading(p):
    sec=fac*(1+r*r.log()/(1-r))
    tan=p*fac*(1/(1-r)+r*(2-r)*r.log()/(1-r)**2)
    return sec,tan
def poly(x,d):return (x*x-d)*(x-N)-x*s
def root(lo,hi,d):
    lo=A(lo); hi=A(hi)
    sign=1 if poly(lo,d)<0 else -1
    assert poly(lo,d)*sign<0 and poly(hi,d)*sign>0
    for j in range(210):
        mid=(lo+hi)/2
        g=sign*poly(mid,d)
        if g<0:lo=mid
        else:
            assert g>0
            hi=mid
    return lo.union(hi)
def tad(d):
    if d==0:
        roots=[(N+j*(N*N+4*s).sqrt())/2 for j in [-1,1]]
    else:
        roots=[root(*i,d) for i in [(-1200,-1000),(1000,1200),(10000,10001)]]
    F=A(0); Fd=A(0)
    for x in roots:
        L=(x*x/(N*N)).log()
        den=3*x*x-2*N*x-d-s
        xd=(x-N)/den
        F+=x**4*(L-1)/den
        Fd+=x**3*(4*L-2)*xd/den-x**4*(L-1)*((6*x-2*N)*xd-1)/den**2
    return -2*y*y*F/B,-2*y*y*Fd/B
zero=tad(A(0))[0]
cold,slope=tad(l*l)
norm=K*f*f
show('tadpoleGeV2 origin cold',zero,cold)
for p in [1,2]:
    lo,lf=leading(p)
    sec=cold-zero
    tan=p*l*l*slope
    show('leading p sec tan tangentMinusSec unitsTarget',p,lo/norm,lf/norm,(lf-lo)/norm)
    show('broken p sec tan tangentMinusSec totalTangentAtMatchedSec',p,sec/norm,tan/norm,(tan-sec)/norm,1+(tan-sec)/norm)
    assert abs(sec/lo-1)<A('1e-5') and abs(tan/lf-1)<A('1e-5')
    if p==1:assert (tan-sec)/norm<-4 and (tan-sec)/norm>-5
    if p==2:
        assert (tan-sec)/norm>75
        # d(tangent-secant)/dln(mu²) = (p−1)fac for m^2(0)=0.
        show('scaleGeV cancel quadratic mismatch',N*((sec-tan)/(2*fac)).exp())
# Identifiability and rivals in reduced units
u,b,c,j,q=Z.Reals("u b c j q")
def check(label,want,*conditions):
    solver=Z.Solver();solver.add(*conditions)
    answer=solver.check()
    print(label,answer)
    assert str(answer)==want
    if want=='sat':print(*sorted((str(v),str(solver.model()[v])) for v in solver.model().decls()))
check('affine_match','unsat',b+u==1,c+u==1,c-b< -4)
check('square_rival','sat',b+u+j==1,c+u+2*j==1,b==95,c==91-1)
check('constant_vacuum_source','unsat',b>0,c>0,q>0,u==0,u*(b+q)==c*q)
check('two_frequency_kinetic','unsat',b>0,c>0,q>0,u*(b+q)==c,u*(b+2*q)==c)
check('pole_rival','sat',c>0,b>0,u==0,j==c,u+j==c)
def energy(d,on):
    if not on:
        roots=[N] + ([l,l] if d>0 else [])
    elif d==0:
        roots=[(N+j*(N*N+4*s).sqrt())/2 for j in [-1,1]]
    else:
        roots=[root(*i,d) for i in [(-1200,-1000),(1000,1200),(10000,10001)]]
    return -sum(x**4*((x*x/N**2).log()-A('1.5')) for x in roots)/(2*B)
delta=energy(l*l,True)-energy(l*l,False)-energy(A(0),True)+energy(A(0),False)
target=v*v*norm/2
kbare=K*(1-delta/target)
U=kbare*v*v/H2
show('energyTargetGeV4 mixedDelta ratio',target,delta,delta/target)
show('kbare targetRatio U b',kbare,kbare/K,U,A('.01755384599')+U/3)
assert abs(delta/target-(cold-zero)/norm)<A('.0001')
assert U< -A('.74') and kbare/K< -94
