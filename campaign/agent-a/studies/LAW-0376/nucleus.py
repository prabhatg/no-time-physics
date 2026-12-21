"""Positive dipole spectrum, energy in MeV, distance in fm, shift in kHz."""
from flint import arb as A, ctx
ctx.prec = 256
def out(label,*args):
    print(label, *(A(x).str(11) for x in args))

af = 1/A('137.03599918')
hc = A('197.3269804')
me, md, mn = map(A,('.51099895','1875.61294','938.92'))
mr = me*md/(me+md)
g = A('2.2246')
T = A('19.65')
s = A('.01882')
e = A('.719')-A('.082')
width = sum(A(x)**2 for x in ('.009','.014','.023','.004')).sqrt()
strength = 2*af*hc/3
m0 = s*3/2/af
trk = 3*hc**2/(4*mn)
coef = A(7)/8*5*me*mr**3*af**4/A.pi()/hc**3*1000/A('4.135667696e-15')
def nu(a,l):
    return coef*a*(A(19)/30+l)
def log(x):
    return (2*x/me).log()
def mixture(a, scale, left=None, right=None):
    avg = hc*s/a
    second = strength*trk*scale/a
    var = second-avg**2
    assert var>0 and avg>g
    if left is None:
        left = avg-var/(right-avg)
    else:
        right = avg+var/(avg-left)
    q = (right-avg)/(right-left)
    P = [(q,left),(1-q,right)]
    assert left.lower() > 2 and left<avg and avg<right
    assert abs(left-g)<A('1e-40') or left>g
    # Check actual unweighted transition strengths, including units.
    for k,expected in [(-1,a/strength),(0,m0),(1,trk*scale)]:
        rec = sum((p*x*a/strength)*x**k for p,x in P)
        assert abs(rec-expected)<A('1e-30')
    L = sum(p*log(x) for p,x in P)
    dyn = a*sum(p/(1-1/x**2) for p,x in P)
    return left,right,q,L,nu(a,L),dyn

def bound(a,scale,label):
    mu = hc*s/a
    tau = strength*trk*scale/a
    V = tau-mu**2
    p = mixture(a,scale,left=g)
    r = mixture(a,scale,right=A(40))
    high = nu(a,log(mu))
    assert p[4]<r[4]<high
    assert p[5]>r[5]
    out(label+' a mu tau minimum_TRK_multiplier',a,mu,tau,mu**2*scale/tau)
    out('log range, shift range, width Hz',p[3],log(mu),p[4],high,1000*(high-p[4]))
    out('low pair left right pLeft shift dynamic',*p[:3],p[4],p[5])
    out('other pair left right pLeft shift dynamic',*r[:3],r[4],r[5])
    out('two-pair separation Hz and dynamic difference',1000*(r[4]-p[4]),p[5]-r[5])
    if label=='1.5':
        assert 1000*(r[4]-p[4])>15
    target=A('19.26')
    if p[4]<target<high:print('19.26 inside')
    elif target<p[4] or target>high:print('19.26 outside')
    else:raise ArithmeticError()
    # tail as share of static inverse moment
    left=mu-V/(T-mu)
    assert T>mu
    out('tail alpha bounds by m1, Cantelli, shifted mean, Cantelli left',
        a*tau/T**2,a*V/(V+(T-mu)**2),a*(mu-g)/(T-g),left)
    if left>g:print('Cantelli attainable')
    elif left<g:print('Cantelli unattainable, shifted mean tighter')
    else:raise ArithmeticError()
    return p[4],high

out('SLEGS E1 proxy, width, pull',e,width,(A('.70')-e)/(width**2+A('.05')**2).sqrt())
assert abs(A('.70')-e)<2*(width**2+A('.05')**2).sqrt()
out('remove tail, remove magnetic subtraction',e-A('.012'),e+A('.082'))
out('m0, m1kin, integrated E1 mb MeV, shift coefficient',m0,trk,20*A.pi()**2*strength*trk/hc,coef)
ref=nu(A('.6328'),A('2.9619'))
out('Nijmegen check',ref)
assert abs(ref-A('19.26'))<A('.03')
out('photon threshold including recoil, fractional excess',g+g*g/(2*md),g/(2*md))
for k in ['1','1.5','2']:
    bound(e,A(k),k)
for sign in [-1,1]:
    bound(e+sign*width,A('1.5'),'width'+str(sign))

# Exploratory extra constraint suggested by the first tail calculation.
# Assign the entire 0.012 fm^3 Baldin contribution to E1 at 40 MeV.
# This is an explicit sensitivity test, not a multipole identification.
qtail = A('.012')/e
H = A(40)
scale = A('1.5')
u = (hc*s/e-qtail*H)/(1-qtail)
v = (strength*trk*scale/e-qtail*H**2)/(1-qtail)-u**2
assert v>0
def tailpair(x,y):
    if x is None:
        x = u-v/(y-u)
    else:
        y = u+v/(u-x)
    assert g<x and x<u and u<y and y<T
    p = (y-u)/(y-x)
    P = [((1-qtail)*p,x),((1-qtail)*(1-p),y),(qtail,H)]
    assert abs(sum(w for w,t in P)-1)<A('1e-30')
    for k,expected in [(-1,e/strength),(0,m0),(1,trk*scale)]:
        rec = sum((w*t*e/strength)*t**k for w,t in P)
        assert abs(rec-expected)<A('1e-30')
    f = nu(e,sum(w*log(t) for w,t in P))
    d = e*sum(w/(1-1/t**2) for w,t in P)
    out('common tail low high pLow pHigh pTail shift dyn',x,y,*[w for w,t in P],f,d)
    return f,d
a,b = tailpair(A('2.6'),None)
c,d = tailpair(None,A('18.5'))
out('common tail separation Hz, dynamic difference',1000*(c-a),b-d)
