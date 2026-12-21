"""Finite order heat moments with real signed transports."""
import numpy as np
def test(tag,L):
 D=L.T@L
 m=[len(L)]+[int(np.trace(np.linalg.matrix_power(D,k))) for k in range(1,5)]
 assert np.all(np.triu(L)==0)
 assert m[1]==np.count_nonzero(L)
 assert m[2]==np.sum(D**2)
 print(tag,'positive power traces from k=0',*m,'heat s=1','%.7f'%sum(np.exp(-np.linalg.eigvalsh(D))))
 return m
L=np.zeros((4,4),int)
L[1:3,0]=1
L[3,1:3]=1
test('diamond',L)
# same order, same first coefficient, distinct local weighting (not necessarily unit modulus)
A=L.astype(float)
A[3,:]*=np.sqrt(1.5)
A[:,0]*=np.sqrt(.5)
D=A.T@A
print('weighted diamond tr and square',round(np.trace(D)),round(np.trace(D@D)))
for n in [2,3,4,7]:
 pair=[]
 for parity in [1,-1]:
  L=np.zeros((2*n,2*n),int)
  L[n:,:n]=np.eye(n)+np.roll(np.eye(n),1,axis=1)
  L[-1,0]=parity
  pair.append(test('cycle'+str(2*n)+' sign '+str(parity),L))
 assert pair[0][:n]==pair[1][:n]
 assert round(np.trace(np.linalg.matrix_power(L.T@L,n)))==round(sum((2+2*np.cos((2*j+1)*np.pi/n))**n for j in range(n)))
 if n<5:assert pair[0][n]-pair[1][n]==4*n
