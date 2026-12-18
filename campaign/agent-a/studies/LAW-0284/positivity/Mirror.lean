import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Mirror

-- Leading powers after imposing the two global sign projections.
theorem oddForbidden (v r m n : ℕ) (top : 4*v+2*r+2*m=8*n)
    (even : r%2=0) : m%2=0 := by omega

theorem sameClass (v r m n : ℕ) (top : 4*v+2*r+2*m=8*n)
    (room : v+2*m≤2*n) : 3*m ≤ r := by omega

theorem mixedFour (v r n : ℕ) (top : 4*v+2*r+2*4=8*n)
    (even : v%2=0) : r%4=0 := by omega

theorem diagonalFour (v r n : ℕ) (top : 4*v+2*r+2*4=8*n)
    (twice : v+4≤2*n) : 4 ≤ r := by omega

theorem coverage (v r n m : ℕ) (capacity : 4*v+2*r+2*m≤8*n)
    (allMarks : m=4*n) : v=0 ∧ r=0 := by omega

theorem noMore (v r n m : ℕ) (capacity : 4*v+2*r+2*m≤8*n) : m≤4*n := by omega

theorem strictlyInside (s N : ℕ) (enough : 4*s+4 ≤ N) :
    0<2*(2*s+1) ∧ 2*(2*s+1)+1<N := by omega

theorem nilRecord (x : ℝ) (eq : x^5=0) : x=0 := by
  exact (pow_eq_zero eq)

-- PSD moment matrices cannot have a nonzero even moment immediately
-- between zero higher moments.
theorem momentFailure (a b c : ℝ) (h : b≠0) (hc : c=0) (psd : b*b≤a*c) :
    False := by
  rw [hc,mul_zero] at psd
  exact not_lt_of_ge psd (mul_self_pos.mpr h)

theorem indefinite (a b d : ℝ) (ha : a=0) (nonzero : b≠0) :
    a*d-b*b<0 := by
  rw [ha,zero_mul]
  linarith [mul_self_pos.mpr nonzero]

theorem relativeWindow (a d b z h : ℝ) (hp : 0<h) (ha : a≤h/8)
    (hd : d≤h/8) (hb : h-h/8≤b) (hz : h-h/8≤z) :
    (a+d-2*b)/z < 0 := by
  exact div_neg_of_neg_of_pos (by linarith) (by linarith)

theorem corner (a d b : ℝ) (ha : a=0) (hd : d=0) (hb : 0<b) :
    a+d-2*b<0 := by linarith

#print axioms oddForbidden
#print axioms sameClass
#print axioms mixedFour
#print axioms diagonalFour
#print axioms coverage
#print axioms noMore
#print axioms strictlyInside
#print axioms nilRecord
#print axioms momentFailure
#print axioms indefinite
#print axioms relativeWindow
#print axioms corner
end Mirror
