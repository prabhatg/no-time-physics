"""Retrospective comparison of published fitted coefficients, no event simulation."""
import math
import numpy as np

def pred(study,c):
    if study=='G609': return 0.75,0.25
    if study=='G610':
        L=c['lambda']
        return (1-L*L)/(1+3*L*L),0.
    a=c['a_cal']; L=-math.sqrt((1-a)/(1+3*a))
    B=lambda v: 2*v*(v-1)/(1+3*v*v)
    return B(L),B(-L)

def covariance(study,cs):
    if study=='G610':
        L=cs[0]['lambda']; slope=-8*L/(1+3*L*L)**2
        cal=(slope*math.hypot(.00045,.00033))**2
    elif study=='G611':
        c=dict(cs[0]); a=c['a_cal'];eps=1e-6
        c['a_cal']=a+eps;up=pred(study,c)[0];c['a_cal']=a-eps
        slope=(up-pred(study,c)[0])/(2*eps)
        cal=(slope*math.hypot(.00124,.00133))**2
    else:cal=0
    return np.diag([math.hypot(c['stat'],c['sys'])**2 for c in cs])+cal

def rows(study,cs):
    V=covariance(study,cs); fr=[pred(study,c) for c in cs]
    obs=np.array([c['value'] for c in cs])
    z=[np.array(v)-obs for v in zip(*fr)]
    # For null-a and fixed-delta models the calibration contributes zero variance.
    vr=np.diag([math.hypot(c['stat'],c['sys'])**2 for c in cs])
    if study=='G611':
        c=dict(cs[0]);a=c['a_cal']; eps=1e-6;c['a_cal']=a+eps;u=pred(study,c)[1];c['a_cal']=a-eps
        s=(u-pred(study,c)[1])/(2*eps);vr+=s*s*math.hypot(.00124,.00133)**2
    return {'candidate_residual_covariance':V.tolist(),'rival_residual_covariance':vr.tolist(),
            'candidate_chi2':float(z[0]@np.linalg.solve(V,z[0])),'rival_chi2':float(z[1]@np.linalg.solve(vr,z[1])),
            'dof':len(cs), 'observed_coefficients':obs.tolist()}
