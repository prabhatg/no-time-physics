import sympy as sp
t=sp.symbols('t')
A=(1+t**2)/2; B=t
one=sp.integrate(2*t*A*B,(t,-1,1))/sp.integrate(A**2+B**2,(t,-1,1))
print("one-index spin per energy*omega:",one)
# helicity-basis check: l=2,m=2 pattern; helicity +-2 intensities (1+-t)^4
Sz=sp.integrate(((1+t)**4-(1-t)**4)*t,(t,-1,1))/sp.integrate((1+t)**4+(1-t)**4,(t,-1,1))*2
print("spin S_z per quantum (helicity 2):",Sz," orbital L_z = 2 - S_z =",2-Sz)
print("bare = L + one-index spin =",2-Sz+one," fraction of 2:",(2-Sz+one)/2, " missing:",one/2)
w,h=sp.symbols('omega h',positive=True)
print("Isaacson energy ~ <hdot^2> ~ w^2 h^2 ; U=int E dt ~ w h ; E~w^2 h: U^2 ratio at 2w:",((2*w*h)**2/(w*h)**2)," E^2/w0^2 ratio:",((2*w)**4*h**2)/(w**4*h**2)," -> calibrated ratios 1 vs 4 at equal strain? (A: 4:1 vs 1:1 at equal strain rate/ tidal amplitude choice)")
