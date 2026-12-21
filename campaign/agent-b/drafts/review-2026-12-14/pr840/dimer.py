# Agent B: independent check of the LAW-0397 dimer-point adversary (N=12 ring, dense ED).
import numpy as np
N=12; D=1<<N; s=np.arange(D)
bits=[(s>>i)&1 for i in range(N)]
def SS(i,j,M):   # apply S_i.S_j to every column of M
    i%=N; j%=N; same=(bits[i]==bits[j])[:,None]
    return np.where(same,0.25,-0.25)*M+np.where(same,0.0,0.5)*M[s^((1<<i)|(1<<j))]
I=np.eye(D)
def tsum(f): return sum(f(j) for j in range(N))
B=[tsum(lambda j,r=r: SS(j,j+r,I)) for r in (1,2,3)]
F1=tsum(lambda j: SS(j,j+1,SS(j+2,j+3,I))); F2=tsum(lambda j: SS(j,j+2,SS(j+1,j+3,I))); F3=tsum(lambda j: SS(j,j+3,SS(j+1,j+2,I)))
HMG=B[0]+B[1]/2
P=N/2*I+(4/3)*HMG          # sum of spin-3/2 triple projectors
F=(4/9)*(1.5*N*I+6*B[0]+4*B[1]+B[2]+2*(F1+F2))
Q=5*N/16*I+(5/12)*(3*B[0]+2*B[1]+B[2])+(F1+F2+F3)/3
# dimer states
def dimer(off):
    v=np.zeros(D); v[0]=0
    # build product of singlets on (off+2k, off+2k+1)
    v=np.array([1.0])
    st=np.zeros(1,dtype=np.int64); amp=np.ones(1)
    for k in range(N//2):
        a=(off+2*k)%N; b=(off+2*k+1)%N
        st=np.concatenate([st|(1<<a),st|(1<<b)]); amp=np.concatenate([amp,-amp])/np.sqrt(2)
    out=np.zeros(D); np.add.at(out,st,amp); return out
d0,d1=dimer(0),dimer(1)
for name,O in (("sumP",P),("F",F),("Q",Q)):
    print("%-5s |O d0| %.2e |O d1| %.2e"%(name,np.linalg.norm(O@d0),np.linalg.norm(O@d1)))
print("[HMG,Q] norm %.4f  [HMG,F] norm %.4f"%(np.linalg.norm(HMG@Q-Q@HMG),np.linalg.norm(HMG@F-F@HMG)))
for g,e in ((0,0),(0.2,0.5),(0.4,-0.1),(0.45,0.0),(0.6,0.0),(-0.4,0.0),(0.0,-0.5),(0.0,-1.2)):
    H=P+g*F+e*Q; w=np.linalg.eigvalsh(H)[:4]
    print("gamma %5.2f eta %5.2f bracket %5.2f  lowest %s"%(g,e,1-2*abs(g)-max(0,-e)," ".join("%.6f"%x for x in w)))
print("edge of the exact-ground-space cone along gamma (eta=0) and eta (gamma=0), N=12")
import scipy.sparse.linalg as sla
def ok(g,e):
    w=sla.eigsh(P+g*F+e*Q,k=3,which='SA',tol=1e-10)[0]; w.sort()
    return w[0]>-1e-8 and w[2]>1e-6
for name,dirn in (("gamma+",(1,0)),("gamma-",(-1,0)),("eta-",(0,-1)),("eta+",(0,1))):
    lo,hi=0.0,8.0
    if ok(hi*dirn[0],hi*dirn[1]): print(name,"still exact at 8"); continue
    for _ in range(14):
        m=(lo+hi)/2
        if ok(m*dirn[0],m*dirn[1]): lo=m
        else: hi=m
    print("%s edge %.4f (A's sufficient bound %s)"%(name,lo,{"gamma+":"0.5","gamma-":"0.5","eta-":"1","eta+":"none"}[name]))
