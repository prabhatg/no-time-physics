from ident import w,v,cols,A,calc,common
def show(tag,*xs):print(tag,*[x.str(13) for x in xs])
edges=[3,4.25,5,6,9,12,20,10**8]
def f(W,t):return sum((weight*col[10] for weight,col,u in zip(W,cols,edges) if u>=t),A(0))
for t in [2.5,4,6.5,10,16,24,100]:
 show('t,base filter,rival',A(t),f(w,t),f(v,t))
for S in [20,100,10**4,10**8]:
 terms=[col[10]*calc(common(A(min(S,u))),lambda t,T,J:t*T) for u,col in zip(edges,cols)]
 a,b=[sum(z*j for z,j in zip(W,terms)) for W in (w,v)]
 show('upper t,mu0,mu1,ratio',A(S),a,b,b/a)
 if S==20:assert abs(b/a-1)<A('.1')
# incoming quanta spin-2 port, normalize to single bin full acceptance=1/2,
# rejection discards outgoing unabsorbed excitation
p=f(v,24)/2
assert f(w,24)==0
N=int((A('.05').log()/(1-p).log()).ceil().unique_fmpz())
assert (1-p)**N<A('.05')<(1-p)**(N-1)
print('t=24 p, N, failure',p.str(12),N,((1-p)**N).str(12))
# coefficient in a finite band arbitrarily far below added pole
