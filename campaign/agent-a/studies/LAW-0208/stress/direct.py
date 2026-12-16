from wave import *
import wave as w
Q=[('.25','1'),('1','4'),('4','16')]
before=[compare(q,r) for q,r in Q]
w.a=4*A('1.52540012842e-24')**2
w.g=A('11.6722595627303')
w.us=cut(top,w.g)
w.endpoints=[(n,A(j)/9,w.a+12*A(j)/9/w.g) for n,j in groups]
w.target=integral(lambda t:1)*target/delta
fields.cache_clear()
out('rounded normalization',w.target)
check(integral(lambda t:1),delta)
for (q,r),(K0,H0,X0) in zip(Q,before):
 u,v,D,y=fields(q)
 a,b,E,z=fields(r)
 p=A(q);k=A(r)
 X=integral(lambda t:p/(t+p)+k/(t+k))*D*E
 L=integral(lambda t:p*k/((t+p)*(t+k)))*D*E
 T=u*a+v*b
 K=T+L-X
 H=u*a/4+v*b+integral(lambda t:t*p*k/((t+p)*(t+k)))*D*E
 short=integral(lambda t:t*t/((t+p)*(t+k)))*D*E+(v-u/4)*(b-a/4)/N
 check(short,K)
 check((D-E)/(k-p),K)
 check(H+p*K,E);check(H+k*K,D)
 for actual,ref in zip([K,H,X],[K0,H0,X0]):assert abs(actual-ref)<A('1e-7')
 out(q+' '+r+' vector bath minusMix net mass ratio',T,L,-X,K,H,X/K)
