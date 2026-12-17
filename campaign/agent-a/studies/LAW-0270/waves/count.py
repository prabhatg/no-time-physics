"""Follow the proposed number constraint, including basis and zero-mode tests."""
from analysis import *
for key,(n,L,mul,seed,end) in cases.items():
    raw=np.loadtxt(root/(key+'.raw'))
    y=np.memmap(root/key,mode='r',dtype='float64').reshape(-1,4,n,n,n)
    rows=[]
    for j,(x,b,p,q) in enumerate(y):
        t=480+40*j
        la=raw[t*4,-1]
        info,k,a,v=measure(y[j],n,L,la)
        denom=info[0]
        h=v/np.sqrt(1+k*k)/denom
        # Alternative quadratic mass-shell decomposition with the measured total
        # as denominator. The difference in potential is interaction energy.
        r=np.hypot(x,b)
        w=np.sqrt(1+grid(n,L)[0]**2*np.exp(-2*la))
        l=16*(abs(fft((x*p+b*q)/r))**2/w+w*abs(fft(r-1))**2)/denom
        rows.append([t,info[2],h[1:].sum(),h.sum(),l.sum()-l.flat[0],l.sum(),((r**4-1)**2-16*(r-1)**2).mean()/denom])
    np.savetxt(key+'.num',rows,fmt='%.10g',header='s UV J J_all J_free J_free_all interaction')
