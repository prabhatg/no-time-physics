"""Static leading residues. Exact fractions until the alignment test."""
from fractions import Fraction as F
from math import cos,pi,sqrt
def mode(w,B,V=0):
    E=2*B/w
    return w,w*(B-V),B,-E/2,V-4*B,E
one=F(1);half=one/2
eps=F(1,10**6);s=F(1,10**9)
examples={'tensor':[mode(one,half)],'scalar':[(one,half,half,half,0,0)],
          'hidden':[mode(s,eps),mode(one,half-s*eps)],
          'fast':[mode(half,one/3),mode(2*one,one/6)],
          'current':[mode(half,one/4,one/8),mode(one,one/2)]}
def calc(k,mm):
    K=lambda x:sum(A+2*B+C+D*x+E*x*x for w,A,B,C,D,E in mm)
    g=K(one)
    delta=sum(B-A for _,A,B,*_ in mm)
    m=(K(-one)+2*K(half))/3-sum(A+2*B for _,A,B,*_ in mm)
    loss=h=0
    for w,A,B,C,D,E in mm:
        V=D+2*w*E
        M=C+E/2
        Y=A-w*w*E/2+w*V
        r=B-w*E/2
        assert min(Y,M,V,E)>=0 and r*r<=Y*M
        loss+=(1-w)*E/2+V
        h+=r+M
    assert m==sum(C+E/2 for w,A,B,C,D,E in mm)
    assert 3*g==K(-one)-6*K(0)+8*K(half)
    assert loss==g+delta+2*m-3*h
    if k!='fast':
        assert 0<=loss and h*h<=g*m and g>=0
    print(k,'parallel,60,90,120,180,delta,m,loss',*[format(float(v),'.12g') for v in (g,K(half),K(0),K(-half),K(-one),delta,m,loss)])
    print('m offset for +.001 rad at 60: %.10g'%((K(-1)+2*K(cos(pi/3+.001)))/3-float(m)-float(sum(A+2*B for _,A,B,*_ in mm))))
    if k=='hidden':
        for u in (0,half,1):
            val=lambda x:K(x)-g*u*u*(2*x*x-1)
            print('q/q0',u,'parallel,orthogonal,m change',*[format(float(v),'.12g') for v in (val(1),val(0),(val(-1)+2*val(half)-K(-1)-2*K(half))/3)])
    return K
for name,mm in examples.items():calc(name,mm)
print('synthetic bounds at g,m <= 1e-4, delta<=4.5e-5',.0001+.000045+.0002+3*sqrt(.0001*.0001))
