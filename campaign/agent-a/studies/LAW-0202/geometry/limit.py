from softdec import H,J,N,d
from heat import A,lo,hi
p=A.pi()
# |cos x - cos y| ≤ |x²-y²|/2, 1-cos x ≥4x²/π² for |x|≤π/2.
f=1/(36*A(6).sqrt())
g=(1+A(1)/N)**2
c=2*p**(A(3)/2)/(4*(2*p)**3)*(3*p*p/4)**(A(7)/2)
R=2*(A(1)+1/A(N))**2/3
tail=f*(c*g/(N-1)+8*(N+1)**2*(A(2)/3)**N/(1-R))
print('tail',hi(tail))
a=b=A(0)
w=f
for i in range(N):
 if i%2:
  a+=w*H[i]
  b+=w*J[i]
 w*=(2*i+5)/(6*d)
pad=A(0,tail.upper())
a+=pad;b+=pad
def bound(x):return lo(x),hi(x)
print('limit A/t², -B/t², B/A',*bound(a),*bound(b),*bound(-b/a))
