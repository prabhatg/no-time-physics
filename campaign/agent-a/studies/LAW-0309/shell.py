"""Mean link and one-intermediate layers plus a finite probability certificate."""
from flint import arb as A,ctx
import mpmath as mp
ctx.prec=192
mp.mp.dps=50
u=A('.344043410837');s=A(6).sqrt();c=s/(2*A.pi());D=s/4
def mean(n):
    b=(A.pi()*n).sqrt()
    E=n.sqrt().erf()
    return 3*((b-b/(2*n))*E+(-n).exp()-A.const_euler()-n.log()+(-n).ei())
def integral(N,k):
    # z=u/v, w=v^4. Integrate w first with incomplete gamma.
    def f(z):
        if z==0:return 0
        return 3*(1-z)**2*mp.gammainc(k+1,0,N*z*z)/(mp.factorial(k)*z*z)
    return mp.quad(f,[0]+[mp.mpf(10)**j for j in range(-len(str(N))//2-1,1)])
def coefs(r):
    b=1/(2*A.pi()*s*r*r)
    a=(1+c*u)*3*b
    g=-(1+c*u)*4*b-c*u*u*(3*b)**2/2
    return [(A(3),A(-4)),(a,g),(-a/D**2,a*a/D**3-g/D**2)]
for power in [2,4,6,8,12,16]:
    N=10**power;n=A(N)
    L=mean(n)
    # E L1 = E L0 - N d/dN E L0. Differentiate closed form.
    b=(A.pi()*n).sqrt();E=n.sqrt().erf()
    der=3*((b/2+b/(4*n))*E+(-n).exp()/2-1)
    H=L-der
    for k,target in enumerate([L,H]):
        val=integral(N,k)
        assert abs(A(str(val))/target-1)<A('1e-32')
    # mean # shell points, integrating min(1, eps/Nz²)
    e=A('.01');a=(e/n).sqrt()
    mu=3*n*(a-a*a+a**3/3+a*a*(1/a+2*a.log()-a))
    assert 0<mu<=n
    # P[L0 < mu/2] <= P[points < 3mu/4] + P[nonlinks > mu/4]
    fail=(-mu/32).exp()+4*e
    print('N links one shell half failureUpper',N,*[x.str(11) for x in (L,H,mu,mu/2,fail)])
    for r in [4,n.sqrt().sqrt()]:
        for name,(x,y) in zip(['B','F','K'],coefs(r)):
            norm=x*x*L+y*y*H
            print('energy',N,name,'fixed' if r==4 else 'refine',norm.str(10),'pump unclipped',(norm-1).str(10))
print('limits L0 L1 signed energy over sqrt N',*[x.str(12) for x in [3*A.pi().sqrt(),3*A.pi().sqrt()/2,51*A.pi().sqrt()]])
