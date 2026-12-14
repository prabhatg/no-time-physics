import math
# name, signed transverse component, cosine, orientation bias, load
cases=[('straight',0.,1.,1,1.),('bend',.8,.6,1,1.),('reverse',-.8,.6,1,1.),
       ('mirror',-.8,.6,-1,1.),('heavy',.6,-.8,1,1.7)]
mass=(5.,7.,9.)
angles=(.29,-.21,.17)
hop=(.84,1.12,.93)
pump=.72
stores=(.89,1.05)
N=2**18
def setup(case):
    name,y,x,b,l=case
    e=b*y
    oriented=1 if y>=0 else -1
    p=[oriented*v for v in (1.,-2.,1.)]
    k=[.75*t*t/(m*l) for t,m in zip(p,mass)]
    # guide response to bend at fixed external bias
    travel=[h*(1+a*e)/math.sqrt(l) for h,a in zip(hop,[.48,-.42,.17])]
    phases=[math.atan2(math.sin(a),math.cos(a))*(x+d*e) for a,d in zip(angles,[.6,-.5,.3])]
    return p,k,travel,phases
