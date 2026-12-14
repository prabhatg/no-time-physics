"""Exact polynomial transfer and ranks for the specified rays."""
from variation import Base,combine
from obstruction import mul,add,cech,basis,H,project,include,char,closed
from sympy import zeros,Symbol,Rational
import sys
t=Symbol('t')

def transfer(M,family,u):
    work={0:include(u)}
    total={}
    for _ in range(30):
        tmp={}
        for n,w in work.items():
            add(tmp.setdefault(n,{}),M.delta(w))
            for j,a in enumerate(family,1):
                add(tmp.setdefault(n+j,{}),mul(a,w))
        work={}
        for n,v in tmp.items():
            add(total.setdefault(n,{}),project(v))
            h=H(v)
            if h: work[n]={k:-c for k,c in h.items()}
        if not work:return total
    raise ValueError('nonterminating tail')

def check(M,family):
    for n in range(1,2*len(family)+1):
        x={}
        if n<=len(family):
            x=cech(family[n-1])
            add(x,M.delta(family[n-1]))
        for i,a in enumerate(family,1):
            if 1<=n-i<=len(family):add(x,mul(a,family[n-i-1]))
        assert not x
    B=basis(False)
    result=[]
    for h in [0,2,1]:
        U={d:[u for u in us if char(u)==h] for d,us in B.items()}
        blocks=[]
        for d in (-1,0,1):
            m=zeros(len(U[d+1]),len(U[d]))
            for j,u in enumerate(U[d]):
                for n,v in transfer(M,family,u).items():
                    for k,c in v.items():m[U[d+1].index(k),j]+=c*t**n
            if blocks:assert all(x.expand()==0 for x in m*blocks[-1])
            blocks.append(m)
        def counts(ms):
            a,b,c=[m.to_DM().rank() for m in ms]
            assert a==ms[0].cols and a+b==ms[1].cols
            p=ms[2].cols-b-c
            q=ms[2].rows-c
            assert p-q==3
            return (p,q)
        gen=counts(blocks)
        for x in [0,1,Rational(-2,3),Rational(7,5)]:
            ct=counts([m.subs(t,x) for m in blocks])
            assert ct==(gen if x else (9,6) if h==0 else (7,4)),(h,x,gen,ct)
        result.append(gen)
    l,q,r=[j for i,j in result]
    print('generic and 1, -2/3, 7/5',result,'beta',(3*(q+r),3*(l+r),3*(l+q)))
    return l,q,r

def run(f):
    base=Base(f)
    sets=[[16],[12,13,16,17],[18,19,22,23]] if f=='0111' else [[12,13,15,16],[17,18,20,21]]
    for ids in sets:
        for cs in ([[1]*len(ids)] if f=='0111' else [[1]*len(ids),[1,2,3,4]]):
            print(f,ids,cs)
            a=combine([base.A[i] for i in ids],cs)
            print('arrows',sorted(set((i,j) for i,j,*_ in a)))
            check(base.M,[a])
if __name__=='__main__':run(sys.argv[1])
