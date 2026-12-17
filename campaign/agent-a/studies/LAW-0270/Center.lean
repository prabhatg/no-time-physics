import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Selection

def S (r : ℝ) := 1+r+r^2+r^3
def A (r : ℝ) := 1+r+r^2-r^3
def gap (c x r : ℝ) := 1-r^8+2*c*x*(r^6-r^2)

theorem anyCenter (c x r : ℝ) :
    gap c x r = (r-1)^2*S r*A r +
      2*(c-1)*r*(r^6-r^2) - 2*c*(r-x)*(r^6-r^2) := by
  unfold gap S A
  ring

theorem capFactor (r R : ℝ) :
    S R*A r - S r*A R =
      2*(R-r)*(R^2+R*r+r^2+R*r*(R+r)+R^2*r^2) := by
  unfold S A
  ring

theorem shift (c x r R : ℝ) (lo : 0 ≤ r) (hi : r ≤ R) :
    A R*(1-r^4)^2 + S R*(2*(c-1)*r*(r^6-r^2)-2*c*(r-x)*(r^6-r^2))
      ≤ S R*gap c x r := by
  have hr := le_trans lo hi
  have hd := sub_nonneg.mpr hi
  have h : 0 ≤ (r-1)^2*S r*(2*(R-r)*(R^2+R*r+r^2+R*r*(R+r)+R^2*r^2)) := by
    unfold S
    positivity
  unfold gap S A at *
  linear_combination h

theorem centered (r x : ℝ) (lo : 0≤r) (hi : r≤3/2) :
    (44/65)*(1-r^4)^2-8*(r-x)*(r^6-r^2) ≤ 4*gap 1 x r := by
  have h := shift 1 x r (3/2) lo hi
  unfold S A at h
  linear_combination (32/65)*h

theorem stationary (e p V G X B c R D : ℝ)
    (vir : e-3*p=4*G) (mean : X=0)
    (bound : A R*V+S R*(2*(c-1)*D-2*c*B) ≤ S R*(G+2*c*X)) :
    4*A R*V+8*S R*((c-1)*D-c*B) ≤ S R*(e-3*p) := by
  rw [vir]
  rw [mean] at bound
  linear_combination 4*bound

-- No constant center c other than 1 permits even a nonnegative pointwise gap.
theorem uniqueCenter (c : ℝ)
    (all : ∀ r : ℝ, 0≤r → r≤3/2 → 0 ≤ gap c r r) : c=1 := by
  have fac : ∀ r : ℝ, gap c r r=(1-r^4)*(1+r^4-2*c*r^3) := by
    intro r
    unfold gap
    ring
  rcases lt_trichotomy c 1 with h|h|h
  · let d := min ((1-c)/8) (1/4 : ℝ)
    have hd : 0<d := lt_min (by linarith) (by norm_num)
    have h1 : d ≤ (1-c)/8 := min_le_left _ _
    have h2 : d ≤ 1/4 := min_le_right _ _
    have b := all (1+d) (by linarith) (by linarith)
    rw [fac] at b
    have a : 1 < (1+d)^4 := by
      nlinarith [show 0<d^3 by positivity,show 0<d^4 by positivity]
    have u : c*(1+d)^3 < 1 := by
      have hh : c ≤ 1-8*d := by linarith
      nlinarith [mul_le_mul_of_nonneg_right hh (show 0≤(1+d)^3 by positivity),
        show 0<d^3 by positivity,show 0<d^4 by positivity]
    exact False.elim ((not_lt_of_ge b)
      (mul_neg_of_neg_of_pos (by linarith) (by linarith)))
  · exact h
  · let d := (c-1)/(4*c)
    have hc : 0<c := by linarith
    have hd : 0<d := div_pos (by linarith) (by positivity)
    have he : d*(4*c)=c-1 := div_mul_cancel₀ _ (by positivity)
    have h2 : d < 1/4 := (div_lt_iff₀ (by positivity : 0<4*c)).mpr (by linarith)
    have b := all (1-d) (by linarith) (by linarith)
    rw [fac] at b
    have a : (1-d)^4 < 1 := by
      nlinarith [show 0<d^3 by positivity,
        mul_pos (show 0<4-d by linarith) (show 0<d^3 by positivity),
        mul_pos hd (show 0<4-6*d by linarith)]
    have u : 1 < c*(1-d)^3 := by
      nlinarith [mul_pos (show 0<c*d^2 by positivity) (show 0<3-d by linarith)]
    exact False.elim ((not_lt_of_ge b)
      (mul_neg_of_pos_of_neg (by linarith) (by linarith)))

end Selection
#print axioms Selection.anyCenter
#print axioms Selection.capFactor
#print axioms Selection.shift
#print axioms Selection.centered
#print axioms Selection.stationary
#print axioms Selection.uniqueCenter
