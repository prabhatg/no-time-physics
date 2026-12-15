import mpmath as m
import sympy as s
# bulk Hessian via metric, no field-equation substitution
t,x,y,z=s.symbols('t x y z')
X=(t,x,y,z)
f=s.Function('b')(t,z)
g=(-1,s.exp(2*f),s.exp(-2*f),1)
d=range(4)
def G(i,j,k):
    return s.simplify((int(i==k)*s.diff(g[i],X[j])+int(i==j)*s.diff(g[i],X[k])-int(j==k)*s.diff(g[j],X[i]))/(2*g[i]))
from functools import lru_cache
G=lru_cache(None)(G)
R=sum(sum(s.diff(G(i,j,j),X[i])-s.diff(G(i,i,j),X[j])+sum(G(i,i,k)*G(k,j,j)-G(i,j,k)*G(k,i,j) for k in d) for i in d)/g[j] for j in d)
assert s.simplify(R-2*(f.diff(t)**2-f.diff(z)**2))==0
print("R/2",s.simplify(R/2))
def test(T,prec):
    m.mp.dps=prec
    P=m.pi
    def terms(y):
        if y==0 or y>=T*T:return (0,0)
        v=P*y*y/24
        pol=1-9*v+8*v**2-4*v**3/3
        K=pol*m.exp(-v)
        L=v*(-9+16*v-4*v*v-pol)*m.exp(-v)
        h=T*m.sqrt(T*T-y)
        b=m.acosh(T/m.sqrt(y))
        I=(h-y*b)/2
        J=(h*(2*T*T-y)-y*y*b)/8
        U=L/30-K/6
        return J*U+y*I*L/180, (J-y*I)*U/3-y*I*L/180
    pts=[a for a in [0,1,3,6,10,16,24,40] if a<T*T]+[T*T]
    return [8*P/m.sqrt(6)*m.quad(lambda y:terms(y)[i],pts) for i in (0,1)]
print('depth Ric00 sumRicii preferred-frame residual precision delta')
for T in (4,8,16,32,64):
    u,v=test(T,32)
    a,b=test(T,45)
    e=max(abs(u-a),abs(v-b))
    print(T,*(m.nstr(q,13) for q in (a,b,a+b)),m.nstr(e,4))
    assert e<m.mpf('1e-19')
assert max(abs(a-.5),abs(b+.5),abs(a+b))<.005
