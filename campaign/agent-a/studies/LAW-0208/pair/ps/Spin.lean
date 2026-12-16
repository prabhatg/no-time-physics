import Std
namespace Spin
theorem blocked (m e : Int) (p : e>0) : 2*m-e < 2*m := by omega
theorem opened (m f e : Int) (p : e<2*(m-f)) : 2*f<2*m-e := by omega
theorem fraction (s m x : Int) (h : x>s*m) : x+s*m > 2*(s*m) := by omega
#print axioms blocked
#print axioms opened
#print axioms fraction
end Spin
