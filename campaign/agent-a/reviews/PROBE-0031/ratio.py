"""Arithmetic audit of B's published input transcriptions. No fitted constants."""
from math import log, hypot, tau, exp
def ratio(name,p,*errors):
    s=hypot(*errors)
    print(name,'product %.9f sigma_log %.9f z %+.6f'%(p,s,log(p)/s))
    return log(p),s
a,sa=ratio('Na',16.254/16.237,.035/16.237,.022/16.254)
b,sb=ratio('Rb',tau*.006062*26.24,.017/6.062,.04/26.24)
ratio('Rb alternative',tau*.006062*26.20,.017/6.062,.09/26.20)
ratio('Sr broadened',tau*.0145*20.1,.5/14.5,.4/20.1)
ratio('pion',8.97/8.34,.22/8.97,.17/8.97,.06/8.34,.11/8.34)
ratio('pion with B width errors',8.97/8.34,.22/8.97,.17/8.97,.052/7.802,.105/7.802)
for rho in (0,1):
    c=rho*(.022/16.254)*(.04/26.24)
    d=sa*sa+sb*sb-2*c
    print('beam error rho',rho,'ratio %.8f z %+.6f'%(exp(a-b),(a-b)/d**.5))
