# Agent B independent rebuild of the LAW-0233 boundaries from the formulas stated in scalar.md
# (own background solver; no code from the study).
import mpmath as mp
mp.mp.dps=40
p=mp.mpf('0.0086543123993'); r=1-2*p; c=p/r
def bg(yR,k,guess):
    # fixed ratio k=e_L/e_R ; unknown yL
    def g(yL):
        x=c*((yL**3-1)+(yR**3-1))
        return yL**2*(x-3*yL+3*yL**2)-k*yR**2*(x-3*yR+3*yR**2)
    yL=mp.findroot(g,guess)
    x=c*((yL**3-1)+(yR**3-1))
    ys=[yL,yR]; e=[p*y**2*(x-3*y+3*y*y) for y in ys]
    J=mp.matrix([[1,-c*3*yL**2,-c*3*yR**2],
                 [1,-(-2*e[0]*yL**-3/p+3-6*yL),0],
                 [1,0,-(-2*e[1]*yR**-3/p+3-6*yR)]])
    rhs=mp.matrix([0,-4*e[0]*yL**-2/p,-4*e[1]*yR**-2/p])
    xp,a,b=mp.lu_solve(J,rhs)
    yp=[a,b]; n=[ys[i]+yp[i] for i in range(2)]; w=[n[i]/ys[i] for i in range(2)]
    D=-x-xp/2
    RL=(4*x+xp+2*x*yp[0]/ys[0])/(ys[0]*n[0]); CL=RL*ys[0]**2/x
    E=sum(e)
    return dict(yL=yL,x=x,ys=ys,w=w,D=D,CL=CL,Ep=E/p,n=n)
def mats(s):
    ys,w,x,D=s['ys'],s['w'],s['x'],s['D']
    Y=[y*y for y in ys]
    K=mp.matrix(2,2); G=mp.matrix(2,2); A=mp.matrix(2,2); C=mp.matrix(2,2); bm=mp.matrix(2,2)
    L=[3+9*y*(y-1)/x for y in ys]
    for i in range(2):
        for j in range(2):
            K[i,j]=3*c*Y[i]*Y[j]+(ys[i]**2*(3+2*D/ys[i])/w[i] if i==j else 0)
            G[i,j]=c*Y[i]*Y[j]*(2*w[i]+2*w[j]-1)+(ys[i]**2*w[i]*(3-(4*x-2*D/w[i])/(3*ys[i])) if i==j else 0)
            A[i,j]=-3*c*ys[i]*ys[j]+(w[i]*(2*L[i]-3) if i==j else 0)
            C[i,j]=K[i,j]/4+(ys[i]**2*L[i]/(2*w[i]) if i==j else 0)
        bm[i,i]=ys[i]*L[i]
    S0=bm*mp.inverse(C)*bm-A
    ev=mp.eig(mp.inverse(K)*G)[0]
    return mp.det(K),min(K[0,0],K[1,1]),mp.det(S0),min(mp.re(v) for v in ev)
if __name__=="__main__":
     for name,k in (("LAW-0232 reference",mp.mpf('6.880068e-7')/mp.mpf('7.928406e-5')),("B mixture 5/27",mp.mpf(5)/27)):
        # exact reference ratio
        if name.startswith("LAW"):
            yR0=mp.mpf('1.003'); x0=c*(yR0**3-1); k=(p*x0)/(p*yR0**2*(x0-3*yR0+3*yR0**2))
        print("==",name," e_L/e_R=%.8f"%k)
        yL=mp.mpf(1)+mp.mpf('1e-9'); prev=None; cmax=-1; kin=None; grad=None
        yR=mp.mpf(1)+mp.mpf('1e-6')
        while yR<12:
            s=bg(yR,k,yL); yL=s['yL']
            dK,mK,dS,mg=mats(s)
            if s['Ep']>0 and kin is None:
                cmax=max(cmax,s['CL'])
            if prev:
                if kin is None and (dS*prev[0]<0 or dK<=0 or mK<=0):
                    kin=s['Ep']; ckin=s['CL']
                if grad is None and mg<0<=prev[1]:
                    grad=s['Ep']
            prev=(dS,mg)
            yR*=mp.mpf('1.0005')
            if grad: break
        print("  first kinetic boundary E/p ~ %.2f (C_L there %.5f, max C_L before it %.5f)"%(kin,ckin,cmax))
        print("  gradient boundary E/p ~ %s"%(("%.2f"%grad) if grad else "not reached"))
