"""Weak hydrostatic solution and local plane response audit."""
import kernel as k
from kernel import R
import sympy as s
import z3 as z

x,h,t=s.symbols('x h t')
e=s.Rational(1,100)
eps=s.Rational(1,1000)
X=1-e+e*h
f=(1-eps*X**2)*(1+2*h)*(1-h)**2
assert s.expand(-s.diff(f,h)/e-2*eps*X*(1+2*h)*(1-h)**2-(1-eps*X**2)*6*h*(1-h)/e)==0
I=(1-e)**3-3*eps*(1-e)**5/5+3*e*s.integrate(X**2*f,(h,0,t))
assert s.expand(s.diff(I,t)-3*e*(X**2*f).subs(h,t))==0
def rat(t):return R(int(t.p))/int(t.q)
assert k.Tc.overlaps(rat(1000/I.subs(t,1)))
assert k.Tc<1017 and k.Tc>1000
print("exact compressible mass, Tc",k.Tc)
print("surface mean",k.mean(R(1)))
ub,vb=k.enclose(R(1008,9))
F=k.bg(ub,vb,k.T)[4]
print("uniform Q, u, v",F,ub,vb)
assert F>998 and F<1020
mu=R(1)/100000
print("uniform P/rho ceiling",mu**2*1020/4)
print("uniform cs2 ceiling",mu**2*1020/(4*k.eps))
assert mu**2*1020/(4*k.eps)<1
# Local pressure by monotone integral bounds and interval Q over each subrange
def pressure(n):
    result=R(0)
    for i in range(n):
        hl=R(7)/10+R(3)*i/(10*n)
        hr=R(7)/10+R(3)*(i+1)/(10*n)
        u,v=k.enclose(k.mean(hl).union(k.mean(hr)))
        q=k.bg(u,v,k.T)[4]
        area=s.integrate(X*f,h) if i==0 else area
        result+=q*rat(e*(area.subs(h,s.Rational(7*n+3*(i+1),10*n))-area.subs(h,s.Rational(7*n+3*i,10*n))))
    return 3*k.Tc*mu**2*result/2
P0,P=pressure(12),pressure(48)
print("pressure intervals",P0,P)
assert P.overlaps(P0) and P>0 and P.rad()<P0.rad()
L=R(7)/10
force=k.prepare(L)
xL=1-k.e+k.e*L
rho=3*k.Tc*k.dens(L)
cs2=mu**2*force*xL*k.dens(L)/(2*rat(-s.diff(f,h).subs(h,s.Rational(7,10))/e))
print("local x, mean, density",xL,k.T,rho)
print("P/rho, cs2, cs",P/rho,cs2,cs2.sqrt())
assert 0<cs2<1 and rho+P<700
jeans=mu*(rho/(2*cs2)).sqrt()
print("Newtonian Jeans wave number times radius",jeans)
scale=k.dens(L)/rat(-s.diff(f,h).subs(h,s.Rational(7,10))/e)
for qr in [10,10**6]:
    print("q_hub R, q_L/q_Jeans, q_L H_rho",qr,qr*k.u/jeans,qr*k.u*scale)
assert 10*k.u<jeans and 10**6*k.u/jeans>1000
# Local conserved fluid in the presence of h_ab, with q_L=1
r,C,d,v,z0,z1,tr=s.symbols('r C d v z0 z1 tr')
continuity=r*(d+tr/2)+s.I*v
euler=r*(v+z1)+s.I*(C*d-z0/2)
sol=s.solve([continuity,euler],[d,v])
assert s.cancel((r**2+C)*sol[d]-(z0/2+s.I*r*z1-r**2*tr/2))==0
assert s.cancel(sol[v]-s.I*r*(sol[d]+tr/2))==0
print("Euler and continuity transfer exact")
def test(name,*e,want=z.unsat):
    sol=z.SolverFor('QF_NRA')
    sol.add(*e)
    result=sol.check()
    print(name,result)
    assert result==want
f1,p1,g1,cs,r,c,d,v,aa,bb,cc,V=z.Reals('f1 p1 g1 cs r c d v aa bb cc V')
test('constant density with hydrostatic barotrope',f1==0,g1>0,p1==-g1,cs>0,p1==cs*f1)
test('decreasing density repairs force',f1==-2,g1==1,p1==-g1,cs>0,cs<1,p1==cs*f1,want=z.sat)
test('growing susceptibility',3*r>=1,5*r<=2,c>=0,
     2*d*(r*r+c)<=1+2*r+3*r*r,d>9)
test('velocity susceptibility',5*r<=2,r>=0,d<=9,2*v<=r*(2*d+3),5*v>21)
test('oscillatory sound pole',r>0,3*r==1,r*r==c,c>0,c<1,want=z.sat)
test('cold static singularity',r==0,c==0,(r*r+c)*d==1)
# Robust determinant signs, even nonsymmetric corrections
for sign in [1,-1]:
    test('endpoint correction sign '+str(sign), sign*aa>3.5,cc<-.5,
         bb>=-.51,bb<=.51,V>=-.51,V<=.51,sign*(aa*cc-bb*V)>=0)
# Parent angular determinant and explicit error budget
lo,hi=R(68)/100,R(72)/100
for end,sgn in [(lo,1),(hi,-1)]:
    A,B,C,det=k.response(2,end**2)
    print("angular endpoint, LL, LR, RR, det",end,A,B,C,det)
    assert sgn*A>4 and abs(B)<R('.01') and C<-1
g=k.a[0]
rg=lo.union(hi)*g/k.u
assert rg>R(1)/3 and rg<R(2)/5
D=g*k.z[0]*k.u**2
p2=k.u**2
omega2=lo.union(hi)**2*g**2
J=k.source([g-1,k.z[0]-1,k.u-1,k.u-1],2,k.A,k.B,p2,omega2)
assert max(*map(abs,J[:4]),abs(J[4])*(p2*omega2).sqrt())<2
assert p2+omega2>1 and D>R('.48')
# Component norm: |2 trace reverse|<=6, |fluid covariant stress|<=10*(rho+P)
qR=10**6
feedback=6*10*(rho+P)*(mu/qR)**2
hchange=12*feedback/(1-feedback)
cost=16*2*hchange/(2*D)
print("growth ratio on L, det map",rg,D)
print("fluid iteration norm, h correction, scalar LL budget",feedback,hchange,cost)
assert cost<R('1e-14')
for i in range(36):
    mid=(lo+hi)/2
    A,B,C,det=k.response(2,mid**2)
    if det<0:lo=mid
    elif det>0:hi=mid
    else:raise ArithmeticError
for end,sgn in [(lo,1),(hi,-1)]:
    A,B,C,det=k.response(2,end**2)
    assert sgn*det < -abs(C)*cost
print('pole bracket including bounded LL fluid feedback',lo,hi)
# Pure gauge h_ab = d_a xi_b + d_b xi_a at frozen proper density
r,T,X=s.symbols("r T X")
pure=s.cancel((2*r*T)/2+s.I*r*(r*X+s.I*T)-r*r*(2*s.I*X)/2)
assert pure==0
assert s.cancel(r*T-s.I*r*r*X)!=0
print("pure gauge density exact zero, omission of shift fails")
# frozen unit scalar, τ=i t so Q0=−Γ yields positive Euclidean off diagonal J
rate=lo.union(hi)*g
r=rate/k.u
jj=k.source([g-1,k.z[0]-1,k.u-1,k.u-1],2,k.A,k.B,p2,rate**2)
prefac=-2/(p2+rate**2)
hE=[prefac*(ji-sum(jj[:4])/2) for ji in jj[:4]]
mix=prefac*jj[4]*rate*k.u
tt=-hE[0]
tr=sum(hE[1:])
def delta(shift):return (tt/2-r*shift-r**2*tr/2)/(r*r+cs2)
d=delta(mix)
v=r*(d+tr/2)
print("dimensionless delta and v/i, ignoring shift",d,v,delta(0))
print("feedback errors in delta and v/i bounded by",9*hchange,R(21)/5*hchange)
assert abs(d)>9*hchange and abs(v)>R(21)/5*hchange
