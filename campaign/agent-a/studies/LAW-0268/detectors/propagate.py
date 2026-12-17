"""Transfer a tensor spectrum without assuming the scalar instability is the tensor peak."""
from flint import arb as A,ctx
from pathlib import Path
ctx.prec=190
pi=A.pi(); m=A('9059.32'); M=A('2.435e18'); G=A('1555848.307')
hbar=A('6.582119569e-25'); H100=A(100000)/A('3.0856775814913673e22')
T0=A('2.72548')*A('8.617333262e-14'); gs0=A('3.91')
ref=A('106.75'); year=A(31557600)
rhoc=3*(M*hbar*H100)**2
phot=pi**2*T0**4/(15*rhoc)
def display(name,*vs):
    print(name,*[A(v).str(10) for v in vs])
def close(a,b):
    assert abs(a-b)<A('1e-32')*abs(b)
def scale(e,R=1,w=0,p=1,D=1,g=ref,s=ref):
    e,R,w,p,D,g,s=map(A,(e,R,w,p,D,g,s))
    T=G*(30*e*p/(pi**2*g*R)).root(4)
    N=R.log()/(3*(1+w))
    z=(-N).exp()*T0/T*(gs0/(s*D)).root(3)
    f=m*z/(2*pi*hbar)
    omega=G**4*z**4/rhoc
    shift=R.log()/4-N
    cross=phot*g/(2*e*p)*(gs0/(s*D)).root(3)**4*(4*shift).exp()
    close(omega,cross)
    return T,z,f,omega,shift
def detection(f,omega):
    hc=(3*omega/2).sqrt()*H100/(pi*f)
    S=hc/f.sqrt()
    close(2*pi*pi*f**3*S*S/(3*H100**2),omega)
    def noise(T,B,rb,snr):
        return S*(2*T*B).root(4)*(A(rb)/snr).sqrt()
    return hc,S,noise(year,A(2000),1,5),noise(year,f/100000,1,5)
def output(label,q,B,e,width=1,R=1,w=0):
    T,z,F,O,_=scale(e,R=R,w=w)
    f=F*A(q)
    omega=O*A(B)/A(width)
    display(label,f,omega,*detection(f,omega))
def table():
    display('T0GeV rhoCritical_h2 OmegaGamma_h2 hc_prefactor',T0,rhoc,phot,(A(3)/2).sqrt()*H100/pi)
    print('e R w p D g s | T_rad GeV a*/a0 Hz/q Oh2_per_emitted_unit dN')
    for e in (1,'.5'):
        for R,w,p,D,g,s in [(1,0,1,1,ref,ref),(3,0,1,1,ref,ref),(10**8,0,1,1,ref,ref),
                               (10**8,A(1)/3,1,1,ref,ref),(10**8,1,1,1,ref,ref),
                               (1,0,'.5',1,ref,ref),(1,0,1,2,ref,ref),(1,0,1,1,190,190)]:
            u=scale(e,R,w,p,D,g,s)
            display('history',e,R,w,p,D,g,s,*u)
            a=scale(e)
            close(u[3]/a[3],(u[2]/a[2])**4)
        u=scale(e);display('scalar_comparator_q.35_Hz',e,u[2]*A('.35'))
    for q in ('.35',1):
        print('illustrative q',q,'e=.5 B=1e-20 per log | Hz Oh2 hc ASD noise_2kHz noise_Q1e5')
        output('prompt',q,'1e-20','.5')
        output('matterR3',q,'1e-20','.5',R=3)
        output('matterR1e8',q,'1e-20','.5',R=10**8)
    # Typical angular expansion rate and measurement identities
    display('H*/m q=.35 over H*',H:=(A('.5')/3).sqrt()*G**2/M/m,A('.35')/H)
    display('relative freq uncertainty CMB and entropy',A('.00057')/A('2.72548'),(A('3.931')/gs0).root(3)-1)
    # A shared redshift cannot resolve these histories.
    p=scale('.5',R=16,w=0)
    r=scale('.5',D=2)
    close(p[2],r[2]);close(p[3],r[3])
    display('degenerate R=16 w=0 versus D=2',p[2],p[3])
    # Multiple phases, R1=16 matter and R2=16 stiff.
    stiff=scale('.5',R=16,w=1)
    assert abs(p[-1]+stiff[-1])<A('1e-40')
    print('opposite shifts agree')

def audit():
    tt=512*(G**2/(m*M))**2
    tt2=16*A('.938272')/M
    assert abs(tt/tt2-1)<A('2e-7')
    display('tensor_prefactors',tt,tt2,tt/tt2-1)
    # Test the two boundaries of a constant stress with and without smoothing.
    E=2*(31*pi/2).sin()**2
    close(E,2)
    for n in (9,10):
        x=n*pi/2
        ratio=(x.sin()/x)**2
        if n==10:assert abs(ratio)<A('1e-40')
        display('width_in_pi abrupt smoothed ratio',n,E,E*ratio,ratio)
    # Zero stress or a plane wave longitudinal gradient has zero projected power.
    # Polarization sum versus explicit projector for integer k=(3,4,0), |k|=5.
    u=(3,4,0)
    a=(-4,3,0)
    b=(0,0,5)
    def dot(x,y):return sum(i*j for i,j in zip(x,y))
    def norm(x,y):
        # TT power of x⊗x+y⊗y, multiplied by 2*5^4
        plus=sum(dot(z,a)**2-dot(z,b)**2 for z in (x,y))
        cross=sum(2*dot(z,a)*dot(z,b) for z in (x,y))
        def transverse(p,q):return 25*dot(p,q)-dot(p,u)*dot(q,u)
        direct=2*sum(transverse(p,q)**2 for p in (x,y) for q in (x,y))
        direct-=sum(transverse(z,z) for z in (x,y))**2
        assert plus**2+cross**2==direct
        return direct
    assert norm(u,u)==norm(a,b)==0
    assert norm(a,u)==25**4
    assert norm((1,3,5),(7,11,13))>0
    print('TT longitudinal, isotropic-transverse and nonzero controls passed')
    f=A('1e8')
    def measure(width,transfer):
        _,S,noise,_=detection(f,A('1e-25')/width)
        return S,noise*A(transfer).sqrt()
    s,n=measure(1,1)
    s1,n1=measure(A(1)/4,A(1)/5)
    close(s1,2*s)
    close(n1,2*n/A(5).sqrt())
    display('narrower_bin_ASD_ratio imperfect_detector_target_ratio',s1/s,n1/n)
    print('self-checks passed')

def lattice(path):
    # spectrum.py uses exact equal widths of .25 in log momentum.
    text=path.read_text().splitlines()
    assert text[0].split()==['#','lo','hi','count','taper20','taper40','abrupt']
    bins=[]
    for line in text[1:]:
        lo,hi,n,*powers=map(A,line.split())
        assert abs((hi/lo).log()-A('.25'))<A('1e-6')
        assert len(powers)==3 and min(powers)>=0
        if n>0:bins.append((lo,hi,n,powers))
    groups={'1':('fall','half','resolve','launch'),'.5':('base','step','fine','box','seed')}
    e,=[key for key,tags in groups.items() if path.stem in tags]
    _,_,F,O,_=scale(e)
    common=[x for x in bins if x[0]>A('.286') and x[1]<A('1.285')]
    assert len(common)==6
    display(path.stem+'_e_commonQlo_Qhi_flo_fhi_integralOh2',e,common[0][0],common[-1][1],F*common[0][0],F*common[-1][1],O*sum(x[3][0] for x in common))
    for i,win in enumerate(['taper20','taper40','abrupt']):
        lo,hi,n,powers=max(bins,key=lambda row:row[3][i])
        total=sum(row[3][i] for row in bins)
        display(path.stem+'_'+win+'_qlo_qhi_modes_peakBin_sumBins_integratedOh2',lo,hi,n,powers[i],total,total*O)
        q=(lo*hi).sqrt()
        output('peak_Hz_Oh2_hc_ASD_noise2kHz_noiseQ1e5',q,powers[i],e,'.25')
        if i==0:
            display('low_high_Hz',lo*F,hi*F)
            output('matterR3',q,powers[i],e,'.25',R=3)
            output('matterR1e8',q,powers[i],e,'.25',R=10**8)
            # Illustrative comparison at precisely 100 MHz, under interpolation.
            near=[row for row in bins if row[0]*F<=10**8<row[1]*F]
            if near:
                x=near[0]
                omega=4*O*x[3][i]
                display('100MHz_modes_Oh2_hc_ASD_noise2kHz_noiseQ1e5_limitRatio',x[2],omega,*detection(A('1e8'),omega),A('6e25')/omega)
if __name__=='__main__':
    import sys
    if len(sys.argv)==1:
        table()
        audit()
    for p in sys.argv[1:]:lattice(Path(p))
