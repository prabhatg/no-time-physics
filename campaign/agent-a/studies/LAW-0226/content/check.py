from flint import arb as A, acb as C, ctx
from math import comb,factorial
from fractions import Fraction as Q
from scipy.integrate import quad
import math
import z3
ctx.prec=192
g=A('.44392331348')
B0=8*A(2).log()/3
def show(*args): print(*(x.str(11) if isinstance(x,A) else x for x in args))
def mu(k,n,log=False):
    # integral y^(2k) ((1-y^2)/4)^n times optional log((1-y²)/4)
    def logterm(j): return -2*sum(Q(1,2*l+1) for l in range(j+1))
    return A(str(sum((-1)**l*comb(n,l)*Q(1,4**n*(2*(l+k)+1))*(logterm(l+k) if log else 1) for l in range(n+1))))
def zero(Q2):
    q=A(Q2)
    m=A.const_euler()+q.log()
    def J(k):
        return (mu(k,0)+q*((m-1)*mu(k,1)+mu(k,1,True))
                +sum((-1)**(n+1)*q**n*mu(k,n)/(factorial(n)*(n-1)) for n in range(2,26))+A(0,'1e-23'))
    U=-m-mu(0,0,True)+sum((-1)**(n+1)*q**n*mu(0,n)/(n*factorial(n)) for n in range(1,26))+A(0,'1e-23')
    return J(1),J(0)-2*J(1),J(1)-2*J(0)+1-q*U/2
def massive(t,q,i):
    def f(y,analytic):
        a=(1-y*y)/4
        x=t+q*a
        if not x.real>0:return C('nan')
        e=x.expint(1)
        j=(-x).exp()-x*e
        return [y*y*j,(1-2*y*y)*j,(y*y-2)*j+J(t)-q*e/2][i]
    ans=C.integral(f,0,1,abs_tol=1e-24,rel_tol=1e-24)
    assert ans.imag.contains(0) and ans.real.rad()<A('1e-17')
    return ans.real
def J(t):return (-t).exp()+t*(-t).ei()
def fields(t):
    b=[1,1,-2]
    if not t:j=A(1); low=zero('0.25'); high=zero(1)
    else:
        j=J(t)
        low=[massive(t,A(1)/4,i) for i in range(3)]
        high=[massive(t,A(1),i) for i in range(3)]
    return [(f*j/3,h-4*l+f*j,h) for f,l,h in zip(b,low,high)]
def add(*xs):return tuple(sum(w*v[i] for w,v in xs) for i in range(3))
S,D,V=fields(0)
N0=B0*g
def scalar(t):
    h=massive(t,A(1),0)
    return J(t)/3,h-4*massive(t,A(1)/4,0)+J(t),h
def solve(f,hi='10'):
    l=A('1e-14'); u=A(hi)
    assert f(l)>0 and f(u)<0
    for i in range(35):
        m=(l+u)/2
        if f(m)>0:l=m
        else:u=m
    return l,u
def fit(name,F,n):
    B,N,H=F
    p=N/B
    good=B>0 and H>0 and abs(B/B0-1)<A('.01') and abs(N/N0-1)<A('.01') and abs(p/g-1)<A('.01')
    show(name,n,B,N,p,H,good)
def exactN(base,n):
    l,u=solve(lambda t:scalar(t)[1]-(N0-base[1])/n)
    t=l.union(u)
    j=J(l).union(J(u))
    xi=(base[0]+n*j/3-B0)/(2*n*j)
    h=base[2]+n*scalar(u)[2]-(base[0]+n*j/3-B0)
    show('N and B by improvement, t xi A1 floor',t,xi,h)
    assert h>0
for nv in range(4):
    total=B0*3+2*nv
    nd=(N0-V[1]*nv-total*S[1])/(D[1]-S[1])
    show('massless V S D',nv,total-nd,nd)
for tx in [0,A('1e-10'),A('.0001')]:
    d=fields(tx)[1]
    base=add((1,V),(3,d))
    show('neutrino t',tx)
    for n in [4,4.5,5,6,8]:
        fit('zero',add((1,base),(n,S)),n)
        for k in [0,n-1]:
            f=add((1,base),(k,S))
            if f[0]<B0<f[0]+(n-k)*S[0]:
                l,u=solve(lambda t:f[0]+(n-k)*J(t)/3-B0)
                sl,su=scalar(l),scalar(u)
                s=tuple(a.union(b) for a,b in zip(sl,su))
                show('degenerate B t' if k==0 else 'last only B t',l.union(u))
                fit('minimal',add((1,f),(n-k,s)),n)
    exactN(base,5)
M=A('1.22089e19')
cut=(2*A.pi()/B0).sqrt()*M
low=A('1e-6')
show('cutoff GeV; B required for 1 keV',cut,2*A.pi()*(M/low)**2)
for m in ['.000511','.2','80','91']:
    show('mass GeV t at low high',m,(A(m)/low)**2,(A(m)/cut)**2)
a=2*A.pi()/(7*(cut/A('.2')).log())
required=(V[1]*9-B0*g*A('1.01')**2)/(8*V[1])
show('alpha_s, correction fraction, coefficient on alpha_s/pi',a,required,required*A.pi()/a)
print('running perturbation screen')
for c in [1,10,100,150]:
    minN=V[1]*(1+8*(1-c*a/A.pi()))
    show(c,minN,minN>B0*g*A('1.01')**2)
f=add((1,V),(3,fields(A('1e-10'))[1]),(4,scalar(A('1e-8'))),(1,scalar(A('.224712754'))))
fit('follow-up gapped candidate',f,5)
assert abs(f[0]/B0-1)<A('.01') and abs(f[1]/N0-1)<A('.01') and abs(f[1]/f[0]/g-1)<A('.01')
t=(A(91)/cut)**2
show('maximum vector shift at gravity cutoff',13*t*(1-t.log()))
assert 13*t*(1-t.log())<A('1e-30')
assert 13*(-A(261121)).exp()<A('1e-1000')
show('equal-temperature effective two-state neutrino count for 4 complex fields',A(32)/7)
def cand(q):
    out=zero(q)[2]
    for t,n,i in [('1e-10',3,1),('1e-8',4,0),('.224712754',1,0)]:
        out+=n*massive(A(t),q,i)
    return out
# For Q > 4 the short series is insufficient. Resum the logarithmic terms
# at higher precision with a longer truncation. Only the massless vector needs it.
def vect(q):
    m=A.const_euler()+q.log()
    def moment(n):
        return A(factorial(n)**2)/factorial(2*n+1)
    u=-m-mu(0,0,True)
    k=A(1)/3-2+q*((m-1)*(moment(1)/5-2*moment(1))+mu(1,1,True)-2*mu(0,1,True))
    for n in range(1,301):
        z=(-1)**(n+1)*q**n*moment(n)/factorial(n)
        u+=z/n
        if n>=2:k+=z*(A(1)/(2*n+3)-2)/(n-1)
    return k+1-q*u/2+A(0,'1e-20')
assert vect(A(1)).overlaps(V[2])
show('extra paired p(.25)',(cand(A(1)/4)-4*cand(A(1)/16)+3*f[0])/f[0])
for q in [4,16,64,256]:
    with ctx.workprec(384):
        q=A(q)
        val=vect(q)
        for t,n,i in [('1e-10',3,1),('1e-8',4,0),('.224712754',1,0)]:
            val+=n*massive(A(t),q,i)
        show('Q A',q,val)
def j3(t):return ((-t).exp()-t*J(t))/2
limit=2*(4*j3(A('1e-8'))+j3(A('.224712754'))-3*j3(A('1e-10'))-1)
show('limit Q A',limit)
assert limit<0
