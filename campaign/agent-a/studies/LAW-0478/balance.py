from math import sqrt
# signed frequencies. Use gyromagnetic-ratio quotients, not a recommendation.
r=2.75408281
t=3.37337
g=(-r,-1,1/t)
w=[(g[1]-g[2])/(g[2]-g[0]),1,(g[0]-g[1])/(g[2]-g[0])]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
assert abs(sum(w))<1e-15 and abs(dot(w,g))<1e-15
print('gyro rel',g,'w',w,'noise factor',sqrt(dot(w,w)))
for n,p,j,k in [(1,0,-.2,0),(.718,.056,-.151,-.006),(.6,.026,-.145,-.008),(.546,-.004,-.083,-.0005),(.658,.020,-.181,-.006)]:
 N=dot(w,[.87,n,j])
 P=dot(w,[-.027,p,k])
 sign=P-N
 print('Xe n fractions',n,j,'N, P, P-N',*(round(i,8) for i in [N,P,sign]))
print('threshold for 1 nHz from 131 alone (nHz)',1/abs(w[2]))
print('bias from 250 nHz 131 alone (nHz)',250*abs(w[2]))
print('bias from 1 ppm scale mismatch 1 nT oscillatory, 129 alone nHz',11.777e6*1e-9*1e-6*1e9)
