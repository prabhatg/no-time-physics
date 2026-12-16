from model import *
M,g,R,C0,W,m0,m1=inputs()
L=electron**2*sum(moment(r) for r in R)/Z
H=10**11*electron
Y=charge(5,M,g,H*H,True)-1-H*H*C0
K=2*MP
Wk=1/current(K*K,R)-K*K*C0
assert L<A('.00016') and Y<1 and W<175
assert all(r[1]<33 for r in R) and W>174 and A('.54')<MP
pr('m MP L Y W_eff and crude ratio',electron,MP,L,Y,Wk,Wk*alpha*pi/2)
I=pi*pi/2;D=I/2+1;F=1+D/I
pr('density transverse spatial',D/I,F,A(2))
pr('UV max Coulomb strength, W, bare direct min',4/(pi*F),4/(pi*F*alpha),pi*alpha*F/4)
for k,l,n in [(5,62,0),(5,62,1),(5,0,0),(6,68,0),(6,0,0),(5,62,62),(5,62,-1)]:
    s=(inputs(k,l,n)[4] if n>=0 else A(100))*alpha*pi/4
    pr(f'{k} {l} {n} spinless density transverse spatial',s,s*D/I,s*F,s*2)
    assert ((s*F>1) if n>=0 else (s*F<1))
K=A(100)
low=alpha*W*(pi/4*(F-2/A(12)-6*electron/K)-A(33).sqrt()/K)
assert low>1
pr('finite window low momentum/MP high/MP trial ratio lower',K/MP,K*A(12).exp()/MP,low)
for z in [1,4,16,64,256]:
    r=A(z)
    c=(r-1)/(r+1);th=pi-2*(1/r.sqrt()).atan()
    J=(pi*pi-th*th)/2
    B=(1+r)/2*(1+th*th.sin()+th.cos()-c*J)
    factor=(2*J-(D-B)/r)/I
    ratio=pi*W*alpha/4*factor
    if z==4: assert factor<A(".918")
    assert ratio>1 or ratio<1
    pr('taper '+str(z)+' factor, ratio',factor,ratio)
U=A(9)/4
for P in (1,2,3):
    d=A(4*P*P)/25
    # For reciprocal velocities in units c, Ward invariance exact
    lam=1+d
    base=(1+d*8/17)/lam
    spread=base*A(1).union(1+lam*U*L)
    assert spread<A('.99')
    pr('lab '+str(P)+' R lower and upper',base,base*(1+lam*U*L))
assert Wk<90 and F<A("1.703") and pi<A("3.141593") and pi>3
loss=(alpha/2)**2*(6+12*(electron/MP)**2)
assert loss<A('.00008')
pr('projected trial relative loss ceiling',loss)
assert 30*(alpha/2)**2<A('.0004')
pr('uncut zeta4 trial loss ceiling',30*(alpha/2)**2)
