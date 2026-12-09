"""Post-score exact check for N=2, flux range -3…3, and all charge/flux labels."""
import numpy as np
from model import geom
record=[]
for full in (False,True):
    labels,_,fermi,loop,E,occ=geom(2,3,full,True)
    lab,_,hard,loop_h,E_h,occ_h=geom(2,3,full,False)
    assert labels==lab and np.array_equal(E,E_h) and np.array_equal(loop,loop_h)
    for j in range(4):
        sign=-1 if j==3 else 1
        assert np.array_equal(fermi[j],sign*hard[j])
    record.append((full,len(labels),len(fermi)))
for full,n,edges in record:print(f'full_basis={full} dimension={n} exact_oriented_link_identities={edges}')
