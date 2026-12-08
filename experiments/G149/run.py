import numpy as np
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigvalsh
from ladder import Ladder
from record import checks, plot, write

rows=[]
for k in (0.,.35,.8):
    records=[]
    for x in (0,1,2,4):
        H=Ladder(3,k,0,pinned=x).H
        energy=eigvalsh(H.toarray(),subset_by_index=[0,0])[0]
        # The electric term is nonnegative. Each elementary magnetic shift
        # plus its adjoint has norm <= K, hence sigma lies below the full spectrum.
        # Shift-invert resolves the zero vacuum missed by the first bare Lanczos.
        sigma = -2*k-1
        energy_sparse=eigsh(H,k=1,sigma=sigma,which="LM",return_eigenvectors=False,
                            v0=np.ones(H.shape[0]),tol=1e-12)[0]
        Hf=Ladder(5,k,0,pinned=x).H
        fine=eigvalsh(Hf.toarray(),subset_by_index=[0,0])[0]
        records.append((x,energy,energy_sparse,fine))
    one_edge=records[1][1]-records[0][1]
    euv,eu_sparse,eu_fine=records[0][1:]
    for x,energy,energy_sparse,fine in records:
        distance=x%3+int(x>=3)
        v=energy-euv
        rows.append(dict(K=k,vertex=x,hop_distance=distance,energy=energy,vacuum_energy=euv,
                         potential=v,rival_string_energy=distance*one_edge,
                         rival_error=v-distance*one_edge,sparse_error=abs(energy-energy_sparse),
                         cutoff_error=abs(v-(fine-eu_fine))))
write("observations.csv",rows)
potential=lambda x,k:next(r["potential"] for r in rows if r["K"]==k and r["vertex"]==x)
diff=potential(4,.8)-potential(2,.8)
off=abs(potential(4,0.)-potential(2,0.))
a=max(r["sparse_error"] for r in rows); b=max(r["cutoff_error"] for r in rows)
checks([("signed equal-hop splitting",diff,"<-0.02",diff<-.02),("electric-only degeneracy",off,"<1e-9",off<1e-9),
        ("sparse verifier",a,"<1e-9",a<1e-9),("cutoff",b,"<1e-5",b<1e-5)])
ks=[0.,.35,.8]
plot(ks,{name:[potential(x,k) for k in ks] for x,name in [(2,"Straight two-link pair"),(4,"Diagonal two-link pair")]},
     "Magnetic coupling K (electric units)","Static pair energy above the vacuum")
