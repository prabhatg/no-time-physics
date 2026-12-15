from sympy import Rational as R, factorial as f, binomial, Matrix, harmonic
def I(a,b,l=0):
    # sum powers of (v-u)^2l from the spatial radius factor on the square
    def beta(x):return f(x)*f(b)/f(x+b+1)
    return 6*sum((-1)**i*binomial(2+2*l,i)*beta(a+i)*beta(a+2+2*l-i) for i in range(3+2*l))/4**l
def coeff(k):
    if k==0:return R(1),R(0)
    b=2*k-2
    return I(6,b),R(2,3)*I(5,b,1)
if __name__=='__main__':
    C=[coeff(k) for k in range(11)]
    B=[b/(a+b) for a,b in C]
    print('B per E',B)
    T=[]
    for i,b in enumerate(B):
        n=i+2
        j=f(n+1)
        # divide all by basic Gamma(n+2)
        D=R(2,3)*(1+b)
        T.append([D/(n+1),f(2*n+2)/4**(n+1)/f(n+1)/j,D*f(2*n+2)/4**(n+1)/f(n+1)/j,1,D,b*harmonic(n+1),harmonic(n+1)])
    M=Matrix(T).T
    for n in range(2,12):print(n,M[:6,:n].rank(),M[:,:n].rank())
    print(M.T.nullspace())
def chain(k):
    # ordered distribution of k-1 independent points (no permutation)
    return R(1) if k<2 else chain(k-1)*I(0,2*(k-2))
def light(p,k):
    # moment of z^2p times its lightfront power 2p, relative to elementary c_p
    if not k:return R(1)
    b=2*k-2
    a=4+p
    def beta(x):return f(x)*f(b)/f(x+b+1)
    return 12*(beta(a)*beta(a+2*p+2)-beta(a+1)*beta(a+2*p+1))/(2*p+1)
def next4(k):
    # q rapidity l=sinh. coeff l^2 of (|z_lab|²)^2
    # avg (q0*t+l*r*mu)^4 - 2s*(q0^2*t²+l²*r²/3)+s²
    # = [2t^4+2t²r²-2s(t²+r²/3)] -> (10/3)s r² + 4 r^4
    if k==0:return R(0)
    return R(10,3)*I(7,2*k-2,1)+4*I(6,2*k-2,2)
if __name__=='__main__':
    for k,(a,b) in enumerate(C):
        assert light(1,k)==a+2*b
    U=[]
    for i,b in enumerate(B):
        n=i+2
        den=sum(C[i])
        U.append([light(2,i)*T[i][1]/den,light(2,i)/den,next4(i)/den,light(3,i)/den])
    N=M[:6,:].col_join(Matrix(U).T)
    print('augmented ranks')
    for n in range(6,12):print(n,N[:,:n].rank(),N.col_join(M[6:,:])[:,:n].rank())
    for A in [M[:6,:],N]:
        n=next(j for j in range(6,12) if A[:,:j].rank()<A.col_join(M[6:,:])[:,:j].rank())
        w=A[:,:n].nullspace()[0]
        w=w/(M[6:,:n]*w)[0]
        print('normalized moments',list(w))
        print('raw relative coefficients (common 1/c)',[w[j]*2/chain(j)/sum(C[j])/f(j+3) for j in range(n)])
        print('quartic, sextic witnesses',list(Matrix(U).T[:,:n]*w))
def pulse(j,k):
    # s^5 times the (2j+2)th longitudinal moment. Power index 5 is unchanged for time derivatives.
    if k==0:return R(1)
    b=2*k-2
    a=5
    m=2*j+2
    def beta(x):return f(x)*f(b)/f(x+b+1)
    return 12*(beta(a)*beta(a+m+2)-beta(a+1)*beta(a+m+1))/(m+1)
if __name__=='__main__':
    L=Matrix([[pulse(j,k)/sum(C[k])/(k+3) for k in range(10)] for j in range(11)])
    assert L[0,:]==R(3,2)*M[0,:10]
    for J in [M[:6,:6],N[:,:10]]:
        t=J.nullspace()[0]
        t=t/(M[6:,:len(t)]*t)[0]
        print('stem count, pulse rank, leading responses j=0..10',len(t),L[:len(t),:len(t)].rank(),
              [float(e) for e in L[:,:len(t)]*t])
