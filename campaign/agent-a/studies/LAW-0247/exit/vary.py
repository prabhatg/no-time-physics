"""Sensitivity, challenge the exit and compare a common final density."""
from gate import np,sweep,cuts,out,ndtr
from scipy.special import expit
def compact(x,r,w):
    z=np.clip(x/(3*w),-1.,1.)
    return (r*(.5-35/32*(z-z**3+.6*z**5-z**7/7)),
            r*35/32*(1-z**2)**3/(3*w))
def logistic(x,r,w):
    a=np.pi/(w*np.sqrt(3))
    return r*expit(-x*a),r*a*expit(-x*a)*expit(x*a)
def printrow(label,row):
    out(label,*row[:5],row[7],np.sqrt(row[10]),row[14],row[15],row[18])
base=np.array([.1,.4,10.])
std=np.array([base*np.exp(i*s) for i in np.eye(3) for s in (-.001,-.0005,.0005,.001)])
scan=np.array([[.1,.4,w] for w in np.arange(7.,15.125,.25)])
comb=sweep(np.vstack([std,scan]),.15,begin=-130.)
out('type u gamma sigma Tmax hmax d170 amp170 N140 d140 R')
for row in comb: printrow('profile',row)
good=cuts(comb[len(std):])[1]
out('width_samples',*scan[good,2])
for j in (0,1):
    data=comb[:12].reshape(3,4,-1)
    den=.002/(1+j)
    E=(np.log(data[:,-1-j,18])-np.log(data[:,j,18]))/den
    N=(data[:,-1-j,14]-data[:,j,14])/den
    t=1966.10208*np.sqrt(.4)
    out('step_logR_partial_u_g_sigma',den/2,*E)
    out('step_N_partial_u_g_sigma',den/2,*N)
    out('width_temperature_and_Fisher',t,(2*E[1]/t/.01)**2)
for name,gate in [('compact',compact),('logistic',logistic)]:
    for row in sweep(scan,.20,gate):printrow(name,row)
eps=np.r_[0.,np.logspace(-8,-3,11)]
def pulse(x,r,w):
    residual=r*eps
    return ((r-residual)*ndtr(-x/w)+residual*ndtr(30-x),
            ((r-residual)*np.exp(-.5*(x/w)**2)/w+residual*np.exp(-.5*(x-30)**2))/np.sqrt(2*np.pi))
for e,row in zip(eps,sweep(np.tile(base,(len(eps),1)),.15,pulse,begin=-130.)):
    printrow('pulse_%.9g'%e,row)
for start in [-60.,-100.]:
    offsets=np.array([[0,1,-1,0,0],[0,0,0,1,-1]])*1e-5
    for i,row in enumerate(sweep(np.tile(base,(5,1)),.15,offset=offsets,begin=start)):
        printrow('offset_%g_%d'%(start,i),row)
out('single_source_beta',*(E*E/(E*E+N*N)))
out('delta_logp_for_As',*(np.sqrt(2.1e-9)/abs(N)))
