from release import *
print('Q h c tail gg seed Qmirror hm fine V W A free mixed shift Tmax TpeakMirror Nhalf err')
def run(Q,h,c,tail=0,gg=1,seed=0,other=None,hm=0,fine=0):
 r=release(G0,Q,h,c,tail,gg,seed,other,hm,fine)
 print(Q,'%.8g'%h,c,tail,gg,seed,other,hm,fine,*['%.8g'%a for a in r[:10]],flush=True)
 return r
for Q in (6000,15000,30000,60000,90000,120000,150000):
 for h in (1,4*pi):
  for c,gg in [(-1,1),(.5,1),(.5,0)]:
   # no thermal absorption with a completely blocked seed is checked separately
   if c>0 and Q==15000 and h>1 and gg==0:continue
   run(Q,h,c,0,gg)
for Q in [6000,90000]:
 for h in ([4*pi] if Q==6000 else [1]):
  for c in [-1,.5]:
   p=run(Q,h,c)
   r=run(Q,h,c,fine=1)
   assert abs(r[0]-p[0])<.001
  for tau in [1e-6,1e-4,.001]:run(Q,h,.5,tau,0)
  run(Q,h,.5,hm=h)
for q in [f*.001,90000,6000,2800]:
 for c in [-1,.5]:
  run(f*.001,0,c,other=q)
  run(q,0,c,other=f*.001)
