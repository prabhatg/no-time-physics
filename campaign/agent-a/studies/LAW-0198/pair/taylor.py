from flint import arb as A,ctx
ctx.prec=144
for W in (8,12,16):
 a=2*A.pi()/W
 c=3*(2+a.cosh())
 h=(c/2-2).acosh()
 e=(c-2).acosh()
 # f=acosh(c/(2+cos p)-2)^2/a². p=pi/2−4 or pi−4.
 linear=(h*h-2*4*h*c/4/h.sinh())/a**2
 second=(e*e-16*e*c/e.sinh())/a**2
 assert linear<-1 and second<-1
 # at s from one transverse component of angle pi, j=0
 z=(7*A(1)).acosh()**2/4
 assert z>A('1.73') and z<A('1.74')
 print(W,'Taylor upper (phase 4)',int(linear.ceil().unique_fmpz()),int(second.ceil().unique_fmpz()),'edge residue in (1.73,1.74)')
