from flint import arb as A, acb as C, ctx
from math import factorial
ctx.prec=300
N=80
pi=A.pi()
c=[None];b=[None]
for j in range(1,N+2):
    u=A(j+1)/2
    c.append(u.gamma()/pi.sqrt()/4**j/factorial(j-1)/factorial(j))
    b.append(u.digamma()/2-A(j).digamma()-A(j+1).digamma()-A(4).log())
a=A(1)/4
for j in range(1,N+2):
    tj=a**(j+2)
    c[j]*=2/(1-a*a)*(1-tj)/(j+2)
    b[j]-=1/A(j+2)+tj*a.log()/(1-tj)
def err(der):
    e=sum(c[j]*32**(j-der)*(30*j**(1+der)) for j in [N,N+1])*2
    assert 32**2*(N+2)**2/(32*N*(N+1)*(N+2)*N**2)<.5
    return C(A(0,e),A(0,e))
T0,T1=err(0),err(1)
def pair(q,lip=False):
    assert abs(q)<=32
    w=C((-q.real).log(),pi) if lip else q.log()
    assert abs(w)<16
    u=v=C(0)
    for j in reversed(range(1,N)):
        z=c[j]*(w+b[j])
        u=u*q+z
        v=v*q+(j*z+c[j])
    return 1+q*u+T0,v+T1
def pr(label,*args):
    print(label,*(x.str(13) for x in args))
def poles(m):
    q=C(-m,m*m/3).mid()
    for _ in range(14):
        f,df=pair(q)
        q=(q-(q+m*f)/(1+m*df)).mid()
    print('candidate',m.str(5),q.str(16))
    assert q.imag>0
    r=A('1e-30')
    box=q+C(A(0,r),A(0,r))
    assert box.imag>0
    f,df=pair(q)
    a=(1/(1+m*df)).mid()
    v=abs(a*(q+m*f))
    slope=abs(1-a*(1+m*pair(box)[1]))
    pr('defect slope radius',v,slope,r)
    assert v+r*slope<r
    # t=1 gives Q=q/m, so omega=+i sqrt(q/m) at rest
    w=C(0,1)*(box/m).sqrt()
    assert w.imag>0
    pr('pole Q, unstable frequency at rest',box/m,w)
if __name__=='__main__':
    pr('tail F and derivative',T0,T1)
    for eps in map(A,['1','.5','.25']):
        # q is scaled squared momentum mQ at tower t=1.
        m=(24/pi).sqrt()*eps**2
        q=C(-m)
        F=pair(q,True)[0]
        x=m/(q+m*F)
        pr('eps, Im F(-m+i0), Im x(t=1)',eps,F.imag,x.imag)
        assert F.imag<0 and x.imag>0
        q=C(-m,m*A('.01'))
        F=pair(q)[0]
        x=m/(q+m*F)
        pr('Im x(t=1, Q=-1+.01i)',x.imag)
        assert x.imag>0
        poles(m)
