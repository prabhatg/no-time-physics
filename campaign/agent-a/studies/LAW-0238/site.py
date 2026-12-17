import sympy as S
from math import sqrt,pi
from scipy.special import zeta
import z3 as z
p=S.symbols('p',positive=True)
r=1-2*p
c=p/r
K=S.eye(2)+c*S.ones(2)
for source,s in [('L',S.Matrix([1-p,-p])),('hub',S.Matrix([-r,-r]))]:
    assert all(S.cancel(x)==0 for x in K*s-(S.Matrix([1,0]) if source=='L' else -S.ones(2,1)))
    H=S.diag(*s)+c*S.Matrix(2,2,lambda i,j:s[i]+s[j]+int(i==j)*sum(s))/3
    print(source,'shear',s.T)
    if source=='hub':
        for sign in (1,-1):
            v=S.Matrix([1,sign])
            rate=-r if sign==1 else -r*(1+2*c/3)
            assert all(S.cancel(x)==0 for x in H*v-rate*K*v)
            print('even' if sign==1 else 'odd',S.factor(rate))
    else:
        assert S.cancel(H[1,1]+2*p*(1-p)/(3*r))==0
# residues in L,hub,R order
weights=S.diag(p,r,p)
M=S.Matrix([[1,1,r],[1,0,-2*p],[1,-1,r]])
assert S.simplify(M.T*weights*M-S.diag(1,2*p,2*p*r))==S.zeros(3)
g=M*S.diag(1,1/S.sqrt(2*p),1/S.sqrt(2*p*r))
assert S.simplify(g*g.T-weights.inv())==S.zeros(3)
print('normalized couplings and completeness verified')
P,r,h,A,d,B,W,X,J,t=z.Reals('P r h A d B W X J t')
def test(label,*eq,want=z.unsat):
    q=z.SolverFor('QF_NRA')
    q.add(*eq)
    result=q.check()
    print(label,result)
    assert result==want
base=[P>0,2*P<1,r==1-2*P]
test('hub even mode both directions contained at leading order',*base,(1-A)*r<=0,(1-A)*r>=0,A!=1)
test('exception at A=1',*base,A==1,(1-A)*r==0,want=z.sat)
test('dual static dense core',W==1+A*d,J==1+2*A*d+B*d*d,J>0,2*W==J,X==A+B*d,X>0,-B*d>0)
test('leaf strength minimum',*base,4*(1-P)<=4*P)
# thermal gas: u=T_odd/T_gamma, m in eV. Small velocities at equality require m >=270*T_eq*u.
u,m=z.Reals('u m')
test('cold thermal population at 20 meV for standard dilution',u>=.33,m<=.02,m>0,m>=270*.8*u)
test('unmatched hot thermal abundance',u>0,u<=1,m>0,m<=.02, .62*(.000235*u)**3*m>=.1*9.71e-12)
# fixed-density input, compare required m and velocity
target=9.7125e-12
for gs in [106.75,10.75,3.91]:
    u=(3.91/gs)**(1/3)
    n=5*zeta(3)/pi**2*(u*.0002348)**3
    for m in [.0063,.0134,.02,target/n]:
        k=2.701*u*.8
        print('g_s, m eV, cold abundance ratio, speed proxy at equality',gs,m,n*m/target,k/sqrt(m*m+k*k))
# Photon lifetime using the odd coupling g^2=1/(2p)
for m in [.02,33.]:
    print('p for photon lifetime equal to 4.35e17 s at m',m,4.35e17*m**3/(160*pi*6.58212e-16*(2.435e27)**2))
