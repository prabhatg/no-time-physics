"""Exact-order massless link field, single canonical pair per marked molecule."""
import numpy as np
from pathlib import Path
from sample import samples
import io,contextlib
from flint import arb as A
with contextlib.redirect_stdout(io.StringIO()):
    import model as m
rng=np.random.default_rng(172376)
rows=['T run N i j degree_i degree_j nu thermal_gap entropy noncommuting_peers']
for T in [4,6,8]:
    vals=[];empty=0;pairs=0;clash=0
    for trial,n,mol,D,V,degree in samples(rng,T):
        if not mol:
            empty+=1;rows.append(f'{T} {trial} {n} -1 -1 0 0 nan nan nan 0');continue
        for i,j in mol:
            clash_i=sum(np.any(D[np.ix_([i,j],other)]) for other in mol if other!=(i,j))
            pairs+=len(mol)-1;clash+=clash_i
            nu=(V[i,i]*V[j,j]-V[i,j]**2)**.5
            assert nu>=.5-1e-10 and 2*nu<=(degree[i]*degree[j])**.25+1e-10
            occ=max(0,nu-.5)
            z=np.log1p(1/occ) if occ>1e-10 else np.inf
            S=np.log1p(occ)+(occ*z if np.isfinite(z) else 0)
            vals.append((nu,z,S))
            rows.append(f'{T} {trial} {n} {i} {j} {int(degree[i])} {int(degree[j])} {nu:.7g} {z:.7g} {S:.7g} {clash_i}')
    v=np.array(vals)
    print('T,Nmol,empty,pure,meet gap,noncommuting pairs,all pairs',T,len(v),empty,sum(np.isinf(v[:,1])),sum(v[:,1]<=.4104523756),clash//2,pairs//2)
    print('min z,median z,mean S,max S',*[f'{u:.7g}' for u in [np.min(v[:,1]),np.median(v[:,1]),np.mean(v[:,2]),np.max(v[:,2])]])
Path('modes.dat').write_text('\n'.join(rows)+'\n')
# Any link in an N-point sample. Per-mode entropy <=1+ln(nu+.5).
P=A.pi()
T=2*m.M/m.H
N=P*T**4/24
s=1+((1+(2*N).sqrt())/2).log()
required=(2*(m.c-1).exp()-1)**2+1
tail=N*(2*A(2).log()-1)
print('pivot full diameter, mean N, S ceiling at twice N, necessary N, Chernoff exponent',*[v.str(10) for v in [T,N,s,required,tail]])
assert s<25 and required>A('1e31') and tail>A('4e20')
