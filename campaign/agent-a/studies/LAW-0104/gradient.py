from gauge import *
from windows import columns,index
def response(L):
    H=ladder(L)[0];B=list(H)
    col=columns(L)
    weights={w:1+.1*index(w,col)/L for w in B}
    n=sum(v*v for v in H.values())
    sq=0
    for row in comm(H,B).values():
        sq+=sum(H[B[i]]*v*weights[B[i]] for i,v in row.items())**2
    a=3*L+1
    assert weights[bit(a),0]==weights[0,bit(a)]==weights[0,bit(a)+1]==1
    return np.sqrt(sq/n)/100,weights[bit(a+1),0]
for L in [4,8,16,32,64,128]:print('length, normalized defect, B multiplier',L,*response(L))
# Spreading from the initial edge. A k-fold commutator cannot get outside this collar.
for L in [3,5,8]:
    H=ladder(L)[0]
    start=1<<(L+1)
    def hops(end):
        s=start
        for k in range(100):
            if s&end:return k
            old=s
            for x,z in H:
                if (x|z)&old:s|=x|z
    print('L, minimum steps to far electric and clock B',L,hops(1<<L),hops(1<<(3*L+2)))
# Normal-normal cross bracket computed directly via two independent functional derivatives.
n=256
r=2*np.pi*np.arange(n)/n
def d(x):return np.fft.ifft(1j*np.fft.fftfreq(n,1/n)*np.fft.fft(x)).real
def integ(x):return 2*np.pi*x.mean()
N=1+.3*np.cos(r)
M=.5+.2*np.sin(r)
L=1.2+.1*np.cos(2*r)
F=(N*d(M)-M*d(N))/L**2
def defect(a,b,shift):
    q=np.sin(2*r+shift)
    p=np.cos(2*r+.2)
    def normal(A):return -d(A*b*d(q)/L),A*a*p/L
    x,y=normal(N);u,v=normal(M)
    D=integ(F*p*d(q))
    bracket=integ(x*v-u*y)
    assert abs(bracket-a*b*D)<1e-11
    return bracket-D
for Z in [.25,1,3,10]:
    for speed in [1,1.01]:
        print('Z speed defect',Z,speed,defect(.5,2,0)+defect(Z,speed**2/Z,.37))
