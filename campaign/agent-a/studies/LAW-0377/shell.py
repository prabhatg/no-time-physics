"""Independent spherical means and translated mixed responses, synthetic at 256 bits."""
from flint import arb as R,ctx
ctx.prec=256
def log(*args):print(*[x.str(13) if isinstance(x,R) else x for x in args])
def tiny(x):
    assert abs(x)<R('1e-20'),x
def J(u):
    return R(1) if u.is_zero() else u.sinh()/u
def matrix(L,modes,F=0,drift=False):
    # Full nine states, massless background, two local offsets. Units G M1 M2 / R or / R².
    weights=[[-1,1,0],[R(1)/4,-1,R(3)/4]]
    def value(i,j):
        m=1+R(2*i-j)/7
        for u,alpha in modes:
            J1=J(u*i)
            if drift and i==3:J1*=R('1.001')
            m+=J1*J(u*j)*alpha*(-u*L).exp()*(1+F*u*L)
        return m
    M=[[value(i,j) for j in (1,2,3)] for i in (1,2,3)]
    return [sum(a[i]*b[j]*M[i][j] for i in range(3) for j in range(3))
            for a in weights for b in weights]
L=9
G=R('6.67430e-11')
R0=R('.09')
E=G*R('.01')**2/R0
alpha=2*(R('.28898')*R('1e-6'))**2
def modes(*items):return [(R(x),R(w)) for x,w in items]
single=modes(('.7','.01'))
pairs=modes(('.4','.005'),('1.1','.005'))
signed=modes(('.4','.005'),('1.1','-.0005'))
def phi(c):return 1/(c+(c*c-1).sqrt())
for name,model in [('zero',modes(('0','1'))),('one',single),('pair',pairs),('signed',signed),('physical',modes(('.7',alpha)))]:
    data=[matrix(i,model) for i in range(7,12)]
    forces=[matrix(i,model,1) for i in range(7,12)]
    X,Y,Yt,Z=data[2]
    minus,plus=data[1][0],data[3][0]
    fx,fy,_,fz=forces[2]
    log(name,'X Y Z plus force',X,Y,Z,plus,fx)
    tiny(Y-Yt)
    tiny(plus+minus-2*Y)
    tiny(forces[4][0]+forces[0][0]+2*fx-4*(forces[1][1]+forces[3][1])+4*fz)
    for i in range(5):
        tiny(data[i][0]-sum(a*(-u*(7+i)).exp()*(J(2*u)-J(u))**2 for u,a in model))
    if name=='zero':
        for v in data[2]:tiny(v)
        continue
    det=X*Z-Y**2
    log('det, distance defect, mixed J and N',det,plus*minus-X**2,X*E,fx*E/R0)
    if name=='signed':
        assert det<0
        continue
    c=Y/X
    ratio=phi(c)
    log('mean cosh, fitted u, predicted plus/X, relative excess, force residual/X',c,c.acosh(),ratio,plus/X-ratio,fx/X-1-L*c.acosh())
    if name=='pair':
        assert det>0 and plus*minus>X**2 and plus/X>ratio
        assert 1-L*(plus/X).log()<fx/X<1+L*c.acosh()
    else:
        for k in [det,plus-X*ratio,fx-X*(1+L*c.acosh())]:tiny(k)
    for eps in ['.000001','.001']:
        e=R(eps)
        # worst margin after perturbing inputs and checking against a fresh prediction
        cm=(c-e)/(1+e)
        assert cm>1
        lower=plus/X-e-(1+e)*phi(cm)
        dl=(1-e)*(Z/X-e)-(c+e)**2
        log('guard; minimum forward,det margins',eps,lower,dl)
    if name=='physical':
        log('tolerance in base-force units, and one gap error m (first order)',fx,fx*R0/2)
        log('mixed shift Hz, reversible thermal log odds at 300K',X*E/R('6.62607015e-34'),X*E/R('1.380649e-23')/300)
X,Y,Yt,Z=matrix(9,single,drift=True)
log('one shell has shifted charge; reciprocity discrepancy B,A minus A,B over X',(Yt-Y)/X)
assert not (Yt-Y).contains(0)
# Perturb the physical separation increment while keeping the shell unit unchanged
X,Y,_,Z=matrix(9,single)
log('5 percent step drift, prediction minus actual / X',phi(Y/X)-matrix(R('10.05'),single)[0]/X)
# One finite angular realization. Complete independent angular averages are required.
# Six unit positions along Cartesian axes on each shell. Center offset along +z.
axes=[tuple(s*int(i==j) for i in range(3)) for j in range(3) for s in (-1,1)]
def discrete(i,j):
    l=R(9)
    return sum(l/sum((i*a[k]-j*b[k]+l*int(k==2))**2 for k in range(3)).sqrt()
        for a in axes for b in axes)/36
leak=discrete(2,2)-discrete(1,2)-discrete(2,1)+discrete(1,1)
log('six-axis Newton leakage, relative to benchmark X',leak,leak/matrix(9,modes(('.7',alpha)))[0])
assert abs(leak)>X
# Degenerate local mass change. Two settings share unknown support mediation.
log('Newton energy J and force N',E,E/R0)

