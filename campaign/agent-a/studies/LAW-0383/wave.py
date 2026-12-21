"""Sampled retarded, advanced and SJ readings in a unit-duration 4D diamond.
Input positions are used by preparation and the continuum benchmark only.
"""
from math import pi,sqrt
import numpy as np
from scipy.linalg import solve_triangular,eigh
from scipy.special import j1,zeta
from pathlib import Path
V=pi/24
c=1/(2*pi*sqrt(6))
def diamond(n,rng):
 k=rng.poisson(n)
 h=.5*rng.random(k)**.25
 t=np.where(rng.random(k)<.5,h,1-h)
 y=rng.normal(size=(k,3))
 y*=((h*rng.random(k)**(1/3))/np.linalg.norm(y,axis=1))[:,None]
 order=np.argsort(t)
 return t[order],y[order]
def relations(t,y):
 dt=t[:,None]-t
 D=np.sum(y*y,axis=1)
 C=(dt>0)&(D[:,None]+D-2*y@y.T<dt**2)
 from scipy.sparse import csr_matrix
 L=csr_matrix(C,dtype=np.int64)
 return C,(L@L).toarray()
def continuum(z,m):
 return z/8 if not m else (1-2*j1(m*np.sqrt(z))/(m*np.sqrt(z)))/m**2
def state(G):
 H=1j*(G-G.T.conj())
 s,u=eigh(H,driver='evd')
 q=np.maximum(s,0)
 return (u*(q))@u.sum(0).conj(),q.sum(),q@q
def run():
 rng=np.random.default_rng(383)
 log=[]
 print('targets ret SJ','%.9f %.9f'%(pi/1152,zeta(3)/(32*pi*pi)))
 for n in [64,192,512,2048]:
  rho=n/V
  rows={}
  for k in range(24):
   t,y=diamond(n,rng)
   C,N=relations(t,y)
   dist=(y*y).sum(1)
   mask=rng.random(len(C))<.25
   for e in (1.,.25):
    A=c*sqrt(e/rho)*C*(1-e)**N
    for m in [0,3]:
     z=continuum(t*t-dist,m)
     w=continuum((1-t)**2-dist,m)
     if n<2048:
      G=A if not m else solve_triangular(m*m*A,A,unit_diagonal=True,lower=True,check_finite=False)
      r=G.sum(1); a=G.sum(0)
      b,tr,q=state(G)
      assert abs(q-(G*G).sum())<1e-8
      sj=b.sum().real/rho
      trace=tr/len(t)*rho
      if e==.25:
       D=C[mask][:,mask]
       R=c/sqrt(rho*e)*D*((D.astype(int)@D)==0)
       R=R if not m else solve_triangular(m*m*R,R,unit_diagonal=True,lower=True)
       lift=state(R)[0].sum().real/(rho*e)
      else:lift=sj
     else:
      r=solve_triangular(m*m*A,A.sum(1),unit_diagonal=True,lower=True)
      a=solve_triangular(m*m*A.T,A.sum(0),unit_diagonal=True)
      sj=trace=lift=0.
     assert abs(r.sum()-a.sum())<1e-7
     row=[(r-z)@(r-z)/rho,z@z/rho,(a-w)@(a-w)/rho,w@w/rho,r.sum()/rho,sj,trace,lift]
     rows.setdefault((e,m),[]).append(row)
     log.append([n,k,len(t),e,m]+row)
  for (e,m),samples in rows.items():
   Z=np.array(samples);mean=Z.mean(0)
   out=[sqrt(mean[0]/mean[1]),sqrt(mean[2]/mean[3]),mean[4],mean[5],Z[:,5].std(ddof=1)/sqrt(len(Z)),mean[6],mean[7]]
   print(n,e,m,*['%.7g'%i for i in out])
 with open('trials.tsv','w') as f:
  print('expected draw actual e mass retErr2 retRef2 advErr2 advRef2 response SJ meanSiteVar randomLift'.replace(' ','\t'),file=f)
  for l in log:
   print(*['%.7g'%x for x in l[:10]],*(['NA']*3 if l[0]==2048 else ['%.7g'%x for x in l[10:]]),sep='\t',file=f)
if __name__=='__main__':run()
