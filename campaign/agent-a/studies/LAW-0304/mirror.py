"""Real-scalar certificates for the interacting bound and separate atomic approximation."""
from flint import arb as A,ctx
import numpy as np
from math import pi,sin,cos,sqrt
ctx.prec=160
def bound(i,t,h=0):
    g=A(2*i);p=A(29)*g/2;C=4*A(13).sqrt();M=8*C
    if 9*g*p<=M*M:return A(0),A(0)
    o=C/(p-M*M/(9*g));e=M*o/(9*g)
    q=o*o+e*e
    y=C*((1+2*(2*q).sqrt())**2+24*(8*e+8*q)+144*o/C).sqrt()
    tt=A(t);b=A(h)
    a=A(1) if t==0 else tt**2/(1+tt**2).sqrt()
    leak=a/p+a/(A('.1')-b)*(q.sqrt()+(y+b)/p)
    if leak>=1:return A(0),A(0)
    w=1-leak**2
    if t==0:return w,w
    u=A(2) if not h else A('1.9998')
    detector=((1-1/u**2)*w).sqrt()-(A('.1')+b)/(u*(u-1))
    return w,detector**2 if detector>0 else A(0)
for i in range(1,31):
    print(i,'interacting lower bounds t=2, adjacent, complete',*(t.str(10) for t in (*bound(i,2),bound(i,0)[0])))
    for t in [4,6]:assert bound(i,t)[0]==0
w,b=bound(30,2)
assert w>A('.4573') and b>A('.286')
assert bound(30,0)[0]>A('.8304')
a,d=bound(30,'2.0001','.017321')
print('nearby t=2 cubes',a.str(10),d.str(10))
assert a>A('.206')
print('volume limit per site lower',(3*32*A('.02')**3*a/(2*A.pi())**3).str(9))
# 2m cells, A,B ordered per cell. Auxiliary orbitals implement local Sigma=(14.5g)^2/z.
def model(m,t,s,g,full):
    n=4*m
    start=2*m-int(not full)
    H=np.zeros((2*n-start,)*2)
    idx=np.arange(n-1)
    H[idx,idx+1]=H[idx+1,idx]=np.where(idx%2,-1,t)
    H[np.arange(n),np.arange(n)]=np.tile([s,-s],2*m)
    i=np.arange(start,n)
    H[i,n+i-start]=H[n+i-start,i]=14.5*g
    return np.linalg.eigh(H)
def scan():
    rows=[]
    for l,m in [(4,2),(8,4),(16,8),(32,16),(64,24),(128,32)]:
        for i in range(1,31):
            g=2*i
            for full in (False,True):
                for t in [0,2,4,6]:
                    E,V=model(m,t,0,g,full)
                    low=abs(E)<=.1
                    nz=abs(E)>1.e-8
                    w=V**2
                    cap=2*m-int(not full)
                    b=w[cap]
                    near=w[cap-1,low].sum()
                    inverse=(b[nz]/E[nz]**2).sum()
                    invlow=(b[nz&low]/E[nz&low]**2).sum()
                    if not full and t:
                        v=t**np.arange(m,dtype=float)
                        v/=np.linalg.norm(v)
                        weight=(v@V[0:2*m:2,low])**2
                        a=weight.sum()
                        cc=t*v[-1]
                        assert abs(a-1/(1+(cc/(14.5*g))**2))<1e-8
                        assert abs(cc*cc*inverse+a-1)<1e-7
                    else:a=near
                    rows.append([l,m,i,int(full),t,near,a,b[low].sum(),inverse,invlow])
                k=2*pi/l
                E,V=model(m,1-cos(k),sin(k),g,full)
                w=V[0]**2
                rows.append([l,m,i,int(full),-1,w[abs(E-sin(k))<.1*sin(k)].sum(),0,0,0,0])
    return np.asarray(rows)
r=scan()
# Smaller window, larger depth. Store every ratio, interface and inverse moments.
for t in [2,4,6]:
    for i in range(1,31):
        m=64
        E,V=model(m,t,0,2*i,False)
        a=V[2*m-2]**2;b=V[2*m-1]**2
        nz=abs(E)>1e-8
        inv=sum(b[nz]/E[nz]**2)
        for width in [.01,.05,.1]:
            lo=abs(E)<=width
            print('corner',t,i,width,'%.10g %.10g %.10g %.10g'%(a[lo].sum(),b[lo].sum(),inv,sum(b[nz&lo]/E[nz&lo]**2)))
from fractions import Fraction as Q
import sympy as sp
e=[Q(1,100),Q(1,10),Q(1),Q(2),Q(3)]
rows=[[x*x if x<=Q(1,10) else 0 for x in e]]+[[x**k for x in e] for k in [0,2,4]]
z=sp.Matrix(rows).nullspace()[0]
def part(sign):
    a=[max(Q(sign*x),0) for x in z]
    return [x/sum(a) for x in a]
def ex(a,k):return sum(x*y**k for x,y in zip(a,e))
# each side has same second moment; add common high or low line to set it to four
a,b=part(1),part(-1)
line=Q(4) if ex(a,2)<4 else Q(1)
f=(4-line**2)/(ex(a,2)-line**2)
e.append(line)
pairs=[]
for v in [a,b]:
    A=[x*f for x in v]+[1-f]
    B=[x*y*y/4 for x,y in zip(A,e)]
    assert min(A+B)>=0 and sum(A)==sum(B)==1
    print('A lines',*e,'weights',*A)
    print('B weights',*B)
    print('band A B',float(sum(A[:2])),float(sum(B[:2])))
    print('below .05 cap and interface',float(B[0]),float(A[0]))
    pairs.append((sum(B[:2]),ex(B,2),ex(A,4),sum(A[:2])))
assert pairs[0][:3]==pairs[1][:3] and pairs[0][3]!=pairs[1][3]
