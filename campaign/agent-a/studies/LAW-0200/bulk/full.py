from mesh import stencil,A,emit
for line in open('trials.txt'):
 W,L,b,q,z,*_=map(int,line.split())
 if W not in [48,64] or q!=8:continue
 print(W,z)
 L=16*W
 a=2*A.pi()/W
 for y in (a*a,(2*a.sin()/a)**2):emit(y)
 for i in range(8*W+1):
  for j in stencil(W,L,i,1)[:2]:emit(j)
