from flint import arb as A,ctx
from z3 import Reals,Solver,sat,unsat
ctx.prec=185
def out(*a):return ' '.join('%.9g'%float(x) for x in a)
one=A(1)
pi=A.pi()
P,H=A('.443923313481635'),A('.0296930900839314')
s=(P-H)/(16*H-P)
W=P*(s+1)*(4*s+1)/3
g=s.sqrt()
w=(s+one/4).sqrt()
F=3*pi**4*w.sin()/(w*(w*w-pi*pi)*(w*w-4*pi*pi))
Y=g*W*F/w
def M(t):return -Y*(w*(t-1)).sin()
def sinc4(u):return 15*((3-u*u)*u.sin()-3*u*u.cos())/u**5
goal=-s*M(3)*sinc4(w/4)
print('envelope, derivative ceiling, target',out(Y,Y*w,goal))
assert 534<goal<535
def invh(h):
    l=A(0)
    r=one
    for i in range(92):
        z=(l+r)/2
        if z*z*(3-z)/(1+z)<h:l=z
        else:r=z
    return (1-r)/r.sqrt(),(1-l)/l.sqrt()
def ruler(e):
    d=4*pi
    h=A('.002')
    Llo=(d*d+d*d/4-(d+h)**2/4).sqrt()
    Lhi=(d*d+d*d/4-(d-h)**2/4).sqrt()
    def overlap(x):
        z=(((x*x+4).sqrt()-x)/2)**2
        return z*z*(3-z)/(1+z)
    low=overlap((d+h)/Llo)*(Llo/Lhi)**4
    high=overlap((d-h)/Lhi)*(Lhi/Llo)**4
    r=(1+e)/(1-e)
    assert low*(Llo/2)**4>1 and (1+e)*(Lhi/2)**4<2000
    lowd=invh(high*r)[0]*Llo/r**(one/4)
    highd=invh(low/r)[1]*Lhi*r**(one/4)
    return max(d/lowd-1,1-d/highd)
for n in (32,128,512):
    t=[];v=[];y=[]
    for i in range(n):
        x=A(2*i+1)/n-1
        t.append(3+x/4)
        y.append(A(15)/8*(1-x*x)**2)
        v.append(A(15)/8*16*(12*x*x-4)+y[-1]/4)
    def signal(f):return sum(b*M(f(a)) for a,b in zip(t,v))/n
    raw=signal(lambda a:a)
    quad=abs(raw-goal)
    print('N, midpoint, fixed latency .5, density x2, absolute bias',n,out(raw,signal(lambda a:a+one/2),signal(lambda a:((a**4+16)/2)**(one/4)),quad))
    assert max(map(abs,v))<241
    print('log10 λ, attempts, time, k rel, geom+quad rel, with latency, total with latency')
    for j in (6,9,12,15):
        lam=A(10)**j
        for m in (1,10**5,10**9):
            B=m*(2*n+1)+2
            e=(3*A(80*B).log()/lam).sqrt()
            b=((1+e)/(1-e))**(one/4)*A('1.000000000001')
            time=A('3.25')*(b-1)
            assert A('2.75')/b>2 and (1+e)*(A('3.25')*b/2)**4<8
            k=ruler(e)
            K=(2*k+k*k)/4
            def err(delay):
                return (quad+sum(map(abs,v))/n*Y*w*(time+delay)+sum(y)/n*K*Y)/goal
            nominal=err(0)
            extra=err(A('.0001'))
            det=241*Y/A('.8')*(2*A(80).log()/m).sqrt()/goal
            print(j,m,out(time,k,nominal,extra),out(extra+det) if m>1 else 'ideal')
            if n==512 and j==12 and m==10**9:
                assert k<A('.001') and extra+det<A('.01')
                print('register bits',int((8*10**j).bit_length()),int((2000*10**j).bit_length()))
print('spatial symmetric pair minimum energy',out(pi/A('.001')))
print('readable orthogonal step cost and probability .95 relaxation at gap .0002',out(A(5000),5000*(1-2*(A('.95')*A('.05')).sqrt())))
z,q,c,d=Reals('z q c d')
def test(name,expected,*expr):
    p=Solver()
    p.add(*expr)
    r=p.check()
    assert r==expected
    print(name,r)
    if r==sat:print('witness',*(str(j)+'='+str(p.model()[j]) for j in (z,q,c,d) if p.model()[j]!=None))
test('early trigger',unsat,z>0,q>0,q<1,d>1,d**4*(1-q)>1+q,c*d**4<=z*(1+q),c>=z*(1-q))
test('causal time warp after stop',sat,d>0,d<3,2*(d**4-16)==3**4-16)
test('common time and length scale',sat,d==2,z*d**4==1,c*d==1,q*d==1)
test('readable step under energy cap',unsat,d>0,d*5000<=1,c>0,c<=100,c*d>=1)
