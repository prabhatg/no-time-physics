"""Neutral observable with the exact overlap determinant on the 12-layer quotient.
Arb/Acb for every phase sample. See pulse.md for the uniform strip certificate."""
import sympy as s
from flint import arb as A,acb as C,acb_mat as M,ctx
ctx.prec=224
n=12
I=M([[int(i==j) for j in range(n)] for i in range(n)])
b=[0,0,3,3,3,0]*2
L=s.eye(n)*s.Rational(19,10)+s.diag(*b)/2
for j in range(n):L[j,(j+1)%n]=L[(j+1)%n,j]=-1
# Lower bound on Hermitian part by 2(1-X)+diag(b)/2-1/10
P=3*(L-s.eye(n)/4)
minors=[P[:j,:j].det() for j in range(1,n+1)]
assert min(minors)>0
print('positive leading minors for gap 1/4',minors)
D=M([[int(i==j)*b[i] for j in range(n)] for i in range(n)])
def adj(m):return m.conjugate().transpose()
v=[-12,-11,97,-11,-12]
u=[1,0,0,0,1]
def bilinear(m,x):
    return -sum(x[i]*x[j]*m[1+i,n-1-j] for i in range(5) for j in range(5))
def evaluate(j,N,control=False):
    S=M(n,n)
    for i in range(n-1):S[i,i+1]=1
    S[n-1,0]=-C(0,A.pi()*2*j/N).exp()
    X=(S+adj(S))/2
    K=(5*I-X*X-4*X+(0*I if control else D))/2-I/10+(S-adj(S))*(X+2*I)*A(2).sqrt()/6
    # The exact iterates have unchanged polar factor and after step one singular
    # values >=1. Entrywise absolute sum of Q*Q-I bounds distance to the exact polar.
    Q=K
    for _ in range(10):Q=(Q+adj(Q.inv()))/2
    err=sum(abs(w).upper() for w in (adj(Q)*Q-I).entries())
    assert err < A('1e-25')
    Q=Q+M([[C(A(0,err),A(0,err)) for l in range(n)] for i in range(n)])
    R=(I+Q)/2
    weight=abs(R.det())**4
    Y=R.inv()
    vg=bilinear(Y,v)/10000
    ug=bilinear(Y,u)
    if j==0:
        print('free' if control else 'pulse','vGv, uGu, weight',*(a.real.str(16) for a in [vg,ug,weight]))
        if control:assert vg.real>0 and ug.real>0
        else:assert vg.real<0 and ug.real>0
    return weight*(vg*ug.conjugate()).real,weight
def run(N):
    evaluate(0,N,True)
    a=b0=A(0)
    for j in range(N//2+1):
        v0,w=evaluate(j,N)
        scale=1 if j in (0,N//2) else 2
        a+=v0*scale
        b0+=w*scale
    eps=A('.08')
    # Distributed twist in strip |Im(theta)|<=.08. Kernel perturbation bound.
    h=(eps/n).exp()-1
    d=(6*h+h*h)/2+A(2).sqrt()/3*(3*h+(1+h)*h)
    assert d<A('.034')
    delta=d/(A(1)/4-d)
    assert delta<A('.16')
    assert (1+delta/2)**48<41
    assert 2/(A(2).sqrt()-delta)<A('1.6')
    assert 41*(A('1.6')*eps.exp())**2*2 < 300
    error=600/((eps*N).exp()-1)
    a=a/N+A(0,error)
    b0=b0/N+A(0,error)
    assert a<0 and b0>0
    print('N tail average numerator denominator normalized',N,*(val.str(14) for val in [error,a,b0,a/b0]))
if __name__=='__main__':run(512)
