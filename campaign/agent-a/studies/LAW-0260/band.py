from release import *
def run(Q,**kw):
 r=release(Q=Q,other=.001*f,gg=0,exchange=1,**kw)
 print(Q,kw,*['%.9g'%x for x in r[:9]],flush=True)
 return r
print('Q config V W A free mixed shift Tpeak TprimePeak Nhalf')
for Q in [30000,45000,55000,60000,65000,70000,75000,80000,90000]:
 run(Q,h=1)
for c in [.3,.5,.7]:
 for h in [0,.25,1,4]:
  run(60000,c=c,h=h,spin=0)
