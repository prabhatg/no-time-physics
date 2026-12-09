"""Post-registration checks of truncation, normalized rivals and empirical summaries."""
import csv,math
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.stats import binom
from scipy.integrate import solve_ivp
from event import put,CHI
def output(N,g,t,rival):
    j=np.arange(N)/2
    cost=3*j**2 if rival else j*(j+1)
    e,v=eigh_tridiagonal(g*cost,np.full(N-1,-.62))
    s=v@(np.exp(-1j*t*e)*v[0])
    return np.array([s[0].real,s[0].imag,abs(s[1])**2,np.dot(abs(s)**2,(-1.)**np.arange(N)),g*np.dot(cost,abs(s)**2),2*np.vdot(s[:-1],s[1:]).real])
def checks():
    a=[]
    for g in (.35,1.15):
        for t in (.7,1.8,3.3,6.1):
            ref=output(32,g,t,False);short=output(16,g,t,False);rival=output(32,g,t,True)
            for i,(x,y,z) in enumerate(zip(ref,short,rival)):a.append((g,t,i,x,y,z,abs(y-x),abs(z-x)))
    put('gauge-refinement.csv',['g','exposure','index','SU2_32','SU2_16','matched_first_gap_j_squared','truncation_error','rival_error'],a)
    put('Delft-exact-tail.csv',['wins','issued','uniform_setting_local_boundary','one_sided_binomial_tail'],[(196,245,.75,binom.sf(195,245,.75))])
    # Integrate the exact transverse ds²=0 travel equation for a prescribed
    # metric on the arm. Centered small-strain limit suppresses O(h²).
    data=[]
    for L,w,phi in [(1.,.15,0.),(2.3,1.35,.8)]:
        coef=(math.sin(w*2*L+phi)-math.sin(phi))/(2*w)
        for h in (.01,.0025):
            def crossing(sign):
                s=solve_ivp(lambda x,y:np.sqrt(1+sign*h*np.cos(w*y+phi)),[0,2*L],[0.],rtol=1e-12,atol=1e-14)
                return s.y[0,-1]
            val=(crossing(1)-crossing(-1))/(2*h)
            data.append((L,w,phi,h,coef,val,abs(val-coef)))
    put('radar-limit.csv',['L','omega','phase','strain','analytic','centered_ray_derivative','error'],data)
    a=[]
    for beta in (.55,1.7):
        for gap in (.72,1.5):
            for axis in (0.,1.18):
                p=np.array([1.,math.exp(-beta)]);p/=p.sum()
                c=math.cos(axis/2)**2;P=np.array([[c,1-c],[1-c,c]])
                W=np.array([[0,gap],[-1,gap-1]])
                work=(p[:,None]*P*np.exp(-beta*W)).sum()
                a.append((beta,gap,axis,work,(1+math.exp(-beta*gap))/(1+math.exp(-beta))))
    put('partition-check.csv',['beta','gap','angle','exponential_work','partition_ratio'],a)
if __name__=='__main__':checks()
