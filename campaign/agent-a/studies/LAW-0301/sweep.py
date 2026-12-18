"""Intermediate scan. Unit hopping before dividing the first corner by 2."""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    from pair import F,w,z0,z1,z2,zodd,err,d
def study(h,V):
    l=F(1,h)
    # All states in the free low cap subspace have zero trial energy.
    # Excited cap states cost at least 9 in g units before hopping.
    if 9*h<=32:return None
    Z=16*l*l/(9-32*l)
    D=1-1024*l*l/(9*d)
    if D<=0:return None
    a=1/((d+Z)**2*(1+Z/9));b=1/(d*d*D);s=1+16*l*l/(d*d)
    W=lambda z:4*z/V+(F(252,29) if V==2 else 0)
    # Trial ray in each symmetry sector. Upper bounds relative to global ground.
    def upper(q):return min(Z/l,l**3*(b*W(z0+err)-a*W(q)))
    def lower(q):
        return max(0,l**3*(a*W(z0)-b*W(q+err))/s)
    # lowest true Z4-neutral excitation (same charge as the singlet).
    # A vacuum ray orthogonalized against the atomic singlet via min-max
    # may be chosen with nonnegative fourth-order W.
    L=lower(z1);O=lower(zodd)
    spread=min(Z/l,l**3*b*W(z0+err))
    return L,upper(z1),O,upper(zodd),spread,1-l*l/(9-32*l)**2
def floor(x):return int((x*10**12).__floor__())
def ceil(x):return int((x*10**12).__ceil__())
for V in [1,2]:
    print('contacts',V,'g/t, unique, first lo hi, odd lo hi, neutral hi, low A lower (inc zero); units 1e-12')
    for h in range(1,31):
        b=study(h,V)
        if b is None:
            print(h,'unresolved, use norm and moment controls')
            continue
        lo,hi,odd,oh,sp,p=b
        print(h,lo>0,floor(lo),ceil(hi),floor(odd),ceil(oh),ceil(sp),floor(p))
        assert lo<=hi and odd<=oh and hi<=sp
for L in (4,8,16,32,64,128):
    for N in (1,2,4,8,16):
        # target Weyl variance at k=2pi/L via elementary rational estimates when L>=8
        t=F(2); S=sum(t**(2*i) for i in range(N))
        M=S/t**(2*N)
        print('L N and full inverse moments at three corners if no zero atom',L,N,*(str(sum(F(1,q**(2*j)) for j in range(1,N+1))) for q in (2,4,6)))
