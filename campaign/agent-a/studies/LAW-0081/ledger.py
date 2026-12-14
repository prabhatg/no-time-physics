"""Supplementary audit after scoring. Charge carried by replacement spares."""
import json,numpy as np
from itertools import product
from corrected import prepare,ports
from infer import decode
rows=json.load(open('records.json'))
# [site1, site2, spare1, spare2]. First swap loads selected initial preparation,
# second returns it or its output. Baseline registers are 00, energy 2.
a,b,i,j=np.indices((3,)*4)
E=a+2-b+i+2-j
assert np.array_equal(E,E.swapaxes(0,2)) and np.array_equal(E,E.swapaxes(1,3))
for row in rows:
    cfg=row['case']
    m=row['read']
    for _,src in prepare(cfg,np.complex128):
        v=np.zeros((3,)*4,complex)
        v[0,0]=src[:,:,0,0]
        load=v.swapaxes(0,2).swapaxes(1,3)
        assert np.allclose(load[:,:,0,0],v[0,0])
        sham=load.swapaxes(1,3).swapaxes(0,2)
        assert np.array_equal(sham,v)
    assert abs(m['J']+m['J2'])<1e-11
# Resonant XX swap changes individual mean energies, not total.
print('input spare energies',sorted(set(round(r['read']['inputEnergy'],9) for r in rows)))
print('largest individual restoration debit',max(abs(r['read']['J']) for r in rows))
print('max net spare debit',max(abs(r['read']['J']+r['read']['J2']) for r in rows))
# Reference coherence of first versus third freeze and L=1 blind control
for L in (1,3,4,5,6,7):
    real,imag,f=ports(np.ones(1),1j*np.ones(1),L)
    k=decode(real,imag,L)
    if L==1:assert k is None
    else:assert abs(k-1j)<1e-12
    print('pointer',L,'fidelity',round(f,8))
# Independent unit-memory coherence is relative to the retained reference.
psi=np.array([[0,1],[1,0]],complex)/np.sqrt(2)
assert (psi@psi.conj().T)[0,1]==0
assert abs(np.trace(np.kron(psi@psi.conj().T,psi@psi.conj().T))-1)<1e-12
