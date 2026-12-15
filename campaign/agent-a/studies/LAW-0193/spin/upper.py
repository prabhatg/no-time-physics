from verify import *
n,k=1024,66
X,r,T,rows=history(n,k)
primal(n,k,T,rows,table(X,r,rows),99990,True)
