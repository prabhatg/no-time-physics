from sixprep import *
def source(file):
 y=s.zeros(26,1)
 for l in open(file):
  i,r,*m=map(int,l.split())
  y[i]+=s.Rational(r,12**6*275**2*3**m.count(1))*s.prod(u[j] for j in m)
 return y
ids=[0,1,2,3,5,6,7,8,9,10,11,12,14]
D=bf.jacobian([h[i] for i in ids])
r6=source('six.dat')
if __name__=='__main__':
 nz('a',A.T*r6)
 nz('D',D.T*r6)
 nz('K',K.T*r6)
