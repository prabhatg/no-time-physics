from common import *
def register(crossings,typ,rule):
 out={};raw=[];books=[]
 for mat,mass in [('A',1e-7),('B',1.45e-7)]:
  ww=np.array([.13,.22,.15]*2);M=4.2e-7;unit=1e-8
  def response(x,p):
   u,t,v,age,c,d=x
   energy=(1/math.sqrt(1-v*v)-1)*(1e-7 if rule=='mass_blind' else mass)/1e-7
   gate=0 if age<.3 or age>5.65 else (1 if age<3.15 else .65)
   return gate*(.10+.73*energy/(.3+energy) if p==0 else .77/(1+.7*energy))
  pp=np.array([[response(z,p) for p,z in enumerate(c)] for c in crossings])
  if rule=='equal_yield':
   # Constant gains among open planes reproduce the predicted yields.
   opens=np.array([[float(.3<=z[3]<=5.65) for z in c] for c in crossings])
   p1=opens[:,0]*(ww@pp[:,0])/(ww@opens[:,0])
   p2=opens[:,1]*(ww@((1-pp[:,0])*pp[:,1]))/(ww@((1-p1)*opens[:,1]))
   if np.max(p1)>1 or np.max(p2)>1:raise ValueError('infeasible rival')
   pp=np.column_stack((p1,p2))
  groups=np.zeros((3,3),complex);attempts=heat=brake=recoil=battery=work_end=0.
  for j,(traj,probs,w) in enumerate(zip(crossings,pp,ww)):
   surviving=w;battery+=w*unit
   for p,(z,prob) in enumerate(zip(traj,probs)):
    u,t,v,age,A,B=z;yes=surviving*prob
    gamma=1/math.sqrt(1-v*v);E=M+gamma*mass;P=gamma*mass*v;combined=math.sqrt(E*E-P*P)
    internal=(combined-M-mass);motion=E-combined
    heat+=yes*internal;brake+=yes*motion;recoil+=yes*P/E;attempts+=surviving
    battery+=unit*(surviving+2*yes);work_end+=yes*unit
    for ix in (p,2):groups[ix]+=np.array([yes,yes*A,yes*B])
    raw.append(dict(material=mat,launch=j,plane=p,u=u,proper_carrier=t,detector_age=age,local_inward_speed=v,launch_weight=w,at_risk=surviving,captured=yes,missed=surviving-yes,recoil_speed=P/E,impulse=P,internal_heat=internal,braking_heat=motion,spring_re=A.real,spring_im=A.imag,doublet_re=B.real,doublet_im=B.imag))
    surviving-=yes
  capture=groups[2,0].real
  budgets=dict(launches=1.,visits=attempts,captures=capture,missed_visits=attempts-capture,no_capture=1-capture,
    store_spent=battery/unit,sense_heat=attempts,prepare_heat=1.,trigger_heat=capture,field_at_latch=work_end/unit,reset_heat=work_end/unit,
    collision_heat=heat/unit,braking_heat=brake/unit,mean_recoil_per_launch=recoil)
  books.append(dict(material=mat,**budgets))
  for ix,label in enumerate(('plane0','plane1','all')):
   n,A,B=groups[ix];n=n.real
   if n<.005:continue
   for key,v in [('spring',A/n),('doublet',B/n)]:out[f'{mat}/{label}/{key}']=v
   if typ=='T163':out[f'{mat}/{label}/yield']=n
  if typ=='T163':
   for key in ('missed_visits','no_capture','store_spent','collision_heat','braking_heat','mean_recoil_per_launch'):out[mat+'/'+key]=budgets[key]
 return out,raw,books
