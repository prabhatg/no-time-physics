import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real MeasureTheory
noncomputable section
namespace Relay

def B (a x : ℝ) := √(1-a/x^2)
def F (a y : ℝ) := √(y^2+a)
def D (a x : ℝ) := 6*B a x-2*(B a x)^3
def C (a x : ℝ) := 5*x^4*(B a x)^3
def L (a x : ℝ) := 2*x*D a x
def H (a x : ℝ) := 5*x^4*D a x
theorem dF {a : ℝ} (ha : 0<a) (y : ℝ) :
    HasDerivAt (F a) (y/F a y) y := by
  have h : 0<y^2+a := by positivity
  unfold F
  simp only [sqrt_eq_rpow]
  convert (((hasDerivAt_id' y).pow 2).add_const a).rpow_const (p := (1/2 : ℝ)) (Or.inl h.ne') using 1
  rw [show (1/2:ℝ)-1= -(1/2) by norm_num,rpow_neg h.le,div_eq_mul_inv]
  ring
theorem vel {a y : ℝ} (ha : 0<a) (hy : 0≤y) :
    B a (F a y) = y / F a y := by
  have pos : 0 < y^2+a := by positivity
  have e : 1-a/(F a y)^2 = y^2/(y^2+a) := by
    unfold F
    rw [sq_sqrt pos.le]
    field_simp
  unfold B
  rw [e, sqrt_div (sq_nonneg _), sqrt_sq hy]
  rfl

theorem sub {a b : ℝ} (ha : 0<a) (hb : b^2+a=1) (g : ℝ → ℝ)
    (c : ∀ x : ℝ, 0<x → ContinuousAt g x) :
    (∫ x in √a..1, g x) = (∫ y in (0:ℝ)..b, g (F a y)*(y/F a y)) := by
  have d : ∀ y ∈ Set.uIcc 0 b, HasDerivAt (F a) (y/F a y) y := fun y _ => dF ha y
  have t : ContinuousOn (fun y : ℝ => y/F a y) (Set.uIcc 0 b) := by
    unfold F
    exact continuousOn_id.div (by fun_prop) (fun y _ => by positivity)
  have k : ContinuousOn g ((F a) '' Set.uIcc 0 b) := by
    rintro _ ⟨y,_,rfl⟩
    exact (c _ (by unfold F; positivity)).continuousWithinAt
  have u := intervalIntegral.integral_comp_mul_deriv' d t k
  simp only [show F a 0 = √a by simp [F], show F a b=1 by simp [F,hb],Function.comp_apply] at u
  exact u.symm

theorem cont {a x : ℝ} (hx : 0<x) : ContinuousAt (B a) x :=
  (continuousAt_const.sub (continuousAt_const.div (continuousAt_id.pow 2)
    (pow_ne_zero 2 hx.ne'))).sqrt
theorem dcont {a x : ℝ} (hx : 0<x) : ContinuousAt (D a) x :=
  (continuousAt_const.mul (cont hx)).sub (continuousAt_const.mul ((cont hx).pow 3))

theorem scalar {a b : ℝ} (ha : 0<a) (h : 0≤b) (hb : b^2+a=1) :
    (∫ x in √a..1, C a x) = b^5 := by
  rw [sub ha hb (C a) (fun _ hx => (continuousAt_const.mul (continuousAt_id.pow 4)).mul
    ((cont hx).pow 3))]
  have i : (∫ y in (0:ℝ)..b, 5*y^4) = b^5 := by
    rw [intervalIntegral.integral_const_mul,integral_pow]
    norm_num
    ring
  rw [← i]
  apply intervalIntegral.integral_congr
  intro y hy
  rw [Set.uIcc_of_le h] at hy
  have p : 0<F a y := by unfold F; positivity
  unfold C
  dsimp only
  rw [vel ha hy.1]
  field_simp
  ring

theorem high {a b : ℝ} (ha : 0<a) (h : 0≤b) (hb : b^2+a=1) :
    (∫ x in √a..1, H a x) = 10*b^3-6*b^5 := by
  rw [sub ha hb (H a) (fun _ hx => (continuousAt_const.mul (continuousAt_id.pow 4)).mul
    (dcont hx))]
  have i : (∫ y in (0:ℝ)..b, 20*y^4+30*a*y^2) = 10*b^3-6*b^5 := by
    rw [intervalIntegral.integral_add (by apply Continuous.intervalIntegrable;fun_prop)
      (by apply Continuous.intervalIntegrable;fun_prop),
      intervalIntegral.integral_const_mul,intervalIntegral.integral_const_mul,integral_pow,integral_pow]
    norm_num
    rw [show a=1-b^2 by linarith]
    ring
  rw [← i]
  apply intervalIntegral.integral_congr
  intro y hy
  rw [Set.uIcc_of_le h] at hy
  have p : 0<F a y := by unfold F; positivity
  unfold H D
  dsimp only
  rw [vel ha hy.1]
  field_simp
  have e : (F a y)^2=y^2+a := sq_sqrt (by positivity)
  have d := congrArg (fun z : ℝ => z*(F a y)^5*y^2) e
  dsimp only at d
  linarith only [d]

theorem low {a b : ℝ} (ha : 0<a) (h : 0≤b) (hb : b^2+a=1) :
    (∫ x in √a..1, L a x) = 4*b^3 := by
  rw [sub ha hb (L a) (fun _ hx => (continuousAt_const.mul continuousAt_id).mul (dcont hx))]
  have f : ∀ y ∈ Set.uIcc 0 b, HasDerivAt (fun u => 4*u^3/F a u)
      (L a (F a y)*(y/F a y)) y := by
    intro y hy
    rw [Set.uIcc_of_le h] at hy
    have p : 0<F a y := by unfold F; positivity
    unfold L D
    rw [vel ha hy.1]
    convert (((hasDerivAt_id' y).pow 3).const_mul 4).div (dF ha y) p.ne' using 1
    field_simp
    ring
  have i := intervalIntegral.integral_eq_sub_of_hasDerivAt f
    (by
      apply ContinuousOn.intervalIntegrable
      intro y _
      have p : 0<F a y := by unfold F; positivity
      have q := (dF ha y).continuousAt
      have k : ContinuousAt (L a) (F a y) := (continuousAt_const.mul continuousAt_id).mul (dcont p)
      exact ((k.comp q).mul (continuousAt_id.div q p.ne')).continuousWithinAt)
  simpa [F,hb] using i
theorem dirac {a b : ℝ} (ha : 0<a) (h : 0≤b) (hb : b^2+a=1) :
    (5/12)*(∫ x in √a..1, L a x)+(1/3)*(∫ x in √a..1, H a x) = b^3*(5-2*b^2) := by
  rw [low ha h hb,high ha h hb]
  ring
#print axioms scalar
#print axioms high
#print axioms low
#print axioms dirac
end Relay
namespace Relay

-- Positive and negative frequencies under equilibrium at fixed positive gap
theorem noise (r p m c : ℝ) (h : 0≤r) (g : r<1) (d : p-m=c)
    (k : m=r*p) (hc : 0≤c) :
    p=c/(1-r) ∧ m=r*c/(1-r) ∧ 0≤p ∧ 0≤m := by
  have k1 : p=c/(1-r) := (eq_div_iff (by linarith)).mpr (by nlinarith)
  have k2 : 0≤p := by rw [k1]; exact div_nonneg hc (by linarith)
  refine ⟨k1,?_,k2,by rw [k]; exact mul_nonneg h k2⟩
  rw [k,k1,mul_div_assoc]

theorem separate (r s d x y : ℝ) (p : 0<r) (q : r<1)
    (u : s+d=x) (v : s/r+r*d=y) :
    s=(y-r*x)*r/(1-r^2) ∧ d=(x-r*y)/(1-r^2) := by
  rw [← u,← v]
  have h : 0<1-r^2 := by nlinarith
  constructor <;> field_simp <;> ring

theorem dirac_bias {a b : ℝ} (ha : 0<a) (h : 0<b) (hb : b^2+a=1) :
    (∫ x in √a..1, H a x) > b^3*(5-2*b^2) := by
  rw [high ha h.le hb]
  have p : 0 < b^3*(5-4*b^2) := mul_pos (by positivity) (by linarith)
  linarith
#print axioms noise
#print axioms separate
#print axioms dirac_bias
end Relay
namespace Relay
-- Spin-blind moment relations for p=1 and p=2
theorem first (s d : ℝ) :
    97*(s+5*d) = 49*(s+8*d)+48*(s+31/16*d) := by ring
theorem second (s d : ℝ) :
    641*(s+7*d) = 321*(s+12*d)+320*(s+127/64*d) := by ring
-- Integrals use v=sqrt(1−4t/S), normalized by the mass moment.
theorem weight (n : ℕ) :
    (∫ v in (0:ℝ)..1, v^n) = 1/((n:ℝ)+1) := by
  rw [integral_pow]
  simp
theorem blend (n : ℕ) :
    (∫ v in (0:ℝ)..1, v^n*(1-v^2)) = 1/((n:ℝ)+1)-1/((n:ℝ)+3) := by
  simp_rw [mul_sub,mul_one,← pow_add]
  rw [intervalIntegral.integral_sub (by apply Continuous.intervalIntegrable;fun_prop)
    (by apply Continuous.intervalIntegrable;fun_prop),weight,weight]
  push_cast
  ring
#print axioms first
#print axioms second
#print axioms weight
#print axioms blend
end Relay

namespace Relay
theorem neutral (z : ℝ) (l : 0<z) (h : z<1) :
    8*log (1+z) - 8*log (1-z^2) = -8*log (1-z) := by
  have p : 0<1-z := by linarith
  rw [show 1-z^2=(1-z)*(1+z) by ring, log_mul p.ne' (by positivity)]
  ring
#print axioms neutral
end Relay
