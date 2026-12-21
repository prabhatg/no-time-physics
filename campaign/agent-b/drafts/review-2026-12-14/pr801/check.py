# Agent B independent checks of LAW-0379
import sympy as sp, mpmath as mp
mp.mp.dps=30
k,G,N,m,T,R,hb,c=sp.symbols('k G N m T R hbar c',positive=True)
F=k*G*N*m*T**2/R**2; X=k*R; P=hb*k**2*T/(2*m); W=c*k*T
print("1 F X^2/(2 P W N) =",sp.simplify(F*X**2/(2*P*W*N)))
# 2 log-linear identifiability: rows of exponents in (k,G,N,m,T,R,hbar,c)
vars_=[k,G,N,m,T,R,hb,c]
def row(expr):
    pw=sp.powsimp(expr).as_powers_dict()
    return [pw.get(v,0) for v in vars_]
rows={'F':row(F),'X':row(X),'P':row(P),'W':row(W),'N':row(N)}
A=sp.Matrix(list(rows.values())); b=sp.Matrix([row(G*m**2/(hb*c))])
print("2 rank of the five rows:",A.rank()," kernel dim:",len(A.nullspace()))
inrow=lambda M: (M.col_join(b)).rank()==M.rank()
print("2 target in row space (ker A within ker b):",inrow(A))
for name in rows:
    M=sp.Matrix([r for n,r in rows.items() if n!=name])
    print("2   drop %s -> identifiable: %s"%(name,inrow(M)))
# 3 flight function and two-stream rival
B=lambda x: mp.log((1+x)**2/(1+2*x))/x**2
Bq=lambda x: mp.quad(lambda u: min(u,2-u)/(1+x*u)**2,[0,1,2])
print("3 B(0.05) closed form %.15f vs quadrature %.15f"%(B(mp.mpf('0.05')),Bq(mp.mpf('0.05'))))
x1,x2=mp.mpf('0.01'),mp.mpf('0.07')
Fp=(B(x1)+B(x2))/2; Fm=(B(-x1)+B(-x2))/2
xs=mp.findroot(lambda x: B(x)/B(-x)-Fp/Fm, mp.mpf('0.04')); Afit=Fp/B(xs)
print("3 fitted single drift x* = %.7f, strength excess %.5f%%"%(xs,(Afit-1)*100))
# at 2R: x halves; common 1/4 factor cancels in ratio
for s in (1,-1):
    act=(B(s*x1/2)+B(s*x2/2))/2; pred=Afit*B(s*xs/2)
    print("3 at 2R, sign %+d: actual vs fitted point prediction %+.4f%%"%(s,(act/pred-1)*100))
# 4 B: what predicting G in atomic units would require (one-loop QCD, illustrative)
aZ=mp.mpf('0.1179'); MZ=mp.mpf('91.1876'); mt=mp.mpf('172.7'); MP=mp.mpf('1.22089e19')
inv_t=1/aZ+(mp.mpf(23)/3)/(2*mp.pi)*mp.log(mt/MZ)
inv_P=inv_t+mp.mpf(7)/(2*mp.pi)*mp.log(MP/mt)
aP=1/inv_P
print("4 one-loop alpha_s at the Planck mass: %.5f (1/alpha = %.3f)"%(aP,inv_P))
sens=2*mp.pi/(7*aP)
print("4 d ln(Lambda_QCD)/d ln(alpha_s at cutoff) = %.1f; alpha_G ~ (m_p/M_P)^2 so d ln alpha_G/d ln alpha = %.1f"%(sens,2*sens))
print("4 alpha_s at the cutoff needed to %.2f%% to get alpha_G within a factor 2"%(100*mp.log(2)/(2*sens)))
mp_=mp.mpf('0.93827'); print("4 alpha_G for the proton = G m_p^2/(hbar c) = %.3e"%((mp_/MP)**2))
