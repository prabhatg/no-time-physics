"""Independent static targets from a three-dimensional Yukawa Green function.
Distances are in units of the near radius. All cases have F(.5)=1."""
from math import exp,sqrt
from scipy.integrate import quad
def integral(f,t):
    if t=='box': return quad(f,.3,3.7,epsabs=2e-14,epsrel=2e-14)[0]/3.4
    return f(float(t))
def result(t):
    def field(a):
        # minus x gradient magnitude times squared reference separation.
        return integral(lambda m:(1+a*m)*exp(-a*m),t)
    h=sqrt(2)
    u=field(.5)
    dr=lambda a:(field(a)-field(h*a)/h**3)/u
    return dr(1),dr(2),dr(1)-dr(2),(field(1)-field(2))/u
if __name__=='__main__':
    print('mr D1 D2 D1-D2 radial')
    for t in ['0','.15','1','3','10','25','45','box']:
        print(t,*('%.13g'%q for q in result(t)))
