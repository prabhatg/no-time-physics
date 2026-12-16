from triples import A,line,R,waves
Y=list(map(line,waves))
A0=R(waves[0])
A16=R(waves[-1])
M=R(waves[1])
r=waves[1]/16
C=(1-r)*A0+r*A16
G=Y[1]-r*Y[-1]
N=G+C-M
e=2*N/(M+C+((M+C)**2+4*N*G).sqrt())
c=A0/(1+e)
d=(A16/(1+e)-c-Y[-1])/16
assert c>0 and d>0
print('extremal e, c, d',*[v.str(16) for v in (e,c,d)])
for q,y in zip(waves,Y):
    x=R(q)/(c+d*q+y)-1
    z=R(q)/(c+d*q/(1+q/10**14)+y)-1
    print(q.str(4),x.str(15),z.str(15))
    assert abs(z)<A('.01324183331')
assert e>A('.01324183329')
# Parent convention using rounded parameters and exact soft normalization.
import triples as s
from cuts import cut,top,totals
gm=A('11.6722595627303')
s.us=cut(top,gm)
s.a=4*A('1.52540012842e-24')**2
s.endpoints=[(n,r,s.a+12*r/gm) for n,r,_ in s.endpoints]
z=totals(s.us)[1]
for n,charge,u in s.endpoints:
    b=(1-s.a/u).sqrt()
    z+=4*n*charge*(b.atanh()-b)
s.delta=16*s.target/(17*z)
err=max([abs(s.line(q)-y) for q,y in zip(waves,Y)])
assert err<A('1e-8')
print('rounded source Y change ≤ 1e-8 on all waves')
