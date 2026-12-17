"""Arb checks on printed moment boxes and decimal spectral witnesses."""
from flint import arb as A,ctx
from pathlib import Path
ctx.prec=128
lines=Path('../trace/score.log').read_text().splitlines()
def table(symbol):
    k=next(i for i,line in enumerate(lines) if line.startswith(symbol+' '))
    def item(line):
        m,x,y=map(A,line.split()[1:4])
        return m,max(x,y)
    return [item(l) for l in lines[k+1:k+14]]
def fmt(v):return '%.10g'%float(v.mid())
print('upper bound on inf support from ratio at lag t to midpoint, three errors')
for sym in ['G00AA','G10AA','G10resres']:
    rows=table(sym)
    mu,sd=rows[12]
    if mu-3*sd>0:
        for t,(x,y) in enumerate(rows[:12]):
            print(sym,t,fmt(((x+3*y)/(mu-3*sd)).acosh()/(12-t)))
    else:print(sym,'midpoint unresolved')
# For E>=16, |h|<=1/sqrt(.25+E^2)<=1/16 and K1<=2exp(-16).
# For smaller E subdivide adaptively. h is a UNIT AREA exponential source at t<=0,
# read at t=1, normalized by C24(0). Also prove an upper bound for delta response.
def q(s):return A(s)
def check(lo,hi):
    mid=(lo+hi)/2
    E=A(mid,(hi-lo)/2)
    a=(-E).exp()
    def K(j):return (a**j+a**(24-j))/(1+a**24)
    h=(12*E).tanh()*(E*E.cos()+E.sin()/2)/(q('.25')+E**2)
    lb=-q('.647')+q('3.993')*K(1)-q('3.536')*K(4)
    ub=q('.163')+q('.756')*K(1)+q('2.644')*K(2)
    if h>lb and h<ub:return 1
    assert hi-lo>1e-7
    return check(lo,mid)+check(mid,hi)
print('subintervals',check(0,16))
assert -q('.647')+8*A(-16).exp() < -q('.0625') and q('.163')>q('.0625')
def bound(direction,coeff):
    r=table('G00AA')
    return sum(q(c)*r[j][0]+direction*3*abs(q(c))*r[j][1] for j,c in coeff.items())
lo=bound(-1,{0:'-.647',1:'3.993',4:'-3.536'})
hi=bound(1,{0:'.163',1:'.756',2:'2.644'})
print('filtered delay',fmt(lo),fmt(hi),'mid half',fmt((lo+hi)/2),fmt((hi-lo)/2))
assert lo>q('.072') and hi<q('.149')
def impulse(modes,filtered=False):
    return sum(2*w*a*a*((E*E.cos()+E.sin()/2)/(2*(q('.25')+E**2)) if filtered else E.sin()) for E,a,b,w in modes)
for line in Path('../trace/poles.log').read_text().split('shell ')[1:3]:
    modes=[]
    for entry in line.splitlines()[2:]:
        E,a,b,w=map(A,entry.split()[4:])
        modes.append((E,a,b,w*(6*E).tanh()))
    print('old instantaneous,filtered',fmt(impulse(modes)),fmt(impulse(modes,True)))
E=2*(q('.5')).asinh()
print('free filtered nominal',fmt(impulse([(E,1,0,q('.163922')*(6*E).tanh())],True)))
# Independently enclose all axial T24 entries of the two joint extremal examples.
witnesses=Path('infer.log').read_text().split('B-only lower modes allowed True')[0].split('star 0 size 100 low 0.7744269445 ')[1:]
assert len(witnesses)==2
for part in witnesses:
    modes=[list(map(A,l.split()[1:])) for l in part.split('star ')[0].splitlines()[1:] if l.startswith('mode ')]
    assert all(w>0 and E>q('.774426') for E,a,b,w in modes)
    for j,sym in enumerate(['AA','AB','BB','Ares','resres']):
        for t,(mu,sd) in enumerate(table('G00'+sym)):
            y=A(0)
            for E,a,b,w in modes:
                r=b-q('.82')*a
                y+=w*((12-t)*E).cosh()/(12*E).sinh()*[a*a,a*b,b*b,a*r,r*r][j]
            assert abs(y-mu)<3*sd
    print('verified',len(modes),fmt(impulse(modes)),fmt(impulse(modes,True)))
