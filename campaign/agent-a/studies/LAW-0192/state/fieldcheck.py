from flint import fmpz_mat
from math import isqrt,factorial
from fractions import Fraction as F
from shared import get,covers
import numpy as np,sys
n=1024
p,r=get(4,n,0)
P=np.rint(p*10**7).astype(np.int64).tolist()
C=covers(r)
S=10**15;T=S**2
# Round the phase to nearest grid after outward Taylor enclosure
def arc(t,d):
    assert abs(t)<=3*d and 3**45*T<factorial(45)
    a=b=0;m=T;l=1
    for j in range(45):
        if j%2:b+=m//l
        else:a+=m//l
        m*=t if j%2==0 else -t
        l*=d*(j+1)
    return a,b
X=fmpz_mat(n,n);Y=fmpz_mat(n,n)
for i,j in zip(*np.where(C)):
    i,j=int(i),int(j)
    t,x=P[i][:2];u,y=P[j][:2]
    a,b=arc(13*(t*y-u*x),20*10**14)
    X[i,j]=X[j,i]=-b;Y[i,j]=a;Y[j,i]=-a
def herm_square(A,B):
    # (A+iB)(A+iB)* using three integer products
    W=A*B.transpose()
    return A*A.transpose()+B*B.transpose(),W.transpose()-W
def load():
    Z=np.load(sys.argv[1],allow_pickle=False)
    assert Z.shape==(2,n,n) and Z.dtype==np.int64
    return [fmpz_mat(q.tolist()) for q in Z]
A,B=herm_square(*load())
U,V=herm_square(A,B);M,N=herm_square(X,Y)
# realification symmetric row norm. Each K entry error <= 50/T per component.
res=max(sum(abs(x) for x in u)+sum(abs(y) for y in v) for u,v in zip((U-M).tolist(),(V-N).tolist()))
# ||K-K0|| <=100n/T and ||K||+||K0|| <=3n
rad=isqrt(int(res)+300*n*n*T)+1
assert rad*10000<T
print('certified error < 1e-4')
def gain(i,j):
    # 2 Im(W conj(W-K)) = Im(K conj(|K|))
    num=int(Y[i,j]*A[i,j]-X[i,j]*B[i,j])
    err=rad*T+100*2*n*T
    lo=(num-err)*10000//T**2
    hi=-((-(num+err)*10000)//T**2)
    print(i,j,lo,hi)
    return lo,hi
L=[gain(i,j) for i in (108,119) for j in (478,729)]
assert all(x*y>0 for x,y in L)
a,b,c,d=[sorted(map(abs,z)) for z in L]
print('cross ratio abs',F(a[0]*d[0],b[1]*c[1]),F(a[1]*d[1],b[0]*c[0]))
assert [x>0 for x,y in L]==[False,True,False,False]
assert F(a[0]*d[0],b[1]*c[1])>F(563,100) and F(a[1]*d[1],b[0]*c[0])<F(575,100)
