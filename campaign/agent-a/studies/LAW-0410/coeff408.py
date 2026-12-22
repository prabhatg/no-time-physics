"""Independent exact gauge-only RGE coefficients, no running. Python stdlib."""
from fractions import Fraction as F
from math import prod

def rep(n,d):
    # Abelian entries are normalized charge squared. Other entries are dimensions.
    if n==1: return F(d),F(d),1
    if d==1: return 0,0,d
    C=(F(n*n-1,2*n) if n==d else F(n) if d==n*n-1 else
       F((n+2)*(n-1),n) if d==n*(n+1)//2 else
       F((n-2)*(n+1),n) if d==n*(n-1)//2 else None)
    assert C is not None
    return C,C*d/(n*n-1),d

def coefficient(group, fields):
    N=range(len(group))
    G=[n if n>1 else 0 for n in group]
    a=[F(-11*g,3) for g in G]
    b=[[F(-34*G[i]**2*(i==j),3) for j in N] for i in N]
    for kind,m,r in fields:
        f=kind=='W'
        k=F(m,1 if kind=='C' else 2)
        C,T,D=zip(*(rep(n,d) for n,d in zip(group,r,strict=True)))
        for i in N:
            t=k*T[i]*(prod(D)//D[i])
            a[i]+=t*F(4 if f else 1,3)
            for j in N:
                b[i][j]+=t*(4*C[j]+F(20 if f else 2,3)*G[i]*(i==j))
    return [a]+b

q=F(3,8)
for name,g,f,benchmark in [
    ('LR',(2,2,1,3),
     [('W',3,x) for x in [(2,1,q/9,3),(1,2,q/9,3),(2,1,q,1),(1,2,q,1)]]+
     [('R',1,(2,2,0,1)),('C',1,(1,3,4*q,1))],
     ('R',3,(2,2,0,1))),
    ('421',(2,1,4),
     [('W',3,(2,0,4)),('W',6,(1,F(1,4),4)),('C',1,(2,F(1,4),1)),('C',1,(1,1,10))],
     ('C',1,(2,F(1,4),15)))]:
    for tag,fields in [('minimal',f),('1911.11411',f+[benchmark])]:
        print(name,tag)
        for row in coefficient(g,fields):
            print(' '.join(map(str,row)))

def trace(group,fields):
    s=[F(0)]*len(group)
    for k,r in fields:
        C,T,D=zip(*(rep(n,d) for n,d in zip(group,r,strict=True)))
        for i in range(len(group)):
            s[i]+=k*T[i]*(prod(D)//D[i])
    return s

triples=[(6,q*4/9),(3,q*4/9),(1,4*q)]
lr=[(1,x) for x in [(3,1,0,1),(1,3,0,1),(1,1,0,8),(1,1,0,1)]]
lr+=[(2,(1,1,q*4/9,3))]*3  # 10 real and 126 complex six
lr+=[(2,(3,1,t,d)) for d,t in triples]
lr+=[(2,(1,3,t,d)) for d,t in triples[:-1]]
lr+=[(2,(2,2,t,d)) for d,t in [(8,0),(3,q*16/9),(3,q*16/9),(1,0)]]
four=[(1,x) for x in [(1,0,15),(3,0,1),(1,0,1),(1,0,6)]]
four+=[(2,x) for x in [(1,0,6),(3,0,10),(1,0,10),(1,1,10),(2,F(1,4),15),(2,F(1,4),15)]]
for g, fields, lower in [((2,2,1,3),lr,(F(24,5),0,0)),((2,1,4),four,(F(64,5),0,5))]:
    S=trace(g,fields)
    proj=[(3*S[1]+2*S[2])/5,S[0],S[-1]]
    total=[x+y for x,y in zip(proj,lower)]
    assert total==[F(352,5),72,74]
    print("MU scalar trace",*S,"projected + MI",*total)
