"""Finite pair channels and the cost of an intermediate audit."""
import sympy as S
import z3 as Z
from flint import arb as A,ctx
ctx.prec=160
def num(*args):
    print(*(f'{float(x):.10g}' if isinstance(x,A) else x for x in args))
def z3check(name,*clauses,witness=False):
    s=Z.Solver()
    s.add(*clauses)
    r=s.check(); print(name,r)
    assert r==(Z.sat if witness else Z.unsat)
    if witness:
        m=s.model()
        print(' '.join(str(x)+'='+str(m[x]) for x in sorted(m,key=str)))
e,f,k,p,u,v,y,c,g,x=Z.Reals('e f k p u v y c g x')
z3check('pair recoil',e>0,f>0,e*e==k*k+p,f*f==k*k+p,2*e!=2*f)
z3check('positive split',x>=0,x<=1,c*c<=1,u>=0,u*u==x*(1-x),Z.Or(1+2*u*c<0,1-2*u*c<0))
z3check('replacement silence',v>=0,v<=Z.RealVal('.05'),p<=Z.RealVal('.1'),k>=Z.RealVal('.89'),
        (1-v)*k-v-p<Z.RealVal('.6955'))
z3check('positive single port addition',x>=0,y>=0,x+y==0,x-y>0)
z3check('tracking at fixed total',x>=0,y>=0,x+y==1,x-y==1,witness=True)
z3check('change phase with same marginals',x>=0,y>=0,u>=0,v>=0,x==y,u==v,x+y==1,u+v==1,
        c==1,g==-1,c*c==g*g,witness=True)
E=(A('13.2910390806844')+A('.25')).sqrt()
num('incoming meter plus balancing carrier, energy per collision',2*E)
# Order m1,m2,d1,d2. Dot product real.
I=S.eye(4)
M=S.diag(1,1,-1,-1)
u=S.Matrix([1,0,1,0])/S.sqrt(2)
a=S.Matrix([1,0,-1,0])/S.sqrt(2)
b=S.Matrix([0,1,0,-1])/S.sqrt(2)
d=(b-a)/S.sqrt(2)
U=I-2*d*d.T
assert U*u==u and U*b==a and U*a==b and U.T*U==I
for tag,v in [('common',a),('opposite',-a),('orthogonal',b),('steered',U*b)]:
    T=u.row_join(v)
    assert T.T*T==S.eye(2)
    # Positive local Hamiltonian on the combined input and output ports.
    V=S.zeros(6)
    V[:2,2:]=T.T
    V[2:,:2]=T
    V[2:,2:]=I-T*T.T
    assert V==V.T and V*V==S.eye(6)
    assert ((S.eye(6)-V)/2)**2==(S.eye(6)-V)/2
    C=T.T*M*T
    assert C[0,0]==C[1,1]==0
    print('ports',tag,'directional operator',C.tolist())
    for h in [1,-1,S.I,-S.I]:
        amps=T*S.Matrix([1,h])/S.sqrt(2)
        assert (amps.H*amps)[0].simplify()==1
        assert (amps.H*M*amps)[0].simplify()==C[0,1]*S.re(h)
    for overlap in [0,S.Rational(1,2),S.Rational(9,10),1]:
        # erasure basis -> branch A=(cos,sin), branch B=(cos,-sin)
        mean=0; corrected=0
        for q in [1,-1]:
            t=S.sqrt((S.Integer(1)+q*overlap)/2)
            amp=t*T*S.Matrix([1,q])/S.sqrt(2)
            fl=(amp.H*M*amp)[0].simplify()
            mean+=fl
            corrected+=q*fl
        assert mean.simplify()==C[0,1]*overlap and corrected.simplify()==C[0,1]
    print('phase means',*[str(C[0,1]*S.re(h)) for h in [1,-1,S.I,-S.I]])
print('common uncorrected and corrected 0-phase contrasts')
for s in [0,.5,.9,1]:print(s,1)
# Only the scored setting is randomized by 0 or pi. A correlated hidden phase can undo it.
L=2*(A('.45')*A('.55')).sqrt()*A('.9')*A('.1').cos()
assert L>A('.89')
# 5% arbitrary replaced launches, then .10 absolute silent mass.
l=A('.95')*L-A('.05')-A('.1')
r=A('.05')+A('.1')
m=(l+r)/2
a=(l-r)/2
num('lower full, upper null, midpoint, half gap',l,r,m,a)
for t in [A(1),A('.5'),A('.1'),A('.01')]:
    fac=1-t+t*(-a*a/2).exp()
    need=int(float(A(40).log()/(-fac.log())))+1
    assert 2*fac**need<A('.05')<2*fac**(need-1)
    num('tap, minimum per phase, energy for both phases',t,need,4*E*need)
    for n in [100,1000,10000]:
        rad=2*fac**n
        num('n, simultaneous error bound',n,rad,'pass' if rad<A('.05') else 'open')
