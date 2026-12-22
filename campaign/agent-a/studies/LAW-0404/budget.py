"""Supplementary design only. KURVS-CDFS Tables 1-2, no slope values."""
from design import np,iv,kv,G,a0,logV,brentq,power
from math import ceil
D=brentq(lambda x:power(x)-.9,2.,5.)
print('D90 %.7f'%D)
print('z y loggap speed_pct s90 N(.12,.04) N(.20,.04) N(.12,.08)')
for z in [1,2,3]:
    E=np.sqrt(.685+.315*(1+z)**3)
    for y in [.1,1,3,10]:
        m=logV(y,E,1)-logV(y,1,1)
        def number(s,f):
            return ceil(s**2/((m/D)**2-f*f)) if m/D>f else 'inf'
        print('%d %4.1f %.5f %.3f %.5f'%(z,y,m,100*np.expm1(m),m/D),number(.12,.04),number(.20,.04),number(.12,.08))
u=np.genfromtxt('kurvs.tsv',names=True,dtype=None,encoding='utf8').view(np.recarray)
def accel(r):
    x=1.68*r/u.re
    amp=x**3/2*(iv(0,x/2)*kv(0,x/2)-iv(1,x/2)*kv(1,x/2))
    return amp*G*10**u.logstar/.6/r**2/a0
yo=accel(u.outer)
ye=accel(u.re)
print('KURVS ID y_Re y_outer Halpha_extent/Rd sigma_t')
for i,a,b,c,f in zip(u.index,ye,yo,1.68*u.outer/u.re,u.e_t):
    print('%d %.5f %.5f %.3f %.3f'%(i,a,b,c,f))
print('n,median_Re,median_outer,outer<.1,outer<1,reach6Rd,median_sigma_t')
for mask in [u.z>0,(u.support>=1.5)&(u.index!=10)&(u.index!=21)]:
    print('%d %.4f %.4f %d %d %d %.4f'%(mask.sum(),np.median(ye[mask]),np.median(yo[mask]),sum(yo[mask]<.1),sum(yo[mask]<1),sum(1.68*u.outer[mask]>=6*u.re[mask]),np.median(u.e_t[mask])))
# Gas-rich planning example, y=.1 and z=2. Linearized requirements.
for k in (1,np.sqrt(.685+.315*27)):
    x=np.sqrt(.1/k)
    T=.5-x/(4*np.expm1(x))
    print('mass slope, radius slope, total logV for 80 percent gas, .2 or .1 dex per component (independent), .05 log R, .04 logV, no shared offset')
    print('%.5f %.5f'%(T,.5-2*T),*['%.5f'%np.sqrt((T*np.log(10)*s)**2*(.8**2+.2**2)+((.5-2*T)*.05)**2+.04**2) for s in [.2,.1]])
