import numpy as np
# LAW-0132 stock chain: S' = S+5-8H, 0<=S<=15, H in {0,1}
def step(S): return [S+5-8*h for h in (0,1) if 0<=S+5-8*h<=15]
N=64; mn={};mx={}
for S0 in range(16):
    cur={S0:(0,0)}  # S -> (minK,maxK)
    for n in range(N):
        nxt={}
        for S,(a,b) in cur.items():
            for h in (0,1):
                T=S+5-8*h
                if 0<=T<=15:
                    lo,hi=nxt.get(T,(10**9,-1)); nxt[T]=(min(lo,a+h),max(hi,b+h))
        cur=nxt
    mn[S0]=min(v[0] for v in cur.values()); mx[S0]=max(v[1] for v in cur.values())
print("K range over all S0, N=64:",min(mn.values()),max(mx.values()))
print("residues S mod 8 advance by 5 each step (period 8):", all(((S+5-8*h)-S)%8==5 for S in range(16) for h in (0,1)))
# mixing rival: random integer supply with mean 5 (4,5,6 equally), same high rule (high if stock allows and coin), unbounded? use bounded stock with spill/borrow accounting
rng=np.random.default_rng(0)
def run(N,reps=4000):
    D=[]
    for _ in range(reps):
        S=7;K=0
        for n in range(N):
            s=S+rng.integers(4,7)
            h=1 if s>=8+ (rng.random()<.5)*3 else 0  # high if enough stock (sometimes waits)
            s-=8*h; K+=h; S=min(max(s,0),30)
        D.append(K-5*N/8)
    D=np.array(D); return D.var()
for N in (64,256,1024): print("random-supply Var(K-5N/8), N=",N, round(run(N,1500),2))
