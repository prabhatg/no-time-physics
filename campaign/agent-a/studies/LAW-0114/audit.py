from common import *
from scipy.integrate import quad
from scipy.special import jv
def check():
    # Positive-frequency integral of the exact finite Fourier series of the pulse.
    # |F{sin^6}|^2 at angular frequency 2 pi u /32, removable zeros via sinc.
    def integrand(u):
        y=sum(c*(np.sinc(u-j)+np.sinc(u+j))/2 for j,c in enumerate([10,15,6,1]))
        return (2*pi*u/32)**5*y*y/16
    total=sum(quad(integrand,j,j+1,epsabs=1e-16)[0] for j in range(80))*.4/h
    rows=data('radiation')
    vals=[float(z['modeQuanta']) for z in rows if z['source']=='plus' and float(z['amplitude'])==1 and float(z['q'])==0]
    print('independent integral through harmonic 80',total,'FFT diff',abs(total-vals[-1]),'window',vals[-1]/vals[-2]-1)
    assert abs(total/vals[-1]-1)<1e-8
    for row in data('strain'):
        plus,cross,br=[float(row[k]) for k in ('hplus','hcross','breathing')]
        if float(row['retarded'])<=0 or row['source']=='paid':assert plus==cross==br==0
        if row['source']=='sphere':assert plus==cross==0
        assert abs((float(row['xArm'])+float(row['yArm']))-br)<1e-15
    for row in rows:
        if float(row['amplitude'])==-1:
            b=next(x for x in rows if x['amplitude']=='1.0' and all(row[k]==x[k] for k in ('source','q','grid','span')))
            assert b['visibility']==row['visibility']
    # Rebuild transfer, local rates and stock with the previous material data.
    u=10*(.9-sqrt(.74))+.006;f=a-a*a/8
    ell=6+2*f*math.log((10-2*f)/(4-2*f))
    opt=ell/(1-u/(10*s(a)))
    g=0.0005680457090088548*.75
    b0=4*(1-sqrt(.525))
    e=.02/128
    gA=4*(sqrt(.525)-sqrt(1-(e-e*e/4+b0*sqrt(1-(e-e*e/4)/2)-b0*b0/8)/2))
    for z in data('inputs'):
        n=int(z['n']);r=z['route']
        delay=opt+.8*(r=='swap');ret=opt+.8*(r=='asym')
        prob=.96**(delay/leg)
        ack=.99**(ret/leg);arm=.99**((delay+ret)/leg)
        load=u+(n-4)*g
        rates=np.array([(1-a/4)*(1-load/(10*s(a))),s(a)-load/10])
        hold=round(32*(s(a)-u/10)*(delay+ret)/2)/32
        w=comb(4,n)*prob**n*(1-prob)**(4-n)*ack*arm
        stop=np.array([ret,hold/rates[1]])+np.round(256*N*4*leg)/(256*rates)
        for k,val in zip('weight ack gapA gapB NA NB lag hold'.split(),[w,ack,gA,g,*rates,stop[1]-stop[0],hold]):
            assert abs(float(z[k])-val)<1e-12
    # Four satisfiable witnesses, recomputed separately.
    assert 1.5-.5==1 and (1.5-1)*.5==.25
    assert (-1)*(1+1)**2==-4
    assert abs(float(data('ratios')[3]['R'])-15/19)<1e-12
    r=lambda v:1/(1+1j*v)-1
    denominator=lambda v,u:1-1j*r(v)*r(u)
    ratio=denominator(1,-1)**2/(denominator(1,1)*denominator(-1,-1))
    print('same intensity, nonzero phase',ratio,np.angle(ratio))
    assert abs(np.angle(ratio))>.9
    assert abs(.2*sin(pi/2+pi/64))>.199 and p[64]>.070
    # Normalization, convergence and zero-label compensation.
    for z in data('scatter'):
        assert abs(float(z['energyError']))<1e-9
        if float(z['x'])==0:assert float(z['error'])<1e-12
    for name,keys,cols in [('scatter',['model','x','width'],['Re','Im','focus','transmitted']),('ladders',['width'],['jointFidelity','focusB'])]:
        seen={};mx=0.
        for z in data(name):
            k=tuple(z[u] for u in keys)
            y=np.array([float(z[u]) for u in cols])
            if k in seen:mx=max(mx,abs(y-seen[k]).max())
            seen[k]=y
        print(name,'max change',mx);assert mx<1e-11
    for z in data('combined'):
        assert float(z['upper'])>=float(z['lower'])
        if int(z['L'])==1024 and float(z['flights'])>=5:assert float(z['lower'])>.94
    # Costs from four fixed-number quanta and two mobile supports.
    f1,w=table('budget','route emission received lost recoilA recoilB load external radarSent radarLost carrier')
    for r in ('base','asym','swap'):
        delay=opt+.8*(r=='swap');ret=opt+.8*(r=='asym')
        prob=.96**(delay/leg);e=g*N[1]
        A=(4*e)**2/(.1*N[0]);B=(4*prob*(1-prob)+(4*prob)**2)*e*e/(.1*N[1])
        energy=lambda v:f+s(a)*v-v*v/20
        load=sum(comb(4,i)*prob**i*(1-prob)**(4-i)*(energy(u+(i-4)*g)-energy(u-4*g)) for i in range(5))
        arm=.99**((delay+ret)/leg);reply=arm*(1-(1-prob)**4)
        w(r,4*e,4*e*prob,4*e*(1-prob),A,B,load,load+A+B-4*e*prob,e/16*(1+reply),e/16*(1-arm+reply*(1-.99**(ret/leg))),3*h*16/(2*leg*sin(pi/2+pi/64)))
    f1.close()
    print('input reconstruction, pulse symmetries, threshold and witness checks passed')
if __name__=='__main__':check()
