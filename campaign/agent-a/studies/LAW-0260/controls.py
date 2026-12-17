from release import *
print('Q c h spin exchange widthMirror scale V W A free mixed shift peaks Nhalf err')
for Q in [30000,45000]:
 for c in [.3,.5,.7]:
  for h,spin,s in [(1,0,1),(.25,1,.1),(1,1,3)]:
   r=release(Q=Q,h=h,c=c,other=.001*f,gg=0,exchange=s,spin=spin)
   print(Q,c,h,spin,s,.001*f,1,*['%.9g'%v for v in r[:10]],flush=True)
