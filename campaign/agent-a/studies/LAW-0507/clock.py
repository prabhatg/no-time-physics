"""Clock and distance transfer. Python >=3.10, no third-party packages."""
from math import sqrt, hypot, erfc, log, log1p, pi
from statistics import NormalDist
c=299792458.
ryd=10973731.568157
sryd=.000012
ae=.000548579909067
sae=hypot(14,9,2)*1e-15
ia=137.035999163
sia=.000000015
nq=1233607222.12e6
snq=.58e6
tree=3/(16*ia**2)
binding=nq/(3*c*ryd/8)
qed=tree*binding
print('tree %.12g binding %.12g corrected %.12g'%(tree,binding,qed))
sp=[('Rb',4.59135925890e-9,.00000000065e-9,86.9091805291,.0000000065),
    ('Cs',3.0023694721e-9,.0000000012e-9,132.9054519585,.0000000086),
    ('n',3.956033285e-7,.000000287e-7,1.00866491606,.00000000040)]
m=[]
for label,v,sv,x,sx in sp:
    h=v*x
    sh=hypot(sv/v,sx/x)
    m.append((h,sh))
    print(label,'length pm %.12g sigma_ppb %.7g'%(h/(c*ae)*1e12,1e9*hypot(sh,sae/ae)))
    for ref,nu,snu in [('Fee',1233607216.4e6,3.2e6),('Borges',1233607224.1e6,6e6)]:
        r=nu*h/(ae*c*c)
        s=hypot(sh,sae/ae,snu/nu)
        sq=hypot(s,2*sia/ia,snq/nq,sryd/ryd)
        print(ref,'X %.13g sigma %.7g tree_ppm %.8g corrected_ppb %.8g z %.6f'%(r,r*s,1e6*(r/tree-1),1e9*(r/qed-1),(r/qed-1)/sq))
        assert abs(r/qed-1)<3*sq
        print('charge inferred inverse %.12g sigma %.7g'%(sqrt(3*binding/(16*r)),.5*sqrt(3*binding/(16*r))*hypot(s,snq/nq,sryd/ryd)))
D=log(m[1][0]/m[0][0])
s=sqrt(m[0][1]**2+m[1][1]**2-2*.1032*sp[0][4]*sp[1][4]/(sp[0][3]*sp[1][3]))
z0=NormalDist().inv_cdf(.9875)
p90=NormalDist().inv_cdf(.9)
for k in [1,2.5]:
    z=D/(k*s)
    print('factor %.1f log_Cs_Rb_ppb %.9g se_ppb %.9g z %.7g two_sided_p %.8g logL0_Lmax %.8g'%(k,D*1e9,k*s*1e9,z,erfc(abs(z)/sqrt(2)),-.5*z*z))
    print('CI97.5_ppb %.8g %.8g power90_ppb %.8g'%(1e9*(D-z0*s*k),1e9*(D+z0*s*k),1e9*(z0+p90)*s*k))
print('worst se_ppb %.8g'%(1e9*sum(sv/v+sx/x for _,v,sv,x,sx in sp[:2])))
for i in [0,1]:
    print('neutron minus',sp[i][0],'ppb %.7g z %.7g'%(1e9*log(m[2][0]/m[i][0]),log(m[2][0]/m[i][0])/hypot(m[2][1],m[i][1])))
# Balanced crossover cancels both platforms. Treat equal independent log errors.
print('future per arm max SE ppb %.8g for original offset'%(1e9*abs(D)/(z0+p90)))
for species in [0,1]:
    for platform in [0,1]:
        print('species',sp[species][0],'platform',sp[platform][0],'species law ppb %.8g platform bias ppb %.8g'%(1e9*species*D,1e9*platform*D))
# RF phase quadratures record a coherent relative displacement.
for sign in [-1,1]:
    import cmath
    for t in [0,1]:
        amplitudes=[(1+q*cmath.exp(1j*(sign-t)*pi/2))/2 for q in [1,-1]]
        assert abs(sum(abs(u)**2 for u in amplitudes)-1)<1e-13
        print('phase sign',sign,'quadrature',t,'plus %.6f'%abs(amplitudes[0])**2)
