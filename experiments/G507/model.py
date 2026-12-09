"""A charged two-site system on a dynamical compact electric link."""
import math,cmath
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
ES=list(range(-3,4));N=len(ES)
def inputs(c):
    return (c['reference_gap']*c['reference_gate']/c['reference_phase'],c['electric_spacing']*2,c['vacuum_hop_splitting']/2)
def propagate_reduced(s,c,mode,kind):
    h,k,J=inputs(c);scale=s['ratio'] if not(kind=='scale' and mode=='candidate') else 1.
    h*=scale;k*=scale;J*=scale
    sector=abs(s['m']) if kind=='signed' and mode=='rival' else s['m']
    rho=np.diag([1.,0.]).astype(complex);prev=0.
    for j,(dur,sign,bias,phase,chart) in enumerate(s['gates']):
        if kind!='chart' or mode!='rival':
            D=np.diag([1,cmath.exp(1j*(chart-prev))]);rho=D@rho@D.conj().T
        prev=chart
        d=(k*(sector+.5)+scale*bias)/2
        off=-J*sign*cmath.exp(1j*(phase+chart))
        a=math.hypot(abs(off),d);phi=a*dur/h
        V=np.array([[-d,off.conjugate()],[off,d]])
        U=np.eye(2,dtype=complex)*math.cos(phi)-1j*(math.sin(phi)/a if a else dur/h)*V
        rho=U@rho@U.conj().T
        if kind=='electric' and j==0 and mode!='rival':
            rho[0,1]*=math.sqrt(1-s['eta']**2);rho[1,0]=rho[0,1].conjugate()
    p=float(rho[1,1].real)
    return p if kind in ('signed','chart') else k*(sector+.5)*p

def full_static(kind,s,c,refine):
    # Native basis of both charged sites times all electric-flux levels.
    h=.9*s['ratio'];k=.88*s['ratio'];J=.64*s['ratio']
    E=np.tile(ES,2);R=np.repeat([0,1],N);Gauss=E-R
    rho=np.zeros((2*N,2*N),complex);a=ES.index(s['m']);rho[a,a]=1
    S=np.diag(np.ones(N-1),-1);M=np.zeros_like(rho);M[N:,:N]=S
    for j,(duration,sgn,det,phase,chart) in enumerate(s['gates']):
        K=-J*sgn*cmath.exp(1j*phase)*M
        H=np.diag(.5*k*E**2+det*s['ratio']*R)+K+K.conj().T
        # Fixed laboratory gauge; no evaluator dependency on chart changes.
        if refine:
            e,v=np.linalg.eigh(H);u=(v*np.exp(-1j*e*duration/h))@v.conj().T
        else:u=expm(-1j*H*duration/h)
        rho=u@rho@u.conj().T
        if kind=='electric' and j==0:
            out=0*rho
            for sigma in (-1,1):
                effect=np.diag(np.sqrt((1+sigma*s['eta']*(1-2*R))/2))
                out+=effect@rho@effect.conj().T
            rho=out
    pop=np.diag(rho).real;p=float(pop@R);de=float(.5*k*(pop@(E**2)-s['m']**2))
    return (p if kind in ('signed','chart') else de),{'right_charge':p,'electric_energy_change':de,'gauss_variance_about_initial':float(pop@((Gauss-s['m'])**2)),'boundary_population':float(pop[np.abs(E)==3].sum())}

def mobile(s,c,mode,refine=False):
    h,k,j=inputs(c);m=s['m'];k1=c['electric_slope'];M=s['M'];K=c['spring'];F=s['force'];q0=s['q0'];v0=s['v0']
    if mode=='evaluator':
        e=np.tile(ES,2);right=np.repeat([0,1],N);a=np.zeros(2*N,complex);a[ES.index(m)]=1.
        S=np.zeros((2*N,2*N));S[N:,:N]=np.diag(np.ones(N-1),-1)
        Hhop=-j*(S+S.T)
        def f(t,y):
            q=y[-2].real;z=y[:-2];p=np.abs(z)**2
            dz=-1j*(Hhop@z+.5*(k+k1*q)*e**2*z)/h
            return np.r_[dz,y[-1],(F-K*q-.5*k1*(p@(e**2)))/M]
        sol=solve_ivp(f,(0,s['end']),np.r_[a,q0,v0].astype(complex),method='DOP853',rtol=1e-12 if refine else 1e-9,atol=1e-13 if refine else 1e-11)
        a=sol.y[:-2,-1];p=np.abs(a)**2;q=sol.y[-2,-1].real
        aux={'right_charge':float(p@right),'gauss_variance_about_initial':float(p@((e-right-m)**2)),'terminal_flux_squared':float(p@(e**2))}
    else:
        # Reduced Gauss-sector Bloch/Newton equations, real variables.
        def f(t,y):
            x,b,z,q,v=y;hx=-j;hz=-(k+k1*q)*(m+.5)/2
            right=(1-z)/2
            E2=m*m if mode=='rival' else m*m+(2*m+1)*right
            return [-2*hz*b/h,2*(hz*x-hx*z)/h,2*hx*b/h,v,(F-K*q-k1*E2/2)/M]
        sol=solve_ivp(f,(0,s['end']),[0,0,1,q0,v0],method='RK45',rtol=3e-10,atol=1e-12)
        q=sol.y[3,-1];aux={}
    if not sol.success:raise RuntimeError(sol.message)
    return float(c['rest']+q),aux
def score(kind,s,c,mode):
    if kind=='spring':return mobile(s,c,mode)[0]
    return propagate_reduced(s,c,mode,kind)
def observe(kind,s,c,refine=False):
    return mobile(s,c,'evaluator',refine) if kind=='spring' else full_static(kind,s,c,refine)
