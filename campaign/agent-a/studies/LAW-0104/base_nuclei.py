"""Reduced BBN network using historical molar rate fits."""
from rates import evolve
from scipy.interpolate import CubicSpline
from scipy.integrate import solve_ivp
import numpy as np,csv
A=np.array([1,1,2,3,3,4])
Z=np.array([0,1,1,1,2,2])
bind=np.array([0.,0.,2.22457,8.4818,7.7180,28.2957])
g=np.array([2,2,3,2,2,1])
mass=939.565*(A-Z)+938.272*Z-bind
# n p D T He3 He4. index 6 means a photon bath with unit activity.
left=np.array([[0,1],[2,1],[2,2],[2,2],[3,2],[4,0],[4,2]])
right=np.array([[2,6],[4,6],[4,0],[3,1],[5,0],[3,1],[5,1]])
S=np.array([np.bincount(r,minlength=7)-np.bincount(l,minlength=7) for l,r in zip(left,right)])[:,:6]
assert np.all(S@A==0) and np.all(S@Z==0)
def rates(T,dd):
    t=T/.08617333
    x=t**(1/3)
    a=np.sqrt(t)
    def gam(b,*p):return np.exp(-b/x)/x**2*np.polynomial.polynomial.polyval(x,p)
    return np.array([
    4.742e4*np.polynomial.polynomial.polyval(a,[1,-.850,.490,-.0962,.00847,-.00028]),
    2.65e3*gam(3.720,1,.112,1.99,1.56,.162,.324),
    dd*3.95e8*gam(4.259,1,.098,.765,.525,.00961,.0167),
    dd*4.17e8*gam(4.258,1,.098,.518,.355,-.010,-.018),
    1.063e11*gam(4.559,1,.092,-.375,-.242,33.82,55.42)*np.exp(-(t/.0754)**2)+8.047e8/x**2*np.exp(-.4857/t),
    7.21e8*(1-.508*a+.228*t),
    5.021e10*gam(7.144,1,.058,.603,.245,6.97,7.19)*np.exp(-(t/.270)**2)+5.212e8/a*np.exp(-1.762/t)])
def network(row,eta,dd,n):
    table,xn=evolve(row,n)
    x=np.linspace(0,np.log(16.),n*5+1)
    t=.16*np.exp(-x)
    age,v,a,b=np.array([table(T) for T in t]).T
    nb=eta*.24358766*(v*(11/4)**(1/3))**3
    log_ab=np.log(g[:,None]*(mass[:,None]*t/(2*np.pi))**1.5/nb)+bind[:,None]/t
    reverse=-(S@log_ab)
    fw=rates(t,dd)*nb/(1.973269804e-11**3*6.02214076e23)
    fw[2:4]/=2
    interpolant=CubicSpline(x,np.vstack([age,a,b,np.log(fw),reverse]),axis=1)
    def f(z,y):
        w=interpolant(z)
        Y=np.append(y,1.)
        net=(Y[left[:,0]]*Y[left[:,1]]-np.exp(w[10:])*Y[right[:,0]]*Y[right[:,1]])*np.exp(w[3:10])
        r=S.T@net
        d=w[1]*y[0]-w[2]*y[1]
        r[0]-=d;r[1]+=d
        return w[0]*r
    sol=solve_ivp(f,(0,x[-1]),[xn,1-xn,0,0,0,0],method='Radau',rtol=2e-8 if n==48 else 2e-9,atol=1e-15,dense_output=True)
    assert sol.success,sol.message
    err=max(abs(A@sol.y-1))
    assert err<1e-7
    y=sol.y[:,-1]
    if n==96:
        for u in np.linspace(0,x[-1],81):series.writerow([name,.16*np.exp(-u),*sol.sol(u)])
    return np.array([4*y[5],y[2]/y[1],y[3]/y[1],y[4]/y[1],err,sol.y.min()])
with open('nuclei.csv','w') as file,open('abundances.csv','w') as gfile:
    result=csv.writer(file,lineterminator='\n')
    result.writerow('case,eta,dd,n,Y4,D_H,T_H,He3_H,drift,minimum'.split(','))
    series=csv.writer(gfile,lineterminator='\n')
    series.writerow('case,MeV,n,p,D,T,He3,He4'.split(','))
    rows={r['case']:r for r in csv.DictReader(open('cosmos.csv'))}
    for name in ['hot','retune','decay','fixed_early','dd_down','dd_up']:
        eta=6.1e-10
        if name=='fixed_early':eta/=float(rows['decay']['D'])
        dd={'dd_down':.9,'dd_up':1.1}.get(name,1)
        for n in [48,96]:
            vals=network(rows.get(name,rows['decay']),eta,dd,n)
            result.writerow([name,eta,dd,n,*vals])
            if n==48:ref=vals
            else:print(name,vals,'change Y4, relative D/H',vals[0]-ref[0],vals[1]/ref[1]-1,flush=True)
