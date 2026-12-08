from common import *
def trace(s,p):
 if not p['mobile']:return [],'source_sink'
 # Ballistic flight distances between surveyed radial surfaces, calibrated in rods per oscillator radian.
 R=s['R'];l=R-s['back'];h=R+s['wall'];x=R-s['dx'];v=p['v'];q=p['start'];result=[]
 stops=[h] if p['mode'] in (0,3) else ([h,l] if p['mode']==1 else [h,l,h])
 for n,end in enumerate(stops,1):
  sign=1 if end>x else -1
  for side,r in [('inner',R-.025),('radius',R),('outer',R+.025)]:
   if min(x,end)<r<max(x,end):
    at=q+abs(r-x)/v
    if at<=END:result.append((at,n,sign,side))
  q+=abs(x-end)/v;x=end
 return result,('flight_at_horizon' if q>END else ('inside_absorbed' if p['mode']==1 else ('outer_absorbed' if p['mode']==0 else 'escaped')))
def setup(s,j,world,cal,key):
 crosses=[];pulses=[];terminal=[]
 for p in packets(s,j,world,cal):
  hits,stop=trace(s,p);terminal.append(dict(key,packet_id=p['id'],species=p['species'],energy=p['e'],terminal=stop))
  for q,n,sgn,side in hits:
   crosses.append(keyevent(key,p,n,sgn,side,q))
   if side=='radius':pulses.append((q,p['species'],sgn*p['e']))
 return crosses,sorted(pulses),terminal
def drive_edges(s,ev):
 e={}
 for q,sp,z in ev:
  force=(.86 if sp=='stored' else .49)*z
  for t,v in [(q,force),(q+s['drivewidth'],-force)]:
   if t<END:e[t]=e.get(t,0)+v
 return e
def arc(x,v,c,w,d):return c+(x-c)*math.cos(w*d)+v/w*math.sin(w*d),-(x-c)*w*math.sin(w*d)+v*math.cos(w*d)
def segments(s,j,ev,cal):
 w=cal['clock']['piston_frequency_per_reference_frequency'];K=cal['spring']['stiffness_force_per_rod']
 edges=drive_edges(s,ev);breaks=sorted({round(i*TAU/16,13) for i in range(33)}|{round(z,13) for z in edges})
 edges={round(k,13):v for k,v in edges.items()};x=0.;v=.67+.12*j;F=0;rows=[];returns=[]
 for l,h in zip(breaks,breaks[1:]):
  F+=edges.get(l,0);c=F/K;d=h-l;y,V=arc(x,v,c,w,d)
  if x>1e-10 and y<=1e-10:
   z=brentq(lambda t:arc(x,v,c,w,t)[0],0,d);returns.append((l+z,abs(arc(x,v,c,w,z)[1])))
  rows.append((l,h,x,v,c,F,y));x,v=y,V
 return rows,returns
def clocks_at(segs,t,cal,mat):
 w=cal['clock']['piston_frequency_per_reference_frequency'];a=cal['material'];I=J=0.
 for l,h,x,v,c,F,y in segs:
  if l>=t:break
  d=min(h,t)-l;m=x-c;n=v/w
  i=c*d+m*math.sin(w*d)/w+n*(1-math.cos(w*d))/w
  j=(c*c+(m*m+n*n)/2)*d+2*c*(i-c*d)+(m*m-n*n)*math.sin(2*w*d)/(4*w)+m*n*(1-math.cos(2*w*d))/(2*w)
  I+=i;J+=j
 return push(a['rotor_free']*t+a['rotor_linear']*I),push(a['doublet_free']*t+a['doublet_quadratic'][mat]*J)
def position(segs,t,w):
 for l,h,x,v,c,F,y in segs:
  if l-1e-11<=t<=h+1e-11:return arc(x,v,c,w,t-l)[0]
 raise ValueError(t)
def input_tape(s,j,world,key,cal):
 cross,ev,terminal=setup(s,j,world,cal,key)
 segs,returns=segments(s,j,ev,cal);w=cal['clock']['piston_frequency_per_reference_frequency']
 tape=[]
 for ind,(l,h,x,v,c,F,y) in enumerate(segs):
  for nm,q in [('start',l),('mid',(l+h)/2),('end',h)]:
   tape.append(dict(key,segment=ind,point=nm,**ref(q),encoder_count=encoder(arc(x,v,c,w,q-l)[0],cal)))
 sol=lambda t:clocks_at(segs,t,cal,key['material'])
 pos=lambda t:position(segs,t,w)
 work=lambda t:sum(F*(arc(x,v,c,w,min(t,h)-l)[0]-x) for l,h,x,v,c,F,y in segs if t>l)
 return cross,ev,terminal,tape,returns,sol,pos,work
def atom(s,ev,pos,stop,cal):
 kg=-90*cal['source']['g227_kappa']/s['R']**2
 e=sum(z*.5*(max(2*T-q,0)**2-2*max(T-q,0)**2) for q,typ,z in ev)
 mirror=lambda t:0. if t>=stop else pos(t)
 return kg*e+.85*(mirror(0)-2*mirror(T)+mirror(2*T))
