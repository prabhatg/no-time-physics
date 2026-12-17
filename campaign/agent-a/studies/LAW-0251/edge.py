import sys,subprocess,numpy as np
for r,o in [(.005,1),(.005,1.2),(.005,1.5),(.0025,3),(.005,3)]:
 for n,dt,hi in [(384,.01,12),(384,.01,48),(640,.005,12)]:
  proc=subprocess.run([sys.argv[1],str(r),str(o),'1',str(hi),'.1','950',str(n),str(dt)],capture_output=True,text=True,check=True)
  print(r,o,n,dt,hi,proc.stderr.strip(),flush=True)
