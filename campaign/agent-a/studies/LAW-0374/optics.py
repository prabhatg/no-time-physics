"""Two-polarization Dirichlet test, tip adversary and simultaneous score bounds."""
import numpy as np
from scipy.linalg import expm
from numpy.polynomial.legendre import leggauss
from pulse import observables
from flint import arb,ctx
ctx.prec=180
I=np.eye(2)
Z=0*I
def shape(prof,shear,n):
    t,w=leggauss(n)
    total=0.
    blocks=[]
    for j,k in enumerate(prof):
        c,s=np.cos(1.3*j),np.sin(1.3*j)
        a=k*I+shear*np.array([[c,s],[s,-c]])
        assert np.max(np.linalg.eigvalsh(a))<np.pi**2
        blocks.append(np.block([[Z,I],[-a,Z]]))
    def ric(i,x,seq):
        M=np.eye(4)
        for j in seq:
            M=expm(.25*blocks[j])@M
        M=expm(x*blocks[i])@M
        return M[2:,2:]@np.linalg.inv(M[:2,2:])
    for i in range(4):
        for x,z in zip((t+1)/8,w/8):
            H=ric(i,x,range(i))+ric(i,.25-x,range(3,i,-1))
            assert np.linalg.norm(H-H.T)<1e-9 and min(np.linalg.eigvalsh(H))>0
            total+=6*z/np.sqrt(np.linalg.det(H))
    return total
for p in [[0]*4,[.36]*4,[.81,.81,.04,.04]]:
    r=np.arange(5)/4
    floor=1+np.diff(2*r**3/3-r**4+2*r**5/5)@p
    for shear in [0.,.7,4.]:
        y=shape(p,shear,32)
        assert abs(y-shape(p,shear,16))<1e-10 and y>floor-1e-12
        if not shear:assert abs(y-observables(np.sqrt(p),np.ones(4)/4)[0])<1e-10
        print('trace/2',p,'shear',shear,'floor %.10f F %.10f'%(floor,y))
for m in [1,2,4,6]:
    e=10.**-m
    F,B,_=observables(np.array([0.,0.,0.,.6/e]),np.array([(1-e)/3]*3+[e]))
    a=arb('0.6')
    l=arb(10)**(-m)
    c=a.cos()
    s=a.sin()
    D=(1-l)*c+l*s/a
    deriv=-(1-l)**3*c/6-(1-l)*s*l*l/(2*a)+l**3*(a*c-s)/(2*a**3)-l*s/a*(1-l)**2/2
    f=-6*deriv/D
    assert f>1 and abs(float(f)-F)<1e-10
    print('tip',m,(f-1).str(10),'B %.10f'%B)
rows=[list(map(int,s.split())) for s in open('pulse.log') if s.startswith('100000000000000 32 ')]
assert len(rows)==5 and all(r[4]==0 and min(r[5:])==2048 for r in rows)
print('Bonferroni 30 CP lower',((arb(1)/600)**(arb(1)/2048)).str(12))
