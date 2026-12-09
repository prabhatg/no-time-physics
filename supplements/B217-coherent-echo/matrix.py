"""Use total spin in the full probe, reference, path and pointer Hilbert space."""
import csv
import numpy as np

def observations(j, k, angle):
    m = np.arange(j,-j-1,-1,dtype=float)
    dim=len(m)
    plus=np.diag(np.sqrt((j-m[1:])*(j+m[1:]+1)), 1)
    sx=(plus+plus.T)/2
    sy=(plus-plus.T)/(2j)
    sz=np.diag(m)
    paulis=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    dot=sum(np.kron(s,p) for s,p in zip(paulis,(sx,sy,sz)))
    w,v=np.linalg.eigh(dot)
    contact=(v*np.where(w>0,1.,-1.))@v.conj().T
    initial=np.zeros(2*dim,complex)
    initial[[0,dim]]=[np.cos(angle/4),np.sin(angle/4)]
    reference=np.stack([initial,np.zeros_like(initial)],axis=1)/np.sqrt(2)
    arm=contact@reference
    # Rotate the pointer only if the source left the original m sector.
    marked=np.tile(m!=j,2)
    rot=np.array([[k,-np.sqrt(1-k*k)],[np.sqrt(1-k*k),k]])
    arm[marked]=arm[marked]@rot.T
    arm=contact@arm
    neg=(reference-arm)/np.sqrt(2)
    pos=(reference+arm)/np.sqrt(2)
    def norm(a): return np.vdot(a,a).real
    assert abs(norm(neg)+norm(pos)-1)<1e-12
    return [norm(neg),norm(neg[marked])+norm(pos[marked]),norm(neg[marked])]

with open('forecasts.csv') as src, open('matrix-check.csv','w',newline='') as dst:
    w=csv.writer(dst)
    w.writerow(['J','overlap','angle_rad','port','recoil','both','max_error'])
    for row in csv.DictReader(src):
        j=int(row['J']); k=float(row['overlap']); theta=float(row['angle_rad'])
        found=observations(j,k,theta)
        error=max(abs(f-float(row[col])) for f,col in zip(found,['port','recoil','coincidence']))
        assert error<1e-11
        w.writerow([j,k,theta,*found,error])
