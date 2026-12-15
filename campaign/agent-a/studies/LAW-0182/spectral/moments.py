"""Exact ambiguity for propagation factors, independent of parent measurements."""
from fractions import Fraction as F
from math import prod,lcm,comb
import mpmath as mp
mp.mp.dps=220
y=[0,2,7,16,28,41,56,72,87,100,112,121,126,128]
def bary(v):
    den=[prod(i-j for j in v if i!=j) for i in v]
    return [lcm(*den)//d for d in den]
def check(x,T):
    w=bary(x)
    for j in range(T+1):
        assert sum(a*v**j for a,v in zip(w,x))==0
    s=sum(a*v**(T+1) for a,v in zip(w,x))
    assert s>0 and len(x)==T+2
    return w
w=check(y,12)
total=sum(w[1::2])
print('nodes',*y)
print('signed numerators',*w)
print('total by sign',total)
print('lowest masses',F(w[-1],total),-F(w[-2],total))
for p in [F(1,8),F(7,25),F(1,2)]:
    v=[p+(1-p)*F(j,160) for j in y]
    for j in range(13):
        for h in [F(1),F(1,2),F(0)]:
            assert sum(a*(t**j+h*t**(12-j)) for a,t in zip(w,v))==0
print('affine and reflected rational moments verified')
w25=check(list(range(26)),24)
assert w25==[(-1)**(25-j)*comb(25,j) for j in range(26)]
print('T=24 calibration regenerated with 13 poles per rival')
fmt=lambda x:mp.nstr(x,11)
print('type shell q E_lowA E_lowB fractionA fractionB C24_A C24_B fractional-split pass')
for f in [False,True]:
    M=mp.log(mp.mpf(11)/10) if f else 0
    for label,q in [(str(L)+'x'+str(d), 2*mp.sin(mp.pi/L)*mp.sqrt(d)) for L in (4,6) for d in (1,2)]+[
                    ('small',mp.mpf('0.01')),('smaller',mp.mpf('1e-5'))]:
        x0=mp.exp(-mp.sqrt(M*M+9*q*q))
        x1=mp.exp(-mp.sqrt(M*M+q*q))
        mm=[]
        held=[]
        for sign in [1,-1]:
            poles=[(x0+(x1-x0)*u/128,mp.mpf(sign*a)/total) for u,a in zip(y,w) if sign*a>0]
            s=1 if f else -1
            vals=[(x,t*(1+s*x**12)) for x,t in poles]
            Z=sum(a for x,a in vals)
            rho=mp.mpf('0.5') if f else 1
            def C(T,j,reverse=False):
                a,b=(rho,1) if reverse else (1,rho)
                h=Z*(1+rho) if f else Z
                return sum(A*(a*x**j+b*x**(T-j))/(1+s*x**T) for x,A in vals)/h
            if f:assert abs(C(12,0)+C(12,12)-1)<1e-60
            if label=="6x1": held.append([C(T,T//2) for T in [48,96,192,384,768]])
            mm.append(([-mp.log(vals[-1][0]),vals[-1][1]/Z,C(24,12)],
                       [C(12,j,rev) for j in range(13) for rev in [False,True]]))
        assert max(abs(fr-br) for fr,br in zip(mm[0][1],mm[1][1]))<1e-60
        a,b=mm[0][0],mm[1][0]
        rel=abs(b[2]/a[2]-1)
        print('F' if f else 'B',label,fmt(q),*[fmt(t) for p in zip(a,b) for t in p],fmt(rel),rel>.01)
        if held:
            for T,(u,v) in zip([48,96,192,384,768],zip(*held)):
                print('extended T C_A C_B split alarm',T,fmt(u),fmt(v),fmt(abs(1-v/u)),abs(1-v/u)>.01)
        if label=='smaller':
            print('speed check',*[fmt(mp.sqrt(j[0]**2-M*M)/q) for j in (a,b)])
joint=check(list(range(38)),36)
for sign in [1,-1]:
    nodes=[F(i+1,40) for i in range(38)]
    residues=[p*(1+sign*x**12)*(1+sign*x**24) for p,x in zip(joint,nodes)]
    assert sum(residues)==0
    for T in (12,24):
        for j in range(T+1):
            assert sum(a*x**j/(1+sign*x**T) for x,a in zip(nodes,residues))==0
print('simultaneous T12+24 exact rational check with 19 levels per spectrum')
