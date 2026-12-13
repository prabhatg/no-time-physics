import Std
namespace Bounds
-- Integer algebra in common scaled units. The two coordinates can
-- represent real pointer amplitudes without a square-root oracle.
theorem lagrange (a b c d : Int) :
    (a*c+b*d)*(a*c+b*d)+(a*d-b*c)*(a*d-b*c)=(a*a+b*b)*(c*c+d*d) := by
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_assoc]
  simp only [Int.mul_left_comm c a, Int.mul_left_comm c b, Int.mul_left_comm d a, Int.mul_left_comm d b]
  simp only [Int.mul_comm d c]
  omega

theorem contrast (a b : Int) :
    (a*a-b*b)*(a*a-b*b)+(a*b+b*a)*(a*b+b*a)=(a*a+b*b)*(a*a+b*b) := by
  have h := lagrange a b a (-b)
  simp only [Int.mul_neg,Int.neg_mul,Int.neg_neg] at h
  rw [show a*a + -(b*b)=a*a-b*b by omega,
      show -(a*b)-b*a= -(a*b+b*a) by omega,
      Int.neg_mul,Int.mul_neg,Int.neg_neg] at h
  exact h

theorem square (a : Int) : 0≤a*a := by
  by_cases h : 0≤a
  · exact Int.mul_nonneg h h
  · have w := Int.mul_nonneg (show 0≤ -a by omega) (show 0≤ -a by omega)
    rwa [Int.neg_mul,Int.mul_neg,Int.neg_neg] at w

theorem order (a b : Int) (p : 0≤b) (h : a*a≤b*b) : a≤b := by
  apply Int.le_of_not_gt
  intro hbad
  have x := Int.mul_lt_mul_of_pos_right hbad (show 0<a by omega)
  have y := Int.mul_le_mul_of_nonneg_left (show b≤a by omega) p
  omega

theorem overlap (k v w n : Int) (p : 0≤w)
    (probe : k*k+v*v≤n*n) (ideal : k*k+w*w=n*n) :
    -w≤v ∧ v≤w := by
  have hi := order v w p (by omega)
  have lo := order (-v) w p (by rw [Int.neg_mul,Int.mul_neg,Int.neg_neg]; omega)
  omega

theorem disturbance (k v w n factor : Int) (p : 0≤w) (pos : 0≤factor)
    (probe : k*k+v*v≤n*n) (ideal : k*k+w*w=n*n) :
    factor*(n-w)≤factor*(n-v) ∧ factor*(n-v)≤factor*(n+w) := by
  obtain ⟨lo,hi⟩ := overlap k v w n p probe ideal
  exact ⟨Int.mul_le_mul_of_nonneg_left (by omega) pos,Int.mul_le_mul_of_nonneg_left (by omega) pos⟩

theorem frontier (k v D : Int) (h : k*k+v*v=D*D) :
    (D+3*v)*(D+3*v)+12*(k*k)+3*((D-v)*(D-v))=16*(D*D) := by
  simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_assoc]
  rw [Int.mul_left_comm D 3, Int.mul_left_comm v 3,Int.mul_comm v D]
  omega

theorem scoreCap (u v c : Int) (nonneg : 0≤c) (hi : u≤v) : u*c ≤ v*c :=
  Int.mul_le_mul_of_nonneg_right hi nonneg

theorem pairInterval (pp pm mp mm : Int)
    (b : 0≤pm) (d : 0≤mm) :
    (pp+pm-mp-mm)+(pp+mp-pm-mm)-(pp+pm+mp+mm) ≤ pp+mm-pm-mp ∧
    pp+mm-pm-mp ≤ (pp+pm+mp+mm)-(pp+mp-pm-mm)+(pp+pm-mp-mm) := by omega

theorem bias (n p m : Int) (a : p+m=n) : p-m=2*p-n := by omega

theorem half (n p m : Int) (a : p+m=n) (b : p=m) : 2*p=n := by omega
theorem partitions (n valid miss good bad : Nat) (a : valid+miss=n)
    (b : good+bad=valid) : good+bad+miss=n := by omega
-- Common eigenvalue of a polynomial and a rank-one update requires
-- vanishing of its cofactor. This implication uses an integral domain.
theorem rankOne (f g delta : Int) (active : g ≠ 0) (shift : delta ≠ 0)
    (root : f=0) : f-delta*g ≠ 0 := by
  have h := Int.mul_ne_zero shift active
  omega

theorem pooled (f g signal : Int)
    (s : signal≤3*f) (h : f≤4*g) (p : 0<g) : signal<14*g := by omega

theorem jump (a b u : Int) (h : 20*a=3*u) (l : 8*b=3*u) :
    40*(b-a)=9*u := by omega
end Bounds
#print axioms Bounds.lagrange
#print axioms Bounds.contrast
#print axioms Bounds.square
#print axioms Bounds.order
#print axioms Bounds.overlap
#print axioms Bounds.disturbance
#print axioms Bounds.frontier
#print axioms Bounds.scoreCap
#print axioms Bounds.pairInterval
#print axioms Bounds.bias
#print axioms Bounds.half
#print axioms Bounds.partitions
#print axioms Bounds.rankOne
#print axioms Bounds.pooled
#print axioms Bounds.jump
