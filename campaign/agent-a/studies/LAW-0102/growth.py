"""Physical momentum bins feed both the background and the linear growth comparison."""
from flux import Universe,h0,rb,rr,T0,ai
from thermal import B,m,g
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
import numpy as np

class Cell(Universe):
    def __init__(self,R):
        self.R=R;self.D=0
        rows=np.loadtxt('bins.csv',delimiter=',',skiprows=1)
        _,q,d,c=rows[rows[:,0]==R].T
        self.p=q*T0*(3.91/g)**(1/3)
        self.w=(d+c)*B['yield_factor']/h0**2
        self.dust=rb+sum(self.w)*m
    def ex(self,a,l):
        rho,tr=self.stress(a)
        return np.sqrt(rho+l),-(4*rho-tr)/(2*(rho+l))
    def one(self,l):
        def vol(A,p):
            return quad(lambda z:np.exp(p*z)/self.ex(np.exp(z),l)[0],np.log(ai),np.log(A),epsabs=1e-11)[0]
        A=brentq(lambda a:vol(a,3)-.25,.2,2)
        return A,vol(A,0)
    def grow(self,l):
        a0=.02;stop=.8
        def eq(z,y):
            a=np.exp(z)
            E,d=self.ex(a,l)
            return [y[1],1.5*self.dust*y[0]/(a**3*E*E)-(2+d)*y[1],1/E,1/(a*E)]
        z=solve_ivp(eq,(np.log(a0),np.log(stop)),[a0,a0,0.,0.],rtol=1e-11,atol=1e-13,method='DOP853',dense_output=True)
        D,F,age,light=z.y[:,-1]
        def gr(a,y):
            E=np.sqrt(self.dust/a**3+rr/a**4+l)
            return [y[1]/(a**3*E),1.5*self.dust*y[0]/(a*a*E),1/(a*E),1/(a*a*E)]
        H0=np.sqrt(self.dust/a0**3+rr/a0**4+l)
        u=solve_ivp(gr,(a0,stop),[a0,a0**3*H0,0.,0.],rtol=1e-11,atol=1e-14,max_step=.005)
        test=u.y[:,-1].copy()
        test[1]/=stop**2*np.sqrt(self.dust/stop**3+rr/stop**4+l)
        err=max(abs(z.y[:,-1]/test-1))
        assert z.success and u.success and err<1e-6
        q=self.p/a0
        rms=np.sqrt((self.w@(q*q/(q*q+m*m)))/sum(self.w))
        # Dimensionless pressure estimate k v/(aH), using k=0.1/Mpc.
        ratio=.1*299792.458*rms/(a0*100*h0*self.ex(a0,l)[0])
        print('growth check',self.R,'rms velocity/c, pressure ratio, max GR mismatch',rms,ratio,err)
        path=np.linspace(.02,.8,120)
        vals=z.sol(np.log(path))
        return [D,F/D,D/stop,age,light,err],np.c_[path,vals.T]
if __name__=='__main__':
    # The same dust equation with radiation and constant turned off.
    z=solve_ivp(lambda t,y:[y[1],1.5*y[0]-.5*y[1]],(0,np.log(40)),[.02,.02],rtol=1e-11,atol=1e-14)
    assert max(abs(z.y[:,-1]-.8))<1e-9
    rows=[];series=[]
    for R in [40,80,200,500]:
        u=Cell(R)
        low,_=u.boundary(.25,1,72)
        b,res=u.boundary(.25,1,144)
        assert max(abs(res))<1e-8 and max(abs(low-b))<1e-8
        if R==40:common=b[1]
        for branch,l in [(2,b[1]),(1,common)]:
            end,age=u.one(l)
            if branch==2:assert max(abs(end-b[0]),abs(age-b[4]))<1e-8
            assert end>=.8
            x,path=u.grow(l)
            rows.append([R,branch,u.dust,l,end,age,*x])
            series.extend(np.c_[path[:,0]*0+R,path[:,0]*0+branch,path])
            print('branch, source, constant, end, age, D,f,D/a,delta time, null range',branch,R,l,end,age,*x[:-1])
    np.savetxt('growth.csv',rows,fmt='%.13g',delimiter=',',comments='',header='R,constraints,Omega_m,Lambda_eff,A,age,D,f,D_over_a,clock,light,GR_error')
    np.savetxt('series.csv',series,fmt='%.10g',delimiter=',',comments='',header='R,constraints,a,D,dD_dln_a,clock,light')
