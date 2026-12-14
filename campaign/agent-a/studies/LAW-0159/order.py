from mixed import *
z=symbols('z')
for i,(a,b,g,h,j,k,l) in enumerate([(3,5,2,7,1,3,4),(3,0,3,5,0,0,5),(1,1,1,1,1,1,-2)]):
 args={A:a,B:b,G:g,H:h,I:g*h+z*j,J:k,K:g*k+z*l}
 raw=Poly(M.xreplace(args).det(method='domain-ge'),S)
 for r in range(3):
  coeff=Poly(raw.nth(r),z)
  print(i,r,'order',min((a[0] for a,v in coeff.terms() if v),default='inf'),'poly',coeff.as_expr())
