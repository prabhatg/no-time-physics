import numpy as np
import sympy as s
from pathlib import Path
from sample import samples
rng=np.random.default_rng(172376)
rows=['T trial N molecules endpoints rank det S ceiling gaps']
for T in [4,6,8]:
    vals=[]
    for trial,n,mol,D,V,degree in samples(rng,T):
        if not mol:continue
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
        ceiling=len(nu)*(1+np.log(np.sqrt(n-1)/2))
        assert entropy<=ceiling+1.e-9 and len(nu)<=len(mol)
        rows.append(f'{T} {trial} {n} {len(mol)} {len(U)} {len(cols)} {det} {entropy:.8g} {ceiling:.8g} '+','.join('%.7g'%x for x in sorted(np.log1p(1/occ))))
        vals.append((len(mol),len(U),len(cols),entropy,ceiling,np.sum(np.log1p(1/occ)<.4104523756)))
    q=np.array(vals)
    print('T, nonempty windows, with center, molecules, total rank, total S, sum bound, small gaps',T,len(q),sum(q[:,1]>q[:,2]),int(q[:,0].sum()),int(q[:,2].sum()),'%.7g'%q[:,3].sum(),'%.7g'%q[:,4].sum(),int(q[:,5].sum()))
Path('subspace.dat').write_text('\n'.join(rows)+'\n')
