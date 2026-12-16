from check import *
old=list(csv.DictReader(open('sites.csv')))
S=[r for r in old if r['mult']=='1' and r['side']=='1' and r['ref']=='0' and r['gap']=='6']
by=defaultdict(list)
for r in S:by[r['key']].append(r)
def window(r):
    M,K,n=map(int,[r['M'],r['K'],r['n']])
    assert K<n<M
    P=[(logcomb(M-1,n)-logcomb(M+K-1,n)).exp()]
    for j in range(K):
        P.append(P[-1]*(K-j)*(n-j)/((j+1)*(M-n+j)))
    assert sum(P).contains(1)
    y=[None]+[(A(n)/i).log() for i in range(1,K+1)]
    z=A(0);weight=A(0);k=1
    for i in range(1,K+1):
        while k<=K and y[i]*10000<=10201*y[k]:
            weight+=P[k];k+=1
        assert k>K or y[i]*10000>10201*y[k]
        z=z.max(weight)
        weight-=P[i]
    return z
product=A(1)
for key,grp in by.items():
    if len(grp)!=1:continue
    w=window(grp[0]);product*=w
    print('window',key,w.str(11))
print('cap for 21 simultaneous',product.str(12))
# Occupation exchangeability rival. Draw H occupied modes uniformly from M.
# H=1 or min(M,K). Their mixture matches both K and each marginal.
def rival(r):
    M,K,n=map(int,[r['M'],r['K'],r['n']])
    U=K+M-1
    p=A(K)/U;B=min(K,M)
    top=(M*p-1)/(B-1)
    assert 0<top<1 and ((top*B+1-top)/M).overlaps(p)
    pair=top*B*(B-1)/(M*(M-1))
    orig=p*(K-1)/(U-1)
    assert pair>orig
    return p,top,pair,orig
for mult in ['1','512','4096']:
    rows=[r for r in old if r['mult']==mult]
    vals=[rival(r) for r in rows]
    print('rival',mult,'min pair excess',min(v-w for p,t,v,w in vals).str(11))
    print('largest single-train blank floor',max((1-t)/17 for p,t,v,w in vals).str(11))
    prob=A(1)
    for p,t,v,w in vals:
        prob*=1-(1-t)/17
    print('independent rival cap for 21 simultaneous',prob.str(11))
