from tower import *
import sympy as sy
j=sy.symbols('j')
r=1-4*j
# Scalar kernels: S=(1-2v)^2 F, F=exp(-u*v*(1-v)), u=tau*k^2.
# <S>=1/3-u/30, <F>=1-u/6 through first order.
u=sy.symbols('u')
S=sy.Rational(1,3)-u/30
Z=1-u/6
As=S-2*j
Bs=S/2+r/2-r*Z-r**2*u*Z/4
Ad=Z-2*S
Bd=-S
assert sy.expand((As+Bs).subs(u,0))==0
def coeff(a,b,n):
    expr=sum(i*a.subs(j,w)+g*b for i,g,w in zip(s,f,xi))
    return sy.expand(expr).coeff(u,n)
assert coeff(As,Ad,0)==coeff(Bs,Bd,0)==0
assert coeff(As,Ad,1)==-F(25,2) and coeff(Bs,Bd,1)==-F(22,189)
assert sy.expand(Ad).coeff(u,1)==-F(1,10) and As.coeff(u,1)==-F(1,30)
def run(L,k):
    h=1/A(L)**2
    Q=1/A(k)**2
    K=[(A(str(m)),i,g,A(str(j))) for m,i,g,j in zip(x,s,f,xi)]
    def integral(col):
        def fm(v,ana):
            z=0
            for m,i,g,j0 in K:
                w=h*(m+Q*v*(1-v))
                if not w.real>0:return C('nan')
                t=1-4*j0
                H=(h*m).expint(2)/h
                F0=w.expint(2)/h
                S0=(1-2*v)**2*F0
                if col==0:
                    z+=i*(S0-2*j0*H)+g*(F0-2*S0)
                else:
                    z+=i*(S0/2+t*H/2-t*F0-t*t*Q*w.expint(1)/4)-g*S0
            return z
        z=C.integral(fm,0,1,abs_tol=1e-22,rel_tol=1e-24)
        assert z.imag.contains(0)
        return z.real
    a,b=integral(0),integral(1)
    a0=sum(A(str(di))*(m*h).expint(2)/h for di,(m,*rest) in zip(d,K))/3
    assert a>0 or a<0
    def gate(v):
        assert abs(v)>A('.01') or abs(v)<A('.01')
        return int(abs(v)<A('.01'))
    print(L,k,*(tick(z) for z in (a0,a,b,b/a,a/a0)),int(a>0),gate(1+b/a),gate(a/a0-1),sep=',',flush=True)
print('Lambda,1/k,soft,A,B,ratio,drift,positive,einstein,small')
for L in (4,8,16,64,128):
    for k in (4,2):run(L,k)
