from background import m,p,r,state
from functools import lru_cache

yR=m.mpf('1.003')
x0=p/r*(yR**3-1)
eL=p*x0
eR=p*yR**2*(x0+3*yR*(yR-1))
@lru_cache(None)
def bg(F):
    x,y,_,n=state((eL+eR)*F,eR/(eL+eR),4)[:4]
    return m.sqrt(x/3),y,n

def line(name,*vals):
    print(name,*[m.nstr(v,13) for v in vals])

@lru_cache(None)
def aperture(F,n):
    # Log B integration for each leg. Return B★ times comoving aperture and L proper time.
    h=m.log(2)/4
    out=[]
    xx,ww=m.gauss_quadrature(n,'legendre')
    for sign in (-1,1):
        leg=tau=0
        for x,w in zip(xx,ww):
            t=(x+sign)*h/2
            H,y,N=bg(F*m.exp(-4*t))
            leg+=h*w*N/(2*y*H*m.exp(t))
            tau+=h*w*N/(2*H)
        out+=[leg,tau]
    return out

for F,q in [(100000,m.mpf('.08520903759455617')),(1000,1),(1000,3)]:
    H,y,N=bg(F)
    line('F q q/H H_L',F,q,q/H,H/y)
    bare=aperture(F,8)
    full=aperture(F,16)
    err=max(abs(a/b-1) for a,b in zip(bare,full))
    line('B* chi_in tau_in B* chi_out tau_out',*full)
    line('8/16 relative difference',err)
    assert err<m.mpf('1e-11')
    line("conformal amplitude to cancel illustrative 1e-5",m.mpf("1e-5")*(H/q)**2/2)
    a,b=q*full[0],q*full[2]
    alpha=min(a,b)
    line('phase in/out, half-wave diameter fractions joint/prearranged',a,b,2*alpha/m.pi,2*b/m.pi)
    # f(t)=cos(alpha sqrt(t)), t=(z/R)^2. Optimal quadratic residual.
    assert alpha<m.mpf('4.415')
    slope=m.cos(alpha)-1
    lo=m.mpf(0)
    hi=m.mpf(1)
    for i in range(180):
        mid=(lo+hi)/2
        der=-alpha*m.sin(alpha*m.sqrt(mid))/(2*m.sqrt(mid))
        if der<slope:
            lo=mid
        else:
            hi=mid
    t=(lo+hi)/2
    eps=(1+slope*t-m.cos(alpha*m.sqrt(t)))/2
    assert eps>0
    # delta constant-only case uses full range on patch, even past first minimum.
    delta=(1-m.cos(min(alpha,m.pi)))/2
    line('design t residual_quadratic residual_constant',t,eps,delta)
    threshold=3+m.sqrt(2)*m.erfinv(m.mpf('.8'))
    direct=(threshold*100)**2
    line('N known/offset/quadratic (continuous)',direct,direct/delta**2,direct/eps**2)
    weights=[(1-t)/2,m.mpf('.5'),t/2]
    counts=[int(m.ceil(w*direct/eps**2)) for w in weights]
    contrast=[1-t,-1,t]
    assert m.almosteq(sum(contrast),0)
    assert m.almosteq(sum(c*d for c,d in zip(contrast,[0,t,1])),0)
    gain=sum(c*m.cos(alpha*m.sqrt(d)) for c,d in zip(contrast,[0,t,1]))
    assert abs(gain/(2*eps)-1)<m.mpf('1e-50')
    snr=gain/(100*m.sqrt(sum(c*c/m.mpf(n) for c,n in zip(contrast,counts))))
    assert snr>=threshold
    print('sufficient counts',*counts,'total',sum(counts))
    line('achieved sigma and power',snr,(1+m.erf((snr-3)/m.sqrt(2)))/2)
