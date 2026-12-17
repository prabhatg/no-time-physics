"""Exact four-wave challenge via a second, factored vertex calculation."""
from fractions import Fraction as F
from itertools import product
from math import factorial,atan
from vertices import leg, exchange,soft
import numpy as np

# r=4 atan(11/60). Powers give (cos,sin)(k r/4).
def trig(k):
    x,y=F(1),F(0)
    for _ in range(abs(k)):
        x,y=(60*x-11*y)/61,(11*x+60*y)/61
    return x,y if k>=0 else -y
def cos(k):return trig(k)[0]
def sin(k):return trig(k)[1]
def ph(k,n):return (sin(k),cos(k))[n]
a,b,c,d=[[ *x,0] for x in [[2,0,1],[0,2,1],[2,1,0],[0,1,2]]]
def f(k):return (2+cos(4*k))/3
ch=(3+F(1,50))/(f(1)*f(2))-2
cs=(ch+1)/2
def vertex(u,v,n):
    sig=[1-2*i for i in n]
    pre=lambda w,i:1+2*(cos(2*w[i])**2 if i!=3 else cs)
    post=[1+2*sig[i]*(cos(2*u[i])*cos(2*v[i]) if i!=3 else cs) for i in range(4)]
    def spectator(j,w):
        value=0
        for mask in product((0,1),repeat=3):
            t=sum(mask)
            z=F(factorial(t)*factorial(3-t),24)
            for b,i in zip(mask,[i for i in range(4) if i!=j]):
                z*=pre(w,i) if b else post[i]
            value+=z
        return value
    out=[]
    for j in range(4):
        if j<3:
            A=cos(2*v[j])*ph(u[j]+v[j],n[j])
            B=cos(2*u[j])*ph(-u[j]-v[j],n[j])
        elif n[j]:A=B=cs
        else:A,B=1,-1 # common i sinh E / 2 factored out
        out.append(F(sig[j],27)*(A*spectator(j,v)-B*spectator(j,u)))
    return out
def graph(a,b,c,d):
    for n in product((0,1),repeat=4):
        x=vertex(a,c,n)
        y=vertex(b,d,n)
        Q=[2*ph(t-s,i) for s,t,i in zip(a,c,n)]
        assert sum(i*j for i,j in zip(Q,x))==0
        assert sum(i*j*(1-2*k) for i,j,k in zip(Q,y,n))==0
        q2=sum(i*i for i in Q)
        assert q2>0
        if not n[3]:x[3]*=-(ch**2-1)/4
        yield sum(i*j*(1-2*k) for i,j,k in zip(x,y,n))/(32*q2)
z=list(graph(a,b,c,d))+list(graph(a,b,d,c))
diff=F(151,150)*(sin(8)/f(2)-2*sin(4)/f(1))
assert ch>1 and sum(z)<0 and diff<0
print('exact cosh(E)',ch)
print('exact defect y',diff)
print('exact exchange sum',sum(z))
print("distinct neutral t", -sum(z[:16]))
assert -sum(z[:16])>0
print('nonzero product sign +')
r=4*atan(11/60)
A,B,C,D=[leg(r*np.array(u[:3])) for u in [a,b,c,d]]
check=np.r_[exchange(A,B,C,D),exchange(A,B,D,C)]
assert np.max(abs(np.array(z,float)-check))<1e-12
assert abs((soft(A)+soft(B)-soft(C)-soft(D))[1]-float(diff))<1e-12
print('r %.10f, amplitude %.10f, defect %.10f, 32-band cross-check passed'%(r,sum(z),diff))
