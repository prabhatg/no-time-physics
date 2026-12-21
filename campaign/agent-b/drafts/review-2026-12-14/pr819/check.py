"""Agent B checks for LAW-0387 (#819). Independent code; mpmath."""
import mpmath as mp
mp.mp.dps=25
c=mp.pi/24
def model(a,b):
    l=(1+a+b)*mp.sqrt(6)/4
    dens=lambda U: mp.e**(-U)*(1 if (a,b)==(0,0) else (mp.mpf('1.08')-mp.mpf('.32')*U+mp.mpf('.12')*U**2))
    def J(x):  # E over U (density above) and V ~ Gamma(2,1) of exp(-x sqrt(U/c)/(4V))
        return mp.quad(lambda U: dens(U)*mp.quad(lambda V: V*mp.e**(-V)*mp.e**(-x*mp.sqrt(U/c)/(4*V)),[0,1,mp.inf]),[0,1,mp.inf])
    f=lambda x: x*l*J(x)/(1-J(x))
    return l,f
for name,(a,b) in [('original BD',(0,0)),('degree five',(mp.mpf('.02'),mp.mpf('.03')))]:
    l,f=model(a,b)
    vals=[(x,f(x)) for x in (mp.mpf('1e-4'),mp.mpf('0.1'),1,10,100)]
    print('1 %s: f(x) = x[G(x) - l] at x = 1e-4, 0.1, 1, 10, 100:'%name,[mp.nstr(v,6) for _,v in vals])
print('1 f falls from 1 to 0; a positive spectrum would make it nondecreasing, so negative weight is forced (sum rule 0 = 1 + integral of rho)')
# 2. scale mixing preserves total spectral mass: int u rho(u s) ds = int rho
rho=lambda s: mp.e**(-s)*(s-2)          # any test density
for u in (mp.mpf('0.3'),2,7):
    print('2 u = %s: total mass after scaling %s vs before %s'%(u,mp.nstr(mp.quad(lambda s: u*rho(u*s),[0,mp.inf]),8),mp.nstr(mp.quad(rho,[0,mp.inf]),8)))
# 3. N_eff
std,obs,sig=mp.mpf('3.044'),mp.mpf('2.99'),mp.mpf('0.17')
for lab,T in [('full temperature',1),('half temperature',mp.mpf(1)/2)]:
    d=mp.mpf(4)/7*T**4
    print('3 one real scalar at %s: Delta N_eff = %s, pull (3.044 + Delta - 2.99)/0.17 = %s sigma'%(lab,mp.nstr(d,4),mp.nstr((std+d-obs)/sig,3)))
