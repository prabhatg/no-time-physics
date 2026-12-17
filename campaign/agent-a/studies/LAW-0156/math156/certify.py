from lift import *
from geometry import v,w,test
def case(m,h,c):
 p=shape(h)
 a=exact(relations(1,m,None))
 b=exact(relations(2,m,p))
 assert len(a)==18 and len(b)==361-c
 print('v',m,'w',h,'dimensions',45-len(a),361-len(b))
 for q in (10009,10039):
  assert sp.isprime(q)
  Z,W=sectors(2,m,None,q)
  assert [len(x) for x in W.values()]==[3 if m==old else 2]+[1]*8
  assert list(exact(relations(2,m,None)))==list(Z)
  X,Y=sectors(2,m,p,q)
  assert list(b)==list(X)
  assert list(a)==list(frame(relations(1,m,None),q))
  print('prime',q,'sector dims',[len(t) for t in Y.values()])
  if c==2:
   assert score(m,h,q)==[3]*4
  if c==1:assert [len(t) for t in Y.values()]==[1]+[0]*8
if __name__=='__main__':
 print(sym())
 h=[P[m] for m in sym()]
 test(old,h)
 case(old,h,1)
 T=tune(old)
 assert list(T.rref()[0][0,:])==[1]+[0]*11
 test(v,h)
 case(v,h,0)
 T=tune(v)
 assert T.rank()==1 and not any(T*sp.Matrix(w))
 test(v,w)
 case(v,w,2)
