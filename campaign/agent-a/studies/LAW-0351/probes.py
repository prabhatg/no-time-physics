from math import factorial as fac,pi,sqrt,exp,expm1,sin
from scipy.integrate import quad
from scipy.special import hyp0f1
from fractions import Fraction as F
import numpy as np
def trace():
    print('x Fseries directTrace correction c=.02 or 2x^2')
    w=lambda r:r*r*(1-r*r)**3
    J=lambda f:quad(f,0,1,epsabs=1e-14)[0]
    for x in [.01,.1,.3,1,3]:
        profile=lambda r:(1-r*r)**3
        lap=lambda r:-18+60*r*r-42*r**4
        value=J(lambda r:r*r*(-lap(r)-3*x*x*profile(r))*sin(x*r)/(x*r))/(-2*x*x*J(w))
        f=hyp0f1(5.5,-x*x/4)
        assert abs(f-value)<1e-8 and 0<=f-1+x*x/22<=x**4/1144+1e-15
        print(x,*('%.10f'%a for a in [f,value,.98*f,(1-2*x*x)*f]))
        if x==.1:assert abs(f-1)<.01 and abs((1-2*x*x)*f-1)>.01
def ion():
    Z=2
    print('M run gapSize bindingFraction size_m gapRatio inferredRadiiProduct closure')
    for M in (100,1000):
        for label,m,n,g in [('base',1,M,F(1,50)),('both',2,2*M,F(1,50)),('electron',2,M,F(1,50)),('charge',1,M,F(101,5000))]:
            mu=F(m*n,m+n);a,b=1/(m*g),1/(n*g)
            D=3*mu*g*g/8;G=m+n-mu*g*g/2;X=G+D
            absorb=(X*X-G*G)/(2*G);emit=(X*X-G*G)/(2*X)
            gap=2*absorb*emit/(absorb+emit)
            ground=gap/(absorb/emit-1)
            assert ground==G and gap==D
            # elastic slopes, neither mass used in inversion
            A=a*a-Z*b*b;B=a**4-Z*b**4
            def infer(A,B):
                C=B-A*A
                y=C/(Z*A+sqrt(float((Z*A)**2+Z*(Z-1)*C)))
                return sqrt(float((A+Z*y)*y))
            product=infer(A,B)
            ratio=float(gap*(ground+4*gap/3))*product
            assert abs(ratio-3/8)<1e-8
            if label=='base':base=gap
            print(M,label,*('%.10g'%v for v in [gap*(a+b),mu*g*g/(2*(m+n)),m*(a+b),gap/base,product,ratio]))
            if label=='base':
                # R(q)=2(F(q)-F(0))/q²=A-3B q²/8+...
                def R(q):
                    f=lambda r:1/(1+(r*q)**2/4)**2
                    return 2*(Z*(f(b)-1)-(f(a)-1))/q**2
                for u in (F(1,10),F(1,100),F(1,1000),F(1,10000)):
                    q=u/a
                    af=(4*R(q)-R(2*q))/3;bf=8*(R(q)-R(2*q))/(9*q*q)
                    print('finite qa',float(u),'fractionalProductError',
                          '%.9g'%(infer(af,bf)/float(a*b)-1) if bf>af*af else 'inconsistent')
                print('relative fourth moment margin','%.8g'%float(1-A*A/B))
    print('co-scaled rest work / initial total mass: external 1, internal net 0')
def fifth():
    c=[1,-6,6,-1]
    assert all(c[k]*(3-k)*(4-k)+c[k+1]*(k+1)*(k+2)==0 for k in range(3))
    # i^2 times three derivatives at the second endpoint give a plus.
    C=sum(c[j]*c[k]*fac(j+4-k)*fac(4-j+k) for j in range(4) for k in range(4))
    print('timelike contraction coefficient',C)
    assert C<0
    print('H width b2 b3 b4 b5 err5 errHeldout recoveredH2 gaussianError')
    f=open('channels.csv','w')
    print('H,width,n,E,excitation,deexcitation',file=f)
    for H in [2*sqrt(.014589448742),2*sqrt(.153369014729)]:
        for s in (5,20):
            def read(E,n):
                def y(t):
                    w=E+t/s
                    v=w/expm1(2*pi*w/H) if w else H/(2*pi)
                    for j in range(1,n):v*=w*w+j*j*H*H
                    return exp(-t*t)*v/sqrt(pi)
                return quad(y,-12,12,points=[0],epsabs=1e-16,epsrel=2e-13)[0]
            v=1/(2*s*s);b=[];gaps=np.array([.1,.2,.4,.8,1.6,2.])
            for n in [2,3,4,5]:
                q=[]
                for E in gaps:
                    x,y=read(E,n),read(-E,n)
                    print(','.join('%.13g'%a for a in [H,s,n,E,x,y]),file=f)
                    q.append((y-x)/E)
                a=np.polyfit(gaps[:-1]**2,q[:-1],n-1)
                b.append(a[1]/a[0])
                if n==3:h=sqrt(4*a[2]/a[0]-.6*b[-1]**2)
            e1=b[-1]-30*H*H-36*v;e2=np.polyval(a,4)/q[-1]-1
            print(*('%.10g'%x for x in [H,s,*b,e1,e2,h,h-H**2]))
            assert max(abs(e1),abs(e2),abs(h-H**2),abs(5*b[-1]-54*b[1]+120*b[0]))<1e-5
    f.close()
if __name__=='__main__':trace();ion();fifth()
