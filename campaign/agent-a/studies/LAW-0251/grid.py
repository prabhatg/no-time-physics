import sys,subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import io
def jobs():
 for r in (.01,.005,.02,.0025):
  for o in ([0,.1,1,3,10,30] if r in (.01,.005) else [0,3]):
   yield ('main',r,o,1,12,.1,950,192,.02)
 for nu in [0,.01,10,100]:yield ('delay',.01,3,nu,12,.1,950,192,.02)
 for tag,r,hi,seed in [('wider',.01,48,.1),('earlier',.01,12,.05),('mirror',-.01,12,.1),('zero',0,12,.1)]:
  yield(tag,r,3,1,hi,seed,950,192,.02)
 for r in [.01,.005,.0025]:
  for o in [0,3]:yield('fine',r,o,1,12,.1,950,384,.01)
def run(j):
 p=subprocess.run([sys.argv[1],*map(str,j[1:])],capture_output=True,text=True,check=True)
 return p.stderr.strip(),p.stdout.splitlines()
print('id tag r omega nu high seed end n dx seed_A pmax exit Nexit tpeak mumax peak_A driftpeak_A heatpeak_A Teq maxFrac peakSelf peakMix Ndown bestDown end_A endHeat_A endRoll_A work_A return_A error kickerr Y V')
with ThreadPoolExecutor(4) as pool,open('samples.csv','w') as out, open('last.csv','w') as final:
 cases=list(jobs())
 for i,(a,(line,raw)) in enumerate(zip(cases,pool.map(run,cases))):
  print(i,*a,line,flush=True)
  z=np.array(line.split(),float)
  assert z[0]<.0057e-10 and z[-4]<1e-6
  if not i:
   for f in [out,final]:print('id,'+raw[0],file=f)
  print(str(i)+','+raw[-1],file=final)
  if i in [0,3,9,15,16,18,19,24,25]:
   for row in raw[1:-1:24]:print(str(i)+','+row,file=out)
  if i==3:ref=np.loadtxt(io.StringIO('\n'.join(raw[1:])),delimiter=',')
  if a[0]=='mirror':
   other=np.loadtxt(io.StringIO('\n'.join(raw[1:])),delimiter=',')
   other[:,12]*=-1
   assert np.allclose(other,ref,atol=1e-14,rtol=1.e-7)
