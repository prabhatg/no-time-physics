import numpy as np
from current import m,h
# Neighbour lookup with signed directed links ±1...±4.
def get(a,i):return np.roll(a,-int(np.sign(i)),abs(i)-1)
axes=range(1,5)
def calc(A,U):
    def link(i):return U[i-1] if i>0 else get(U[-i-1],i).conj()
    def nbr(i):return link(i)*get(A,i)
    E=(m*m+8*h)*A-h*sum(nbr(i)+nbr(-i) for i in axes)
    J=[2*h*(A.conj()*nbr(i)).imag for i in axes]
    c=sum(j-get(j,-i) for i,j in zip(axes,J))+2*(A.conj()*E).imag
    assert abs(c).max()<1e-9
    out=[]
    for n in axes:
        u=link(n);B=nbr(n);G=u*get(E,n)
        D0=h*(abs(A)**2-(nbr(-n).conj()*B).real)-(A.conj()*E).real
        div=get(D0,n)-D0
        rhs=(A.conj()*G-E.conj()*B+A.conj()*E-B.conj()*G).real
        force=np.zeros_like(div)
        out.extend([D0,J[n-1]])
        def corner(i):
            v=link(i);w=get(v,n);z=get(u,i)
            C=nbr(i);D=u*get(C,n);P=v*z*(u*w).conj()
            W=C.conj()*B-A.conj()*D
            return .5*h*((1+P)*W).real,.5*h*((P-1)*W).real
        for i in axes:
            if n==i:continue
            t,r=corner(i);s,l=corner(-i)
            assert abs(get(t,-i)+s).max()<1e-9
            div+=t+s
            force+=r+l
            out.append(t)
        assert abs(div-rhs-force).max()<1e-9
        out.append(force)
    return np.array(out),np.linalg.norm(force)
rng=np.random.default_rng(186)
size=(4,)*4
A=rng.normal(size=size)+1j*rng.normal(size=size)
U=np.exp(1j*rng.normal(size=(4,*size)))
g=np.exp(1j*rng.normal(size=size))
for a in [np.ones_like(U),U]:
    o,r=calc(A,a)
    p,_=calc(g*A,[a[i-1]*g*get(g,i).conj() for i in axes])
    assert abs(o-p).max()<1e-9
    print('Ward, gauge, orientation passed, force on axis 4 norm %.8f'%r)
