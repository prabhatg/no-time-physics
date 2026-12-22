"""Exploratory cross-prediction. Real summary inputs, idealized charge rows."""
from inputs421 import *
from scipy.special import ndtr, ndtri
from itertools import product
names=['Satellite','Torsion','Atoms','BeAl']
y,s=np.array([data[k] for k in names]).T
def predict(d):
    r=d[[0,1,3]]
    w=np.linalg.lstsq(r.T,np.array([0.,0.,0.,1.]),rcond=None)[0]
    b=np.linalg.lstsq(r.T,d[2],rcond=None)[0]
    return w,b
w,b=predict(D)
print('contrasts ordered Ti_alloy-Pt_alloy Be-Ti Rb85-Rb87 Be-Al')
print('rank and nonzero singulars',np.linalg.matrix_rank(D),fmt(*np.linalg.svd(D,compute_uv=False)[:3]))
A=D[[0,1,3]]
assert np.allclose(w@A,[0,0,0,1],atol=2e-13)
assert np.allclose(b@A,D[2],atol=2e-13)
u=y[[0,1,3]]; v=s[[0,1,3]]
for label,t in [('alpha_Earth',w),('Rb',b)]:
    print(label,'weights',fmt(*t),'mean iid_SD maxcorr_SD',fmt(t@u,np.linalg.norm(t*v),abs(t*v).sum()))
res=y[2]-b@u
sd=hypot(s[2],np.linalg.norm(b*v))
print('Rb residual SD z p2 SDmax_all',fmt(res,sd,res/sd,2*ndtr(-abs(res)/sd),s[2]+abs(b*v).sum()))
print('reverse Rb sign p',fmt(2*ndtr(-abs(y[2]+b@u)/sd)))
print('prospective 90pct anomaly (2tail approx), equal noise threshold',fmt((ndtri(.975)+ndtri(.9))*sd,np.linalg.norm(b*v)))
# Bounds independent of residual correlations from simultaneous Bonferroni 95% intervals
print('alpha abs95 Rb_prediction_abs95 residual_abs95',fmt(*[abs(t@u)+ndtri(1-.025/3)*sum(abs(t*v)) for t in (w,b)],abs(res)+ndtri(1-.025/4)*(s[2]+sum(abs(b*v)))))
# Perturb the eight effective rows by per mil. TA, PR = lumped alloys.
# These are stress tests, not priors on nuclear theory.
keys=sorted(set(sum(pairs,())))
print('effective rows',*keys)
out=[]
for signs in product([-.001,.001],repeat=len(keys)):
    f={k:Q[k]*(1+z) for k,z in zip(keys,signs)}
    d=np.array([f[i]-f[j] for i,j in pairs])
    out.append([np.linalg.matrix_rank(d),np.linalg.norm(w@d[[0,1,3]]-[0,0,0,1]),
                np.linalg.norm(b@d[[0,1,3]]-d[2])])
    if np.linalg.matrix_rank(d)==4:
        witness=d.copy()
print('corners fullrank max leakage alpha Rb',len(out),sum(x[0]==4 for x in out),fmt(*np.max(out,axis=0)[1:]))
# Per-unit invisible normalized product vector along the last right singular vector
r=witness[[0,1,3]]
p=np.linalg.svd(r,full_matrices=True)[2][-1]
p *= -np.sign(p[2])
print('example null vector alpha leakage Rb leakage',fmt(*p,p[-1],witness[2]@p))
assert np.linalg.norm(r@p)<1e-15
# Scan normalization-free surface-term uncertainty as one separate model challenge
for factor in [.7,1.3]:
    f={k:Q[k].copy() for k in atoms}
    for k,(a,z) in atoms.items():f[k][0]-=(factor-1)*.036*a**(-1/3)
    f['TA']=.90*f['Ti']+.06*f['Al']+.04*f['V']
    f['PR']=.90*f['Pt']+.10*f['Rh']
    d=np.array([f[i]-f[j] for i,j in pairs])
    h=1-sum(((f['Fe']+2*f['Si'])/3)[:3])
    print('surface G coeffs Satellite Atoms upper95_sat',fmt(factor,-sum(d[0,:3])*h,-sum(d[2,:3])*h,
        (ndtri(.95)*s[0]+y[0])/(-sum(d[0,:3])*h)))
# Same-source ratio for pure electromagnetic portal
print('Solar eta/kAlpha, published_solar_abs95_to_kAlpha',fmt(D[-1,3],2.1e-13/abs(D[-1,3])))
# NIST tabulations. (A, atomic mass / u, atom fraction). Rb species separated.
iso=dict(Be=[(9,9.012183065,1)],Al=[(27,26.98153853,1)],Rh=[(103,102.9054980,1)],
    Rb85=[(85,84.9117897379,1)],Rb87=[(87,86.9091805310,1)],
    V=[(50,49.94715601,.0025),(51,50.94395704,.9975)],
    Ti=[(46,45.95262772,.0825),(47,46.95175879,.0744),(48,47.94794198,.7372),
        (49,48.94786568,.0541),(50,49.94478689,.0518)],
    Pt=[(190,189.9599297,.00012),(192,191.9610387,.00782),(194,193.9626809,.3286),
        (195,194.9647917,.3378),(196,195.96495209,.2521),(198,197.9678949,.07356)])
def restored(t=1):
    def charge(k,a):
        z=atoms[k][1]; h=row(a,z)
        h[0]-=.036*(t-1)*a**(-1/3)
        return h
    q={k:sum(a*f*charge(k,a) for a,m,f in vals)/sum(m*f for a,m,f in vals) for k,vals in iso.items()}
    q['TA']=.90*q['Ti']+.06*q['Al']+.04*q['V']
    q['PR']=.90*q['Pt']+.10*q['Rh']
    return np.array([q[i]-q[j] for i,j in pairs])
for t in [1,.7,1.3]:
    d=restored(t)
    r=d[[0,1,3]]
    p=np.linalg.svd(r,full_matrices=True)[2][-1]
    p *= -np.sign(p[2])
    assert np.linalg.norm(r@p)<1e-15
    print('NIST surface rank condition',fmt(t,np.linalg.matrix_rank(d),np.linalg.cond(d)))
    print('null_vector alpha Rb response',fmt(*p,p[-1],d[2]@p))
    w=np.linalg.solve(d.T,[0,0,0,1])
    print('k_alpha weights estimate iid_SD maxcorr_SD',fmt(*w,w@y,np.linalg.norm(w*s),abs(w*s).sum()))
    print('G E updated satellite upper nominal Earth',fmt(*[(ndtri(.95)*s[0]+np.sign(g)*y[0])/abs(g)
        for g in (-q('G','Earth')*sum(d[0,:3]),q('E','Earth')*d[0,3])]))
# Design only. Fixed existing three Earth tests, one alternative to Rb.
# Minimize worst propagated maximum-correlation SD over three surface coefficients.
from itertools import combinations
pool={k+str(a) if not k.startswith('Rb') else k:(a,m,atoms[k][1]) for k,r in iso.items() for a,m,f in r
      if f>=.05}
def sample(k,t):
    a,m,z=pool[k]; val=row(a,z)
    val[0]-=.036*(t-1)*a**(-1/3)
    return val*a/m
def design(pair,sd):
    out=[]
    for t in [.7,1,1.3]:
        d=restored(t)
        d[2]=sample(pair[0],t)-sample(pair[1],t)
        if np.linalg.matrix_rank(d)<4:return np.inf,[]
        w=np.linalg.solve(d.T,[0,0,0,1])
        out.append((abs(w)@[s[0],s[1],sd,s[3]],np.linalg.cond(d),w))
    return max(j[0] for j in out),out
for sd in [s[2],1e-15]:
    results=sorted((design(k,sd)[0],k) for k in combinations(sorted(pool),2))
    best,pair=results[0]
    print('scan pairs sigma winner worst runner-up baseline_Rb',len(results),fmt(sd),*pair,fmt(best,results[1][0],design(('Rb85','Rb87'),sd)[0]))
    for v,c,h in design(pair,sd)[1]:print('sd cond weights',fmt(v,c,*h))
# A fifth contrast can test the whole four-column fit. Freeze Ti isotope pair as prospective.
# Use the same ionization or neutral protocol. No such target enters calibration.
for t in [.7,1,1.3]:
    d=restored(t)
    diff=sample('Ti46',t)-sample('Ti50',t)
    w=np.linalg.solve(d.T,diff)
    sd=hypot(np.linalg.norm(w*s),1e-15)
    print('Ti46-50 response coeffs, predicted, SD_iid, SDmax, 90pct gap at 1e-15',fmt(t,*w,w@y,np.linalg.norm(w*s),abs(w*s).sum(),(ndtri(.975)+ndtri(.90))*sd))
