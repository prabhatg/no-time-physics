import numpy as np
import sympy as s
from pathlib import Path
from sample import samples
c=4/np.sqrt(6)
rng=np.random.default_rng(172376)
rows=['T trial N molecules endpoints rank det S ceiling gaps']
for T in [4,6,8]:
    vals=[]
    for trial,n,mol,D,V,degree in samples(rng,T):
        if not mol:
            rows.append(f"{T} {trial} {n} 0 0 0 1 0 0 -")
            continue
        V=(np.diag(degree)-np.cos(c)*np.abs(D))/(2*np.sin(c))
        U=sorted(set(v for pair in mol for v in pair))
        M=s.Matrix(D[np.ix_(U,U)].astype(int))
        cols=M.rref()[1]
        assert len(cols)%2==0
        keep=[U[i] for i in cols]
        J=M.extract(cols,cols)
        det=J.det()
        assert det>=1
        J=np.array(J.tolist(),dtype=float)
        V0=V[np.ix_(keep,keep)]
        eig=np.linalg.eigvals(1j*np.linalg.solve(J,V0))
        assert np.max(abs(eig.imag))<1e-8
        nu=eig[eig.real>0].real
        assert len(nu)*2==len(cols) and np.min(nu)>=.5-1e-9
        occ=np.maximum(nu-.5,1.e-14)
        entropy=np.sum(np.log1p(occ)+occ*np.log1p(1/occ))
        ceiling=len(nu)*(1+np.log((n-1)/(2*np.sin(c))))
        assert entropy<=ceiling+1.e-9 and len(nu)<=len(mol)
        rows.append(f'{T} {trial} {n} {len(mol)} {len(U)} {len(cols)} {det} {entropy:.8g} {ceiling:.8g} '+','.join('%.7g'%x for x in sorted(np.log1p(1/occ))))
        vals.append((len(mol),len(U),len(cols),entropy,ceiling,np.sum(np.log1p(1/occ)<.4104523756)))
    q=np.array(vals)
    print('T, nonempty windows, with center, molecules, total rank, total S, sum bound, small gaps',T,len(q),sum(q[:,1]>q[:,2]),int(q[:,0].sum()),int(q[:,2].sum()),'%.7g'%q[:,3].sum(),'%.7g'%q[:,4].sum(),int(q[:,5].sum()))
Path('wire.dat').write_text('\n'.join(rows)+'\n')
# Independent fixed-size phases. Density is N/volume in each unit diamond.
rng=np.random.default_rng(1733781)
with open('phase.dat','w') as f:
    print("N run N0 N1 N2 N3 volume_minus_weight",file=f)
    for n in (16,32,64,128,256):
        phase=[]
        for j in range(256):
            t=np.sort((1-rng.random(n)**.25)*rng.choice([-1,1],n))
            x=rng.normal(size=(n,3))
            x*=((1-np.abs(t))*rng.random(n)**(1/3)/np.linalg.norm(x,axis=1))[:,None]
            dt=t[:,None]-t
            R=(dt>0)&(dt*dt>((x[:,None]-x[None,:])**2).sum(axis=2))
            B=R.astype(float)
            counts=np.bincount((B@B)[R].astype(int),minlength=4)[:4]
            u=n-int(counts@[1,-9,16,-8])
            print(n,j,*counts,u,file=f)
            phase.append(u)
        print('N, rms action about mean, visibility, complex SE',n,'%.8g'%(np.std(phase,ddof=1)*c),
              '%.8g'%abs(np.mean(np.exp(1j*c*np.array(phase)))),'%.8g'%(np.std(np.exp(1j*c*np.array(phase)),ddof=1)/16))
import mpmath as m
m.mp.dps=50
for n in [5,16,64,256]:
    def moment(q):
        return (n-1)*m.fsum(w*m.binomial(n-2,k)*m.quad(lambda u:u**(q+k-1)*(1-u)**(n-2-k),[0,1]) for k,w in enumerate([1,-9,16,-8]))*n**(q-1)
    for q in [m.mpf('.5'),m.mpf(1),m.mpf('1.5')]:
        assert abs(moment(q))<1e-20
    print('fixed N, local full-moment curvature ratio',n,m.nstr(m.sqrt(n)*m.gamma(n)/m.gamma(n+m.mpf('.5')),13))
