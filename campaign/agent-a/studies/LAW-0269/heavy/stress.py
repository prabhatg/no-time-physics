from rate import *
def soft(T,K,reg=0):
    u=alpha(T)
    def channel(m):
        z2=(m/T)**2+reg*4*pi*u/3
        def c(r):
            a=2*K*r/(z2+2*K*r)
            w=-np.log1p(-a)-a-a*a/2 if a>.005 else sum(a**j/j for j in range(3,9))
            return np.exp(-(r+z2/r)/2)*w
        b=2*z2/K
        def ann(r):
            return np.exp(-r/2)*2*np.arccosh(np.sqrt(r/b))
        p=quad(c,0,160,epsabs=1e-19,epsrel=2e-7)[0]
        q=quad(ann,b,b+160,epsabs=1e-19,epsrel=2e-7)[0] if b<1400 else 0
        return p+q
    return T*u/(pi**2*f2*K)*sum(n*m*m*channel(m) for n,m in [(4,30000),(3,100000)])
if __name__=='__main__':
    for T in [537000,100000,30000,10000,5000,3000]:
        a=9059.32/(2*T);b=9059.32/(2*537000)
        print('T,fixed_reg,redshift_reg,net_fixed_reg,net_redshift_reg',T,*[f'{soft(T,k,1)/H(T)*(-np.expm1(-k) if net else 1):.7g}' for net in [0,1] for k in [a,b]])
        if T in [537000,5000]:
            avg=quad(lambda k:soft(T,k,1)*np.exp(-k)*k*k/2,0,70,epsrel=2e-6,epsabs=1e-19)[0]
            assert abs(avg/projected(T,True,1).sum()-1)<1e-4
            print('MB stress average',f'{avg/projected(T,True,1).sum():.6f}')
    k=4529.66/537000
    assert abs(soft(537000,k)/H(537000)-7169.56)<.005
    print('bare absorption check',f'{soft(537000,k)/H(537000):.8g}')
