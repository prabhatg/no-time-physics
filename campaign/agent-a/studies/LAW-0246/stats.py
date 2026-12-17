"""Numerical conditioning under explicitly hypothetical measures."""
from thermal import *
def section(m):
    R=Response(model,m)
    H=History()
    r,F,p,v,k,s=R.i
    y=F+p
    e,f,_=H.at(xmax)
    rh=e*R.unit*1e16
    ratio=((4*e-f)/(4*e0-f0))*(1e4/170)**3
    # Independent area computation by mapped boundary polygon.
    for n in [128,512]:
        theta=np.arange(n)*2*np.pi/n
        a=.1*k
        Y=y
        for j in range(5):Y=y+a*np.cos(theta)*(1+Y)**.25
        V=v+a*np.sin(theta)*(1+Y)**.75
        Y,V=move(R,H,np.c_[np.array([Y,V]),[y,v]],True)
        h=hub(rh,Y,V)
        dx=Y[:-1]-Y[-1]
        dy=h[:-1]-h[-1]
        dv=V[:-1]-V[-1]
        area=abs(dx@np.roll(dy,1)-dy@np.roll(dx,1))/2
        # local ellipse, determinant for (Y,V) -> (Y,h)
        phi=1+y
        deriv=(1-v/np.sqrt(v*v+phi*(4*r+y*y)))/(2*phi)
        pred=np.pi*a*a*phi*deriv*ratio
        assert max(abs(Y))<.01 and max(abs(h-np.sqrt(rh)))<.2
        assert abs(area/pred-1)<.001
        out('m n centerY V h widths_Y_V_h area local prior',m,n,Y[-1],V[-1],h[-1],max(abs(dx)),max(abs(dv)),max(abs(dy)),area,*pred,area/.008)
    for step in [.001,.0005]:
        c=np.vstack([[0,0],step*np.eye(2),-step*np.eye(2)])
        values=screen(R,History(c),step=.012)[2:4]
        J=(np.log(values[:,1:3])-np.log(values[:,3:]))/(2*step)
        out('step Jacobian lnA lnCold rowmajor',step,*J.ravel())
        for corr in [-.9,0,.9]:
            K=J@np.array([[1,corr],[corr,1]])@J.T
            out('corr local cov diag cross epsilon_scale_1pc',corr,K[0,0],K[1,1],K[0,1],.01/K[1,1]**.5)
    # Nonlinear cubature: a specified discrete prior, equiprobable signs.
    for scale in [.01,1.]:
        C=scale*np.array([[1,1],[1,-1],[-1,1],[-1,-1]])
        values=screen(R,History(C),step=.012)[2:4]
        out('prior_scale means std min max',scale,*values.mean(1),*values.std(1),*values[1,[np.argmin(values[1]),np.argmax(values[1])]])
if __name__=='__main__':
    for m in [mfit,20.]:section(m)
