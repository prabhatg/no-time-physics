import Std

namespace Filter
-- Common positive denominators cleared for the weights and separately for the data.
theorem positive (f g h j n a b c : Int)
    (u : f > j) (v : f ≥ g) (w : h ≥ j)
    (z : n - a + b - c = 0) (p : n > c) (r : c ≥ 0) (s : b ≥ 0) :
    n*f - a*j + b*h - c*g > 0 := by
  have dec : n*f - a*j + b*h - c*g =
      (n-c)*(f-j) + c*(f-g) + b*(h-j) := by
    have ha : a=n+b-c := by omega
    rw [ha]
    simp only [Int.sub_mul, Int.add_mul, Int.mul_sub]
    omega
  have i1 := Int.mul_pos (show n-c > 0 by omega) (show f-j > 0 by omega)
  have i2 := Int.mul_nonneg r (show f-g ≥ 0 by omega)
  have i3 := Int.mul_nonneg s (show h-j ≥ 0 by omega)
  omega

theorem neutral (s d : Int) (h : s=2*d) :
    s-2*d = 0 ∧ -s + 2*d = 0 ∧ s+3*d=5*d ∧ s+4*d=6*d := by omega

-- Cleared limiting linear system at inverse shifts 1,2,4.
theorem limiting (a b c n : Int)
    (h0 : a-b+c=n) (h1 : a-2*b+4*c=0) (h2 : a-4*b+16*c=0) :
    3*a=8*n ∧ b=2*n ∧ 3*c=n := by omega
#print axioms positive
#print axioms neutral
#print axioms limiting
end Filter
