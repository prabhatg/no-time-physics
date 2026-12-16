import Std
namespace Area
-- Common denominator, in real-scalar units.
theorem tower (s d xi : Int) :
    (2*s + 2*d) - 12*xi = 2*(s-6*xi+d) := by omega
theorem vectorPackage (n : Int) :
    3*n+n+2*n-6*n=0 := by omega
theorem lightPackage (n : Int) :
    2*(2*n)+2*n-3*(2*n)=0 := by omega
theorem matched (e f c d r t g : Int) (a : e+c+r=g) (b : f+d+t=g) :
    e-f=d-c+t-r := by omega
theorem scale (e y a b : Int) (u : e=b*y) (v : a=y*b) : e=a := by
  rw [u,v,Int.mul_comm]
#print axioms tower
#print axioms vectorPackage
#print axioms lightPackage
#print axioms matched
#print axioms scale
end Area
