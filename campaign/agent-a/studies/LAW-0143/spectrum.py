"""Off-shell reduction, component contractions and independent spin embedding."""
from gravity import *
def columns(T):
    R=lower(0,T)
    W=s.zeros(8,4)
    W[:3,:3]=-rt*T
    for j,h in enumerate(H):
        V=lower(1,-h/2)
        W[3+j,:3]=rt*cs(R,V)[2:,:].T
        # scalar equation: 2 R.U divided by four
        K=raise_indices(V,0)
        W[3+j,3]=sum(x*K.get(ids,0) for ids,x in R.items())/2
        assert s.expand(W[3+j,3]+s.trace(T*h))==0
    return W
def full(T,r=1):
    W=r*columns(T)
    return direct(T).row_join(W).col_join(W.T.row_join(s.zeros(4)))
def spin():
    p=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
    S=s.Matrix.vstack(*p)
    Q=S*S.H/3;P=I(6)-Q
    eq(Q*Q,Q);eq(P*Q,s.zeros(6))
    basis=[s.I*rt*P[:,2*k:2*k+2]/2 for k in range(3)]
    basis += [s.kronecker_product(h,I(2))*S/2 for h in H]
    basis += [s.I*S*x/s.sqrt(6) for x in p]+[S/s.sqrt(6)]
    def project(D):
        return s.Matrix(12,12,lambda i,j:s.trace(basis[i].H*D*basis[j]))
    eq(project(I(6)),I(12))
    for T in H:
        Y=s.kronecker_product(T,I(2))
        eq(Q*Y*Q,s.zeros(6))
        eq(project(2*P*Y*P-s.sqrt(6)*(P*Y*Q+Q*Y*P)),full(T))
    print('independent Pauli projection, five basis tensors, all entries pass')
if __name__=='__main__':
    a,f,w,r,z,b=s.symbols('a f w r z b')
    # f=F0, w=r*Fa, suppress curvature indices
    assert s.expand(3*(f/rt+w)*f/rt-s.Rational(9,2)*(f/rt)**2-
           ((-s.Rational(1,2)+1-1)*f*f+rt*w*f))==0
    print('two on-shell CFF coefficients agree')
    T=sum((x*h for x,h in zip(s.symbols('t:5'),H)),s.zeros(3))
    M=direct(T); W=columns(T)
    t=2*s.trace(T*T)/3;q=s.trace(T**3)
    eq(M,red(T));eq(M*M,t*I(8))
    eq(W.T*W,3*t*I(4));eq(W.T*M*W,4*q*I(4))
    print('all STF Schur identities pass')
    spin()
    for T in [s.diag(1,2,-3),s.diag(1,-1,0),s.diag(-1,-1,2),s.zeros(3)]:
        d=full(T,r)
        P=z**3-(1+3*r*r)*2*s.trace(T*T)*z/3-4*r*r*s.trace(T**3)
        assert s.cancel((z*I(12)-d).det(method='domain-ge')-P**4)==0
        print(list(T.diagonal()),'P',s.factor(P))
    T=s.diag(1,2,-3);D=full(T,1/s.sqrt(42))
    D[:3,8:11]*=-1;D[8:11,:3]*=-1
    print('wrong CFF sign',s.factor(D.charpoly(z).as_expr()))
    assert D.charpoly(z).as_poly().sqf_part().degree()==12
    # Hyper mixing violates the predicted zero column.
    L=columns(T)[:,3]
    assert (L.T*L)[0]==28
    print('added hyper GB column norm squared', (L.T*L)[0])
