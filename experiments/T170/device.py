"""Independent physical-coordinate force solver and finite Fock-space comparator."""
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh,expm
from scipy.integrate import solve_ivp
def classical(c):
 m,M,k,K=c['m'],c['M'],c['k'],c['K'];y=np.zeros(6);rows=[]
 for h,f in c['pulses']:
  def rhs(t,y):
   x,X,v,V=y[:4]
   return [v,V,(f-k*(x-X))/m,(-f+k*(x-X)-K*X)/M,.5*f*(x-X),f*(v-V)]
  y=solve_ivp(rhs,[0,h],y,method='DOP853',rtol=3e-12,atol=2e-14,max_step=h/12).y[:,-1]
  x,X,v,V,A,W=y;E=.5*(m*v*v+M*V*V+k*(x-X)**2+K*X*X)
  assert abs(E-W)<5e-11
  rows.append(dict(x=x,support=X,v=v,support_v=V,relative=x-X,signed_action=A,work=W,material_kinetic=.5*m*v*v,support_kinetic=.5*M*V*V,bond_energy=.5*k*(x-X)**2,mount_energy=.5*K*X*X))
 return rows
def quantum(c,chi,theta,cut,drive=1.):
 # The generalized mechanical eigenproblem gives two independent quantum factors.
 k,K=c['k'],c['K'];lam,vec=eigh([[k,-k],[-k,k+K]],np.diag([c['m'],c['M']]));w=np.sqrt(lam)
 b=vec[0]-vec[1];idx=np.arange(cut);low=np.diag(np.sqrt(idx[1:]),1);Z=1+0j;pop=[];energies=[];tail=[]
 for wi,bi in zip(w,b):
  H=wi*np.diag(idx+.5);pos=(low+low.T)/np.sqrt(2*chi*wi)
  u=np.eye(cut,dtype=complex);T=0.
  for h,f in c['pulses']:
   u=expm(-1j*h*(H-f*drive*chi*bi*pos))@u;T+=h
  gibbs=np.exp(-wi*idx/(chi*theta));gibbs/=sum(gibbs)
  free_inv=np.exp(1j*wi*(idx+.5)*T)
  Z*=sum(free_inv*np.diag(u)*gibbs)
  out=np.abs(u)**2@gibbs;pop.append(out);energies.append((out-gibbs)@idx*wi/chi);tail.append(out[-1])
 return Z,w,pop,sum(energies),tail
def receiver(c,chi,d,cut):
 z,w,p,work,tail=quantum(c,chi,d['temperature_energy'],cut)
 freq=w[0]/chi;g=d['receiver_coupling_time'];hot=c['bath_excited'];dist=p[0]
 qin=qout=0.;rows=[]
 # Each two-state excitation manifold evolves under its own JC Hamiltonian.
 for n,pr in enumerate(dist):
  for init,p0 in enumerate([1-hot,hot]):
   exc=n+init;mix=expm(-1j*np.array([[0,g*np.sqrt(exc)],[g*np.sqrt(exc),0]]))[:,init]
   for final,amplitude in enumerate(mix):
    weight=pr*p0*abs(amplitude)**2;delta=final-init
    if weight<1e-30:continue
    if delta>0:qin+=weight
    if delta<0:qout+=weight
    rows.append(dict(mode_in=n,receiver_in=init,mode_out=exc-final,receiver_out=final,probability=weight,heat=delta*freq))
 Q=sum(z['probability']*z['heat'] for z in rows);v=sum(z['probability']*(z['heat']-Q)**2 for z in rows)
 assert abs(sum(z['probability'] for z in rows)-1)<1e-12
 return dict(drive_work=work,absorption=qin,emission=qout,calorimeter_heat=Q,bath_variance=v,residual_material=work-Q,final_detector_excited=hot+qin-qout),rows
