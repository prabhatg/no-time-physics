"""SMT cross-checks and exact calibration feasibility."""
import z3 as z

def exclude(title,*conditions):
    s=z.Solver()
    s.add(*conditions)
    assert s.check()==z.unsat
    print(title,'unsat')

# Rayleigh witness on any extremal eigenvector of X-Y with X,Y PSD.
u,v,e=z.Reals('u v e')
exclude('square root error',u>=0,v>=0,e>=0,(u-v)*(u+v)<=e,
        (u-v)*(u+v)>=-e,(u-v)**2>e)
# Applied to one term of the polarized weighted-sum decomposition.
x,y,a,b,w=z.Reals('x y a b w')
exclude('polarized deviation',w*(x-a)*(y-b)+w*a*b+w*(x-a)*b+w*(y-b)*a!=w*x*y)
# Stronger noise obstruction. If X and Y=X+N with N PSD are
# both positive, Tr Y conjugate(Y) includes positive cross terms.
p,q,r,t=z.Reals('p q r t')
exclude('independent positive noise recovery',p>0,q>=0,r>=0,t>=0,p+q+r+t==0)
# Exact powered inequalities. f is the d-th power of the moving / stationary
# time calibration after an arbitrary change of the energy reference.
f=z.Real('factor')
tests={2:[],4:[]}
totals=[0,0,0]
for line in open('ruler.log'):
    d,n,A,B,C,clock,radar=line.split()
    d,n,A,B,C=map(int,(d,n,A,B,C))
    lo,hi=9**d*2**(d//2),11**d*2**(d//2)
    def check(X,Y):
        return z.And(X>0,Y>0,Y*lo<=10**d*X,10**d*X<=Y*hi)
    u,v=check(A,B*f),check(B*f,C)
    for i,c in enumerate((u,v,z.And(u,v))):
        ok=z.is_true(z.simplify(z.substitute(c,(f,z.RealVal(1)))))
        totals[i]+=ok
        assert ok==[clock=='pass',radar=='pass',clock==radar=='pass'][i]
    s=z.Solver()
    s.add(f>0,u,v)
    if C:
        assert s.check()==z.sat
        tests[d].append(z.And(u,v))
    else:
        assert s.check()==z.unsat
    print(d,n,'positive relative calibration',s.check())
assert totals==[6,6,5]
print('clock radar joint',*totals)
exclude('shared 4D calibration on populated histories',f>0,*tests[4])
exclude('4D 256 requires larger moving time',f>0,f<=1,tests[4][0])
exclude('4D 512 requires smaller moving time',f>=1,tests[4][1])

# Exploratory 3-event fork. All earlier transfer amplitudes unchanged.
# Source 0 fires, outgoing charge from the surplus and local readout
# is routed to 2. Output reserve at 1 can be 1 or 2.
h=z.Real('layer')
b1,b2=z.Reals('branch1 branch2')
exclude('fork reserve feasibility',h>0,h<=1,z.Or(1+3*h>4,1+h>2))
exclude('fork current equality',h>0,h<=1,4*b1==h,4*b2==2*h,b1==b2)
# Prefix 0->1, then 0->1 and 1->2 with future layer h on each
# cover and g on (0,2). Same source normalization in both experiments.
g=z.Real('skip')
exclude('fixed-prefix through-wire equality',h>0,g>=0,h==h*(1+h))
