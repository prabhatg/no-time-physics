import numpy as np
from math import pi,sinh,exp,log,sqrt,asinh
from scipy.integrate import quad
from scipy.special import expit
from itertools import combinations_with_replacement,product
eta=.125
masses=(.4,.2,.1,.05,.01,.001,0.)
def cv(m):
    t=log(1+m)
    return sqrt(t*(1+1/sinh(t))/(1+m)) if m else 1.
def fermion(m,d,s):
    a=m+d/2
    return 2*np.arcsinh(.5*np.sqrt((a*a+s)/(1+a)))
def rival(q):
    d=(q*q).sum(-1)
    C=np.zeros((len(d),3,3))
    for a in range(3):
        b,c=(a+1)%3,(a+2)%3
        C[:,a,b]=-q[:,c]
        C[:,a,c]=q[:,b]
    def t(x):return x.swapaxes(1,2)
    K=t(C)@((1+eta*q*q)[:,:,None]*C)
    M=eta*t(C)@C
    for a in range(3):
        M[:,a,a]+=1+eta*(d-q[:,a]**2)
    G=np.linalg.inv(np.linalg.cholesky(M))
    eig=np.linalg.eigvalsh(G@K@t(G))
    assert abs(eig[:,0]).max()<1e-12 and eig[:,1:].min()>0.
    return 2*np.arcsinh(.5*np.sqrt(eig[:,1:]))
def rays():
    for m in masses:
        print('mass %.6g gap %.9g kinetic speed %.10f relative alarm'%(m,log(1+m),cv(m)),1-cv(m)>.01)
        if m>0:assert 0<cv(m)<1
    for L in [4,16,32,64,128,256]:
        for ray in [[1,0,0],[1,1,1]]:
            k=(2*pi/L)*np.array([ray])
            q=2*np.sin(k/2)
            d=(q*q).sum()
            rho=d if ray[1]==0 else d/3
            a=1 if ray[1]==0 else 1+eta*rho
            b=1+(2 if ray[1]==0 else 5)*eta*rho
            alt=rival(q)[0]
            assert max(abs(4*np.sinh(alt/2)**2-d*a/b))<1e-10
            ref=2*asinh(.5*sqrt(d))
            print('L',L,'ray',ray,'energy %.9g rival %.9g change %.8f'%(ref,alt[0],alt[0]/ref-1))
def grid(L,full=False):
    if full:
        j=np.indices([L]*3).reshape(3,-1).T
        w=np.ones(len(j))
    else:
        j=np.array(list(combinations_with_replacement(range(L//2+1),3)))
        a,b,c=j.T
        w=np.where(a==c,1,np.where((a==b)|(b==c),3,6))*np.prod(1+((j>0)&(j<L//2)),axis=1)
    assert w.sum()==L**3
    k=j*(2*pi/L)
    q=2*np.sin(k/2)
    d=(q*q).sum(-1)
    s=(np.sin(k)**2).sum(-1)
    e=2*np.arcsinh(.5*np.sqrt(d[1:]))
    v=np.vstack([rival(block) for block in np.array_split(q[1:],1+len(q)//24000)])
    w=w/L**3
    out={}
    for Nt in (8,16,32,64):
        B=(2*w[1:])@(e/np.expm1(e*Nt))*Nt**4
        U=w[1:]@(v/np.expm1(v*Nt))*Nt**4
        for m in masses if Nt==16 else (.1,.001):
            f=fermion(m,d,s)
            F=(4*w)@(f*expit(-f*Nt))*Nt**4
            out[Nt,m]=np.array([B,*U,F])
    return out
def cont(m,Nt):
    z=log(1+m)*Nt
    return 2/(pi**2*cv(m)**3)*quad(lambda x:x*x*sqrt(z*z+x*x)*expit(-sqrt(z*z+x*x)),0,100)[0]
if __name__=='__main__':
    rays()
    print('L Nt m B rival_low rival_high F B+F cont_F')
    for L in (16,32,64,128,256):
        data=grid(L)
        if L==16:
            full=grid(16,True)
            assert max(abs(data[k]-full[k]).max() for k in data)<1e-10
            print('full crosscheck',data[64,.1][0]/(pi*pi/15)<.9)
        for (t,m),(B,lo,hi,F) in data.items():
            print(L,t,m,'%.9g %.9g %.9g %.9g %.9g %.9g'%(B,lo,hi,F,B+F,cont(m,t)))
    print('reference alarm',abs(data[16,.1][0]/(pi*pi/15)-1)<.02)
    print('rival shift',abs(sum(data[8,.1][1:3])/data[8,.1][0]-1)>.01)
