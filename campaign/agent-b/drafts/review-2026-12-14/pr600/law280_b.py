# Agent B checks of LAW-0280 (#600)
import sympy as sp
# 1. ratios reported
print("kinetic plus/cross:",round(.01385542/.01163727,4)," uniform plus/cross:",round(.24487321/.21652149,4))
# 2. A diffeomorphism-invariant vacuum term Lambda*sqrt(g) gives equal uniform terms for both traceless shears
e=sp.symbols('e')
def sqrtg2(h):
    g=sp.eye(4)+e*h
    return sp.series(sp.sqrt(g.det()),e,0,3).removeO().coeff(e,2)
X=sp.zeros(4); X[0,1]=X[1,0]=1
P=sp.zeros(4); P[0,0]=1; P[1,1]=-1
print("second-order sqrt(g) coefficient: cross",sqrtg2(X)," plus",sqrtg2(P))
# 3. pointwise identity check K_X+K_P numerator at random momenta (zero external momentum)
import numpy as np
rng=np.random.default_rng(280)
worst=0
for _ in range(2000):
    p=rng.uniform(-np.pi,np.pi,4); m=.25
    s=np.sin(p); M=m+np.sum(1-np.cos(p)); L=M*M+s@s
    tot=0
    for h in [np.array([[0,1,0,0],[1,0,0,0],[0,0,0,0],[0,0,0,0.]]),np.diag([1,-1,0,0.])]:
        w=h@s; tot+=4*(2*(s@w)**2-L*(w@w))/L**2
    u,v=s[0]**2,s[1]**2; R=M*M+s[2]**2+s[3]**2
    worst=max(worst,abs(tot-(-8*(u+v)*R/L**2)))
print("max |K_X+K_P - (-8(u+v)R/L^2)| over 2000 points:",worst)
# 4. one-loop beta coefficients quoted
print("b3 SM (6 flavours) = -11 + 2/3*6 =",-11+sp.Rational(2,3)*6," b2 =",-sp.Rational(22,3)+4+sp.Rational(1,6))
