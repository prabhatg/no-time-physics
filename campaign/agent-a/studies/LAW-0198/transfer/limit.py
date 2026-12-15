from flint import arb as R, ctx
ctx.prec=512
pi=R.pi()
t=pi/8
# Analytic strip constants
assert 2-R(1).cosh()>R('.45')
assert 3*(2+(pi/4).cosh())/R('.45')+2<25
assert R(4).sinh()>25
assert 16+pi*pi<36
last=1
for W in (8,16,32,64):
    L=48*W
    a=2*pi/W
    M=3*(2+a.cosh())
    re=im=R(0)
    for j in range(L):
        p=2*pi*j/L
        w=(M/(2+p.cos())-2).acosh()/a
        scale=(p*W).cos()/(2*L*w)
        s,c=(w*t).sin_cos()
        re+=scale*c
        im-=scale*s
    response=4*re*im
    bd=2*t*(-5*R(W)/8).exp()/(1-R(-L).exp())
    print('W',W,'response',response.str(12),'upper on magnitude',bd.str(12))
    assert 0<abs(response)<bd
    assert abs(response)<last
    last=abs(response)
