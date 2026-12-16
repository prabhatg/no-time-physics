from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from fit import A,a,b,s,t,g,fmt,odd,even
N=512
x=[A(2*i+1)/N-1 for i in range(N)]
T=[3+i/4 for i in x]
H=[A(15)/8*(1-i*i)**2 for i in x]
D=[A(30)*(12*i*i-4)+h/4 for i,h in zip(x,H)]
pi=A.pi()
def mode(z,p):
    w=(z+A(1)/4).sqrt()
    F=3*pi**4*w.sin()/(w*(w*w-pi*pi)*(w*w-4*pi*pi))
    return w,p*z*F/(g*w)
def avg(f):return sum(f)/N
modes=[mode(s,a),mode(t,b)]
Y=sum(abs(y) for w,y in modes)
L=sum(w*abs(y) for w,y in modes)
time=A('.00001594')+A('.0001')
dk=((1+A('.0004834'))**2-1)/4
first=avg(map(abs,D))*L*time+avg(H)*Y*dk
noise=241*Y/A('.8')*(2*A(80).log()/10**9).sqrt()
print('envelope, Lipschitz, geometry, noise',fmt(Y,L,first,noise))
for sign in [1,-1]:
    def mix(t):
        return -sum(f*y*(w*(t-1)).sin() for (w,y),f in zip(modes,[sign,1]))
    def read(fn):return avg(d*mix(fn(t)) for t,d in zip(T,D))
    ref=sign*odd[5]+even[5]
    bias=abs(read(lambda t:t)-ref)
    radius=first+noise+bias
    print('sign, reference, bias, radius, lower, upper, shell attack, late',sign,fmt(ref,bias,radius,ref-radius,ref+radius,read(lambda t:((t**4+16)/2).sqrt().sqrt()),read(lambda t:t+A('.5'))))
    assert ref-radius>0
    if sign==1:cut=ref-radius
    else:assert ref+radius<cut
