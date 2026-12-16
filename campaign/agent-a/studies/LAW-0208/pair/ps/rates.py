from flint import arb as A,ctx
ctx.prec=180
pi=A.pi()
a=1/A('137.036')
e=A('510998.95')
h=A('6.582119569e-16')
m=A('2.81239693613e-24','5e-36')
p=A('4.185e-23')
g=a*a/4
s=a**5/2
t=2*(pi*pi-9)*a**6/(9*pi)
# free rate normalization from threshold spin sums
psi=a**3/(8*pi)
q=4*pi*a
assert (psi*16*q*q/(4*8*pi*2)).overlaps(s)
assert (psi*64*q**3*(pi*pi-9)/(3*4*32*pi**3*6)).overlaps(t)
def show(tag,*values):print(tag,*[v.str(15) for v in values])
show('gap/m gap_eV',g,g*e)
show('para/m para/gap lifetime_ps',s,s/g,h*10**12/(s*e))
show('ortho/m ortho/gap lifetime_ns',t,t/g,h*10**9/(t*e))
assert 124<h*10**12/(s*e)<125 and 137<h*10**9/(t*e)<140
assert m*(2-g)<2*m and p*(2-g)>2*m
show('m/m_external, mass_eV, para_ps, ortho_ns',m/p,e*m/p,h*p*10**12/(s*e*m),h*p*10**9/(t*e*m))
k=(m/p)**2
v=(1-k).sqrt()
w=a**5*v*(1+k/2)/6
D=2*a/(3*pi)*(v**3/3+(k-2)*v+2*v.atanh()-k*v/(1-v*v))
assert w/t>100
for n in (1,2,3,7,8):
 show('charge_weight='+str(n)+' ortho_pair/m pair/3g lifetime_ps LO_conversion/2g',n*w,n*w/t,h*10**12/((n*w+t)*e),n*D)
