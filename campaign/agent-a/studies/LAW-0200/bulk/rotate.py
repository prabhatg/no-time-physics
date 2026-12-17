from mesh import emit,stencil,A
for W in [8,12,16,24,32,48,64]:
 L=4*W
 for p in (0,1,2):
  print(W,p)
  emit(10**8/(8*A.pi())**3)
  for i in range(L//2+1):
   for u in stencil(W,L,i,1)[:2]:emit(u)
