from gate import *
def test(s):
 q=c*c*(s/2).sqrt()
 h=d*d*(s/2).sqrt()
 m=(s-P/2)/b
 u=(B/101-photonU(q))/b
 def data(x):
    t1=(q/u-q)*x
    t2=m+(t1+q)*(u*(m+q)-q)/(q-u*(t1+q))
    p=(t2-m)/(t2-t1)
    assert 0<t1<m<t2 and 0<p<1 and (p*t1+(1-p)*t2-m).contains(0)
    assert (p*one(t1,q)+(1-p)*one(t2,q)-u).contains(0)
    return (photonK(h)+b*(p*K(t1,h)+(1-p)*K(t2,h)))/B-A('.05'),t1,t2,p
 pr('rho, q, h, mean, target',s,q,h,m,u)
 assert one(m,q)<u<1
 for i in [1,10,100,300,500,700,900,990,999]:
    pr('trial '+str(i),*data(A(i)/1000))
 return data
data=test(A(2))
for a,bx in [('0.01','0.1'),('0.1','0.3')]:
 l=A(a);r=A(bx);positive=data(l)[0]>0
 for i in range(29):
    j=(l+r)/2;f=data(j)[0]
    if f.contains(0):break
    if (f>0)==positive:l=j
    else:r=j
 assert data(l)[0]*data(r)[0]<0
 _,x,y,p=data(l.union(r))
 pr('signs, atoms, low weight, Xg4',data(l)[0].mid(),data(r)[0].mid(),x,y,p,1-(photonU(A(4))+b*(p*one(x,A(4))+(1-p)*one(y,A(4))))/B)
