from common import *
RULES=[('joint','separable'),('joint','discard_misses'),('joint','separable'),('joint','discard_misses'),('local_bound','fixed_visibility')]
def run(i,rule):
    if i==4:
        # Fixed success probabilities for an ideal unbiased CHSH game;
        # flag deviations beyond 1.96 plug-in observational standard errors.
        measured=196/245
        guess=.75 if rule=='local_bound' else .5+.86*math.sqrt(2)/4
        yield 'Delft-2015','win_fraction',measured if rule=='observe' else guess,1.96*math.sqrt(measured*(1-measured)/245)
        return
    x=np.array([[0.,1.],[1.,0.]]);z=np.diag([1.,-1.]);I=np.eye(2)
    bell=np.array([0.,1.,-1.,0.])/math.sqrt(2)
    for visibility,eta in product((.65,.94),(0.65,.9,1.)):
        rho=visibility*np.outer(bell,bell)+(1-visibility)*np.eye(4)/4
        values=[];coinc=[]
        for a,b in product((0.,math.pi/2),(math.pi/4,-math.pi/4)):
            if rule=='observe':
                A=z*math.cos(a)+x*math.sin(a);B=z*math.cos(b)+x*math.sin(b)
                # On no click record +1. Efficiencies are independent of
                # basis and local outcome; expectation includes every trial.
                full=np.trace(rho@np.kron(eta*A+(1-eta)*I,eta*B+(1-eta)*I)).real
                detected=np.trace(rho@np.kron(A,B)).real
            else:
                detected=-visibility*(math.cos(a)*math.cos(b) if rule=='separable' else math.cos(a-b))
                full=detected if rule=='discard_misses' else eta**2*detected+(1-eta)**2
            values.append(full);coinc.append(detected)
        S=abs(values[0]+values[1]+values[2]-values[3])
        vals=[{'XXlike_correlation':values[2],'ZZlike_correlation':values[0]},
              {'all_trial_CHSH':S},{'conditional_CHSH':abs(coinc[0]+coinc[1]+coinc[2]-coinc[3])},
              {'double_detection_probability':1 if rule=='discard_misses' else eta**2}][i]
        yield from yield_values(name(visibility,eta),vals)
