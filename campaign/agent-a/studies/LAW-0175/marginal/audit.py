"""Finite marginal challenge, integer event geometry, exact qubit algebra."""
from itertools import product, permutations, combinations
from functools import reduce
from pathlib import Path
import sympy as s
from sympy import Rational as Q
from flint import arb,ctx
import z3 as z
ctx.prec=180

# Events 0,1,2 marks, 3..5 earlier tips, 6..8 later tips.
marks=[(0,0,0),(2,2,0),(2,0,2)]
pairs=list(combinations(range(3),2))
mids=[tuple((u+v)//2 for u,v in zip(marks[a],marks[b])) for a,b in pairs]
events=[(0,t) for t in marks]+[(t,m) for t in (-2,2) for m in mids]
def lt(i,j):
    t,x=events[i];u,y=events[j]
    return u>t and (u-t)**2>=sum((a-b)**2 for a,b in zip(x,y))
edges=[(i,j) for i,j in permutations(range(9),2) if lt(i,j)]
closures=[]
for k,(a,b) in enumerate(pairs):
    D={3+k,6+k}|{i for i in range(9) if lt(3+k,i) and lt(i,6+k)}
    assert D=={3+k,a,b,6+k}
    closures.append(D)
    print('diamond',k,sorted(D))
assert all(len(A&B)==1 for A,B in combinations(closures,2))
# No copying. Intervene in D_AB only. Idle tips act as identities.
def extend(prefix,left):
    if not left:
        yield prefix
    for i in sorted(left):
        if not any(j in left and k==i for j,k in edges):
            yield from extend(prefix+[i],left-{i})
lines=[];before=after=0
for x in extend([],set(range(9))):
    # Event 6 is the AB pulse. Event 2 transports C independently.
    assert max(x.index(0),x.index(1)) < x.index(6)
    before+=int(x.index(2)<x.index(6));after+=int(x.index(2)>x.index(6))
    lines.append(''.join(map(str,x)))
assert before and after
print('order extensions C before / after pulse',before,after)
Path('extensions.dat').write_text('\n'.join(lines)+'\n')
I=s.eye(8);J=s.eye(2)
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
tensor=lambda *xs:reduce(s.kronecker_product,xs)
def dot(i,j):
    return sum((tensor(*(X if k in (i,j) else J for k in range(3))) for X in pauli),s.zeros(8))
AB,AC,BC=[dot(a,b) for a,b in pairs]
S=AB+AC+BC
C=sum((s.LeviCivita(*x)*tensor(*(pauli[i] for i in x)) for x in permutations(range(3))),s.zeros(8))
P=(I+AB)/2
assert (P*P-I)==s.zeros(8) and P*BC*P==AC and s.I*(P*BC-BC*P)==C
# P acts only on AB. All operators on C are fixed, even with ancillary entanglement.
for X in pauli:
    Y=tensor(J,J,X)
    T=Y+tensor(J,X,J)+tensor(X,J,J)
    for Z in (Y,T,S):
        assert P*Z==Z*P
assert S*S==9*I and S*C==C*S==-3*C and C*C==6*I-2*S
P0=(3*I+S)/6
Pp=(I-P0+C/(2*s.sqrt(3)))/2
Pm=I-P0-Pp
for X in (P0,Pp,Pm):
    assert (X*X-X).expand()==s.zeros(8)
assert (Pp*Pm).expand()==s.zeros(8)
print('joint spectral multiplicities',*[s.trace(X).simplify() for X in (P0,Pp,Pm)])
r,k,a,b=s.symbols('r k a b',real=True)
rho=(I-r*S+k*C)/8
def expectation(X):
    return s.expand(s.trace(rho*X))
assert expectation(C)==6*k and expectation(S)==-9*r
for i,j in pairs:
    h=3-i-j
    partial=s.zeros(4)
    for l,m,n,o,t in product(range(2),repeat=5):
        idx=lambda u,v:4*u//(2**i)+4*v//(2**j)+4*t//(2**h)
        partial[2*l+m,2*n+o]+=rho[idx(l,m),idx(n,o)]
    assert (partial-(s.eye(4)-r*sum((tensor(X,X) for X in pauli),s.zeros(4)))/4).expand()==s.zeros(4)
U=a*I-s.I*b*P
value=expectation(U.H*BC*U)
assert s.expand(value+3*r*(a*a+b*b)-6*k*a*b)==0
print('output BC for a=cos θ, b=sin θ',value)
for X in (P0,Pp,Pm):
    print('spectral masses',s.factor(expectation(X),extension=s.sqrt(3)))
for j in (-1,0,1):
    E=value.subs({r:Q(1,3),k:j/s.sqrt(3)})
    probs=[]
    for theta in (0,s.pi/4,-s.pi/4,s.pi/2):
        vals={a:s.cos(theta),b:s.sin(theta)}
        prob=(1-E.subs(vals))/4
        assert 0<=prob<=1
        probs.append(prob)
    print('chirality',j,'P(singlet) at 0,+π/4,−π/4,π/2',probs)
for i in (Q(-1,3),Q(0),Q(1,3)):
    for j in (-1,0,1):
        eigenvalues=rho.subs({r:i,k:j*(1+3*i)/(2*s.sqrt(3))}).eigenvals()
        assert min(eigenvalues)>=0
print('CMI endpoint minimum, maximum-response minimum, one-run optimal BC success',
      (arb(3)/2).log().str(15),arb(3).log().str(15),((2+arb(3).sqrt())/4).str(15))
v=Q(3,2)
for x in (-1,Q(-1,2),0,1,Q(-3,4)):
    print('c, pair min, global min, classical and quantum feasibility',x,v-abs(x),
          min(v-x,v+2*x),bool(min(v-x,v+2*x)>=0),bool(min(v-x,v+2*x)>=Q(1,2)))
def check(name,*eqs,good=False):
    solver=z.SolverFor('QF_NRA')
    solver.add(*eqs)
    result=solver.check()
    print(name,result)
    assert result==(z.sat if good else z.unsat)
R,H,L,T,D,E,X=z.Reals('r chir s t d e x')
joint=(L>=0,T>=0,D>=0,L+T+D==1,3*L-3*(T+D)==-9*R,H==2*X*(T-D),X>0,X**2==3)
check('pair-consistent but impossible global',*joint,R==1)
check('upper marginal',*joint,3*R>1)
check('lower marginal',*joint,3*R< -1)
check('chirality bound',*joint,H**2>3*(1+3*R)**2)
check('saturator',*joint,R*3==1,H>0,H**2==12,good=True)
check('markov recovery incompatible marginal',R!=0,R*E==R,(1-E)*D==R)
check('same decoder worst case',L+T>=1,L>=0,T>=0,2*L<1,2*T<1)
check('Gaussian overlap failure',2*X==3,2*D== -2,X+D>=Q(1,2),X+2*D>=Q(1,2))
check('classical allowed quantum impossible',2*X==3,4*D== -3,X+2*D>=0,X+2*D<Q(1,2),X+D>=Q(1,2),good=True)
