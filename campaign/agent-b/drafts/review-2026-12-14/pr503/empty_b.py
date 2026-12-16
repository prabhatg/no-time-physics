# Agent B independent check of the empty-sector limit (e_L = 0 exactly), parametrized by y_L in (0,1).
import mpmath as mp, sys
sys.path.insert(0,'.')
from law233_b import mats, p, c
mp.mp.dps=40
def state(yL):
    x=3*yL*(1-yL)
    yR=mp.cbrt(2+x/c-yL**3)
    eR=p*yR**2*(x-3*yR+3*yR**2)
    # derivatives: e_L=0 so leaf-L eq x = 3yL-3yL^2 ; e_R' = -4 e_R
    J=mp.matrix([[1,-c*3*yL**2,-c*3*yR**2],
                 [1,-(3-6*yL),0],
                 [1,0,-(-2*eR*yR**-3/p+3-6*yR)]])
    rhs=mp.matrix([0,0,-4*eR*yR**-2/p])
    xp,a,b=mp.lu_solve(J,rhs)
    ys=[yL,yR]; yp=[a,b]; n=[ys[i]+yp[i] for i in range(2)]; w=[n[i]/ys[i] for i in range(2)]
    D=-x-xp/2
    RL=(4*x+xp+2*x*a/yL)/(yL*n[0]); CL=RL*yL**2/x
    return dict(x=x,ys=ys,w=w,D=D,CL=CL,Ep=eR/p,n=n,yL=yL)
best=None; prev=None
yL=mp.mpf('0.999999')
while yL>mp.mpf('0.01'):
    s=state(yL)
    if min(s['n'])<=0: print("lapse sign lost at yL=%.6f"%yL); break
    dK,mK,dS,mg=mats(s)
    if mg<0: print("first gradient failure near yL=%.6f, E/p=%.3f, H/m=%.6f"%(yL,s['Ep'],mp.sqrt(s['x']/3))); break
    if best is None or s['CL']>best[0]: best=(s['CL'],mp.sqrt(s['x']/3),s['Ep'],dK>0 and mK>0)
    yL-=mp.mpf('0.0002')
print("sup C_L before gradient failure ~ %.6f at H_hub/m ~ %.6f (E/p %.3f), kinetic positive: %s"%best)
