"""Re-evaluate small q with a different variable, no tail subtraction."""
import mpmath as mp
mp.mp.dps=44
def integral(q,diff=False):
    def term(t):
        x=t*q*q
        if x<mp.mpf('1e-38'): return 4*mp.pi
        z=2*mp.exp(x)-1
        g=2*mp.pi*(z+1)*(z-(z*z-1)*mp.atanh(1/z))
        y=4*mp.pi/3*(x+mp.expm1(-x))/q**4
        p=1+y*(-9+y*(8-4*y/3))
        return g*mp.exp(-y)*(p*(1-y)+y*(-9+y*(16-4*y)) if diff else p)
    j=mp.quad(term,[0,1,3,6,12,25])/q**2
    return 4/mp.sqrt(6)*(2*j if diff else 1-j)/(6*q*q)
print('q r fprime source absFDError')
for v in ('.001','.01','.1'):
    q=mp.mpf(v)
    r,f=integral(q),integral(q,True)
    h=mp.mpf('1e-5')
    fd=r+(integral(q*mp.exp(h))-integral(q*mp.exp(-h)))/(4*h)
    print(v,*[mp.nstr(x,12) for x in (r,f,2*r-f,abs(fd-f))])
    assert abs(fd-f)<mp.mpf('1e-9')
