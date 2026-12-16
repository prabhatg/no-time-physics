# Exploratory after one conditional window was inconclusive.
from check import *
from flint import fmpz_poly
D=10**16
def poly(r):
    M,K,n=map(int,[r['M'],r['K'],r['n']])
    U=M+K-1
    mid=n*K//U
    l=max(1,mid-520);u=min(n-1,K,mid+520)
    prob=(logcomb(K,l)+logcomb(M-1,n-l)-logcomb(U,n)).exp()
    sgn=(-1)**((r['gap']=='4')+(r['side']=='0')+(r['ref']=='1'))
    a=defaultdict(int)
    for j in range(l,u+1):
        z=floor(sgn*10000*(A(n)/j).log().log())
        a[z]+=floor(prob*D)
        prob*=A(K-j)*(n-j)/((j+1)*(M-n+j))
    assert sum(a.values())<=D
    return min(a),fmpz_poly([a[i] for i in range(min(a),max(a)+1)])
by=defaultdict(list)
for r in csv.DictReader(open('sites.csv')):
    if r['mult']=='1':by[r['key']].append(r)
cap=A(1);nkey=0
for key,grp in by.items():
    if len(grp)!=8:continue
    P=fmpz_poly([1]);s=0
    for r in grp:
        u,G=poly(r)
        s+=u;P*=G
    bad=sum(c for j,c in enumerate(P.coeffs()) if j+s>100 or j+s+8< -100)
    failure=A(bad)/D**8
    print(key,'failure floor',failure.str(10))
    cap*=1-failure;nkey+=1
print(nkey,'keys, simultaneous upper',cap.str(12))
