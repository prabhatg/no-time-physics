"""Retrospective tests of published, periodically calibrated observation summaries."""
from math import hypot, log1p, sqrt
C=299792458.
OM=.30  # specified test point, not fitted to these tables
ZHI=2.33
ZLO=.51

def kernel(z,coasting,n):
    if coasting:return 1+z,log1p(z)
    def E(u):return sqrt(OM*(1+u)**3+1-OM)
    h=z/n
    sm=1/E(0)+1/E(z)
    for i in range(1,n):sm+=(4 if i%2 else 2)/E(i*h)
    return E(z),h*sm/3

def physical(axis,n):
    if axis==0:
        # Gradient in the image coordinate pointing downward, normalized to
        # 10^-20 per mm. g is a rounded external local gravity value.
        obs=-9.8
        return "strontium gradient", -9.80/C**2*1e-3*1e20, 0.,obs,2.3,2.3
    if axis==1:
        return "supernova width exponent",1.,0.,1.003,hypot(.005,.010),hypot(.005,.010)
    if axis==2:
        return "S2 precession coefficient",1.,0.,1.10,.19,.19
    if axis==3:
        # Use the likelihood of the linear contrast M - F H. Its variance
        # includes the covariance of the two axis measurements.
        m,h,sm,sh,rho=39.71,8.52,.95,.17,-.48
        F=[E*chi for E,chi in (kernel(ZHI,c,n) for c in (False,True))]
        sig=[sqrt(sm**2+(f*sh)**2-2*f*rho*sm*sh) for f in F]
        return "transverse at radial anchor",F[0]*h,F[1]*h,m,*sig
    # Carry the low redshift angular acoustic measurement into the remote
    # radial one. H0 and rd cancel for any frozen shape E(z).
    mlo,slo=13.62,.25
    mhi,shi=8.52,.17
    ratios=[1/(kernel(ZLO,c,n)[1]*kernel(ZHI,c,n)[0]) for c in (False,True)]
    sig=[hypot(shi,r*slo) for r in ratios]
    return "radial from low-z angular anchor",ratios[0]*mlo,ratios[1]*mlo,mhi,*sig

def rows(axis):
    name,pred,alt,observed,sig,al_sig=physical(axis,1024)
    vals=physical(axis,128);coarse=(vals[1]-vals[3])/vals[4]
    unit=["10^-20 mm^-1","exponent","Schwarzschild scale","D_M/r_d","D_H/r_d"][axis]
    ledger=dict(case=name,observation=observed,conditional_prediction=pred,rival_prediction=alt,
            combined_sigma=sig,rival_combined_sigma=al_sig,physical_units=unit)
    yield ledger,dict(case=name,prediction=(pred-observed)/sig,alternative=(alt-observed)/al_sig,
          evaluator=0.,coarse=coarse,physical_observation=observed,physical_prediction=pred,
          physical_rival=alt,physical_unit=unit,sigma=sig,rival_sigma=al_sig)
