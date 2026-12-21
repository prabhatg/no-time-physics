"""Mass-lumped Jacobi trace and an independent dense inverse."""
from flint import arb as R,ctx
import numpy as np
ctx.prec=512
I=R(16)/3+4*R(3).log()
x=R('.6')
F=3*(1-x/x.tan())/x**2
def show(label,*a):print(label,*(b.str(10) for b in a))
show('constant F and leading efficiency, optimal',F,R(15)/(2*I),R(1))
def dets(d):
    f=[R(1)]
    for x in d:f.append(x*f[-1]-(f[-2] if len(f)>1 else 0))
    assert all(x>0 for x in f)
    return f
for n in [16,32,64,128]:
    h=R(1)/n
    v=[h*i*(1-i*h) for i in range(1,n)]
    idx=list(range(n//4-1,3*n//4-1))
    win=sum(h/v[j]**2 for j in idx)
    for name in ['constant','inner']:
        p=[x*R(2).sqrt() if name=='constant' else R('.05')/a**2 if i in idx else R(0)
           for i,a in enumerate(v)]
        K=[d*d/2 for d in p]
        d=[2-h*h*k for k in K]
        L=dets(d)
        Rr=dets(d[::-1])
        G=[h*L[i]*Rr[n-2-i]/L[-1] for i in range(n-1)]
        grid=6*h*sum(G)+h*h
        J=np.diag([float(a) for a in d])-np.eye(n-1,k=1)-np.eye(n-1,k=-1)
        alt=6*np.linalg.inv(J).trace()/n**2+1/n**2
        assert abs(float(grid)-alt)<1.e-9
        if name=='constant':
            assert abs(grid-F)<5*h
        weighted=sum(h*(a*b)**2 for a,b in zip(v,p))
        aug=weighted+sum(h**3*a*k for a,k in zip(v,K))
        C=sum(h*p[j] for j in idx)
        assert grid-1>aug and abs(win-I)<300*h
        if name=='inner':assert (C*C).overlaps(weighted*win)
        else:assert C*C<weighted*win
        show(str(n)+' '+name+' Fgrid weighted augmented CauchyEfficiency',grid,weighted,aug,C*C/(win*weighted))
        if name=='constant':show('constant error',grid-F)
        else:show('Igrid',win)
