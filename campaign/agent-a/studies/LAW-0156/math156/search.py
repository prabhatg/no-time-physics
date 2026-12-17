from lift import *
import math
def family(v):
 T=tune(v)
 u=next(row for row in T.tolist() if any(row))
 d=lcm(*(a.q for a in u))
 u=[int(a*d) for a in u]
 scale=100
 A=sp.eye(12).row_join(sp.Matrix([a*scale for a in u])).lll()
 Y=A[:11,:12]
 assert T*Y.T==sp.zeros(10,11)
 return Y
if __name__=='__main__':
 for v in [[1,1,0,0,0,1,2,1,1,1,1,1,2,2]]:
  Y=family(v)
  for i in range(15):
   w=list(map(int,list(sp.Matrix([[R.randrange(-3,4) for t in range(11)]])*Y)))
   if any(w[t]==0 for t in (0,2,3)):continue
   print('eq',w)
   score(v,w);break
