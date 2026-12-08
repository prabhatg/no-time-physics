"""Unit-circle moment reconstruction and lower certificates for harmonics 1 and 2."""
import cmath
import math
import numpy as np

def unit_projection(z):
    return z / max(1., abs(z))

def project_second(a,b):
    radius=max(0.,1.-abs(a)**2)
    off=b-a*a
    if abs(off)<=radius: return b
    return a*a + radius*off/abs(off) if off else a*a

def chord_atoms(a,b):
    """Two perpendicular chords through the first moment realize the covariance."""
    radius=1-abs(a)**2
    if radius<=2e-15:
        return [(1.,a/abs(a))]
    off=b-a*a
    direction=cmath.exp(.5j*cmath.phase(off)) if abs(off)>0. else 1.+0.j
    bias=min(1.,abs(off)/radius)
    atoms=[]
    for d,mix in [(direction,(1+bias)/2),(1j*direction,(1-bias)/2)]:
        if not mix:continue
        proj=(a.conjugate()*d).real
        root=math.sqrt(proj*proj+radius)
        pos,neg=-proj+root,-proj-root
        # Solve the quadratic using its product when the direct root cancels.
        if proj>=0:pos=-radius/neg
        else:neg=-radius/pos
        weight=-neg/(pos-neg)
        atoms.extend([(mix*weight,a+pos*d),(mix*(1-weight),a+neg*d)])
    return atoms

def gram_bound(a,b):
    T=np.array([[1,a,b],[a.conjugate(),1,a],[b.conjugate(),a.conjugate(),1]],complex)
    lambdas,V=np.linalg.eigh(T)
    if lambdas[0]>=0:return 0.
    v=V[:,0]
    c1=v[0].conjugate()*v[1]+v[1].conjugate()*v[2]
    c2=v[0].conjugate()*v[2]
    return -float(lambdas[0])/(2*(abs(c1)+abs(c2)))

def bounds(a,b,e=None):
    vals=(a,b) if e is None else (a,b,e)
    lower=max(0.,*(abs(q)-1 for q in vals))
    fractions=[0] if e is None else [0,.25,.5,.75,1.]
    if e is not None:lower=max(lower,abs(a-e)/2)
    best=(math.inf,None,None)
    for f in fractions:
        mix=a if e is None else (1-f)*a+f*e
        lower=max(lower,gram_bound(mix,b))
        for shrink in (0,.01,.02,.05,.1,.25,.5,1.):
            first=unit_projection(mix)*(1-shrink)
            second=project_second(first,b)
            errors=[abs(first-a),abs(second-b)]
            if e is not None:errors.append(abs(first-e))
            dist=max(errors)
            if dist<best[0]:best=(dist,first,second)
    upper,first,second=best
    atoms=chord_atoms(first,second)
    residual=max(abs(sum(w for w,_ in atoms)-1), abs(sum(w*z for w,z in atoms)-first),
                 abs(sum(w*z*z for w,z in atoms)-second),max(abs(abs(z)-1) for w,z in atoms))
    assert min(w for w,z in atoms)>-1e-12 and residual<1e-10 and lower<=upper+1e-10
    return lower,upper,atoms,residual

def status(lo,hi):
    if lo>.01+1e-9:return "excluded"
    if hi<.01-1e-9:return "compatible"
    return "unresolved"
