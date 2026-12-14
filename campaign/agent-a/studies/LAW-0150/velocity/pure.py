"""Producer of b0.txt. X1 in the normal calculation denotes its second coefficient."""
from sixprep import *
pt=dict.fromkeys(h,0)
b0=bf.xreplace(pt)
c0=cf.xreplace(pt)+L*E.diff(xi)*xi
q0=b0.xreplace({w[3]:0})
q=s.expand(q0.dot(M.xreplace(dict(zip(x,q0))))/2)
gc=s.expand(g.dot(c0))
if __name__=='__main__':
 print("b",b0.todok())
 dump(b0,u,'b0.txt')
 print('constant q(LC)',q)
 print('g.c',gc)
