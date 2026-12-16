from upper import *
c=(m+F(1,2))**2
J=(b-a)*(c-a)
U=F('2.18')
K=F('4.7')
beta=F('.29')
cost0=4*beta**3/(27*K*K)
delta=4*W-D
g=beta*(4-1/b)-cost0
H0=beta*delta/g
Hmax=delta/2
l=W-H0
assert (2*g-1)*(W-Hmax)>l
assert W*g/beta< 5*(W-Hmax)
def ratio(t):
    return cost(t)/C0*(ar(J/((b-t)*(c-t))).sqrt()**3)
# comparison R lambda^(3/2), R lower ratio at interval start
for x,y in [(F(1,2),F(1)),(F(1),F(2)),(F(2),U)]:
    R=ar(1) if x<2 else ratio(x)
    for z in [x,y]:
        test=R*ar(b*z)*ar((b-z)*(c-y)**3/J**3).sqrt()
        print('linear',x,y,z,test)
        assert test>ar(beta)
assert ratio(U)*ar((c-b)*b*U/J).sqrt()**3>ar(K)
for x,y in [(a,F(2)),(F(2),U),(U,b)]:
    R=ar(1) if x<2 else ratio(x)
    slope=R*3*ar(n+y-a)*ar((b-x)*(c-x)/J**3).sqrt()/8
    print('cost per X',slope)
    assert slope<ar(F(1,5))
print('Hstar',H0,'Lstar',l)
for N in (6,10,14):
    print(N,'lower upper 1e-14',tick(factor(N)*C0*ar(l)**2),tick(factor(N)*two(F('2.2151')))+1)
