import Std
namespace Decay
theorem unequal (common x y : Int) (ne : x ≠ y) : common+x ≠ common+y := by omega
theorem box (a b : Int) (ha : a = 7^4+1^4) (hb : b=5^4+5^4) : a-b=1152 := by omega
theorem pin (a b : Int) (ha : a = 7^2+1^2) (hb : b=5^2+5^2) : a=b := by omega
theorem linear (a b c : Int) : (a+b)*c-a*c=b*c := by rw [Int.add_mul];omega
#print axioms unequal
#print axioms pin
#print axioms box
#print axioms linear
end Decay
