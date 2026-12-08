"""Held physical-coordinate trajectory, action, elastic oscillator, and energy-flow integration."""
import numpy as np
from scipy.integrate import solve_ivp
from base import times
def charge(s,h,cmd,g,d):
 rows=dict(incoming=0.,reflected=0.,primary_return=0.,thermal_return=0.,dump=0.,spill=0.)
 if cmd>0:
  rows['incoming']=cmd;candidate=s+cmd*g
  if candidate>d['capacity']:rows['reflected']=candidate-d['capacity'];s=d['capacity']
  else:s=candidate
  h+=cmd*(1-g)
 else:
  demand=abs(cmd);taken=min(demand,s);s-=taken
  rows['primary_return']=taken*d['recovery'];h+=taken*(1-d['recovery'])
  recovered_stock=min(h,d['aux_fraction']*(demand*(1+d['aux_allowance'])-taken));h-=recovered_stock
  rows['thermal_return']=d['aux_recovery']*recovered_stock;rows['dump']=recovered_stock-rows['thermal_return']
 if h>d['heat_capacity']:rows['spill']=h-d['heat_capacity'];h=d['heat_capacity']
 return s,h,rows
def simulate(d,hw,case,bound,tol):
 g=hw['third_fraction'];chi=hw['chi'];ts=times(d,hw,case);A,B=d['boundaries'][bound]
 w0=d['clock_w'];mass=d['atom_m'];k=d['atom_k'];recoil=k/(mass*chi);x0,v0=d['atom_initial']
 # E,H,x,X,v,V; running clock displacement/velocity, spin real/imag;
 # branch xu,vu,xl,vl; signed kinetic and potential actions, gap integral,
 # independent open-system heat, platen work, damper heat, heat-time area.
 y=np.zeros(21);y[6]=1;y[8]=1;y[10:14]=[x0,v0+recoil,x0,v0];ticks=[];mid=None;cum={};T=0.
 for j,(cmd,t) in enumerate(zip(d['orders'],ts)):
  if j==3:mid=y[[10,12]].copy();y[11]-=recoil;y[13]+=recoil
  eb,hb=y[0],y[1]
  y[0],y[1],ev=charge(eb,hb,cmd,g,d)
  for name,val in ev.items():cum[name]=cum.get(name,0.)+val
  assert abs(eb+hb+ev['incoming']-y[0]-y[1]-sum(ev[k] for k in ['reflected','primary_return','thermal_return','dump','spill']))<1e-12
  def rhs(tt,u):
   e,h,x,X,v,V,xx,vv,zr,zi,xu,vu,xl,vl=u[:14];F=.83*e-.49*h;ax=.43*e-.37*h+.18*(x-X);gap=d['spin_w']+chi*e;ww=w0*(1+.13*e+.025*(x-X))
   return [-A*e,-B*h,v,V,(F-d['k']*(x-X))/d['m'],(-F+d['k']*(x-X)-d['K']*X-d['damp']*V)/d['M'],
           vv,-ww*ww*xx,-gap*zi,gap*zr,vu,ax,vl,ax,chi*mass*(vu**2-vl**2)/2,chi*mass*ax*(xu-xl),e,A*e+B*h,F*(v-V),d['damp']*V*V,h]
  y=solve_ivp(rhs,[0,t],y,method='DOP853',rtol=tol,atol=tol*.01,max_step=t/8).y[:,-1];T+=t
  ticks.append(dict(contact=j,dwell=t,clock_time=T,entry_E=eb,entry_H=hb,end_E=y[0],end_H=y[1],rod_x=y[2],support_X=y[3],
                    rod_v=y[4],support_V=y[5],osc_position=y[6],osc_velocity=y[7],quantum_x=y[8],quantum_y=y[9],
                    upper_x=y[10],upper_v=y[11],lower_x=y[12],lower_v=y[13],kinetic_action=y[14],potential_action=y[15],
                    gap_area=y[16],dwell_loss=y[17],servo_work=y[18],mount_heat=y[19],**ev))
 y[13]-=recoil;laser=k*(x0-sum(mid)+y[12]);sep=-chi*mass*(y[11]+y[13])*(y[10]-y[12])/2
 for row in ticks:row['final_laser']=laser;row['final_separation']=sep
 M=y[6]-1j*y[7]/w0;M/=abs(M);kin=.5*(d['m']*y[4]**2+d['M']*y[5]**2);el=.5*(d['k']*(y[2]-y[3])**2+d['K']*y[3]**2)
 assert abs(kin+el+y[19]-y[18])<3e-9
 heat=cum['dump']+cum['spill']+y[17]
 assert abs(cum['incoming']-cum['reflected']-cum['primary_return']-cum['thermal_return']-heat-sum(y[:2]))<1e-9
 def phase(tag):return y[14]+y[15]+laser+sep-chi*tag*d['tag']*y[16]
 return {'T180':dict(mechanical_x=M.real,mechanical_y=M.imag,spin_x=y[8],spin_y=y[9],elapsed=T,gap_action=y[16]),
         'T181':{key+str(tag):z for tag in (-1,0,1) for key,z in [('phase',phase(tag)),('real',np.cos(phase(tag))),('imag',np.sin(phase(tag)))]},
         'G243':dict(relative_mark=y[2]-y[3],support_mark=y[3],material_kinetic=kin,elastic=el,servo_work=y[18],mount_heat=y[19]),
         'G244':dict(incoming=cum['incoming'],reflected=cum['reflected'],primary_return=cum['primary_return'],thermal_return=cum['thermal_return'],
                     spill=cum['spill'],dwell_heat=y[17],heat_exported=heat,stored_gap=y[0],stored_heat=y[1],net_recovered=cum['thermal_return']+cum['primary_return'])},ticks
