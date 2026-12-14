from init import *
def load(file,n):
 y=s.zeros(26,1)
 for l in open(file):
  i,r,*m=map(int,l.split())
  y[i]+=s.Rational(r,12**n)*s.prod(u[j] for j in m)
 return y
def nz(name,M):
 print(name,M.applyfunc(s.factor).todok())
f=load('five.dat',5)
G=K.T*f
if __name__=='__main__':
 nz('full',f);nz('K',G);nz('a',A.T*f)
 print('sym',G.jacobian(h)==G.jacobian(h).T)
