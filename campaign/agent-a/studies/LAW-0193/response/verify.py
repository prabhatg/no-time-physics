"""Check exact flux norm witnesses with outward matrix and path enclosures."""
from flint import fmpz_mat
import sys,subprocess,struct
from paths import S,table,times,scale
from shared import get
from math import comb
import numpy as np
def scaled(n,a): # signed coefficient at epsilon = a/100
    def layer(k):
        v=sum(w*comb(k,h)*a**(h+1)*(100-a)**(k-h) for h,w in enumerate([1,-9,16,-8]) if h<=k)
        d=100**(k+1)
        t=v*S//d
        return (v,d,t)
    return list(map(layer,range(n)))
def check(n):
    P,R=get(4,n,0)
    X=np.rint(P*10**7).astype('int64')
    t=X[:,0];d=t-t[:,None]
    assert np.array_equal(R,(d>0)&(d*d>sum((z-z[:,None])**2 for z in X.T[1:])))
    D=X.tolist()
    links=[(int(i),int(j),int((R[i]&R[:,j]).sum())) for i,j in zip(*np.where(R))]
    tab=table(X,R,[(j,np.where(row)[0],None) for j,row in enumerate(R.T)])
    for a in (100,30,10,3):
        L=scaled(n,a)
        # Exact trace gate on free rows, including all with at least N/8 predecessors
        hits=0;active=0
        hist=[[] for j in range(n)]
        for i,j,k in links:hist[j].append(k)
        for cols in hist:
            if len(cols)>=n//8:
                active+=1
                q=L[max(cols)][1]
                h=sum(L[k][0]*(q//L[k][1]) for k in cols)
                if h==q:hits+=1
        # Full-order candidate, test no omitted initial data except minimal rows
        for field in (0,1):
            upper=a==3 and n<=256
            m=2*n
            if upper:
                A=np.zeros((m,m),np.int64);B=A.copy()
            else:
                p,r=np.load(sys.argv[2]+f'/{n}-{a}-{field}.npy',allow_pickle=False).tolist()
                assert len(p)==len(r)==m and all(type(i)==int for i in p+r)
                norm=sum(x*x for x in p+r)
                assert norm>0
                u=[0]*m;v=[0]*m
            Q=10**7
            for i,j,k in links:
                w=L[k][2]
                w=scale(times((w,w+1,0,0),tab[i,j]),S) if field else (w,w+1,0,0)
                t,x,y,z=[b-a for a,b in zip(D[i],D[j])]
                for l,(s,h) in enumerate(((t+z,0),(x,-y),(x,y),(t-z,0))):
                    el=times((Q*s,Q*s,Q*h,Q*h),w)
                    c,e=el[0]//(t*S),el[2]//(t*S)
                    assert el[1]<=(c+2)*t*S and el[3]<=(e+2)*t*S
                    row,col=2*j+l//2,2*i+l%2
                    if upper:A[row,col]=c;B[row,col]=e
                    else:
                        u[row]+=c*p[col]-e*r[col]
                        v[row]+=e*p[col]+c*r[col]
            # Frobenius error < 1/1000
            assert 8*m*m*10**6 < Q*Q
            if not upper:
                assert sum(z*z for z in u+v)>(Q+Q//1000)**2*norm
            else:
                A,B=fmpz_mat(A.tolist()),fmpz_mat(B.tolist())
                T=A*B.transpose()
                Y=-(A*A.transpose()+B*B.transpose())
                Z=T-T.transpose()
                for i in range(m):Y[i,i]+=(849*Q//1000)**2
                G=np.block([[np.array(q.tolist(),object) for q in pair] for pair in ((Y,-Z),(Z,Y))])
                assert np.array_equal(G,G.T)
                H=np.array([int(x)//100 for x in G.ravel()],np.int64).reshape(2*m,2*m)
                H[np.diag_indices(2*m)]-=2*m
                status=subprocess.check_output([sys.argv[1]],input=struct.pack('i',2*m)+H.tobytes())
                assert status==b'positive\n'
        print(n,a,'both', '< .850' if upper else '> 1','trace hits',hits,'of',active,flush=True)
for n in (128,256,512,1024):check(n)
