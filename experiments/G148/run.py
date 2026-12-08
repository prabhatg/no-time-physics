from itertools import product
import numpy as np
from scipy.sparse.linalg import expm_multiply
from ladder import INCIDENCE, Ladder
from record import checks, plot, write

def evolve(model,s):
    launch=model.launch()
    psi=expm_multiply((-1j*s)*model.H,launch)
    density=abs(psi)**2
    p=np.bincount(model.vertex,weights=density,minlength=6)
    flux=density@model.flux
    inferred=INCIDENCE@flux
    inferred[0]+=1
    return (p, flux, inferred, abs(density.sum()-1),
            abs(np.vdot(psi,model.H@psi)-np.vdot(launch,model.H@launch)))

rows=[]
for k,j in product((0.,.65),(0.,.40)):
    fixture, fine=Ladder(3,k,j),Ladder(5,k,j)
    for s in (1.,2.5):
        p, flux, inferred, norm, energy = evolve(fixture,s)
        pf=evolve(fine,s)[0]
        rival=np.eye(6)[0] # Undressed matter leaves a divergence-free field.
        rows.append(dict(K=k,J=j,coordinate=s,away_probability=sum(p[1:]),local_error=max(abs(inferred-p)),
                         rival_error=max(abs(p-rival)),cutoff_error=max(abs(pf-p)),
                         norm_error=norm,energy_error=energy,basis_gauss_error=fixture.gauss_error,
                         **{f"flux_{i}":v for i,v in enumerate(flux)},
                         **{f"port_{i}":v for i,v in enumerate(p)},
                         **{f"flux_inference_{i}":v for i,v in enumerate(inferred)}))
write("observations.csv",rows)
maxval=lambda key:max(row[key] for row in rows)
off=max(r["away_probability"] for r in rows if r["J"]==0)
checks([("Gauss inference",maxval("local_error"),"<1e-10",maxval("local_error")<1e-10),
        ("rival discrimination",maxval("rival_error"),">0.05",maxval("rival_error")>.05),
        ("transport",maxval("away_probability"),">0.1",maxval("away_probability")>.1),
        ("frozen charge",off,"==0",off==0),("basis Gauss law",maxval("basis_gauss_error"),"==0",maxval("basis_gauss_error")==0),
        ("cutoff",maxval("cutoff_error"),"<1e-5",maxval("cutoff_error")<1e-5),
        ("norm",maxval("norm_error"),"<1e-9",maxval("norm_error")<1e-9),
        ("energy",maxval("energy_error"),"<1e-9",maxval("energy_error")<1e-9)])
last=rows[-1]
plot(list(range(6)),{"Matter detector":[last[f"port_{i}"] for i in range(6)],
     "From link flux":[last[f"flux_inference_{i}"] for i in range(6)],"Undressed-field rival":[1,0,0,0,0,0]},
     "Vertex on the two-plaquette ladder","Probability (K = 0.65, J = 0.4, s = 2.5)")
