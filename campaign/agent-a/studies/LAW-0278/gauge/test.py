from flint import arb as R, ctx
import z3 as z
ctx.prec=148
A=-R(13)/32
B=R(27)/32
C0=-R(1)/2
C=A*B+((1-A*A)*(1-B*B)).sqrt()
sig=(C-C0)*2/3
p=2*A.acos()
s=2*B.acos()
k0=2*C0.acos()
k=2*C.acos()
half0=2*(R(1)/4).acos()
half=2*(1-R(3)/4*(1-sig/2)).acos()
def show(tag,*args):
    print(tag,*(v.str(12) for v in args))
show('scalar energies, common photon, required photon',p,s,k0,k)
show('sigma, common mismatch',sig,p-s-k0)
show('holdout common, rival, difference',half0,half,half0-half)
# qhat_0 = 4 sin(q0/4), bare midpoint temporal vertex Γ0=4 sin((p0+p0')/4).
ward=16*((p-s)/4).sin()*((p+s)/4).sin()-10
# spatial vertex V_i=2sin((p_i+p'_i)/2)=(2,2,1), qhat=(2,2,2)
trans=R(1)/R(2).sqrt()
assert abs(ward)<R('1e-38')
assert 0<sig<1 and abs(p-s-k)<R('1e-38') and k0>p-s
assert half0-half>R('.02')
show('transverse vertex magnitude, absolute Ward residual',trans,abs(ward))
def check(label,want,*args):
    t=z.SolverFor('QF_NRA'); t.add(*args)
    result=t.check()
    print(label,result)
    assert result==want
a,b,c,x,u,m,d=z.Reals('A B C X U M D')
det=1+2*a*b*c-a*a-b*b-c*c
alias=(c-a*b)**2==(1-a*a)*(1-b*b)
check('common-recoil',z.unsat,u>0,m>0,d>0,det>=4*u*m*d,alias)
check('zero-mode',z.sat,a==b,a==0,c==1,d==0,det==0,alias)
check('rival-resonance',z.sat,a*32==-13,b*32==27,c*2==3*x-1,0<x,x<1,c>a*b,alias)
check('rival-out-of-band',z.unsat,0<x,x<1,0<d,d<=3,z.Or(d*(1-x*d/3)<=0,d*(1-x*d/3)>=4))
check('equal-step-stability',z.unsat,u==1-3-z.Q(1,16),u>=0)
check('periodic-lone-charge',z.unsat,a>0,b==0,a+b==0)
