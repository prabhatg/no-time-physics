"""Recover every invariant cubic obstruction and integrate its symmetric tensor."""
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
def dual(b,a):
    out=defaultdict(int)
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
                key=(j,s,m,o,C,D)
                if True:
                    p=(g-1)*r+d*(r+u+l.bit_count())+pm(k,l)
                    p+=(g-1+u)*(C.bit_count()-1)+(d+h)*(C.bit_count()+D.bit_count()-2+m.bit_count())+pm(k+l,m)
                    out[key]+=sign(p+G[j][0])*c*v
            # b z a
            if s==j and R==16-(R&-R) and S==16-(S&-S) and e+r<=4 and g+u<=4:
                C=2*(R&-R)-(1<<(e-1))
                D=2*(S&-S)-(1<<(g-1))
                o=tuple(-1-p-q for p,q in zip(x,y))
                key=(t,i,m,o,C,D)
                if True:
                    w=G[i][0]-G[t][0]-m.bit_count()
                    p=(g-1)*(C.bit_count()-1)+d*(C.bit_count()+D.bit_count()-2+m.bit_count())+pm(k,m)
                    p+=(g-1+D.bit_count()-1)*r+(d+w)*(r+u+l.bit_count())+pm(k+m,l)
                    out[key]+=sign(p+G[j][0])*c*v
    return {u:x for u,x in out.items() if x}
def make(f):
    global T,M,A,lookup
    M=Model(f)
    E,dec=compute(M,True)
    A=[lift(M,v) for u,v in E[1].items() if char(u)==0]
    T=Span()
    for u in basis(True)[1]:
        if char(u)==0:T.push(M.transfer(u),{u:-1})
    lookup=defaultdict(list)
    for j,a in enumerate(A):
        for i,b in enumerate(A):
            for key,c in dual(b,a).items():lookup[key].append((i,j,c))
    print('dual keys',len(lookup),flush=True)
def job(pair):
    i,j=pair
    w=mul(A[i],A[j])
    if i!=j:add(w,mul(A[j],A[i]))
    if not w:return {}
    z=solve(M,w)
    res=defaultdict(int)
    for k,v in z.items():
        for a,b,c in lookup.get(k,()):res[a,b]+=v*c
    return {k:v for k,v in res.items() if v}
if __name__=='__main__':
    import sys,multiprocessing as mp,re
    tag=sys.argv[1];f=tuple(map(int,tag));make(f)
    n=len(A);O=defaultdict(int)
    pairs=list(combinations_with_replacement(range(n),2))
    with mp.get_context('fork').Pool(3) as pool:
        for (i,j),res in zip(pairs,pool.imap(job,pairs)):
            for (a,b),v in res.items():O[a,tuple(sorted((b,i,j)))]+=v
    O={k:v for k,v in sorted(O.items()) if v}
    with open('cubic'+tag+'.csv','w') as h:
        for (a,t),v in O.items():print(a,*t,v,sep=',',file=h)
    print('nonzero terms',len(O))
    ix=[12,16,17,21,22,23] if tag=='1110' else [13,17,19,22,24,25]
    vec=[sum(v for (i,t),v in O.items() if i==j and set(t)<=set(ix)) for j in range(n)]
    print('reconstructed',vec)
    raw=[l.split('sign ')[1] for l in open('trace.log') if l.startswith('cubic trace')][tag=='0111']
    import ast
    expected=ast.literal_eval(re.sub(r'Fraction\((-?\d+), 1\)',r'\1',raw))
    assert vec==expected
    W=defaultdict(int)
    for (a,t),v in O.items():W[tuple(sorted((a,)+t))]+=Q(v,4)
    for t,v in W.items():
        for a in set(t):
            u=list(t);u.remove(a)
            assert O.get((a,tuple(u)),0)==v*t.count(a),(a,t,v,O.get((a,tuple(u)),0))
    print('gradient verified',len(W),'quartic monomials')
    with open('quartic'+tag+'.csv','w') as h:
        for t,v in sorted(W.items()):print(*t,v,sep=',',file=h)
