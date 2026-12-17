import subprocess as sp,sys,itertools,concurrent.futures
from grid import grid,cases
def run(a):
 s=grid(*a)
 p=sp.Popen([sys.argv[1]],stdin=sp.PIPE,stdout=sp.PIPE,stderr=sp.DEVNULL)
 p.stdin.write(s.encode());p.stdin.close()
 row=sp.check_output([sys.argv[2],*s.split()],stdin=p.stdout)
 assert p.wait()==0
 return ' '.join(map(str,a))+' '+row.decode().strip()
with concurrent.futures.ThreadPoolExecutor(4) as pool:
 for row in pool.map(run,cases()):
  print(row,flush=True)
