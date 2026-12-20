import sympy as sp
print("1. Einstein exchange Q = T^{mn}T_{mn} - (1/2)T^2 in signature (-,+,+,+)")
rho,s,j2,TT=sp.symbols('rho s j2 TT')
# T^{00}=rho, T^{0i}=j_i, T^{ij}; T^{mn}T_{mn} = rho^2 - 2|j|^2 + T_ij T_ij ; trace T = -rho + s
Q=sp.expand(rho**2-2*j2+TT-sp.Rational(1,2)*(-rho+s)**2)
print("   Q =",Q)
print("   (A,B,C,D,E) =",(Q.coeff(rho,2),Q.coeff(rho,1).coeff(s,1)/2,Q.coeff(s,2),Q.coeff(j2,1),Q.coeff(TT,1)),"(A: 1/2,1/2,-1/2,-2,1)")
print("2. Light-light exchange: T = k k for each null beam, trace 0, so Q ~ (k1.k2)^2 ~ (1-cos theta)^2")
x=sp.symbols('x')
k1=sp.Matrix([-1,1,0,0]); k2=sp.Matrix([-1,x,sp.sqrt(1-x**2),0]); eta=sp.diag(-1,1,1,1)
dot=(k1.T*eta*k2)[0]
print("   (k1.k2)^2 =",sp.factor(dot**2),"-> K(1)=0, K(1/2)=1/4, K(0)=1, K(-1/2)=9/4, K(-1)=4 (Tolman-Ehrenfest-Podolsky 1931)")
K=lambda v:(1-v)**2
g=K(1); A=B=sp.Rational(1,2); m=(K(-1)+2*K(sp.Rational(1,2)))/3-A-2*B; d=B-A
print("   At the Einstein point g=%s m=%s delta=%s -> bound g+delta+2m+3sqrt(gm) = %s, so L=0"%(g,m,d,g+d+2*m+3*sp.sqrt(g*m)))
print("3. Data")
print("   GP-B frame dragging: |-37.2 - 0|/7.2 = %.2f sigma (A 5.17)"%(37.2/7.2))
print("   GP-B geodetic: (-6601.8 - -6606.1)/18.3 = %.2f sigma"%((6606.1-6601.8)/18.3))
import math
print("   MICROSCOPE: total sigma = sqrt(2.3^2+1.5^2) = %.2f e-15, prediction 0 -> %.2f sigma"%(math.hypot(2.3,1.5),1.5/math.hypot(2.3,1.5)))
