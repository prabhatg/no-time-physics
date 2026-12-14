from boxes import *
def alloy(*p):
    return tuple(sum(x[i]*w for w,x in p)/sum(w for w,x in p) for i in range(4))
Be,Ti,Al=atom(9,4),atom(48,22),atom(27,13)
T=alloy((90,Ti),(6,Al),(4,atom(51,23)))
P=alloy((90,atom(195,78)),(10,atom(103,45)))
E=alloy((30,atom(56,26)),(28,atom(28,14)),(32,atom(16,8)))
pairs=[(T,P),(Be,Ti),(Be,Al)]
I=25
u=2*I
l=Q(-1)
e=-Q(8*u,411)
g=l-2*pi*u/9
r=(g-l)/e
mu=Q('.9537')*r+Q(9,13400)
C=(Q('-8.78')+mu+Q('.002')*r)/Q('-6.95')
print('e,h,l,g,raw r,relative r,mu/a,C/Y',e,l,l,*[i.show() for i in (g,g/e,r,mu,C)])
def charge(A):return g+(l-g)*sum(A[:3])+e*A[-1]
for a,b in pairs:
 m,n,h=map(charge,[a,b,E])
 eta=h*(m-n)/(1+h*(m+n)/2)
 print('eta',eta.show(14))
 assert eta.lo>Q('1e-5')
for b in [42,18]:
 der=-4-8*pi*u/b
 print('b, log slope, slow roll parameter',b,der.show(),(der*der/4).show())
 assert (der*der/4).lo>1
