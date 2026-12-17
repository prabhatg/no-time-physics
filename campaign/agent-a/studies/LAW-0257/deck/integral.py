from pathlib import Path
import subprocess
s=Path('wave.cpp').read_text().replace('L*sub/20','L*sub/80').replace('120','148')
Path('quad.cpp').write_text(s)
subprocess.run('g++ -march=x86-64-v3 -O3 -ffp-contract=off -Wall -shared -fPIC -std=c++17 quad.cpp -o quad.so'.split(),check=True)
exec(Path('score.py').read_text().split("print('D A L")[0].replace("wave.so","quad.so").replace("(121,4)","(149,4)"))
print('D A L pressure QN')
for D in (1,4,8):
 for A in (.25,.5):
  for L in (96,192):
   t=D*np.arange(149)/80;weight=t[-1]-t
   delta=run(b,L,D,A,5)-run(a,L,D,A,5)
   p=simpson(delta[:,1]*weight,x=t)
   q=(16*delta[-1,3]+4*simpson(delta[:,2]*weight,x=t))/3
   emit(None,D,A,L,p,q)
