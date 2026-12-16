"""Two-site exact gas + controlled integer shell approximation."""
from flint import arb as A,ctx
from functools import lru_cache
from math import comb
import numpy as np
ctx.prec=170
S=10**90
Q=20000
SP=[(1,5,1),(2,8,-1),(3,3,1)]  # multiple, degeneracy, 1 for Bose
def tick(x):
    return int((x*10**7).floor().unique_fmpz())

def gas(modes,top):
    # Each mode contributes a geometric series or a binary factor.
    a=[1]+[0]*top
    for k,g,s in modes:
        for _ in range(g):
            rng=range(k,top+1) if s>0 else range(top,k-1,-1)
            for q in rng:
                a[q]+=a[q-k]
    return a

def moment(a,k,s):
    # Multiply partition polynomial by x^k / (1-s*x^k).
    b=[0]*len(a)
    for q in range(k,len(a)):
        b[q]=a[q-k]+s*b[q-k]
    assert min(b)>=0
    return b

@lru_cache(None)
def weight(N):
    J=N*199//400
    cuts=min(Q,J)
    ws=[S if Q<J else comb(N,J)]
    for t in range(1,cuts+1):
        ws.append(ws[-1]*(J-t+1)//(N-J+t))
    rho=A(J)/(N-J+1)
    z=A(9951)/10000
    assert rho<z<1
    tail=A(0) if Q>=J else (rho/z)**(Q+1)*(1-z**33)**(-16)*2**16*7
    assert z**33/(1-z**33)<7 and tail<A("1e-24")
    return ws,tail

def calc(modes,N):
    ws,tail=weight(N)
    c=gas(modes,len(ws)-1)
    def evaluate(a):
        w=sum(i*j for i,j in zip(a,ws))
        err=A(sum(i*q for q,i in enumerate(a)))/S+tail if ws[0]==S else A(0)
        return A(w)/ws[0]+A(0,err.upper())
    Z=evaluate(c)
    assert Z>1
    return [evaluate(moment(c,k,s))/Z for k,g,s in modes]

@lru_cache(None)
def run(f,N):
    assert f>=33
    modes=[(k*h,g,s) for h in (100,f) for k,g,s in SP]
    occ=calc(modes,N)
    assert min(occ)>0
    def read(bose=False):
        b=[(1/n+(1 if bose else s)).log() for n,(_,_,s) in zip(occ,modes)]
        assert min(b)>0
        return [A(1) if f==100 else b[i+3]/b[i] for i in range(3)]
    rs=read()
    err=max(abs(r/2-1) for r in rs)
    agree=max(rs)/min(rs)-1
    assert err>A('.10') or err<A('.10')
    assert agree>A('.01') or agree<A('.01')
    if f==100:
        for a,b in zip(occ,occ[3:]):assert a.overlaps(b)
    return [*map(tick,rs),tick(read(True)[1]),int(err<A('.10')),int(agree<A('.01'))]

def score(i,j,N):
    return [-1]*6 if i*j==0 else run((200*j+i)//(2*i),N)

def controls():
    # Exactly enumerate a small positive shell in two ways.
    small=[(1,1,1),(2,1,-1),(3,1,1)]
    vals=calc(small,400)
    tally=[0]*4
    for a in range(200):
        for b in (0,1):
            for c in range(67):
                q=a+2*b+3*c
                if q>199:continue
                w=comb(400,199-q)
                for i,j in enumerate((1,a,b,c)):tally[i]+=w*j
    for val,tot in zip(vals,tally[1:]):
        assert val.overlaps(A(tot)/tally[0])
    # A negative oscillator multiplicity yields factor (1-y)^8.
    assert -comb(8,1)<0
    print('small common shell exact enumeration OK, isolated negative degeneracy coefficient',-comb(8,1))

def main():
    controls()
    raw=np.loadtxt('data.log',dtype=int,skiprows=1)
    print('bath f r1 r2 r3 wrongBoseR2 lapse agree')
    for N in [10**7,12000]:
        rows=[]
        for line in raw.tolist():
            d,n,r,_,_,_,_,i,j=line[:9]
            a=score(i,j,N)
            rows.append([d,n,r,i,j,*a,min(*line[19:21],line[16],*a[-2:])])
        baseline=[]
        for line in open('masks.log').readlines()[1:9]:
            a=list(map(int,line.split()))
            baseline.append([*a[:2],*a[6:8],*score(*a[6:8],N)])
        for f in sorted({100,200}|{(200*j+i)//(2*i) for d,n,r,i,j,*_ in rows if i*j}|
                        {(200*j+i)//(2*i) for d,n,i,j,*_ in baseline if i*j}):
            print(N,f,*run(f,N))
        def report(label,seq):
            a=np.array(seq)
            x,y=a[:,-3],a[:,-2]
            print('report',N,label,'size/lapse/agree/agree-but-wrong/empty/all',len(a),sum(x==1),sum(y==1),
                  sum((x==0)&(y==1)),sum(x==-1),sum(a[:,-1]==1))
        for lab,subset in [('8',[a for a in rows if a[2]==0]),('256',[a for a in rows if a[2]!=0])]:
            report(lab,subset)
        print('old four roles d n near far r1 r2 r3 wrongBoseR2 lapse agree')
        for a in baseline:print('original',N,*a)
        for a in rows:print('split',N,*a)
if __name__=='__main__':main()
