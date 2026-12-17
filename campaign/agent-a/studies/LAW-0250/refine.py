from grid import *
from math import exp,log,pi,sqrt
from scipy.interpolate import PchipInterpolator
def cases():
 for r,id in [(.02,'20'),(.01,'10'),(.005,'5'),(.0025,'25')]:
  for cut,n in [(75,512),(150,768)]:
   yield ('UV'+id+'_'+str(cut),r,n,.02,1e7,.01,1400,0,.003,cut)
 for r in [.02,.01]:
  for step,n in [(.02,384),(.02,768),(.01,768)]:
   yield ('test'+str(int(r*1e3))+'_'+str(step)+'_'+str(n),r,n,step,100,.01,1400,0,.003)
 for j in [-2,-1,1,2]:
  yield ('shift'+str(j),.01*exp(j*.0005),384,.02,100,.01,1400,0,.003)
print(open('grid.log').readline().strip())
rows={}
with ThreadPoolExecutor(4) as pool:
 for a,(logline,y,spec) in zip(cases(),pool.map(run,cases())):
  print(logline,end='',flush=True)
  assert float(logline.split()[-3])<1e-7
  # fixed total material density .006 A, interpolate the crossing in x
  t=y[:,0]
  energy=y[:,7]+y[:,8]
  assert min(energy)<.006
  j=np.where(energy<.006)[0][0]
  y=y[j-3:j+4]
  e=y[:,7]+y[:,8]
  assert (np.diff(e)<0).all()
  v=PchipInterpolator(-e,y,axis=0)(-.006)
  rows[a[0]]=[*v[[0,1,2,3,4,5]],v[8]/.006]
for k,v in rows.items():print(k,'x N q l Y V vector_fraction',' '.join('%.11g'%z for z in v))
for j in [1,2]:
 d=(np.array(rows['shift'+str(j)])-np.array(rows['shift-'+str(j)]))/(.001*j)
 print('slope',j,' '.join('%.10g'%z for z in d))
 print('H0*abs(dlnf/dsigma) required for 2.1e-9',2*pi*sqrt(2.1e-9)/abs(d[1]))
