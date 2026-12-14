from ambient import basis, char, include
U=basis(False)
with open('module.txt','w') as f:
 for n in (0,1,2):
  print(len(U[n]),file=f)
  for u in U[n]:
   i,j,m,x=u
   print(char(u),i,j,m,*x,len(include(u)),file=f)
   for *_,a,b in include(u):print(a,b,file=f)
