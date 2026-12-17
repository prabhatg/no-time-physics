import os,sys
sys.path.insert(0,'..')
from grid import *
def scan():
 for u in [.07,.064,.06,.05]:
  for r in [.01,.005,.0025]:
   yield ('low'+str(u)+'_'+str(r),r,512,.04,1.e12,.01,2400,0,.003,75,u)
print(open('../grid.log').readline().strip())
with ThreadPoolExecutor(4) as pool:
 for line,y,spec in pool.map(run,scan()):
  print(line,end='',flush=True);assert float(line.split()[-3])<1e-7
