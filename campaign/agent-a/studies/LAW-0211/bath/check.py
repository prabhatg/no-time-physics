from trial import *
from collections import defaultdict

def kl(q,p):
    return q*(q/p).log()+(1-q)*((1-q)/(1-p)).log()
def tail(K,U,n,x):
    # x strictly on either side of n*K/U. Events include the threshold.
    p=A(K)/U
    if x<max(0,n+K-U) or x>min(n,K):return A(0)
    assert 0<x<n and 0<K-x<U-n
    return (-A(n)*kl(x/n,p)).exp().min((-A(U-n)*kl((K-x)/(U-n),p)).exp())
def risk(y,K,U,n):
    l=n*(-y*(1+tol)).exp()
    u=n*(-y*(1-tol)).exp()
    assert l<A(n)*K/U<u
    return tail(K,U,n,l)+tail(K,U,n,u)
def h(p):return -p*p.log()-(1-p)*(1-p).log()
def logcomb(m,k):return A(m+1).lgamma()-A(k+1).lgamma()-A(m-k+1).lgamma()
def census():
    rows=list(csv.DictReader(open('scores.csv')))
    held={str(q["key"]) for q in read() if q["r"]>=12000}
    assert len(held)==512
    for mode in ["fixed","poisson"]:
        G=[q for q in read() if str(q["key"]) in held and q["mode"]==mode]
        print(mode,"prior LAW-0210 ready ideal x1 x512",sum(min(q["near"],q["far"])>0 for q in G),sum(q["uncLapse"]==q["uncAgree"]==1 for q in G),*[sum(q[x+"lapse"]==q[x+"agree"]==1 for q in G) for x in ["x1","x512"]])
    old=list(csv.DictReader(open('sites.csv')))
    for m in ['1','512','4096']:
        for tag,accept in [('old',lambda q:q['old']=='1'),
                ('fixed256',lambda q:q['key'] in held and q['mode']=='fixed'),
                ('poisson256',lambda q:q['key'] in held and q['mode']=='poisson'),
                ('all',lambda q:True)]:
            seq=[q for q in rows if accept(q) and q['mult']==m]
            print(m,tag,'total ready truth agree joint',len(seq),
                  sum(min(int(q[k]) for k in ['near','far'])>0 for q in seq),
                  *[sum(int(q[k]) for q in seq) for k in ['truth','agree']],
                  sum(int(q['truth'])*int(q['agree']) for q in seq))
        # Independent re-evaluation with tick intervals from input counts.
        for q in rows:
            if q['old']!='1' or q['mult']!=m:continue
            s=[r for r in old if r['key']==q['key'] and r['mult']==m]
            V=[]
            for k in ['4','6']:
                Y=[]
                for side in '01':
                    ss=[r for r in s if r['side']==side and r['gap']==k]
                    aa=[(A(r['n'])/A(r['occupied'])).log() for r in ss]
                    Y.append(2*sum(a/b for a,b in zip(aa[::2],aa[1::2]))/len(aa))
                V.append(Y[1]/Y[0])
                assert tick(V[-1])==int(q['farNear'+k+'e9'])
            assert all(A('1.8')<v<A('2.2') for v in V)==bool(int(q['truth']))
            assert (max(V)<min(V)*A('1.01'))==bool(int(q['agree']))
        S=[r for r in old if r['mult']==m]
        assert len(S)==516
        failure=entropy=bits=penalty=A(0)
        cost=[A(0)]*4
        N=Ksum=ntotal=0
        for r in S:
            y=A(r['log9']).union(A(r['log9'])+1)/10**9
            energy=A(r['centerFreq9']).union(A(r['centerFreq9'])+1)/10**9
            M,K,n=[int(r[key]) for key in ['M','K','n']]
            U=M+K-1
            failure+=risk(y,K,U,n)
            entropy+=logcomb(U,K)
            bits+=n*h(A(K)/U)
            penalty+=A(U+1).log()
            N+=M;ntotal+=n;Ksum+=K
            idx=2*int(r['side'])+int(r['ref'])
            cost[idx]+=energy*K
        print(m,'trains modes quanta trials',len(S),N,Ksum,ntotal)
        def show(label,*args):print(label,*[v.str(12) for v in args])
        show('simultaneous failure union',failure)
        show('shell nats, pointer nats low and high',entropy,bits-penalty,bits)
        show('center energies near_local near_ref far_local far_ref',*cost)
        if m=='4096':assert failure<A('.1')
if __name__=='__main__':census()
