"""Upper-half-plane argument estimates, local interval certificates and spacelike controls."""
from flint import arb as A,acb as C,ctx
from math import factorial
ctx.prec=320
pi=A.pi();a=pi/24
D=A(6).sqrt()/4;c=A(6).sqrt()/(2*pi)
def coeff(k,signed=False):
    u=A(k+2)/2
    w=u.gamma()/(4*A(6).sqrt()*a**u*4**k*factorial(k)*factorial(k+1))
    f=(u.digamma()-a.log())/4-A(2).log()-(A(k+1).digamma()+A(k+2).digamma())/2
    h=3-4*u if signed else A(1)
    return w*(h*f-int(signed)),w*h/2
P=[[coeff(k,i) for k in range(96)] for i in [0,1]]
b=-P[0][0][0]
U=((b-D)/c).exp()
assert (P[0][0][1]-c).contains(0)
def detail(*xs):print(*(v.str(13) for v in xs))
detail(D,c,b,U)
assert U<A('.345') and U>A('.344')
# x=-q is the unique preimage of zero on the inner real interval
q=A('.534')
for _ in range(6):
    q=(q+(D-q+c*(1-U*q).log())/(1+c*U/(1-U*q))).mid()
dq=A('1e-60')
def res(q):return D-q+c*(1-U*q).log()
assert res(q-dq)>0 and res(q+dq)<0
q+=A(0,dq)
detail(q,1/q)
def envelope(k,R):
    u=A(k+2)/2
    w=u.gamma()/(4*A(6).sqrt()*a**u*4**k*factorial(k)*factorial(k+1))
    return w*128*(k+1)**4*R**k
tail=2*(envelope(96,21)+envelope(97,21))
print('tail',tail.str(6))
assert 21**2*8<2*97**3 and tail<A('1e-70')
arc=sum((v*v+pi*pi*w*w).sqrt() for v,w in P[0])+tail
lip=P[0][0][1]-sum(abs(w) for v,w in P[0][1:])-tail
detail(arc,lip,U*(1+arc))
assert arc<A('1.74') and lip>A('.25') and U*(1+arc)<1
def val(z,R,i):
    t=z/R
    y=C(0);d=C(0)
    for v,w in reversed(P[i]):
        d=d*t+y+w/t
        y=y*t+v+w*t.log()
    return 1/z+y/R,-1/z**2+d/R**2
def root(r,i,target,seed):
    R=r*r
    z=seed
    for j in range(18):
        v,d=val(z,R,i)
        z=(z-(v+target)/d).mid()
    rad=A('1e-16')
    if not (z.imag>rad and abs(z)<6):
        print('unresolved',z.str(8))
        return
    ball=z+C(A(0,rad),A(0,rad))
    v,d=val(z,R,i)
    change=abs(val(ball,R,i)[1]-d)
    err=abs(v+target)+tail+rad*(change+tail)
    if not (abs(z)>A('.1') and z.imag>A('.00001') and err<rad*abs(d)):
        print('unresolved Newton',z.str(9))
        return
    print('certified z, growth, error/linear',z.str(16),abs((-ball).sqrt().imag).str(11),(err/(rad*abs(d))).str(6))
    return z
if __name__=='__main__':
    from scipy.integrate import quad
    from scipy.special import k1
    import math
    for r0 in [1,1.375,1.5,4,16]:
        r=A(r0)
        print('r',r0)
        for i in range(2):
            print('layer',i,'endpoint then inverse')
            for t in [1/U,q]:
                root(r,i,t,C(-1/t,1/(r*r)*A('.1')))
            for Z in [.01,1,10,20]:
                z=A(Z);R=r*r
                x=val(C(z),R,i)[0].real+A(0,tail.upper())
                def integrand(y):
                    u=math.pi*y**4/24
                    return math.exp(-u)*y*y*k1(y*math.sqrt(Z)/r0)*(3-4*u if i else 1)
                num=2/(math.sqrt(6*Z)*r0)*quad(integrand,0,8,epsabs=1e-12,epsrel=1e-12)[0]
                assert abs(num-float(x))<1e-9
                y=x+c*(1+U*x).log()
                assert z*y>1 or z*y<1
                print(Z,'X and Z(F-D)',x.str(9),(z*y).str(9),'above' if z*y>1 else 'below')
