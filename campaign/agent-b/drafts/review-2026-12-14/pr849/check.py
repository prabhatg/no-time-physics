# Agent B independent check of the LAW-0401 (#849) quark-pair condition, from the one-loop SM beta functions
# with gravitational dressing (Eichhorn-Held form), weak and colour couplings at their Gaussian UV values.
import sympy as sp
yt2,yb2,X,fy,fg=sp.symbols('yt2 yb2 X f_y f_g',real=True)
k=16*sp.pi**2
# beta_y/y = [ (9/2) y^2 + (3/2) y'^2 - c X ]/k - f_y, with c=17/12 (top), 5/12 (bottom), X=g_Y^2 (SM normalisation)
bt=(sp.Rational(9,2)*yt2+sp.Rational(3,2)*yb2-sp.Rational(17,12)*X)/k-fy
bb=(sp.Rational(9,2)*yb2+sp.Rational(3,2)*yt2-sp.Rational(5,12)*X)/k-fy
bg=sp.Rational(41,6)*X/k-fg                         # beta_gY/gY
sol=sp.solve([bt,bb,bg],[yt2,yb2,X],dict=True)[0]
print("y_t^2 - y_b^2 - X/3 =",sp.simplify(sol[yt2]-sol[yb2]-sol[X]/3))
print("y_b^2 =",sp.simplify(sol[yb2]),"  -> positive iff f_y > f_g/82:",sp.simplify(sol[yb2]/(sp.Rational(8,3)*sp.pi**2)))
print("6 y_b^2 = 16 pi^2 f_y - X/12 :",sp.simplify(6*sol[yb2]-(k*fy-sol[X]/12))==0)
print("check against A's four cells (f_g, f_y) -> y_b^2:")
for name,g,y in (("smooth a=0",1.80613,-.50744),("smooth a=1",1.48665,-.93052),("sharp a=0",2.25003,-.00001795),("sharp a=1",1.88915,-.013620)):
    v=sol[yb2].subs({fg:g,fy:y}); print("  %-11s y_b^2 = %.4f   f_y - f_g/82 = %+.5f"%(name,float(v),y-g/82))
print("f_y needed for y_b^2 >= 0 at the smallest f_g in the panel:",1.48665/82)
