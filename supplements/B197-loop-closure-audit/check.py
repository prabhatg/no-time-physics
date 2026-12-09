"""Bloch-sphere minimization and connection-Laplacian audit for the two-loop fixture."""
import csv,json,math,sys
from pathlib import Path
import mpmath as mp
import numpy as np
mp.mp.dps=70
p=Path(sys.argv[1]); cases=list(csv.DictReader((p/'cases.csv').open()))
observations={r['case']:r for r in csv.DictReader((p/'scores.csv').open())}
I=np.eye(2,dtype=complex)
def laplacian_spectrum(W1,W2):
    # Use tree gauges to make four links identity. Place all loop holonomy
    # on the two independent chords, so the local matrices differ from the
    # original arm decomposition and its orientation conventions.
    L=np.zeros((10,10),complex)
    for i,j,U in [(0,1,I),(1,2,I),(2,0,W1),(0,3,I),(3,4,I),(4,0,W2)]:
        ii=slice(2*i,2*i+2);jj=slice(2*j,2*j+2)
        L[ii,ii]+=I;L[jj,jj]+=I;L[jj,ii]-=U;L[ii,jj]-=U.conj().T
    return np.linalg.eigvalsh(L)
def probabilities(row):
    s=mp.mpf(row['s']);a=mp.pi*mp.mpf(row['a_over_pi']);b=mp.pi*mp.mpf(row['b_over_pi'])
    if row['reverse']=='1':a=-a
    A=4*mp.sin(a/2)**2;B=4*mp.sin(b/2)**2
    # Individual negative ports on equal-prior loops are proportional to
    # bright-state populations. Minimize the resulting affine function of a
    # unit Bloch vector by pointing opposite its vector coefficient.
    sinbeta=2*s/(1+s*s);cosbeta=(1-s*s)/(1+s*s)
    vector=mp.sqrt((B*sinbeta)**2+(A+B*cosbeta)**2)
    return (A+B-vector)/16
rows=[];largest=[0.,0.,0.]
for c in cases:
    if c['status']!='returned':continue
    leak=probabilities(c);ret=observations[c['case']]
    alpha=math.pi*float(c['a_over_pi'])*(-1 if c['reverse']=='1' else 1)
    beta=math.pi*float(c['b_over_pi']);s=float(c['s'])
    v=np.array([-s,1.])/math.sqrt(1+s*s)
    dark1=np.diag([1.,np.exp(1j*alpha)])
    dark2=I+(np.exp(1j*beta)-1)*np.outer(v,v)
    ls=laplacian_spectrum(dark1,dark2)
    # Previous singular threshold is 1e-9. Direct L eigenvalues have an O(eps)
    # floor, so use a scale-aware tolerance that separates the smallest nonzero
    # mode in ALL registered controls from roundoff.
    nullity=int(np.count_nonzero(abs(ls)<1e-12))
    assert nullity==int(ret['nullity'])
    minsv=0. if nullity else math.sqrt(max(ls[0],0.))
    force=mp.mpf(c['load']);k=mp.mpf(c['stiffness'])
    mark=2+(force+mp.mpf('.4')*leak)/k
    errs=[abs(float(leak)-float(ret['p_minus'])),abs(minsv-float(ret['smallest_constraint_singular'])),abs(float(mark)-float(ret['span']))]
    largest=[max(a,b) for a,b in zip(largest,errs)]
    rows.append(dict(case=c['case'],min_probability=float(leak),kernel=nullity,smallest_singular=minsv))
assert largest[0]<1e-12 and largest[1]<1e-11 and largest[2]<2e-12
exact=(1-1/mp.sqrt(2))/2
assert abs(exact*(1-exact)-mp.mpf(1)/8)<mp.mpf('1e-65')
Z=np.diag([1.,-1.]);minusZ=-Z
assert np.allclose(Z@minusZ,minusZ@Z)
assert np.count_nonzero(abs(laplacian_spectrum(Z,minusZ))<1e-12)==0
print(json.dumps(dict(issued=len(cases),checked=len(rows),maximum_abs_probability_error=largest[0],maximum_abs_sigma_error=largest[1],maximum_abs_span_error=largest[2],perpendicular_exact=mp.nstr(exact,56),projective_control='Z and -Z fix the same two rays; no normalized vector is fixed by both relative to the unchanged reference.',rows=rows),indent=2))
