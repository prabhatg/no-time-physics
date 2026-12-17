from flint import arb as A,ctx
import z3 as z
a,b,c,d,g,k,x,y,r,l,v,p,h,n=z.Reals('a b c d g k x y r l v p h n')
def check(tag,result,*args):
    s=z.Solver()
    s.add(*args)
    assert s.check()==result
    print(tag,result)
check('opposite_IB',z.sat,x==.006594513513513514,g==1.27,b==2,d==-2,-g*a+b*x==-.45,-g*c+d*x==-.45,10*a*a>11*c*c)
check('counterterm_paired',z.unsat,x>0,g>0,b==d,-g*a+b*x==-g*c+d*x,a!=c)
check('second_mass',z.unsat,x<y,g>0,-g*a+b*x==-g*c+d*x,-g*a+b*y==-g*c+d*y,z.Or(a!=c,b!=d))
check('pion_projection',z.unsat,x+y+r==0,k>0,(a*x+k)**2+(a*y+k)**2+(a*r+k)**2<3*k*k)
check('LOzero',z.sat,a==0,b>0,x>0,b*b*x*x>0)
check('time_or_gap',z.sat,v==105/100,r*v==1,r<1)
check('mass_split',z.unsat,l>0,d>0,x>0,l*d*x==0)
check('B_attractive',z.unsat,x>=.35,3*x<1)
check('abs_monotone_low',z.sat,x<=.419,x>=.300,3*x<1)
check('abs_monotone_high',z.sat,x<=.419,x>=.300,3*x>1)
check('one_sector',z.sat,x>=1.50,x<=1.5402,x==1.51152)
check('strongest_interval',z.unsat,x>=1.582,x<=1.58164)
check('duration_rescaled',z.unsat,x!=0,r!=0,g!=0,p*r==x*(g*r),p!=x*g)
for ctx.prec in [128,192]:
    def out(tag,*args):print(ctx.prec,tag,*(a.str(10) for a in args))
    M=A('2.435e18')
    f=(M*A('.938272')).sqrt()
    eps=f/M/A(6).sqrt()
    ng=A('.938272')/(M*A(6).sqrt())*A('.02')*A('.939565')/f*A('36.999123e-6')**2
    out('R,PSI_m2,gap',-A('.45')/eps,ng,A('8.3e-28')/ng)
    out('timeFraction,gap_m',A('1.1').sqrt()-1,A('36.999123e-6')*A('1.1').log()/2)
    z=A('.48')
    I=(1-z)/(1+z)
    m=A('.137')
    F=A('.086')
    for e in [A('.00218'),A('.00279'),A('.00340')]:
        S=2*e*m**4*I**2/F**2
        B=8*z/(1+z)**2*I*e*m**2/F**2
        out('ell7,B,DeltaM2_MeV2,linearized_dM_MeV',e,B,S*10**6,S*500/m)
        assert (B-4*z/(1+z)**2*S/(I*m**2)).contains(0)
    G=A('1.27')
    X=I*m**2
    u=(A('.45')+2*X)/G
    v=(A('.45')-2*X)/G
    out('Dplus,Dminus,ratio,second_mass_split',u,v,(u/v)**2,4*X)
    assert (u/v)**2>A('1.12')
    # Eqs 70-71, reduced to isovector corrections on top of illustrative LO.
    W=(G*I+A('.010')-A('.45'))/(G+A('.030'))
    out('u-v_from_rounded_NNLO,D_corrected,LO_source_ratio',W,I-W,((I-W)*G/A('.45'))**2)
