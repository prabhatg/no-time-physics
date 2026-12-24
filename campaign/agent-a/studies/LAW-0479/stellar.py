from math import sqrt
M=2.435e18
mn=.939565
mp=.938272
f=sqrt(M*mp)
g=1.2754*mn/(2*f)
SN=1.08*g*g/8.26e-19
print("g, g^2, old HESS fraction, SN fraction, SN critical rate multiplier",
      *["%.8g"%x for x in (g,g*g,g*g/(7.7e-20),SN,1/SN)])
L=1.973269804e-16*f/(.13498*.0921)
gs=mn/(sqrt(6)*M)
G=gs*g/sqrt(5)
lo=L*(1+sqrt(5))/2
hi=L*2/(1+sqrt(5))
print("lambda_L, lambda_H in um, gS, abs residue",
      *["%.8g"%x for x in (lo*1e6,hi*1e6,gs,G)])
A=G*(lo**2-hi**2)
print("UCN observable m^2, UCN nominal limit / observable",
      *["%.8g"%x for x in (A,8.3e-28/A)])
assert abs(A/((gs*g)*L**2)-1)<1e-10
