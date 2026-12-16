from math import gcd
from fractions import Fraction as R
import sympy as S
import z3 as z
from flint import arb,ctx
ctx.prec=180

# 5-site controls. Columns B,C,y0,y1,y2,y3.
metric=S.diag(0,0,1,-1,-1,-1)
metric[0,1]=metric[1,0]=1
for t,h,expected in [(1,[3,3,4,4,3],False),(0,[3,4,4,5,3],True)]:
    V=S.Matrix([[1,0,0,0,0,0],[0,0,1,1,0,0],[0,-1,0,0,0,0],
                [0,-3,-1,0,-1,0],[1,-4,-3,-t,0,t-1]])
    G=V*metric*V.T
    assert all(G[i,j]==0 for i in range(5) for j in range(5) if abs(i-j)<=1)
    heights=S.Matrix(h)*S.Rational(3,8)
    # Existence of a null height covector. Separations at r=1/4.
    pos=(heights.T*G.inv()*heights)[0]
    assert pos>0 and G.det()<0 and all(1<b<2 for b in heights)
    q=lambda i,j: -G[i,j]/(8*heights[i]*heights[j])
    assert all(q(i,j)>0 for i in range(5) for j in range(i+2,5)) and q(0,4)<1
    v=q(1,3)*q(0,4)/(q(0,3)*q(1,4))
    gap=min(abs(v-S.Rational(p,d)) for d in range(1,5) for p in range(d+1))
    assert (gap>2*S.Rational(1,32*4**2))==expected
    print('rational control', v, 'D',q(0,4),'norm',pos,'distance at H=4',gap,'passes',expected)
x,y,v,t,u=S.symbols('x y v t u')
assert S.integrate(12*(S.integrate(x*y,(y,0,1-x))+S.integrate((1-x)*(1-y),(y,1-x,1))),(x,0,1))==1
assert S.integrate(S.integrate(4*u**2*(t*t-u*u)**2/1536,(u,0,t)),(t,0,1))==S.Rational(1,40320)
print('continuum normalization 1/40320')
phi=list(range(65537))
for d in range(2,len(phi)):
    if phi[d]==d:
        for n in range(d,len(phi),d):
            phi[n]-=phi[n]//d
print('H  rational count  resolution  continuum floor  site-probability cap  power floor  max gain floor')
for k in range(1,9):
    H=4**k
    count=1+sum(phi[1:H+1])
    eps=R(1,32*H*H)
    m=1-12*eps*count
    cap=(arb(4)/H)**(arb(7)/8)*18/25
    target=arb(9*m.numerator)/(10*m.denominator)
    noise=target**2/cap
    gain=target/cap
    assert m>R(1,2)
    print(H,count,eps,m,*(v.str(10) for v in (cap,noise,gain)))
assert noise>10
a,b,c=z.Reals('a b c')
sol=z.Solver()
sol.add(a>=z.Q(9,10)*z.Q(m.numerator,m.denominator),b<=z.Q(1,6000),b>=0,c<=10,a*a<=b*c)
assert cap<arb(1)/6000 and sol.check()==z.unsat
print('last power constrained',sol.check())
# Multiplicative prediction by norm counts and gcd inversion.
def rho(k):
    result=R(1)
    for p,a in S.factorint(k).items():
        def norm(b):
            if b==0: return 1
            if p==2: return 2**b
            if p%4==3: return p**(2*(b//2))
            return (b+1)*p**b-b*p**(b-1)
        result*=R(norm(a)-norm(a-1),p**a)
    return result
for k in range(1,161):
    cnt=0
    for a in range(2*k):
        for b in range(2*k):
            j,r=divmod(a*a+b*b-k*k,2*k)
            if not r and gcd(a,b,k,j)==1:cnt+=1
    assert cnt==rho(k)*2*k
print('residue count checked k=1..160, first twelve rho',*(rho(k) for k in range(1,13)))
z0=S.Symbol('z')
p=S.Symbol('p')
for F,chi in [(1/(1-z0),0),((1-z0/p)/(1-z0)**2,1),((1+z0/p)/(1-z0**2),-1)]:
    assert S.simplify(F*(1-z0/p)-(1-z0/p)*(1-chi*z0/p)/((1-z0)*(1-chi*z0)))==0
print('rho summatory slope',(arb.pi()/4/arb(2).zeta()/arb.const_catalan()).str(12))
print('rho finite means',*[str(sum(map(rho,range(1,k+1)))/k) if k==10 else round(sum(float(rho(j)) for j in range(1,k+1))/k,7) for k in (10,100,1000,10000)])
