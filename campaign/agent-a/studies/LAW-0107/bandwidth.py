"""Exploratory receiver mode and temporal resolution calculation."""
from audit import *
def run():
    z=read('dual')
    rows=z[(z['perturb']==0)&(z['co']==.8)&np.isin(z['e'],[0,.02])]
    x,y=rows
    def first(e):
        g=e-e**2/4;u=proper(a,b,m)[0]
        initial=g+u*S(a,g)-u*u/(2*a)
        return S(b,initial)*quad(lambda r:r/(r-2*initial),a,b)[0]
    dt=first(.02)-first(0)
    de=x['incident']-y['incident']
    print('arrival offset, energy offset, end offset',dt,de,y['D']-x['D'])
    # Dilation lambda scales both geometrized energy and time. hbar=1.
    # W is probability rms duration in the original code units.
    with open('bandwidth.csv','w') as f:
        out=table(f,'scale duration fractional_spread time_exponent energy_exponent overlap optimum')
        for scale in [1,10,100,300,1000]:
            opt=sqrt(abs(dt/(2*de)))/scale
            for width in [.001,.01,.1,1,opt]:
                t=dt**2/(8*width**2)
                k=(scale**2*width*de)**2/2
                overlap=exp(-t-k)
                bound=exp(-abs(dt*de)*scale**2/2)
                out.writerow([scale,width,1/(2*width*scale**2*y['incident']),t,k,overlap,bound])
                assert overlap<=bound+1e-14
            print('width and best single-mode overlap',scale,opt,bound)
    # Test cancellation of the complete outgoing mode with a unitary inverse,
    # versus irreversible access to a pointer. A broadband acceptance window alone
    # does not fix either conditional overlap.
    for band in [.00025,.0003]:
        mid=(x['incident']+y['incident'])/2
        print('flat band',band,'accepted',sum(abs(rows['incident']-mid)<=band))
    # Compare Gaussian integral with closed expression at scale 100.
    width=sqrt(abs(dt/(2*de)))/100
    def envelope(t):
        return np.exp(-((t-dt/2)**2+(t+dt/2)**2)/(4*width**2))*np.cos(t*de*10000)/(np.sqrt(2*pi)*width)
    check=quad(envelope,-16*width,16*width,epsabs=1e-13)[0]
    assert abs(check-exp(-abs(dt*de)*5000))<1e-12
if __name__=='__main__':run()
