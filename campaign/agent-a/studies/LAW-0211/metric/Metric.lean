import Std
namespace Metric
-- Cleared integer checks for the transverse response.
theorem zero (x c : Int) : (0:Int) * (x+c) = 0 := by simp
theorem slope (j : Nat) (h : 0 < j) : 0 < 16*j := by omega
theorem quartic (q d : Int) (h : 80*q = 19*d) :
    -19*d + 80*q = 0 := by omega
theorem fixed (x y s : Int) (h : 0 < s) (e : s*x=s*y) : x=y :=
  Int.eq_of_mul_eq_mul_left (by omega) e
theorem support (x y : Nat) (h : 19*x = 33*y) :
    19*(x+33)=33*(y+19) := by omega
theorem newton (x y d : Int) (h : d - 2*x - 2*y = 0) (e : x = y) : 4*x = d := by omega
theorem conflict (x d : Int) (h : 4*x=d) (e : 80*x=19*d) : d = 0 := by omega
#print axioms newton
#print axioms conflict
#print axioms zero
#print axioms slope
#print axioms quartic
#print axioms fixed
#print axioms support
end Metric
