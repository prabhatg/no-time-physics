from flint import arb as A,ctx
ctx.prec=196
one=A(1)
def show(label,*entries):
    print(label,*[x.str(12) for x in entries])
G=A('1555848.307')
M=A('2.435e18')
f=(M*A('.938272')).sqrt()
m=A(32).sqrt()*G**2/f
H0=G**2/(A(3).sqrt()*M)
Y=A(10**8).log()
h=A(2).log()
s0=A('33.0203971')-A('32.9329557')
low=s0-A('.1');high=s0+A('.1')
def w(y,s):return y/(3*(y/4+s))-1
def trace(y,s):return 4*s/(y/4+s)
show('m H0 m/H0',m,H0,m/H0)
show('s low center high',low,s0,high)
for s in [low,s0,high]:
    show('n I chi w S',Y/4+s,4*s,trace(Y,s),w(Y,s),(4*s).exp())
# Remaining constant w after e=.5 needed for fixed mapping.
for D in [A(2),A(3),A(4),A(6)]:
    se=h/D-h/4
    show('D early_n early_s w_after_min_center_max',D,h/D,se,*[w(Y-h,s-se) for s in (high,s0,low)])
show('minimum m_dt_half_DEC',(A(2).sqrt()-1)*m/(3*H0))
assert (A(2).sqrt()-1)*m/(3*H0)>A('2.17e9')
for g in [A('106.75'),A('187.25')]:
    c=A(43)/7*(A('10.75')/g).root(3)
    for a in [A('.226'),A('.1')]:
        F=c/(a+c)
        shift=F.log()/4
        gamma=-(1-F).log()
        show('g cut Fmin ds Gamma_min ChiHi w_min',g,a,F,shift,gamma,4*(high-shift),w(Y,high-shift))
        if g==A('106.75') and a==A('.226'):
            assert F>A('.9267') and shift>A('-.0191') and gamma>A('2.61')
            show('V_lo V_center V_hi',(4*low).exp(),(4*s0).exp(),(4*high).exp())
# Bound under the dominant energy condition, counting all components.
e=one/2
for elapsed in [100,200,300]:
    upper=elapsed*H0*e.sqrt()/m
    lower=(1+3*upper).log()/3
    show('m_dt e-fold_lo_hi dYmax late_visibility_rate_per_H',A(elapsed),lower,upper,6*upper,-A('.073285').log()/upper)
    assert upper<A('1.345e-8')
    phi=(1+e.sqrt()).root(4)
    err=16*phi/(A(elapsed)*e.sqrt())
    show('flat_virial_error',err)
# Time-integrated FLRW virial error.
C=(A(2)/3).sqrt()*f/M*A(2).root(4)
show('HB/rho max_I_error_if_N_le5 s_error',C,17*C,17*C/4)
assert C<A('6.1e-10') and 17*C/4<A('2.60e-9')
for s in [low,s0,high]:
    show('s mean_(1-u8)/e',s,s/(Y/4+s))
# Endpoint twins. All have visible radiation, no residual hidden matter.
for n in [A(0),4*s0,one]:
    final=n+(Y-3*n)/4
    show('dust_duration n_after final s residual',n,(Y-3*n)/4,final,final-Y/4,final-Y/4-s0)
# All radiative split and delayed split have the same comoving visible energy.
for F in [one,A('.95'),A('.93'),A('.92')]:
    n=4*s0-F.log()
    show('F dust_n geometric_s visible_s extra_neutrinos',F,n,n/4,(n+F.log())/4,A(43)/7*(A('10.75')/A('106.75')).root(3)*(1-F)/F)
# Stress representative possible continuations after half energy. No measured values.
for W in [A(0),A('.1'),A('.2'),one/3-A('.05'),one/3,one/3+A('.05')]:
    sr=(Y-h)/(3*(1+W))-(Y-h)/4
    show('post_w post_s residual_if_early_dust residual_if_early_rad',W,sr,sr+h/12-s0,sr-s0)
for elapsed in [80,160,240]:
    delta=H0/(m*A(2).sqrt())*elapsed
    show('m_dt e_fold_upper virial_flat_error',A(elapsed),delta,16*(1+one/A(2).sqrt()).root(4)*A(2).sqrt()/elapsed)
# Compare trajectories with a common early dust phase to half, then identical window.
for d in [A(0),A('.8')]:
    window=A(300)*H0/(m*A(2).sqrt())
    s=h/12+d/4
    show('extra dust s_min s_max',d,s-window/2,s+window)
print('visibility-corrected positive-delay bound')
F=A('.926716731')
show('maximum unresolved budget s psi',high-F.log()/4,4*high-F.log())
