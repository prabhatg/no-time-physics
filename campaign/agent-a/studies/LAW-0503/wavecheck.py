"""Direct spin-one matrix propagation, with no eigenvalue solver or fit."""
from math import sin,cos,pi,sqrt,atan2,prod
from itertools import product
I=[[1.,0.,0.],[0.,1.,0.],[0.,0.,1.]]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def cross(x,y):return [x[i]*y[j]-x[j]*y[i] for i,j in ((1,2),(2,0),(0,1))]
def scale(x,k):return [k*a for a in x]
def tr(A):return list(zip(*A))
def mv(A,x):return [dot(a,x) for a in A]
def mm(A,B):return [mv(tr(B),a) for a in A]
def det(A):return dot(A[0],cross(A[1],A[2]))
def cof(A):return [cross(A[i],A[j]) for i,j in ((1,2),(2,0),(0,1))]
def diff(x,y):return max(abs(a-b) for a,b in zip(x,y))
def check(a,b):assert diff(a,b)<1e-12,(a,b)
def walk(k,h,word='xyz'):
    U=I
    for sym in word:
        i='xyz'.index(sym)
        a=h*k[i]
        e=I[i]
        R=[[cos(a)*dot(r,b)+(1-cos(a))*dot(e,r)*dot(e,b)+sin(a)*dot(r,cross(e,b))
            for b in I] for r in I]
        U=mm(R,U)
    return U
def D(U,h):return [(U[j][i]-U[i][j])/(2*h) for i,j in ((1,2),(2,0),(0,1))]
def B(k,h):
    x,y,z=map(sin,k)
    a,b,c=map(cos,k)
    return [[(b+c)/2,-h*a*z/2,0],[0,(1+a*c)/2,h*x/2],[-h*c*y/2,0,(a+b)/2]]
def phase(k,h,word='xyz'):
    U=walk(k,h,word)
    d=D(U,h)
    return atan2(sqrt(dot(d,d)),(sum(U[i][i] for i in range(3))-1)/2)
def speed(n,r,h,word):
    a=r*1e-4
    return (phase(scale(n,r+a),h,word)-phase(scale(n,r-a),h,word))/(2*a*len(word)/3)
count=0
J=[1.,-2.,3.]
for k in product([-2.1,-.5,0.,.25,1.8],repeat=3):
    s=list(map(sin,k))
    for h in [-1,1]:
        U=walk(k,h)
        for R,S,T,V in zip(mm(U,tr(U)),I,U,walk(scale(k,-1),-h)):
            check(R,S)
            check(T,V)
        assert abs(det(U)-1)<1e-12
        d=D(U,h)
        check(mv(tr(U),d),d)
        A=B(k,h)
        C=B(k,-h)
        check(mv(A,s),d)
        H=scale(mv(cof(A),J),det(C))
        assert abs(dot(d,H)-det(A)*det(C)*dot(s,J))<1e-12
        exact=(prod(cos(i/2) for i in k)+h*prod(sin(i/2) for i in k))
        assert abs(cos(phase(k,h)/2)-abs(exact))<1e-12
        assert abs(phase(k,h,'xyzzyx')-phase(k,-h,'xyzzyx'))<1e-12
        assert abs(phase(k,h)-phase(k,-h,'zyx'))<1e-12
        count+=1
print(count,'signed modes checked at absolute tolerance 1e-12')
print('r     split/r^2    radial split/r    symmetric radial speed')
n=[1/sqrt(3)]*3
for r in (.1,.01,.001,.0001):
    k=scale(n,r)
    split=(phase(k,1)-phase(k,-1))/r**2
    v=(speed(n,r,1,'xyz')-speed(n,r,-1,'xyz'))/r
    v0=speed(n,r,1,'xyzzyx')
    print('%6g %12.7f %14.7f %20.9f'%(r,split,v,v0))
assert abs(split+prod(n))<1e-8 and abs(v+2*prod(n))<1e-7
for k in [(0,.1,.2),(.1,.2,0),(.2,0,.1)]:
    assert abs(phase(k,1)-phase(k,-1))<1e-12
k=[.4,.3,.2]
F=[-.3,.4,0.]
print('ordinary transverse leakage %.8f'%dot(k,mv(walk(k,1),F)))
print('bare source divergence difference %.8f'%(dot(D(walk(k,1),1),J)-dot(D(walk(k,-1),-1),J)))
assert abs(dot(k,mv(walk(k,1),F)))>.0001
assert abs(dot(D(walk(k,1),1),J)-dot(D(walk(k,-1),-1),J))>.01
k=[pi]*3
for a,b in zip(walk(k,1),I):check(a,b)
check(D(walk([pi,0,0],1),1),[0,0,0])
print('extra zero at triple pi and divergence stencil blind at single pi')
# arXiv:2506.20136v1 Eq. (16) acts on columns with z first.
k=[atan2(4,3)]*3
for h,q in [(1,-27/125),(-1,37/125)]:
    U=walk(k,h,'zyx')
    v=sum(U[i][i] for i in range(3))
    assert abs(cos(phase(k,h,'zyx'))-q)<1e-12
    print('Eq16 block %+d trace %.6f cos(phase) %.6f'%(h,v,(v-1)/2))
