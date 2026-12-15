from thermal import cube,params,direct,B0
from numpy import sqrt
W,_,d=cube(22,False)
for kind,m,c in params:
    for T in [.005,.02]:
        b=direct(c*sqrt(d),2*W,T,False)
        alt=direct(sqrt(d)*(1+(c-1)/(1+d/m**2)),2*W,T,False)
        print('rival',kind,m,T,'%.10g %.10g Δ %.7g unitErr %.7g'%(b,alt,alt/b-1,alt/B0-1))
