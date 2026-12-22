"""Neutral diagnostics for inherited points, not model predictions or fits."""
from mpmath import mp as m
m.dps=86
mi=m.mpf('513974356.2636227')
mu=m.mpf('2.679619152712922e16')
pl=m.mpf('2.435e18')
g=m.mpf('.57')
z=m.zeros(3)
I=m.eye(3)
def mass(*blocks):
    n=3*len(blocks)
    M=m.zeros(n)
    for i,row in enumerate(blocks):
        for j,mat in enumerate(row):
            M[3*i:3*i+3,3*j:3*j+3]=mat
    assert m.norm(M-M.T)<1e-60
    return M
def read(label,M):
    U,s,V=m.svd_c(M)
    assert m.norm(U*m.diag(s)*V-M)<1e-60
    assert m.norm(V.H*V-m.eye(len(s)))<1e-60
    light=[j for j,t in enumerate(s) if t<m.mpf('6.42e-11')]
    tr=sum(abs(V[j,k])**2 for j in light for k in range(3))
    print(label,'masses GeV',*[m.nstr(t,9) if t>1e-56 else '<1e-56' for t in s],
          'light',len(light),'weak trace',m.nstr(tr,9))
    if label=='SS':
        assert len(light)>=2 and sum(t<1e-56 for t in s)==2
    else: assert len(light)<3

for j in [4,8]:
    t=list(map(m.mpf,open('repair.txt').read().splitlines()[j-1].split()))
    H=m.diag([m.exp(a) for a in t[:3]])
    Y=m.matrix([m.mpf('.04')*(t[9+i]+1j*t[12+i]) for i in range(3)])
    J=Y*Y.T/m.norm(Y)**2
    A=m.zeros(3)
    for k,(a,b) in enumerate(((0,1),(0,2),(1,2))):
        A[a,b]=m.exp(t[k+3]+1j*t[k+6])
        A[b,a]=-A[a,b]
    x=mu/pl
    D=m.mpf('174.1')*(H-3*x*(A+Y*Y.T))/m.sqrt(1+x*x)
    print('row',j,'d GeV',*[m.nstr(t,10) for t in m.svd_c(D,compute_uv=False)])
    v=mi/g
    read('base',mass([z,D],[D.T,v*J]))
    read('independent',mass([z,D],[D.T,v*I]))
    read('II',mass([m.mpf('174.1')**2*v*J/mu**2,D],[D.T,v*J]))
    read('SS',mass([z,D,z],[D.T,v*J,mi*I],[z,mi*I,mi**2/pl*J]))
    # Isolate the operator on old calibration. NOT spun-up gauge solution.
    vs=v*m.sqrt(m.mpf(8)/9)
    for name,scale in [('Planck',pl),('U',mu)]:
        read(name+'-old-scales-only',mass([z,D],[D.T,vs*J+vs**2/(4*scale)*I]))
