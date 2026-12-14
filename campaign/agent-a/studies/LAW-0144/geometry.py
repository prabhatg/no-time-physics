"""Six rational directions on the quotient. Exact blowup and ambient checks."""
import sympy as s
import itertools as it
import csv
Q=s.diag(1,-3,-3)
a=s.Matrix([3,-1,-1])
zero=s.zeros(3,1)
A=a.col_join(zero);B=zero.col_join(a)
c=s.ones(6,1)*12
I=s.eye(6)
def dot(u,v):return (u.T*Q*v)[0]
def C(u,v,w):
    def term(i,j,k):
        return (dot(i[:3,:],j[:3,:])*dot(a,k[3:,:])+dot(i[3:,:],j[3:,:])*dot(a,k[:3,:]))/3
    return term(u,v,w)+term(v,w,u)+term(w,u,v)
mats=[s.Matrix(6,6,lambda i,j:C(I[:,i],I[:,j],I[:,k])) for k in range(6)]
def matrix(u):return sum((t*m for t,m in zip(u,mats)),s.zeros(6))
def volume(u):return C(u,u,u)/6
if __name__=='__main__':
    # a primitive cube root represented by a formal variable
    z=s.Symbol('z')
    def reduce(x):return s.rem(s.expand(x),z**2+z+1,z)
    pts=[(1,p*z**i,q*z**(2*i)) for p,q in [(1,1),(2,3)] for i in range(3)]
    assert all(reduce(s.Matrix(t).det())!=0 for t in it.combinations(pts,3))
    conic=reduce(s.Matrix([[u*u,v*v,w*w,u*v,v*w,w*u] for u,v,w in pts]).det(method='berkowitz'))
    assert conic!=0
    print('20 non-collinear triples, conic determinant',conic)
    weights=[sum(w)%3 for w in it.combinations_with_replacement([0,1,2],3)]
    assert [weights.count(i)-2 for i in range(3)]==[2,1,1]
    # Independent CICY normal bundle calculation in P3 x P3
    x,y,t=s.symbols('x y t')
    top=9*x*y*(x+y)
    def integrate(f):return s.expand(top*f).coeff(x,3).coeff(y,3)/3
    total=(1+x*t)**4*(1+y*t)**4
    for term in [3*x,3*y,x+y]:
        total=s.series(total/(1+term*t),t,0,4).removeO().expand()
    assert total.coeff(t,1)==0
    e=integrate(total.coeff(t,3))
    pair=[integrate(p*total.coeff(t,2)) for p in [x,y]]
    assert [integrate(x**k*y**(3-k)) for k in range(4)]==[0,3,3,0]
    assert e==-6 and pair==[12,12]
    print('ambient C2',pair,'Euler',e,'h11 h21',6,6-e/2)
    assert C(A,A,B)==C(A,B,B)==3 and C(A,A,A)==C(B,B,B)==0
    assert 4*matrix(A)*B==c and matrix(A+B)*(A+B)*s.Rational(4,3)==c
    print('C_AB*',list(matrix(A)*B),'c',list(c))
    rows=[(i+1,j+1,k+1,mats[k][i,j]) for i,j,k in it.combinations_with_replacement(range(6),3)]
    assert len(rows)==56 and sum(bool(v) for *_,v in rows)==18
    with open('tensor.csv','w') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['i','j','k','C']);w.writerows(rows)
    for da,db,n in [(3,3,3),(3,3,1),(9,9,1),(8,9,1)]:
        N=s.Rational(da*db,n); ca=s.Rational(12*da,n);cb=s.Rational(12*db,n)
        assert 144*N==n*ca*cb
        print('del Pezzo degrees, quotient, c(A), c(B), net',da,db,n,ca,cb,N)
    roots=[s.Matrix(v) for v in [[-2,2,0],[-2,0,2],[4,-2,-2]]]
    L=[v.col_join(v) for v in roots]
    assert sum(L,s.zeros(6,1))==s.zeros(6,1)
    assert s.Matrix(3,3,lambda i,j:dot(roots[i],roots[j]))==4*s.ones(3)-12*s.eye(3)
    cV=-sum((matrix(v)*v for v in L),s.zeros(6,1))/2
    assert cV==c
    assert all(C(v,x*A+y*B,x*A+y*B).expand()==0 and c.dot(v)==0 for v in L)
    assert all(C(*triple)==0 for triple in it.product(L,repeat=3))
    print('visible split rival c2',list(cV),'all slopes zero on positive ray plane, indices 0 0 0')
