import Mathlib
namespace L401
-- T,B,X are squares. F and D are 16 pi^2 times common and extra up dressing.
def pair (T B X F D : ℝ) : Prop :=
  54*T + 18*B - 17*X = 12*(F+D) ∧ 18*T + 54*B - 5*X = 12*F

theorem split {T B X F D : ℝ} (h : pair T B X F D) :
    3*(T-B) = X + D := by linarith [h.1,h.2]

theorem common {T B X F : ℝ} (h : pair T B X F 0) :
    T-B = X/3 := by linarith [split h]

theorem witness (B X D : ℝ) :
    pair (B+(X+D)/3) B X (6*B+X/12+D/2) D := by
  constructor <;> ring

theorem edge {T B X F A : ℝ} (h : pair T B X F 0) (g : 41*X=6*A) :
    492*B=82*F-A := by linarith [h.1,h.2]

theorem absent {T B X F : ℝ} (h : pair T B X F 0)
    (x : 0 < X) (f : F ≤ 0) : B < 0 := by linarith [h.1,h.2]

theorem det {T B : ℝ} (t : 0<T) (b : 0<B) :
    0 < 9*T*(9*B)-3*T*(3*B) := by
  rw [show 9*T*(9*B)-3*T*(3*B) = 72*T*B by ring]
  positivity

theorem transverse {T B a c u v : ℝ}
    (e₁ : (a+9*T)*u+3*T*v=2*c*T) (e₂ : 3*B*u+(a+9*B)*v=2*c*B) :
    ((a+9*T)*(a+9*B)-9*T*B)*(u-v) = 2*a*c*(T-B) := by
  linear_combination (a+12*B)*e₁ - (a+12*T)*e₂

-- Instantaneous comparison of log ratios to a reference on the same gauge path.
theorem lower {T B r s : ℝ} (t : 0<T) (b : 0<B)
    (hr : r<1) (hs : s≤1) :
    9*T*(r-1)+3*B*(s-1)<0 ∧ 3*T*(r-1)+9*B*(s-1)<0 := by
  have ht := mul_neg_of_pos_of_neg t (sub_neg.mpr hr)
  have hb := mul_nonpos_of_nonneg_of_nonpos b.le (sub_nonpos.mpr hs)
  constructor <;> linarith

theorem upper {T B r s : ℝ} (t : 0<T) (b : 0<B)
    (hr : 1<r) (hs : 1≤s) :
    0<9*T*(r-1)+3*B*(s-1) ∧ 0<3*T*(r-1)+9*B*(s-1) := by
  have ht := mul_pos t (sub_pos.mpr hr)
  have hb := mul_nonneg b.le (sub_nonneg.mpr hs)
  constructor <;> linarith

#print axioms split
#print axioms common
#print axioms witness
#print axioms edge
#print axioms absent
#print axioms det
#print axioms transverse
#print axioms lower
#print axioms upper
end L401
