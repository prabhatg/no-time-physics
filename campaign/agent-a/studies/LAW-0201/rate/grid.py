from mesh import *
for w in [16,32,64,128,256]:
 print(w);emit(10**8/(8*A.pi())**3)
 for i in range(2*w+1):
  f,d,_=stencil(w,4*w,i,1)
  emit(f/100);emit(d)
