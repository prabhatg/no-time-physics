from flint import arb as A,acb as C,ctx
from scipy.integrate import quad
import math
import z3 as z
ctx.prec=192
B=8*A(2).log()/3
def show(*args): print(*(x.str(10) if isinstance(x,A) else x for x in args))
def raw(q):
    def f(v,analytic):
        x=q*v*(1-v)
        y=(1-2*v)**2
        ans=C(0)
        for s,d,t in zip([64,0,84,0,2],[0,64,0,11,0],[A(1)/2,1,2,4,8]):
            if not (t+x).real>0:return C('nan')
            ans+=(s*y+d*(1-2*y))*((t+x)*(1+x/t).log()-x)
        return ans
    u=C.integral(f,0,1,abs_tol=1e-28,rel_tol=1e-27)
    assert u.imag.contains(0) and u.real.rad()<A('1e-17')
    return u.real/B
def pair(q): return raw(4*q)-4*raw(q)
P=pair(A(1)/4)
H=pair(A(1)/16)
D=pair(A(1)/64)
def f(y,q):return 12*q*q/((y+4*q)*(y+q))
def weight(y):return (4*y*y+5*y+1)/3
for t in [A(0),A('.01')]:
    p,h=P*(1-t),H*(1+t)
    ratio=h/p
    se=(1-ratio)/(16*ratio-1)
    w=p*weight(se)
    x=se/(w-1)
    k=x.sqrt()
    third=w*f(se,A(1)/64)
    assert 0<x<A('.25') and se>10 and w>60
    assert w*f(se,A(1)/4).overlaps(p) and w*f(se,A(1)/16).overlaps(h)
    assert (w*x/(x+se)).contains(1)
    assert abs(third/D-1)>A('.01') or abs(third/D-1)<A('.01')
    print('tolerance, low P, high H, s, W, Qzero, kzero, pole residue/B^-1, p(.125), reference, relative difference')
    print(*(v.str(15) for v in [t,p,h,se,w,x,k,-w/(w-1),third,D,third/D-1]))
s,t,x,r,w,q=z.Reals('s t x r w q')
def reject(name,*args):
    solver=z.SolverFor('QF_NRA');solver.add(*args)
    ans=solver.check()
    print(name,ans)
    assert ans==z.unsat
def R(s):return (s+1)/(16*s+1)
def F(s):return (4*s*s+5*s+1)/3
reject('r tangent',s>=0,t>=0,R(s)<R(t)-15*(s-t)/(16*t+1)**2)
reject('weight tangent',s>=0,t>=0,3*F(s)<3*F(t)+(8*t+5)*(s-t))
reject('depletion remainder',x>0,x<=z.Q(1,4),4*x*x-5*x+1<0)
reject('depletion slope',t>=10,x>0,x<=z.Q(1,4),4*(t+x)**2<4*x*x-5*x+1)
reject('reciprocal tangent',s>=0,t>=0,x>0,(s+x)*(t+x)-(s+x)*(s-t)>(t+x)**2)
reject('wrong-sign residue',s>0,w>1,x*(w-1)==s,q>0,q!=x,
       (q+s)/(q*(s-(w-1)*q))!=1/q-w/((w-1)*(q-x)))
def rr(y):return (y+1)/(16*y+1)
a=A('.01');b=A(1000)
zeta=(H/P-rr(b))/(rr(a)-rr(b))
v=P*zeta*weight(a);u=P*(1-zeta)*weight(b)
assert v>0 and u>0
assert (v*f(a,A(1)/4)+u*f(b,A(1)/4)).overlaps(P)
assert (v*f(a,A(1)/16)+u*f(b,A(1)/16)).overlaps(H)
y=A(1)/16
Y=1-v*y/(y+a)-u*y/(y+b)
assert Y<0
print('earlier zero witness s low, high, weights low, high, A(.0625)/B',*(i.str(11) for i in [a,b,v,u,Y]))
t=(P-H)/(16*H-P)
x=t/(P*weight(t)-1)
a1=1-P*weight(t)*x/t
print('linear-only Taylor prediction at exact zero',a1.str(11))
for delta in ['-.01','0','.01']:
    p=(1+A(delta))*P
    h=(1-A(delta))*H
    s=(p-h)/(16*h-p)
    cond=2*15*(h/p)/((1-h/p)*(16*h/p-1))
    print('relative P shift, opposite H shift, atom location, local relative condition',delta,s.str(11),cond.str(11))
