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
    T=Span();cols=[]
    for u in basis(True)[1]:
        if char(u)==0:T.push(M.transfer(u),{u:-1})
    left,b=T.reduce(r,{})
    assert not left
    add(z,lift(M,b))
    d=M.delta(z)
    add(d,cech(z));add(d,w,-1)
    assert not d
    return z
# Top trace of b a z + b z a. Enumerate b and a, look up complementary z.
def pm(k,l):
    return sum((k&(bit-1)).bit_count() for bit in (1,2,4) if l&bit)
def trace3(b,a,z):
    result=0
    for (i,j,k,x,A,B),c in b.items():
        if A&(A+1) or B&(B+1):continue
        e=A.bit_length();g=B.bit_length()
        d=G[j][0]-G[i][0]-k.bit_count()
        for (s,t,l,y,R,S),v in a.items():
            if k&l or (t!=i and s!=j):continue
            m=7-k-l
            r=R.bit_count()-1;u=S.bit_count()-1
            h=G[t][0]-G[s][0]-l.bit_count()
            # b a z
            if t==i and R&-R==1<<(e-1) and S&-S==1<<(g-1):
                C=16-(1<<(R.bit_length()-1));D=16-(1<<(S.bit_length()-1))
                o=tuple(-1-p-q for p,q in zip(x,y))
                val=z.get((j,s,m,o,C,D),0)
                if val:
                    p=(g-1)*r+d*(r+u+l.bit_count())+pm(k,l)
                    p+=(g-1+u)*(C.bit_count()-1)+(d+h)*(C.bit_count()+D.bit_count()-2+m.bit_count())+pm(k+l,m)
                    result+=sign(p+G[j][0])*c*v*val
            # b z a
            if s==j and R==16-(R&-R) and S==16-(S&-S) and e+r<=4 and g+u<=4:
                C=2*(R&-R)-(1<<(e-1))
                D=2*(S&-S)-(1<<(g-1))
                o=tuple(-1-p-q for p,q in zip(x,y))
                val=z.get((t,i,m,o,C,D),0)
                if val:
                    w=G[i][0]-G[t][0]-m.bit_count()
                    p=(g-1)*(C.bit_count()-1)+d*(C.bit_count()+D.bit_count()-2+m.bit_count())+pm(k,m)
                    p+=(g-1+D.bit_count()-1)*r+(d+w)*(r+u+l.bit_count())+pm(k+m,l)
                    result+=sign(p+G[j][0])*c*v*val
    return result
def trace(v):return sum(c*sign(G[j][0]) for (i,j,k,x,a,b),c in v.items() if i==j and x==(-1,)*8 and k==7 and a==b==15)
def checkPair(A,B):
    T=Span();cols=[]
    for y in B:
        out={}
        for (i,j,k,x,a,b),c in y.items():
            if a!=16-(a&-a) or b!=16-(b&-b):continue
            r=2*(a&-a)-1;t=2*(b&-b)-1
            l=7-k
            d=G[i][0]-G[j][0]-l.bit_count()
            p=(t.bit_count()-1)*(a.bit_count()-1)+d*(a.bit_count()+b.bit_count()-2+k.bit_count())+pm(l,k)
            out[j,i,l,tuple(-1-s for s in x),r,t]=c*sign(p+G[i][0])
        col={i:v for i,z in enumerate(A) if (v:=sum(c*z.get(u,0) for u,c in out.items()))}
        cols.append(col);T.push(col,{})
    print('Serre rank',len(T.piv))
    assert len(T.piv)==len(A)==len(B)
    return cols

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
    cols=checkPair(A,[lift(M,E[2][k]) for k in B])
    ans=[trace3(b,a,z) for b in A]
    print("cubic trace obstruction up to sign",ans)
    import re
    line=[x for x in open('direct.out') if x.startswith('cubic obstruction')][int(f[0]==0)]
    out={}
    for i,n,d in re.findall(r'\((\d+), Fraction\((-?\d+), (\d+)\)\)',line):
        add(out,cols[int(i)],Q(int(n),int(d)))
    assert any(ans) and ans==[out.get(i,0) for i in range(len(A))]
    print('direct reduction and trace agree')
