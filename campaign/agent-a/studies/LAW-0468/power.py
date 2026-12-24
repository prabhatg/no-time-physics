from scipy.stats import poisson,norm
from math import sqrt,expm1
from pathlib import Path
lines=Path('probe.log').read_text().splitlines()
for i in range(0,len(lines),24):
    r,s=[float(lines[i+k].split()[-1]) for k in (11,23)]
    for n in range(1,512):
        x=poisson.ppf(.99,r/s*n)+1
        p=poisson.sf(x-1,n)
        if p>=.99:break
    print('charge rate ratio annual P(B>=1) triggermin B expectation years power',lines[i].split()[0],s/r,-expm1(-s),x,n,n/s,p)
print('paired size and power',norm.sf(.25*sqrt(8)/.3),norm.cdf(.54*sqrt(8)/.3))
print('reference seconds at 14500',10**(-9.278848006)*365.25*86400)
