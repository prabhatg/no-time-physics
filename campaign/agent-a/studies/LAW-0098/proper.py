"""Independent direct characters, finite differences and logarithmic proper-time quadrature."""
import numpy as np,json
from math import pi,sqrt
from scipy.integrate import quad
L=2.6204687982390857
D=json.load(open('candidate64.json'))
a,b,c=D['coeff']
def setup(N):
    i,j=np.mgrid[-N:N+1,-N:N+1]
    sel=(i!=0)|(j!=0)
    i,j=i[sel],j[sel]
    def weight(k,tw):
        return np.mean([np.cos(2*pi*(i*l/k+j*tw/2)) for l in range(k)],axis=0)
    return i,j,[(m,count*weight(k,tw)) for (m,k,tw),count in [(D['b'],-D['nb']),(D['f'],D['nf'])]]
def value(v):
    p,s,z=v*np.sqrt([1.,2.,2.])
    x=np.exp(p)
    tau=L*(z+1j*np.exp(s))
    R=abs(i+j*tau)**2/tau.imag
    energy=a*x+x*x*(b*abs(tau/L)**2+c)*np.exp(-s)+18*pi*pi*x**3
    # integral in log u, long-double scalar sum of vector reductions
    u=np.exp(np.arange(-16,5.01,.16))
    inv=(pi*R)**(-3)
    for m,n in weights:
        decay=m*m*R/(4*x)
        V=.08*sum(t**3*np.exp(-t)*np.dot(n*inv,np.exp(-decay/t)) for t in u)
        energy+=x**4*V
    return energy
def compare(h):
    unit=np.eye(3)*h
    base=value(np.zeros(3))
    y=np.array([value(e) for e in unit])
    w=np.array([value(-e) for e in unit])
    g=(y-w)/(2*h)
    H=np.diag((y+w-2*base)/h**2)
    for k in range(3):
        for l in range(k):
            H[k,l]=H[l,k]=sum(v*t*value(v*unit[k]+t*unit[l]) for v in (-1,1) for t in (-1,1))/(4*h*h)
    return base,g,H
for N in (64,96):
    i,j,weights=setup(N)
    lo=compare(.003);hi=compare(.0015)
    v,g,H=[(4*x-y)/3 for x,y in zip(hi,lo)]
    E=np.linalg.eigvalsh(H)
    error=np.max(abs(E/D['eig']-1))
    print('cut',N,'V',v,'gradient',g,'spectrum',E,'relative',error)
    assert max(abs(v),max(abs(g)),error)<.001
