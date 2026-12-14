"""Solve d b = -a*a, test the next obstruction for two joint directions."""
from obstruction import *
def lift(M,v):
    z={}
    for u,c in v.items():add(z,M.transfer(u,True),c)
    return z
def solve(M,w):
    v=w;z={}
    for n in range(7):
        h=H(v)
        add(z,h,sign(n))
        if not h:break
        v=M.delta(h)
    r=M.retract(w)
    T=Span()
    for u in basis(True)[1]:
        if char(u)==0:T.push(M.transfer(u),{u:-1})
    left,b=T.reduce(r,{})
    assert not left
    add(z,lift(M,b))
    d=M.delta(z)
    add(d,cech(z));add(d,w,-1)
    assert not d
    return z
for f,ix in [((1,1,1,0),[12,16,17,21,22,23]),((0,1,1,1),[13,17,19,22,24,25])]:
    M=Model(f)
    E,dec=compute(M,True)
    A=[lift(M,v) for u,v in E[1].items() if char(u)==0]
    B=[u for u in E[2] if char(u)==0]
    print('f, chosen indices',f,ix,'strict squares',[len(mul(v,v)) for v in A])
    a={}
    for i in ix:add(a,A[i])
    p=mul(a,a);closed(M,p)
    print('first, square sizes',len(a),len(p))
    z=solve(M,p)
    print('second-order primitive size',len(z))
    q=mul(a,z);add(q,mul(z,a))
    closed(M,q)
    left,r=dec[2].reduce(M.retract(q),{})
    assert not left
    print('cubic obstruction up to sign',len(q),[(B.index(k),v) for k,v in r.items()])
