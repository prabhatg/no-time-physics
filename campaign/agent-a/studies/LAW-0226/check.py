"""Independent deterministic controls and counterexamples. No physical data."""
import csv, math, cmath
from fractions import Fraction as F
from math import log,sin,pi,sqrt
import numpy as np
import z3 as z
x,y,t,u,b,r,e,h,m,n=z.Reals("x y t u b r e h m n")
def test(name,*constraints,sat=False):
    s=z.SolverFor("QF_NRA")
    s.add(*constraints)
    a=s.check()
    assert a==(z.sat if sat else z.unsat)
    print("Z3",a,name)
test("centroid",b>0,(1-b)*x+b*y==x,x!=y)
test("registration",b==F(1,3),y-x==F(1,10),r==-b*(y-x),r>=-1,r<=1,sat=True)
test("variable gain",x==0,y==F(1,10),b==F(1,3),u>0,t>0,u+t==2,u-t==2*b*y,sat=True)
test("Cauchy budget",m>0,n>0,(x+y)**2>(m+n)*(x*x/m+y*y/n))
test("centered alias",x>=0,x<=1,y>=0,y<=1,(x-y)**2>1)
test("conditional leakage",r>=0,r<=e,t<=e*e/2,t+r*r/2>e*e)
test("meter trace distance",x*x+y*y<=1,x>=t,t>=0,t*t+u*u==1,u>=0,y>u)
test("work",m>0,b>=0,x>=0,y>=0,x-y<=b,y-x<=b,z.If(y>=x,y*y-x*x,x*x-y*y)>2*b*x+b*b)
test("battery",b>=0,x>=0,x<=b,y>=0,y<=b,r>=2*b,r<=h,z.Or(r+y-x<b,r+y-x>b+h))
test("power leak",e>=0,r>=0,x<=t+2*e*e,y<=x+2*r,y>t+2*e*e+2*r)
test("mean cap",b==F(1,4),x==2,b*x<=F(1,2),x>1,sat=True)
test("Tully Fisher",x>0,y>0,t>0,u>0,x*x*y*y==t,u*u==x*y,u**4!=t)
test("uniform vacuum destroys universal ratio",x>0,r>0,b!=0,(x/r+b*r*r)**2==(x/(2*r)+4*b*r*r)**2,
     (x/r+b*r*r)**2==(x/(3*r)+9*b*r*r)**2)
# Polygon product, logarithmic singularities and angular quadrature.
rows=list(csv.DictReader(open("grid.csv")))
assert len(rows)==2400
for key in list(rows[0])[-7:]:
    print(key,sum(int(r[key]) for r in rows),"with both resource screens",
          sum(int(r[key])*int(r['kinetic_ok'])*int(r['work_ok']) for r in rows))
count=sing=0
for R in [2,4,8,16,64]:
    for N in [1,2,4,8,16,64]:
        for s in [0,.25,.99,1,1.01,sqrt(R),R,2*R]:
            for radius in [1,R]:
                for angle in [0,pi/N]:
                    if s==radius and angle==0:
                        sing+=1
                        continue
                    v=sum(log(abs(radius*cmath.exp(1j*(angle+2*pi*k/N))-s)) for k in range(N))/N
                    exact=log(abs(s**N-(radius*cmath.exp(1j*angle))**N))/N
                    assert abs(exact-v)<1e-11
                    count+=1
        phi=np.arange(4096)*2*pi/4096
        for chi in [0,pi/6,pi/3]:
            # path phase difference centered by a fixed analyzer for each design
            sig=[]
            for r in [1,R]:
                delta=log(r)-log(2*R)-np.log(abs(1-(r/(2*R))**N*np.exp(1j*N*phi)))/N
                sig.append(np.sin(chi*(delta/log(R)+log(2*R)/log(R)-.5)).mean())
            S=(sig[1]-sig[0])/2
            assert abs(S-sin(chi/2))<=(chi/log(R))**2*sum(q**(2*N)/(2*N*N*(1-q**(2*N))) for q in [1/(2*R),.5])/4+1e-13
            print('R N chi signed reverse dephased',R,N,'%.6g %.9g %.9g 0'%(chi,S,-S))
print('polygon regular singular',count,sing)
for R in [2,16]:
    # single known ray. hidden carrier at r=1 in branch 1, on bisector in branch 2.
    # visible at center vs equidistant, so nominal differential L
    ratio=log((R-1)/.01)+.5
    frac=log(R)/ratio
    assert frac<.5
    print('known angle exact half-G mimic hidden fraction',R,'%.9f'%frac)
for W in [2,4,16,256,4096]:
    out=np.zeros((2,W+1))
    for i in range(1,W+1):
        out[0,i]=out[1,i-1]=1/sqrt(2*W)
    assert np.allclose(out@out.T,[[.5,.5-.5/W],[.5-.5/W,.5]])
    assert np.allclose((out**2*np.arange(W+1)).sum()+.5,(W+1)/2)
    assert np.isclose(np.linalg.norm(out@out.T-.5,ord=2),.5/W)
    diag=sum(np.diag([.5/W,.5/W]) for i in range(W))
    assert np.allclose(diag,np.eye(2)/2)
    print("battery W, trace error coherent, diagonal",W,.5/W,.5)
chi=pi/3
p=.5+.5*sin(pi/8)
print("port retention",.8*.75/p,.8*.25/(1-p))
assert .8*.75/p<1 and .8*.25/(1-p)<1
z0=cmath.exp(1j*chi)
charged=[cmath.exp(1j*(chi+q*chi)) for q in [-1,1]]
assert abs(sum(charged)/2-z0*.5)<1e-14
print("signed charged quadratures",*(round(v.imag,8) for v in charged))
for w in [[1j,1j,-1],[-1,-1,1],[1j,-1j,1j,-1j], [1,1,-1,-1]]:
    assert np.prod(w)==1
    a=sum(w)/len(w)
    print('color dim, normalized trace, Im forward/reverse',len(w),a,round((z0*a).imag,8),round((z0*np.conj(a)).imag,8))
# Counterexample even for the full normalized power-trace sequence.
for k in range(1,25):
    a=[1j,1j,-1]
    assert sum(t**k for t in a)/3==sum(t**k for t in 2*a)/6
# Offset and acceleration
e=sqrt(2*log(80)/10**6)
assert 1/30>2*(.01+2*e)
print("offset signal, two-stream radius, worst lower after bias, efficient sd",1/30,2*e,1/30-2*(.01+2*e),sqrt((2-(1/30)**2)/10**6))
H=67.4/3.0856775814913673e19
for factor in [1,.1230803430709**(-.25),.1230803430709**(-.25)/sqrt(3)]:
    a=299792458*H/(2*pi)*factor
    print("acceleration",a,a/1.2e-10,abs(a/1.2e-10-1)<.2)
for M in [10**4,10**6,10**8]:
    print("attempts per setting, 2e",M,2*sqrt(2*log(80)/M)/.8)
