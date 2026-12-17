"""Compressed SN and conditional CMB distance likelihoods. E=H/H0, DM=H0 D_M(zstar)/c, B=c/(H0 rd)."""
import numpy as np

# Riess et al. 2018 arXiv:1710.00844, table 6. Inverse E.
z = np.array([.07,.2,.35,.55,.9,1.5])
mean = np.array([1.003,.901,.887,.732,.656,.342])
sd = np.array([.023,.017,.029,.033,.052,.079])
corr = np.array([
    [1,.39,.53,.37,.01,-.02],
    [.39,1,-.14,.37,-.08,-.08],
    [.53,-.14,1,-.16,.17,-.07],
    [.37,.37,-.16,1,-.39,.15],
    [.01,-.08,.17,-.39,1,-.19],
    [-.02,-.08,-.07,.15,-.19,1]])
cov = corr*np.outer(sd,sd)
inv = np.linalg.inv(cov)

# Planck 2018 VI, table 2, TT TE EE + lowE. theta stores 100 times the angular scale.
zstar = 1089.95
ratio = 144.39/147.05
theta, error = 1.04109,.00030

def sn(E):
    """log relative likelihood of E with shape (...,6)."""
    E = np.asarray(E,float)
    if E.shape[-1:] != (6,):
        raise ValueError('Expected six redshifts on final axis')
    with np.errstate(divide='ignore', invalid='ignore'):
        d = 1/E-mean
        val = -.5*np.einsum('...i,ij,...j->...',d,inv,d)
    return np.where(np.all(np.isfinite(E)&(E>0),axis=-1),val,-np.inf)

def cmb_distance(DM, r=ratio):
    """Linearized Gaussian in B for analytic integrations at fixed DM. Unit peak."""
    b0 = (100*r/theta)/np.asarray(DM,float)
    return b0,b0*(error/theta)

def cmb(DM,B,r=ratio):
    """Original acoustic-angle Gaussian under fixed r=rstar/rd."""
    DM,B = np.asarray(DM,float),np.asarray(B,float)
    with np.errstate(divide='ignore', invalid='ignore',over='ignore'):
        pred = 100*r/(DM*B)
        val = -.5*((pred-theta)/error)**2
    return np.where((DM>0)&(B>0)&np.isfinite(DM)&np.isfinite(B),val,-np.inf)

def logL(E,DM,B,r=ratio):
    """Sum log likelihoods. Broadcast leading dimensions explicitly."""
    return sn(E)+cmb(DM,B,r)
