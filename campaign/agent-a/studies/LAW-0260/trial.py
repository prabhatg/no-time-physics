from release import *
print('mass GeV, options, V W A free mixed shift Tvis Tmirror Nhalf err')
def run(q=90000,**kw):
 r=release(Q=90000,h=1,other=q,**kw)
 print(q,kw,*['%.8g'%x for x in r[:10]],flush=True)
for q in (90000,6000,.001*f):
 for x in (-1,0,1):run(q,exchange=x)
for kw in [dict(gg=0),dict(gg=.1),dict(gg=0,seed=1e-4),dict(c=.3),dict(c=.7),dict(spin=0),dict(smooth=.002)]:
 run(.001*f,exchange=1,**kw)
