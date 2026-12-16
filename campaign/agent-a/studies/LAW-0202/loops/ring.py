import sympy as S
from flint import arb as A,ctx
ctx.prec=240
x,y=S.symbols('d z')
K=S.Matrix([[x,-1,0,-y],[-1,x,-1,0],[0,-1,x,-1],[-1/y,0,-1,x]])
base=x**4-4*x**2+2
assert S.cancel(K.det()-base+y+1/y)==0
print('ring determinant d^4-4d^2+2-z-1/z')
def ticks(x):
    return (int((x*10**24).lower().floor().unique_fmpz()), int((x*10**24).upper().ceil().unique_fmpz()))
def reading(k,m):
    a=A(1)/2**k
    d=8+(a*m)**2
    p=d**4-4*d*d+2
    r=2/(p+(p*p-4).sqrt())
    # wrapped Gaussian phase average and uniform phase limit
    assert 0<r<1 and (r+1/r-p).contains(0)
    D=A('1.746582784e-9')*2/(a*a)
    def moment(t):
        R=10
        tail=2*r**(R+1)/(1-r)
        return sum(r**abs(j)*(-D*(t+j)**2).exp() for j in range(-R,R+1))+A(0,tail.upper())
    W=moment(1)/moment(0)
    old=(-D).exp()
    assert W>old and W<1
    assert W>1/(1+d**4)
    # Strictly decoupled limit has phase zero and both readings one
    assert r>1/(1+d**4)
    if k==20:
        assert abs(W-r)<A('1e-29')
    print(k,m,'Q',*ticks(old),'dynamical',*ticks(W),'compact uniform',*ticks(r),'floor',*ticks(1/(1+d**4)))
    return W,old
def cost(label,H,L):
    assert H>L
    diff=H-L
    N=8*A(20).log()/diff**2
    K=int(N.upper().ceil().unique_fmpz())
    assert 2*(-A(K)*diff**2/8).exp()<A('0.1000001')
    print(label,'difference',*ticks(diff),'sufficient samples',K)
for k in (12,14,16,20):
    W,old=reading(k,1)
    cost('sea',W,old)
T,_=reading(20,2)
cost('mass',W,T)
