import Std

namespace Rival

-- A multi-affine vertex inverse in four symbols has 16 coefficients.
-- Invariance under exchange of axes makes them depend only on subset size.
-- The expression below is the corresponding elementary polynomial.
def deform (a b c k l t x y z : Int) : Int :=
  a + b*(t+x+y+z) + c*(t*(x+y+z)+(x*y+x*z+y*z)) +
  k*(t*(x*y+x*z+y*z)+x*y*z) + l*t*x*y*z

theorem twoAxes (k l t x : Int) : deform 0 0 0 k l t x 0 0 = 0 := by
  simp [deform]

theorem restSlope (a b c k l t : Int) (positive : t > 0)
    (static : deform a b c k l 0 0 0 0 = 0)
    (rest : deform a b c k l (-t) 0 0 0 = 0)
    (slope : b+c*(-t)=0) : a=0 ∧ b=0 ∧ c=0 := by
  simp [deform] at static
  subst a
  simp [deform] at rest
  have htt : -t ≠ 0 := by omega
  have b0 := (Int.mul_eq_zero.mp rest).resolve_right htt
  subst b
  rw [Int.zero_add] at slope
  exact ⟨rfl,rfl,(Int.mul_eq_zero.mp slope).resolve_right htt⟩

-- With all multiplicative denominators cleared, a planar measurement
-- separates the two third-order couplings at an arbitrary subthreshold pole.
theorem planar (k r t x y : Int) (ht : t ≠ 0) (hx : x ≠ 0) (hy : y ≠ 0)
    (same : deform 0 0 0 k 0 t x y 0 = deform 0 0 0 r 0 t x y 0) :
    k=r := by
  simp only [deform, Int.mul_zero,Int.zero_mul,Int.add_zero,Int.zero_add] at same
  have h : (k-r)*(t*(x*y))=0 := by rw [Int.sub_mul,same,Int.sub_self]
  have c := (Int.mul_eq_zero.mp h).resolve_right (Int.mul_ne_zero ht (Int.mul_ne_zero hx hy))
  omega

-- This version applies also to real root locations without importing Mathlib.
-- A positive stiffness term lowers the zero on any interval where the
-- undeformed inverse is decreasing. Use order reflection of the inverse.
theorem lowered {X Y : Type} [LT X] [LT Y] [Zero Y] (g : X → Y)
    (decreasing : ∀ s r, g r < g s → s < r)
    (s r : X) (base : g r=0) (balance : 0 < g s) :
    s < r := by
  exact decreasing s r (by rw [base]; exact balance)

-- Cross-slice interaction of a mixed third difference is a sum of squares.
theorem twoSlices (a b : Int) :
    (a-b)*(a-b) = a*a + b*b - (a*b+b*a) := by
  rw [Int.sub_mul,Int.mul_sub,Int.mul_sub]
  omega

-- In a cleared, increasing variable the bubble derivative contributes
-- positively to the pole denominator. A positive contact gradient adds to it.
theorem derivative (t x y k : Int) (ht : 0 < t)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hk : 0 ≤ k) :
    0 < t + k*(x*y) := by
  have h := Int.mul_nonneg hk (Int.mul_nonneg hx hy)
  omega

#print axioms twoAxes
#print axioms restSlope
#print axioms planar
#print axioms lowered
#print axioms twoSlices
#print axioms derivative
end Rival
