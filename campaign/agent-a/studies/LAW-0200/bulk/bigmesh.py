from mesh import stencil,emit
for row in open('big.txt'):
 W,p,q=map(int,row.split())
 print(row.strip())
 for i in range(8*W+1):emit(stencil(W,16*W,i,1)[0])
