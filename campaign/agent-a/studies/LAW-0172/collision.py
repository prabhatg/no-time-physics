"""Coherent phase sum, positive independent-flight fluctuations, recoil retained."""
from flint import arb as A,acb as Z,ctx
from functools import lru_cache
ctx.prec=128
I=Z(0,1)
def report(key,*xs):
    print(key,*[A(x).str(11) for x in xs])
def phi(t,law):
    if law=='exp':return 1/(1-I*t)
    if law.startswith('res'):res=True;t=t*4/3
    else:res=False
    if law.endswith('Gamma'):
        D=1-I*t/2
        return (1-I*t/4 if res else 1)/D**2
    if law.endswith('Two'):x,y=A(1)/2,A(2)
    else:
        assert law.endswith('Gauss')
        x,y=(3-A(3).sqrt())/2,(3+A(3).sqrt())/2
    def one(d):
        if res:return d*(I*t*d/2).exp()*(t*d/2).sinc()
        return (I*t*d).exp()
    return ((y-1)*one(x)+(1-x)*one(y))/(y-x)
def F(u,z,R,J,law,shared):
    l,h=1-u,1+u
    a=h/2 if R is None else h*R/(2*(R+l))
    b=l/2 if R is None else l*R/(2*(R+h))
    p,q=z*l,z*h
    P,Q=phi(p,law),phi(q,law)
    U,V=phi(-p,law),phi(-q,law)
    if shared:
        assert J==1
        return 1+a*a+b*b-a*(P+U)-b*(Q+V)+a*b*(phi(p-q,law)+phi(q-p,law))
    mean=(1-a*P-b*Q)*(1-a*U-b*V)
    if not J:return mean
    return mean+(a*a*(1-P*U)+b*b*(1-Q*V))/J
@lru_cache(None)
def power(z,R=None,J=1,law='exp',shared=False):
    v=Z.integral(lambda u,_:F(u,A(z),R,J,law,shared),0,1,abs_tol=1e-24,rel_tol=1e-23)
    assert v.imag.contains(0) and v.real.rad()<A('1e-16') and v.real>=0
    return v.real
if __name__=='__main__':
    for R in [None,100,1]:
        print('R',R or 'infinite','z, J=inf,100,2,1, shared J1')
        for z in ['0','.001','.01','.1','1','10','100']:
            if R is None and z=='0':continue
            row=[power(z,R,j) for j in [0,100,2,1]]
            if z!='0':assert all(x<y for x,y in zip(row,row[1:]))
            report('power',z,*row,power(z,R,1,'exp',True))
    print('frozen interval mean 1. forward recurrence mean .75, z uses actual mean flight')
    c=(A(1).exp()+1)/(A(1).exp()-1)
    m=2*(c-2)
    pp=(m*c+m)/2
    pm=(m*c-m)/2
    assert pp>pm>0 and pp+pm<1
    report('plus minus null b rate2',pp,pm,1-pp-pm,m,m*c-m*m/2)
    for law,m3 in [('Gamma',3),('Two',A(11)/4),('Gauss',3)]:
        third=m-3*m*m*c+2*m**3+3*m**2-(m3-5*A(1)/2)*m**3
        cv=16*m3/A(27)-1
        report(law+' m3, k3/b, residual CV2, leading',m3,third/m,cv,8*(1+cv/2)/15)
        for z in ['.001','.1','1','10']:
            report('z, Palm, residual, shared residual',z,power(z,None,1,law),power(z,None,1,'res'+law),power(z,None,1,'res'+law,True))
