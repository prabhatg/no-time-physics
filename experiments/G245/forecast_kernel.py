from functools import lru_cache
import numpy as np
from scipy.linalg import expm
from base import read
def durations(d,case,ordinal):
 rr=[r for r in read('local-records.csv') if r['case']==case];w=d['witness_omega']
 ans=[]
 for r in rr:
  a=np.arctan2(float(r['osc_y']),float(r['osc_x']))%(2*np.pi)
  est=(int(r['end_tick'])-int(r['start_tick']))*d['encoder_pitch']/d['encoder_v']
  cycles=0 if ordinal else round((w*est-a)/(2*np.pi))
  ans.append((a+cycles*2*np.pi)/w)
 return ans
def event(e,h,w,g,d,mode):
 r=work=heat=ref=reset=0.;offered=max(w,0)
 if w>0:
  inc=min(g*w,d['capacity']-e);ref=g*w-inc;e+=inc;h+=(1-g)*w
 else:
  pulled=min(-w,e);e-=pulled;work=d['recovery']*pulled;h+=pulled-work
  req=d['aux_fraction']*(-w-pulled+d['aux_allowance']*(-w));z=min(h,req) if mode!='no_recovery' else 0.
  h-=z;r=d['aux_recovery']*z;heat+=z-r
 spill=max(h-d['heat_capacity'],0);h-=spill
 return e,h,np.array([offered,ref,work,r,heat+spill,spill])
def system(d,bd):
 a,b=bd;m,M,k,K,dam=[d[x] for x in ('m','M','k','K','damp')]
 A=np.zeros((10,10));A[0,0]=-a;A[1,1]=-b;A[2,4]=A[3,5]=1.
 A[4,:4]=np.array([.83,-.49,-k,k])/m;A[5,:6]=np.array([-.83,.49,k,-k-K,0,-dam])/M
 A[6,0]=1.;A[7,1]=1.;A[8,9]=1.;A[9,:4]=[.43,-.37,.18,-.18]
 return A
def calc(d,case,bound,g,chi,mode):
 ds=durations(d,case,mode=='osc_only');bd=d['boundaries']['insulated' if mode=='sealed' else bound];A=system(d,bd)
 y=np.zeros(10);flow=np.zeros(6);loss=0.;servo=0.;fric=0.;clock=np.array([1.,0.]);spatial_t=0.;jmark=0.;wm=d['clock_w']
 for j,(w,t) in enumerate(zip(d['orders'],ds)):
  if j==3:jmark=y[8]
  y[0],y[1],unit=event(y[0],y[1],w,g,d,mode);flow+=unit;old=sum(y[:2])
  N=120;h=t/N;mid=expm(A*h/2);step=mid@mid
  for _ in range(N):
   u=mid@y;z=wm*(1+.13*u[0]+.025*(u[2]-u[3]));ang=z*h;c=np.cos(ang);s=np.sin(ang)
   clock=np.array([clock[0]*c+clock[1]*s/z,-clock[0]*z*s+clock[1]*c])
   servo+=h*(.83*u[0]-.49*u[1])*(u[4]-u[5]);fric+=h*d['damp']*u[5]**2;y=step@y
  loss+=old-sum(y[:2])
 e,h,x,X,v,V,IE,IH,a,av=y;M=(clock[0]-1j*clock[1]/wm);M/=abs(M);spin=np.exp(1j*(d['spin_w']*sum(ds)+chi*IE))
 def atom(tag):
  return d['atom_k']*(a-2*jmark)-tag*chi*d['tag']*IE
 kin=.5*(d['m']*v*v+d['M']*V*V);elastic=.5*(d['k']*(x-X)**2+d['K']*X**2)
 return {'T180':dict(mechanical_x=M.real,mechanical_y=M.imag,spin_x=spin.real,spin_y=spin.imag,elapsed=sum(ds),gap_action=IE),
         'T181':{k+str(tag):val for tag in (-1,0,1) for k,val in [('phase',atom(tag)),('real',np.cos(atom(tag))),('imag',np.sin(atom(tag)))]},
         'G243':dict(relative_mark=x-X,support_mark=X,material_kinetic=kin,elastic=elastic,servo_work=servo,mount_heat=fric),
         'G244':dict(incoming=flow[0],reflected=flow[1],primary_return=flow[2],thermal_return=flow[3],spill=flow[5],dwell_heat=loss,
                     heat_exported=flow[4]+loss,stored_gap=e,stored_heat=h,net_recovered=flow[2]+flow[3])}
