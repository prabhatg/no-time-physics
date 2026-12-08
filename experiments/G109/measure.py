from util import *
from direct import prepare,block
import sys
out=Path(sys.argv[1]);L=32; J=hopping();rows=[];data=[];tests=[];curves=[]
# Evaluate positive direction particle current from the full normalized pair amplitudes on all ring links.
def current(L,v,J,K):
    x,y=np.indices((L,L)); psi=v[(x-y)%L]/np.sqrt(L)
    return [2*J*np.imag(np.exp(.5j*K)*np.sum(np.conj(np.roll(psi,-1,axis=a))*psi)) for a in [0,1]]
for lab,U in attractions().items():
    rest,v0=prepare(L,J,U);vs={}
    for m in [0,1,-1,2,-2,4,-4]:
        K=4*np.pi*m/L;E,v=prepare(L,J,U,K);a,b=current(L,v,J,K);vs[m]=(a+b)/2
        H=block(L,J,U,K);me=float(np.vdot(v,H@v).real)
        rows.append(dict(case=f'{lab}:{m}',energy_change=me-rest,center_velocity=vs[m],contact=abs(v[0])**2))
        data.append(dict(material=lab,m=m,K=K,velocity_A=a,velocity_B=b,free_rival_velocity=2*J*np.sin(K/2),free_rival_energy=4*J*(1-np.cos(K/2))))
        tests.extend([(f'exchange symmetry {lab} {m}',abs(a-b),'<=',1e-12),(f'eigen energy {lab} {m}',abs(me-E),'<=',1e-12)])
    for m in [0,1,2,4]:tests.append((f'odd current {lab} {m}',abs(vs[m]+vs[-m]),'<=',1e-12))
    # Independent, small-twist current calibration (m away from integer: physical threaded ring).
    h=.001;v=prepare(L,J,U,h)[1]; kappa=np.mean(current(L,v,J,h))/h
    ref=4*J**2/np.hypot(U,4*J);curves.append(dict(material=lab,curvature=kappa,infinite_ring=ref,free_rival=J))
    tests.append((f'small twist curvature {lab}',abs(kappa-ref),'<=',2e-6))
tests.extend([('free transfer',max(abs(r['velocity_A']-r['free_rival_velocity']) for r in data if r['material']=='free'),'<=',1e-12),
              ('rigid offset rival fails',max(abs(r['velocity_A']-r['free_rival_velocity']) for r in data if r['material']=='C'),'>=',.1)])
save(out,'currents.csv',data);save(out,'curvature.csv',curves);compare(out,rows,tests)
