"""Upper bound on projected power, conditional on cold initial populations, no monoenergetic closure."""
from flint import arb as R
from flint import arb_mat as M, acb
def power(U,cells,N,tags,om,vac):
    def f(t,analytic):
        return 1/(1+om*((1+t)**3-1)).sqrt(analytic=analytic)
    delta=R(0)
    dm={};dh={}
    for i in reversed(range(len(cells))):
        b,h=cells[i]
        base=(om*b+vac).sqrt()
        E=(om*b+vac+U[i]).sqrt()
        diff=-U[i]/(E*base*(base+E))
        delta+=diff*h*b.root(3)
        if i%N==0:dm[i//N]=delta;dh[i//N]=diff
    D0=[acb.integral(f,0,z).real for z in tags]
    H0=[f(acb(z),False).real for z in tags]
    y=[];dy=[]
    for l in open('desi_mean.txt'):
        if l.startswith('#'):continue
        t,v,kind=l.split()
        i=min(range(7),key=lambda i:abs(float(tags[i])-float(t)))
        assert tags[i].overlaps(R(t))
        b=D0[i];e=H0[i];r=dm[i];s=dh[i]
        if kind=='DV_over_rs':
            u=(b*b*e*tags[i]).root(3);w=((b+r)**2*(e+s)*tags[i]).root(3)-u
        else:u,w=(b,r) if kind=='DM_over_rs' else (e,s)
        y.append([u]);dy.append([w])
    Q=M([[R(s) for s in l.split()] for l in open('desi_cov.txt')]).inv()
    b=M(y);d=M(dy)
    def dot(a,b):return (a.transpose()*Q*b)[0,0]
    c=dot(b,d).mid()/dot(b,b)
    e=(d-b*c)*30
    # Upper bound on optimal residual by one admissible calibration
    top=dot(e,e).upper().sqrt()
    limit=((R("1.644854")-top)/R(2).sqrt()).erfc()/2
    assert top<R("2.056") and limit<R(".66")
    print("kinetic projection norm upper, power upper",top.str(6),limit.str(6))
