"""Agent B independent recomputation of LAW-0176 action.md moments, from the definitions.
Unit causal interval in 3+1 with tips p=(0,0), q=(1,0). Null coords u=t-r, v=t+r, 0<=u<=v<=1.
Uniform 4-volume measure ~ r^2 dt dr ~ (v-u)^2 du dv. s = uv (squared interval from p),
h = (1-u)(1-v) (squared interval to q), r = (v-u)/2.
Checks: c_2=5/288, c_4=17/1050, 3I(6,0)=1/112, 2I(5,1)=1/3360, weights w, and the pulse residual
sum_k w_k L_1(k)/((k+3)(A_k+B_k)) claimed 760/3927, with L(k)=<s^5 h^(2k-2) v_long^(2j+2)>,
v_long = t + r mu, mu uniform on [-1,1]; L(0)=1, A_0=1, B_0=0."""
import sympy as sp
u,v=sp.symbols('u v',nonnegative=True)
dens=(v-u)**2
Z=sp.integrate(sp.integrate(dens,(u,0,v)),(v,0,1))
def E(f): return sp.nsimplify(sp.integrate(sp.integrate(sp.expand(f*dens),(u,0,v)),(v,0,1))/Z)
s,h,r=u*v,(1-u)*(1-v),(v-u)/2
def I(a,b,l): return E(s**a*h**b*r**(2*l))
# A's closed form I(j,l) (no h) for D=4
def Iform(j,l,D=4): return sp.Rational(D*(D-1)*sp.factorial(j)*sp.factorial(D-2+2*l),(D+2*j+2*l)*4**l*sp.factorial(j+D-1+2*l))
print("I(j,l) closed form matches direct integration:", all(I(j,0,l)==Iform(j,l) for j in range(0,7) for l in range(0,3)))
print("3 I(6,0) =", 3*I(6,0,0), "  2 I(5,1) =", 2*I(5,0,1))
# c_D from the formula (independent recomputation of the stated expression)
def cD(D):
    a=sp.Rational(1,2*(D+1)*(D+2)); b=sp.Rational(D,4*(D+1)*(D+2))
    I_=lambda j,l: sp.Rational(D*(D-1))*sp.factorial(j)*sp.factorial(D-2+2*l)/((D+2*j+2*l)*4**l*sp.factorial(j+D-1+2*l))
    return sp.Rational(1,2)*(b-b*I_(D//2+1,0)-(a+b+sp.Rational(1,4))*I_(D//2,1)/(D-1))
print("c_2 =", cD(2), " c_4 =", cD(4))
w=[sp.Integer(420),sp.Integer(-2945),sp.Rational(20995,3),sp.Integer(-6900),sp.Rational(7280,3)]
def AB(k):
    if k==0: return sp.Integer(1),sp.Integer(0)
    b=2*k-2
    return I(6,b,0), sp.Rational(2,3)*I(5,b,1)
def L(k,j):
    if k==0: return sp.Integer(1)
    m=2*j+2
    mu_avg=sp.cancel((v**(m+1)-u**(m+1))/((v-u)*(m+1)))   # <(t+r mu)^m> over mu
    return E(s**5*h**(2*k-2)*mu_avg)
for j in (1,2,3):
    tot=sum(w[k]*L(k,j)/((k+3)*sum(AB(k))) for k in range(5))
    print(f"pulse residual j={j}: {sp.nsimplify(tot)} = {float(tot):.6f}")
# A's beta formula for L
def Lbeta(k,j):
    m=2*j+2; D=lambda x: sp.gamma(x+1)*sp.gamma(2*k-1)/sp.gamma(x+2*k)
    return sp.simplify(12*(D(5)*D(7+m)-D(6)*D(6+m))/(m+1))
print("A's beta formula for L matches direct integration (k=1..4, j=1..3):",
      all(sp.simplify(L(k,j)-Lbeta(k,j))==0 for k in range(1,5) for j in (1,2,3)))
