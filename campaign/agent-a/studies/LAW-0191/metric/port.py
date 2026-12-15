"""Source and stress diagnostics. The one-site measure is exact at fixed O.
The Coulomb projection at the end is a low energy, tree matching control."""
from fractions import Fraction
from math import factorial
import numpy as np
from scipy.special import roots_legendre,j0
from scipy.integrate import quad
masses=(.1,.05,.025,.0125)
ns=(1,2,4,8,32)
alphas=(1/32,1/16,1/8)
def face(m,n):
    t,w=roots_legendre(n)
    s=(t+1)/2
    w=1.5*s*s*w
    q=2*np.sin(np.pi*s**3/2)**2/3
    a,b,c=np.ix_(q,q,q)
    D=a+(1-a)*(b+(1-b)*c)
    B=1-D
    z=(m*m+1.5*D)/B
    E=2*np.arcsinh(np.sqrt(z))
    W=w[:,None,None]*w[None,:,None]*w[None,None,:]
    y=W*(2/B/np.sinh(E))**2/np.tanh(E)
    p=z/(1+z)
    return y.sum()+1/(2*np.pi**2), -(y*(3*p*p-p)/(1+p)).sum()
def radial(m,N,h,n,q=.25):
    t,w=roots_legendre(n)
    t=(t+1)/2
    R=q*m*m
    u=q*q*t
    V=N*(h*R*R*t-np.log1p(-u)-u)
    def calc(e=0.,j=0.):
        l=np.exp(e)
        d=.5*w*np.exp(-l*(V+e*j*t))
        d/=d.sum()
        return d,np.array([d@t**k for k in range(1,5)])
    d,x=calc()
    A,B,C,D=x
    times=np.array([d@((t**(i+1)-x[i])*V) for i in range(3)])
    cov=x[1:]-A*x[:3]
    def raw(j):
        a,b,c=-times-j*cov
        return np.array([1+a/A,(3*(B-2*A*A)+b-4*A*a)/A**2,
         (5*(C-9*A*B+12*A**3)+c-9*(a*B+A*b)+36*A*A*a)/A**3])
    def rate(e,j):
        l=np.exp(e)
        a,b,c=calc(e,j)[1][:3]
        return np.array([l*a/A,l**3*(b-2*a*a)/A**2,l**5*(c-9*a*b+12*a**3)/A**3])
    j=(A-times[0])/cov[0]
    err=0
    for z in (0.,j):
        eps=2e-5
        err=max(err,max(abs((rate(eps,z)-rate(-eps,z))/(2*eps)-raw(z))))
    assert err<1e-6
    return raw,A,B,C,d@j0(5*np.sqrt(t)),j,err
def score(n,store=False):
    site=[];bound=[]
    for m in masses:
        h,hs=face(m,n)
        M=2*np.arcsinh(m)
        K=(1+2*m*m/3)/np.sinh(M)
        jA=1-M/np.tanh(M)
        a=1+jA+(M*np.sinh(M)-4*m*m)/(3+2*m*m)
        R=.25*m*m
        for N in ns:
            raw,A,B,C,ch,j,err=radial(m,N,h,n)
            L=N*R**2
            J=j/L
            sub=raw(L*hs)[0]
            d=1+sub+2*jA
            Jon=J*(1+2*jA/raw(0)[0])
            assert abs(raw(L*Jon)[0]+2*jA)<1e-9
            row=[m,N,h,A,B,C,B/A**2,ch,hs,J,Jon,sub,*raw(j),a,d,err]
            site.append(row)
            if N in (1,32) and store:
                print('m %.5g N %d B/A² %.8g phi %.8g jSub %.7g jFit %.8g jShell %.8g subDef %.8g D2 %.8g D3 %.8g'%(m,N,row[6],ch,hs,J,Jon,sub,row[13],row[14]))
            for alpha in alphas:
                bohr=2*K/alpha
                EB=alpha**2/(4*K)
                sing=-4*L*A/np.sinh(M)**2
                delta=sing/(np.pi*bohr**3)
                ebdef=1-a
                cddef=(d+3*(1-a)-1)*delta/EB
                total=-(ebdef-cddef)*EB/(2*M-EB+delta)
                bound.append([m,N,alpha,bohr,K,EB,sing,delta/EB,a,d,ebdef,cddef,total])
    site=np.array(site);bound=np.array(bound)
    if store:
        np.savetxt('site.csv',site,fmt='%.11g',delimiter=',',comments='',header='m,N,h,A,B,C,B_A2,phi5,dhSub,dhFit,dhOn,subDef,D1,D2,D3,a,d,diffErr')
        np.savetxt('binding.csv',bound,fmt='%.11g',delimiter=',',comments='',header='m,N,alpha,bohr,K,B,C0,deltaE_B,a,d,CoulDef,ContactDef,totalDef')
        print('max analytic derivative check error %.2g'%max(site[:,-1]))
        print('1% matches of next two after first',*[int((abs(site[:,k])<.01).sum()) for k in (13,14)],'of',len(site))
        print('max |a-1| %.9g max |δE/B| %.9g max |δE/(B α²)| %.9g max |fractional total defect| %.9g'%(max(abs(bound[:,8]-1)),max(abs(bound[:,7])),max(abs(bound[:,7])/bound[:,2]**2),max(abs(bound[:,-1]))))
    return site,bound
def checks():
    for n in [8,10]:
        v=sum(Fraction((-25)**j,4**j*factorial(j)*factorial(j+1)) for j in range(n+1))
        print('even partial',n,v,float(v))
        assert v<Fraction(-1,8)
    # An unmatched off-diagonal element between normalized Coulomb 1S and 2S.
    u=quad(lambda r:r*(2-r)*np.exp(-1.5*r)/np.sqrt(2),0,np.inf)[0]
    assert abs(u-8/(27*np.sqrt(2)))<1e-12
    print('1S-2S T/B %.12g rival |transition|/B %.12g'%(2*u,u))
if __name__=='__main__':
    checks()
    x,y=score(36)
    a,b=score(60,True)
    for label,v,w in [('site',x[:,:-1],a[:,:-1]),('bound',y,b)]:
        err=np.max(abs(v-w)/(1+abs(w)))
        print(label,'scaled drift %.3g'%err)
        assert err<1e-6
    assert np.max(abs((x[:,3:6]-a[:,3:6])/a[:,3:6]))<1e-6
    full=[]
    for m in masses:
        h,hs=face(m,60)
        for N in ns:
            raw,A,B,C,ch,j,err=radial(m,N,h,112,1.)
            raw2,A2,B2,C2,ch2,j2,err2=radial(m,N,face(m,36)[0],88,1.)
            assert max(abs(np.array([A2/A-1,B2/B-1,C2/C-1])))<1e-6
            assert max(abs(raw(j)-raw2(j2)))<1e-6
            full.append([m,N,A,B,C,B/A**2,ch,raw(N*m**4*hs)[0],*raw(j)])
    np.savetxt('full.csv',full,fmt='%.11g',delimiter=',',comments='',header='m,N,A,B,C,B_A2,phi5,subDef,D1,D2,D3')
    for row in full[-5:]:
        print('full m %.5g N %d B/A² %.8g phi %.8g subDef %.8g D2 %.8g D3 %.8g'%(row[0],row[1],row[5],row[6],row[7],row[9],row[10]))
    for n in (88,112):
        for m in masses:
            h=face(m,60)[0]
            t,w=roots_legendre(n)
            t=(t+1)/2
            w*=np.exp(32*(np.log1p(-t)+(1-h*m**4)*t))
            A,B,C,D=[(w@t**i)/w.sum() for i in range(1,5)]
            a=A/2
            b=(B-4*a*a)/2
            c=(C-18*a*b)/2
            d=(D-32*a*c-36*b*b)/2
            print('N32 full n %d m %.5g weighted %.8g eighth %.8g'%(n,m,(a*c-b*b)/a**4,d/a**4))
