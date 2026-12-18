import Mathlib.Data.Matrix.ConjTranspose
import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
open Matrix
namespace Sea
variable {n : Type} [Fintype n]
abbrev Mat (n : Type) := Matrix n n ℂ
def tr (X : Mat n) := ∑ i, X i i
theorem cyclic (X Y : Mat n) : tr (X*Y)=tr (Y*X) := by
  simp only [tr, Matrix.mul_apply]
  rw [Finset.sum_comm]
  simp only [mul_comm]
theorem tr_add (X Y : Mat n) : tr (X+Y) = tr X + tr Y := by
  simp [tr,Finset.sum_add_distrib]
theorem tr_sub (X Y : Mat n) : tr (X-Y) = tr X - tr Y := by
  simp [tr,Finset.sum_sub_distrib]
theorem evenVertex (S A B : Mat n) (ha : S*A=-(A*S)) (hb : S*B=-(B*S)) :
    S*(A*B)=A*B*S := by
  rw [← mul_assoc, ha, neg_mul, mul_assoc, hb, mul_neg, neg_neg, mul_assoc]
variable [DecidableEq n]
theorem evolution (S P U V : Mat n) (hu : S*U=-(U*S))
    (hv : V*S=-(S*V)) (h : S*P*S=1-P) (unit : U*V=1) :
    S*(U*P*V)*S=1-U*P*V := by
  calc
    _ = (S*U)*P*(V*S) := by simp only [mul_assoc]
    _ = U*(S*P*S)*V := by rw [hu,hv]; simp only [neg_mul,mul_neg,neg_neg,mul_assoc]
    _ = _ := by rw [h,mul_sub,mul_one,sub_mul,unit]
theorem halfTrace (S P J : Mat n) (hs : S*S=1)
    (hp : S*P*S=1-P) (hj : S*J=J*S) :
    tr (P*J) + tr (P*J) = tr J := by
  have h : tr (S*P*S*J)=tr (P*J) := by
    calc
      _ = tr (S*(P*(S*J))) := by simp only [mul_assoc]
      _ = tr (P*(S*J)*S) := cyclic _ _
      _ = tr (P*J) := by rw [hj,mul_assoc,mul_assoc,hs,mul_one]
  rw [hp,sub_mul,one_mul,tr_sub] at h
  exact (sub_eq_iff_eq_add.mp h).symm
theorem kubo (S P A B : Mat n) (hs : S*S=1)
    (hp : S*P*S=1-P) (ha : S*A=A*S) (hb : S*B=B*S) :
    tr (P*(A*B-B*A)) = 0 := by
  have h1 : S*(A*B-B*A)=(A*B-B*A)*S := by
    rw [mul_sub,sub_mul,← mul_assoc S A B,ha,mul_assoc A S B,hb,← mul_assoc S B A,hb,mul_assoc B S A,ha]
    simp only [mul_assoc]
  have h := halfTrace S P _ hs hp h1
  rw [tr_sub,cyclic A B,sub_self] at h
  exact (add_self_eq_zero.mp h)
theorem sideband (a c : ℝ) :
    a*c*(1+c^2) + a*(-c)*(1+(-c)^2) = 0 := by ring
theorem tilt (t e : ℝ) (h : 3/5 ≤ t) (g : |e|≤1/25) :
    0 < t-12*|e| := by linarith
end Sea
#print axioms Sea.cyclic
#print axioms Sea.tr_add
#print axioms Sea.tr_sub
#print axioms Sea.evenVertex
#print axioms Sea.evolution
#print axioms Sea.halfTrace
#print axioms Sea.kubo
#print axioms Sea.sideband
#print axioms Sea.tilt
