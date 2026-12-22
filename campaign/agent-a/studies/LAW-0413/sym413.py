"""Independent finite orbit and mass-ratio checks. No optimization or study modules."""
from collections import Counter
from itertools import combinations, permutations
import sympy as S

a,b = S.symbols('a b', real=True)
triples = list(combinations(range(6),3))
def kernel(L,R):
    return S.Matrix([[1 if i==j else a if i//3==j//3 else b for j in R] for i in L])
def swap(L):
    i,j=next((i,j) for i,j in combinations(range(3),2) if L[i]//3==L[j]//3)
    p=S.eye(3)
    p.row_swap(i,j)
    return p

def pure_state_swap(L):
    i,j=next((i,j) for i,j in combinations(L,2) if i//3==j//3)
    k,l=next((k,l) for k,l in combinations(range(6),2)
             if i//3!=k//3==l//3 and k not in L and l not in L)
    # Each logical label s has nine equal-amplitude words.
    def branch(r,s):
        return (r,(r+s)%3,(r-s)%3)
    def words(s):
        return {branch(r,s)+branch(t,s) for r in range(3) for t in range(3)}
    def switch(w):
        v=list(w)
        v[i],v[j]=w[j],w[i]
        v[k],v[l]=w[l],w[k]
        return tuple(v)
    for s in range(3):
        assert set(map(switch,words(s)))==words(-s)
        assert {tuple(-v%3 for v in switch(w)) for w in words(s)}==words(s)

def symbolic():
    for L in triples:
        pure_state_swap(L)
        M=kernel(L,L)
        P=swap(L)
        assert P*M*P==M and P**2==S.eye(3) and (P-S.eye(3)).rank()==1
    print("every unified triple has a common transposition, including the flat pure state",len(triples))
    # all nonzero determinant types, up to sign
    d=1-a
    dets=[0,d**2*(1+2*a),b*d**2,d*(1+a-2*b*b),
          d*(a+a*a-2*b*b),d*(a-b*b),d*(a*a-b*b)]
    buckets=Counter()
    one=S.Matrix([[1,a,b],[a,a,b],[b,b,a]])
    orbit=[one.extract(I,J) for I in permutations(range(3)) for J in permutations(range(3))]
    for L in triples:
        for R in triples:
            f=kernel(L,R).det()
            typ=next(i for i,t in enumerate(dets) if S.expand(f-t)==0 or S.expand(f+t)==0)
            overlap=len(set(L)&set(R))
            if typ==6:assert overlap==1 and kernel(L,R) in orbit
            elif typ!=0:assert overlap>=2
            buckets[typ]+=1
    for i,n in sorted(buckets.items()):print(i,S.factor(dets[i]),n)
    # sharp unified middle-mass estimate
    assert S.expand(9*(a*a+8*b*b)-(a+8*b)**2-8*(a-b)**2)==0
    # loophole at independent positive multi-width limit
    one_mix=one.subs({b:a})
    assert one_mix.det()==0 and S.expand(one_mix.extract([0,1],[0,1]).det()-a*(1-a))==0
    print("independent positive mixture limit det=0 with minor a*(1-a)")
    # loophole at independent complex distance values
    z=S.Symbol("z")
    M=kernel((0,1,3),(0,2,3)).subs({a:z*z,b:z})
    assert S.expand(M.det())==0 and S.expand(M[0,0]*M[2,2]-M[0,2]*M[2,0])==1-z*z
    print("independent complex limit with det=0 and a surviving minor")
    # swap-breaking left rotation can change the mixing at fixed masses
    O=S.Matrix([[1,-1,0],[1,1,0],[0,0,S.sqrt(2)]])/S.sqrt(2)
    U=S.Matrix([[S.Rational(3,5),-S.Rational(4,5),0],[S.Rational(4,5),S.Rational(3,5),0],[0,0,1]])
    T=swap((0,1,3))
    Y=O*S.diag(1,2,3)*O.T
    assert T*Y*T==Y
    Yp=O*U*S.diag(1,2,3)*O.T
    assert Y.T*Y==Yp.T*Yp and T*Yp*T!=Yp
    print("same mass spectra permit broken swap after supplying a new direction")


def envelope():
    """Algebra after singular-value inequalities; p∈[3/2,9/4]."""
    import z3 as Z
    A,B,P=Z.Reals('A B P')
    assumptions=(0<A,A<1,0<B,B<=A,B*B<=A**3,1-B<=P*(1-A),2*P>=3,4*P<=9)
    def prove(label, bad):
        solve=Z.SolverFor('QF_NRA')
        solve.set(timeout=5000)
        solve.add(*assumptions,bad)
        r=solve.check()
        print(label,r)
        assert r==Z.unsat
    prove('one shared determinant floor', A*A-B*B<A*A*(1-A))
    prove('one shared envelope',
          Z.And((1-A)*(1+P)<1,A*(1+P)<P))
    for i,f in enumerate([(1-A)*(1+2*A),1+A-2*B*B,A+A*A-2*B*B,A-B*B]):
        prove(f'multiple shared determinant floor {i}',f<B*(1-A))
    prove('unified middle eigenvalue upper bound',
          3*(1-A)+4*(A-B)>(4*P-1)*(1-A))

def calibration():
    # Outer box from the inherited Antusch et al. Table 2 columns 10^7,10^9,10^12
    # linear interpolation in log scale, each input ±5 tabulated errors.
    # Compare independent worst corners without assuming covariance.
    Q=S.Rational
    u=Q(489,10**8)
    cmin,cmax=Q(156,10**5),Q(242,10**5)
    tmin=Q(4898,10**4)
    p=Q(9,4)
    big=9*cmax/tmin
    assert big < Q(1,20)
    # shared-leaf case a²>=1-big ⇒ a>9/10 ⇒ b>=a³>729/1000
    assert 1-big>Q(9,10)**2
    ratios=[Q(1,27)/(1+p)**2,Q(729,1000)/(27*p*p)]
    assert u/cmin<min(ratios)
    print("up/charm ceiling",u/cmin,"charm/top ceiling",cmax/tmin)
    print("independent real lower, one or multiple shared",*ratios)
    # large corner bounds for PDG CKM convention
    lo=(Q('0.2229'),Q('0.0426'),Q('0.00350'))
    hi=(Q('0.2312'),Q('0.0489'),Q('0.00457'))
    sl=[x-x**3/6 for x in lo]
    cl=[1-x**2/2 for x in hi]
    # column d,s have |Vud|,|Vus| and row t has |Vtb|,|Vts| positive
    assert sl[0]*cl[2]>Q('.2') and cl[0]*cl[2]>Q('.9')
    assert cl[1]*cl[2]>Q('.99')
    assert cl[0]*sl[1]-hi[0]*hi[2]>Q('.04')
    # no entry squared can exceed 1−.04² by row/column unitarity
    # V_ub,V_cb also bounded directly by hi.
    assert max(hi[1:])<Q('.05')
    print("every entry modulus squared below",1-Q('.04')**2)
if __name__=='__main__':
    symbolic()
    envelope()
    calibration()
