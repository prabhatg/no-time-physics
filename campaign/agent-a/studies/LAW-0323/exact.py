from grow import *
from gauge import seven,ten
from sympy import Matrix,eye,Rational as Q,symbols,expand,factor
from flint import arb,arb_mat,ctx
ctx.prec=160
six=[(2,5,3,0,4,1),(2,5,4,0,1,3)]
def dets(c,t):
    C=Matrix(c);I=eye(C.rows)
    K=C*(I+t*C).inv()/2
    D=I+K-K.T;B=I+K*K.T
    return D.det(method='berkowitz'),B.det(method='berkowitz')
def ball(c,t):
    C=arb_mat(c.tolist());I=arb_mat(np.eye(len(c),dtype=int).tolist())
    K=C*(I+C*(arb(int(t.p))/int(t.q))).inv()*(arb(1)/2)
    return [(I+K-K.transpose()).det(),(I+K*K.transpose()).det()]
for ps in [six,seven,ten]:
    a,b=map(adj,ps)
    assert signature(a)==signature(b)
    for boost in [1,4,16]:
        for p in ps:
            u=boost*np.arange(len(p));v=np.array(p)/boost
            assert np.array_equal(adj(p),(u[:,None]<u)&(v[:,None]<v))
    for m in (0,1,2):
        t=Q(m*m,12)
        d0,d1=[dets(c,t) for c in (a,b)]
        for C,d in [(a,d0),(b,d1)]:
            for u,v in zip(ball(C,t),d):
                assert (u-arb(int(v.p))/int(v.q)).contains(0) and u.rad()<arb('1e-30')
        print('pair',len(a),'m',m,'old/local denominators then B probabilities',*d0,*d1,*[x/(x+y) for x,y in zip(d0,d1)])
    for h in (1,2,4,8):
        D=[np.kron(c,np.ones((h,h))) for c in (a,b)]
        d,e=[matrices(c,1/(12*h))[1:] for c in D]
        print('refine n h, log ratios',len(a),h,fmt(np.log(np.array(d)/e)))
# independent formula from a four-block quotient, multiplicities in columns
r,s,i,j,t=symbols('r s i j t')
K=Matrix([[0,1,1,1-t*s],[0,0,0,1],[0,0,0,0],[0,0,0,0]])/2
from sympy import diag
L=diag(r,s,i,j)
assert expand((eye(4)+(K-K.T)*L).det()-(1+r*s/4+i*r/4+j*(s+r*(1-t*s)**2)/4+i*j*r*s/16))==0
for m in (0,1,2):
    vals=[dets(fork(2,6,u,v),Q(m*m,12)) for (u,v) in [(0,0),(1,0),(0,1),(1,1)]]
    for d in zip(*vals):
        x,y,z,w=d
        print('fork m=',m,*d,'conditional failures',1-x/y-x/z+x/w)
for eta in [Q(1),Q(1,2),Q(1,10)]:
    r=1000;s=1000;q=int(100/eta)
    P=lambda u,v:eta**(u+v)*Q(4+r*s,4+r*s+u*r+v*(r+s)+u*v*r*s//4)
    f=P(1,0)+P(0,1)
    var=f/q+(1-Q(1,q))*(P(2,0)+P(0,2))+2*P(1,1)-f*f
    assert var<0
    print('massless normalizer q variance',eta,q,float(var))
