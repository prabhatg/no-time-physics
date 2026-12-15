"""Unconditional arrival, even torus. Second-order amplitude and rigorous tail."""
from math import sqrt,exp,cosh,ceil
from modes import total
for L in [8,16,32,64]:
    (v,work,var,sig,*_),_=total(L)
    V=exp(-sig)
    assert work<=1.5 and var<=4*work
    for model,bond,first,internal in [('projected',.25,.25,0),('full',1,.5,sqrt(6))]:
        n1=sqrt(1.5**2+4*1.5)+internal
        n2=sqrt(3**2+4*3)+internal
        for u in [.01,.03,.1]:
            err=first*bond*u**3*(n1+n2)/3+(6*bond*u)**4*cosh(6*bond*u)/24
            lo=[]
            for tag,fac in [('spin',2*(1-V)),('commuting',2*(1+V)),('straight',1)]:
                a=first*bond*u**2*sqrt(fac)/2
                b=max(a-err,0)**2
                c=(a+err)**2
                print(L,model,u,tag,'leading %.10g lower %.10g upper %.10g at-least-one-95%% %d'%(a*a,b,c,ceil(3/b) if b else -1))
                lo.append((b,c))
            sep=lo[0][0]>0 and lo[0][1]<lo[1][0]
            print('separate',sep)
            if u==.01:assert sep
