"""All energy units GeV. Exact models and interval arithmetic for conditional stresses."""
from flint import arb as A,ctx
import z3 as z
ctx.prec=192
M=A('2.435e18')
f=(M*A('.938272')).sqrt()
H2=A(1555850)**4/(3*M**2)
T=A('2.0071e-15')
tree=A('.052662')
U=A(300000)
Q=A(45000)
D=Q
B=16*A.pi()**2
yd=D/f
yu=U/f
yq=Q/f
test=A('.002')
L7=lambda l,uds: (A(l)**27*(uds/(Q**5*U**2))**2).root(19)
central=L7('.30',A('.00216')*A('.00467')*A('.093'))
high=L7('.40',A('.003')*A('.006')*A('.12'))
def show(tag,*args):
    print(tag,*[x.str(12) for x in args])
def y(m,h):
    return (m*m-h*h).sqrt()/f
def cost(hu,hq):
    return 12*(2*(hu*y(U,hu))**2+4*(hq*y(Q,hq))**2)/(B*H2)
def run(label,formula,goal=z.unsat):
    s=z.Solver()
    s.set(timeout=5000)
    s.add(*formula)
    v=s.check()
    print(label,v)
    assert v==goal
    if v==z.sat:print(' ',sorted((str(k),str(s.model()[k])) for k in s.model().decls()))
a,b,h,n,p,q,r=z.Reals('a b h n p q r')
# Matrix columns (a+i b,-h), (h,a-i b).
# Act on the general input (n+i p,q+i r), testing both polarizations.
c1=a*n-b*p+h*q
c2=b*n+a*p+h*r
d1=-h*n+a*q+b*r
d2=-h*p+a*r-b*q
run('norms',[z.simplify(c1*c1+c2*c2+d1*d1+d2*d2 != (a*a+b*b+h*h)*(n*n+p*p+q*q+r*r),som=True)])
# A general real off-diagonal (h,g) preserves degeneracy for nonzero yPhi only at g=-h.
g=z.Real('g')
run('orthogonal',[a*a+b*b>0,a*h+g*a==0,-b*h-g*b==0,g!=-h])
run('residual_sign',[p>0,q>0,a>0,b>0,n>0,p<=a,q<=a,a<n*(2*b+4*h),h>0,n*(2*b*q+4*h*p)<=p*q])
run('diag_violation',[n>0,p>0,q>0,n*(p+q)<p*q,p*a*a+q*b*b<n*(a+b)**2])
run('sign_trial',[n>0,p>0,q>0,n*(p+q)>p*q,a==q,b==p,p*a*a+q*b*b<n*(a+b)**2],z.sat)
run('weighted_AMGM',[a>0,b>0,a*a+2*b*b<3*r*r,a*b*b>=r*r*r,r>0])
run('small_h_global',[p>=0,p<=z.Q(1,2),p*(1-p)<p/2])
run('trade',[p>=0,p<=1,q>=0,q<=1,z.Implies(p<=.5,z.Implies(q<=.5,n>=.14)),z.Implies(z.Or(p>.5,q>.5),r>=10000),n<=.052662,r<=.052662])
print('calibration')
show('L7 central upper',central,high)
h=A('9e-7')
u=y(U,h)
v=y(Q,h)
def angular(x):
    su=(h*h+(u*x)**2).sqrt()
    sq=(h*h+(v*x)**2).sqrt()
    stability=x*yd*(2/su+4/sq+1/central)
    force=1-x*(2*u*u/su+4*v*v/sq)/yd
    show('x SU SQ angle_cost force_ratio',x,su,sq,stability,force)
    return force
assert (h*h+(u*test)**2).sqrt()<central/10
assert test*yd*(6/h+1/central)<1
assert angular(test)<0
assert angular(A('.002030978105')/2)<0
assert angular(A('.002030978105')/4)<0
assert angular(A('.0003'))>0
assert angular(A('.0004'))<0
sigma=T/yd
show('light h, U, central slope/target, rescaled curvature X,Y',h,cost(h,h),central**3/sigma,sigma*(2*u*u+4*v*v)/(h*H2),sigma*(2*u*u+4*v*v+yd**2*(6+h/central))/(h*H2))
# Even in the best light box, the relaxed U,Q contribution reverses force at the test displacement.
show('required h_eff for forward force',test*(2*yu**2+4*yq**2)*A('.99')/yd)
assert test*(2*yu**2+4*yq**2)*A('.99')/yd>high/10
assert high**3*10/sigma<A('.001')
print('heavy matches')
for label,k,l7 in [('central',1,central),('box',10,high)]:
    l1=(sigma/k).root(3)
    hg=(l1**31/l7**19).root(12)
    hu=hg*(Q/U).root(3)**2
    hq=hg*(U/Q).root(3)
    assert hu>10*l1 and hq>10*l1
    val=cost(hu,hq)
    g=(yu*yq*yq).root(3)
    lo=12*6*g**2*hg**2/(B*H2)
    show(label+' L1 hg hu hq U lower(half) lower(.99) Kcrit_at_99pct',l1,hg,hu,hq,val,lo/2,lo*A('.99'),k*((lo*A('.99')/tree)**18).root(31))
    assert lo/2>A('.14') and val>tree
    if label=='box':assert val<1
    # Test CP aligned through |X|=.002 in a 1-flavor toy with chi_A=L1^4.
    show('negative D angular load and relaxed Y/H² in singlet toy',sigma*yd*test/l1**4,T**2/(l1**4*H2))
    assert sigma*yd*test/l1**4<1
for m,k in [(U,2),(Q,4)]:
    # One pair block integrated out, the other in the chiral gas.
    hr=(l1**(19+2*k)/high**19).root(2*k)
    floor=12*k*(m/f*hr)**2/(2*B*H2)
    show('partial decoupling heavy count, gap min, U floor',A(k),hr,floor)
    assert floor>A('.14')
r=A('.01')
contrast=(1-r)*(1-r).log()+(1+r)*(1+r).log()
for m,k in [(U,2),(Q,4)]:
    V=192*2*A('.797')**4*yd**2*k*(m*m/2)*contrast/(4*B**3*H2)
    show('bare dominated lower bound V',m,V)
    assert V>10000
delta=A('.003')
chi=A('.0755')**4
logA=4*3*(2*U**4+5*Q**4)*f*delta/(B*(f+delta)**2)
show('delta, QCD angle derivative, breaking/chi, log radial slope/target',delta,f/(f+delta),logA/chi,12*delta**3*(2*U**4+5*Q**4)/(B*(f+delta)**4*T))
assert logA/chi>A('7e13')
