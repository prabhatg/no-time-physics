from flux import detfit,np
from scipy.linalg import expm
from flint import arb,ctx

def boost():
    U,a,_=detfit(.12)[0]
    return U,np.arccosh(a)/2
def shell(h,m,b,osc=False):
    j=np.arange(m)
    d=np.sqrt((j+1)*(j+2*h))
    if osc:d*=np.sqrt((m-j)/max(m,1))
    K=np.diag(d,-1)-np.diag(d,1)
    A=expm(b*K)
    assert abs(A.T@A-np.eye(m+1)).max()<1e-10
    assert abs(expm(-b*K)[:,0]-A[:,0]*(-1.)**np.arange(m+1)).max()<1e-10
    return A[:,0]
def ideal(h,b,m):
    z=np.tanh(b)**2
    j=np.arange(m)
    return (1-z)**(2*h)*np.cumprod(np.r_[1,z*(2*h+j)/(1+j)])
def runs():
    U,xi=boost()
    print('xi',xi)
    rows=[]
    for n in [1,256]:
        b=n*xi
        a=np.cosh(2*b)
        print('passes aligned vs direct a',n,a,(np.linalg.matrix_power(U,n)**2).sum()/2)
        for h in [.25,.5,1,2]:
            for m in [0,1,4,16,64]:
                j=np.arange(m+1);P=ideal(h,b,m)
                for osc in (False,True):
                    p=shell(h,m,b,osc)**2
                    tv=(abs(P-p).sum()+max(0,1-P.sum()))/2
                    chi=p@(-1.)**j
                    assert abs((j+h)@p+(m-j)@p-(m+h))<1e-10
                    if m==0:assert p[0]==1
                    if m==64 and not osc:
                        assert max(tv,abs(chi-a**(-2*h)),abs(j@p-h*(a-1)))<1e-8
                    rows.append([n,h,m,int(osc),tv,j@p,chi])
                    if h==1:print('n m osc tv gain chi',n,m,int(osc),tv,j@p,chi)
    np.savetxt('pump.dat',rows,fmt='%.15g')
    ctx.prec=180
    # Conditional bound only. The ray integration is floating point.
    a=arb('1.00000362193649 +/- 1e-14')
    for n in (1,256):
        t=a
        for i in range(n.bit_length()-1):t=2*t*t-1
        chi=1/t**2
        S=2*(2-chi**2).sqrt()
        E=arb(3)/25/(arb(4)/5).sqrt()*(t-1)/24
        assert chi<1 and S>2 and E>0
        print('interval',n,t.str(16),chi.str(16),S.str(16),E.str(16))
if __name__=='__main__':runs()
