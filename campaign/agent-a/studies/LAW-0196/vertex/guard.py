"""Exact real identities and bounds, no dependence on the predictions."""
import z3 as z
from itertools import product
assert __debug__
q = z.Q
def prove(name, claim, *conditions):
    s = z.SolverFor('QF_NRA')
    s.set(timeout=12000)
    s.add(*conditions, z.Not(claim))
    result = s.check()
    assert result == z.unsat, (name, result)
    print('UNSAT', name)

def identity(name, lhs, rhs):
    prove(name, z.simplify(lhs-rhs, som=True)==0)

a,b,c,d,x,y,h,t,w=z.Reals('a b c d x y h t w')
prove('orthogonal orbit', z.And(b==-a,d==-c,a*a+c*c==2,a*a-1>=-1,a*a-1<=1),
      a+b+c+d==0,a+b-c-d==0,a*a+b*b+c*c+d*d==4)
prove('only block permutations survive',z.And(z.Or(x==a,x==-a),z.Or(y==c,y==-c)),
      a*a+c*c==2,x*x+y*y==2,x*x==a*a)
def powers(p,t,x):
    return p**4+6*p*p*t*t*x+t**4*x*x

identity('pair sum fourth', ((c+t*a)**4+(c-t*a)**4)/2,powers(c,t,a*a))
identity('pair sum second', ((c+t*a)**2+(c-t*a)**2)/2,c*c+t*t*a*a)
C,D=1+h/2,1-h/2
U,V=(1+h/4)**2,(1-h/4)**2
mA,mP=1+h*h/16,1+5*h*h/4
identity('axial separation',U-V,h)
identity('axial mean',(U+V)/2,mA)
identity('planar mean',(C*C+h*h*(1+x)+D*D+h*h*(1-x))/2,mP)
def B(x):return (powers(C,h,1+x)+powers(D,h,1-x))/2
def mixed(x):return (U*(C*C+h*h*(1+x))+V*(D*D+h*h*(1-x)))/2
identity('planar difference',B(y)-B(x), h*h*(y-x)*(6*h+h*h*(x+y)))
prove('strict planar separation', 6*h+h*h*(x+y)>0, x>=-1,y>x,y<=1,h>0,h<3)
identity('mixed difference', mixed(x)-mixed(0), h**3*x/2)
identity('swap loss', ((C+h*a)**2-(C-h*a)**2)**2/4,4*C*C*h*h*a*a)
# r = (B(24/25)-B(0))/(4*C²*h²*(49/25))
num=q(24,25)*(6*h+h*h*q(24,25))
den=4*C*C*q(49,25)
band=[h>q(585,1000),h<q(586,1000)]
prove('nontrivial stochastic rival',z.And(num>0,num<den),*band)
# Rows are initial tags. Joint masses T have row and column sums 1/4.
T=[[z.Real('mass_%d%d'%(i,j)) for j in range(4)] for i in range(4)]
I=range(4)
pairs=list(product(I,I))
cross=[(i,j) for i,j in pairs if i//2!=j//2]
mass=sum(T[i][j] for i,j in cross)
stoch=[s>=0 for r in T for s in r]+[sum(r)==q(1,4) for r in T+list(zip(*T))]
def axial(i):return 1 if i<2 else 0
prove('cross masses equal',2*sum(T[i][j] for i,j in cross if i<2)==mass,*stoch)
# A = V+h*1_{upper}, common mean cancels. AA deficit coefficient.
prove('axial deficit', q(1,2)-sum(T[i][j]*axial(i)*axial(j) for i,j in pairs)==mass/2,*stoch)
prove('all off-block cells vanish',z.And(*[T[i][j]==0 for i,j in cross]),*stoch,mass==0)
# AP - stable AP = h sum_ij T_ij (1_{upper i} - 1_{upper j}) Y_j.
# Bounding each sign separately uses equal cross masses.
prove('one mixed cell',z.And(a*b>=0,a*b<=a*q(451,100)),a>=0,b>=0,b<=q(451,100))
prove('planar range', (1+h*c/2+h*a)**2<q(451,100), *band, c>=-1,c<=1,a*a<=2)
prove('radical band',z.And(*band),h<2,(2-h)**2==2)
prove('normalization bands', z.And(mA<q(1022,1000),mP<q(143,100)),*band)
tol=q(1,100000)
prove('cross mass from AA',t<q(62,1000000),*band,t>=0,t*h*h<=2*q(1022,1000)**2*tol)
# x = absolute discrepancy in orbit parameter
prove('one per mille parameter bound',x<q(1,1000),*band,t>=0,t<q(62,1000000),x>=0,
      h**3*x<=2*q(1022,1000)*q(143,100)*tol+h*q(451,100)*t)
# Retain reflected time ordering in the two-line Fourier sum.
identity('forward + backward - origin',
    (1-y)+(1-x)-(1-x)*(1-y),1-x*y)
# Stress with arbitrary transverse piece and contact
prove('free stress Ward', (a+b)*(x+y)-(b-a)*(d+c)==2*(a*d-b*c),x==d-c,y==0)
# If both probe choices are known in advance, keep AA, swap on PP, and
# retain the tag with probability 1/(1+h*z) on a mixed pair, else redraw.
r=q(24,25)
identity('future-aware mixed spoof',mixed(r)-mA*mP,(1+h*r)*(mixed(0)-mA*mP))
prove('spoof is a mixture', 1+h*r>1,*band)
# Verify all Gram coefficients in an arbitrary common bilinear response.
i,j,k,l,m,n=z.Reals('i j k l m n')
u=[1,1,-1,-1]
v=[a,-a,b,-b]
prove('common quadratic response',
      sum(i+j*U+k*V+l*U*U+m*U*V+n*V*V for U,V in zip(u,v))==4*(i+l+n),a*a+b*b==2)
rho=x*x+y*y+w*w
dot=x*a+y*b+w*c
identity('transverse improvement',sum(r*(rho*p-r*dot) for p,r in zip((a,b,c),(x,y,w))),0)
# Extra observable: fourth derivative of -cos along odd compact pullbacks.
# w = first phase derivative, t = third phase derivative, j = source.
# Retain powers up to j^4 and check the discarded polynomial explicitly.
phase=w*j+t*j**3/6
poly=-1+phase**2/2-phase**4/24
identity('quartic jet including contact',poly,
         -1+w*w*j**2/2+(4*w*t-w**4)*j**4/24+
         t*t*j**6/72-(4*(w*j)**3*(t*j**3/6)+6*(w*j)**2*(t*j**3/6)**2+
                       4*(w*j)*(t*j**3/6)**3+(t*j**3/6)**4)/24)
V=[a,-a,b,-b]
X=[1+h*ui/2+h*vi for ui,vi in zip(u,V)]
identity('compact cubic contact cancels',
         sum(xi*(c*ui+d*vi) for xi,ui,vi in zip(X,u,V)),
         2*h*c+2*h*d*(a*a+b*b))
identity('quartic closed walk sum',sum(xi**4 for xi in X),
         2*(powers(C,h,a*a)+powers(D,h,b*b)))
# n=1 pair of paths around an xz fine plaquette
identity('paired path coefficient',q(3*4,162)*q(2,64),q(1,432))
prove('rival fourth separation', B(r)-B(0)>q(6,5), *band)
prove('per-corner fourth witness',4*x*y>q(1,1500),x>q(6,5),y>=q(1,6912))
# Bound all tails by an eventually geometric series with n^3 growth.
prove('tail ratio beyond a positive mass cutoff',
      (1+x)**3*(1-y)<=1-y/2, y>0,y<1,x>0,14*x<=y)
prove('full first trace lower bound', (41-26*x)/324>q(13,1000),x*x==2,x>0)
prove('fourth density separation', 4*x*y>q(3,100)*d,x>q(6,5),y>q(13,1000),0<d,d<2)
# Nonlinear source extension beyond the fixed ansatz, one box at a time.
prove('cubic correction on real plane',x*(2*x*x+y*y+y*y)==2*x,x*x+y*y==1)
identity('four-copy common contact coefficient',
         sum(4*w*xi*12*l*(2*h)**3*w for xi in X),192*l*(2*h)**3*w*w)
# x = B4 difference, y = S4, d = S2. Invert a strictly positive coefficient.
prove('one fourth reading can be imitated',
      z.And(48*(2*h)**3*d>0,-4*x*y+192*l*(2*h)**3*d==0),
      h>0,d>0,48*(2*h)**3*d*l==x*y)
