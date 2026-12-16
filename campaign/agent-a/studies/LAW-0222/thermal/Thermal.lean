import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real
namespace Thermal
noncomputable def free (Z : ℝ → ℝ) (T : ℝ) : ℝ := -T*log (Z T)
noncomputable def entropy (Z : ℝ → ℝ) (T : ℝ) : ℝ := -deriv (free Z) T

theorem openPort (w R : ℝ) (p : 0<w) :
    w*(1/√w)*R*(1/√w)=R := by
  have h := Real.sqrt_pos.mpr p
  have q : w*(1/√w)*(1/√w)=1 := by field_simp
  calc
    _ = w*(1/√w)*(1/√w)*R := by ring
    _ = R := by rw [q,one_mul]

theorem closed (Z : ℝ → ℝ) (p : ∀ T, 0 < Z T) (w : ℝ) :
    free (fun T => (Z T)^w) = fun T => w*free Z T := by
  funext T
  unfold free
  rw [Real.log_rpow (p T)]
  ring

theorem entropyScaling (Z : ℝ → ℝ) (p : ∀ T, 0 < Z T) (w T : ℝ)
    (d : DifferentiableAt ℝ (free Z) T) :
    entropy (fun u => (Z u)^w) T = w*entropy Z T := by
  unfold entropy
  rw [closed Z p w, (d.hasDerivAt.const_mul w).deriv]
  ring

theorem thermalDerivative (Z : ℝ → ℝ) (p : ∀ T, 0 < Z T) (w T : ℝ)
    (d : DifferentiableAt ℝ (free Z) T) :
    HasDerivAt (free (fun u => (Z u)^w)) (-w*entropy Z T) T := by
  rw [closed Z p w]
  unfold entropy
  rw [neg_mul_neg]
  exact d.hasDerivAt.const_mul w

theorem annihilation (w a b : ℝ) (hw : 0<w) (hb : 0<b)
    (h : (2+7*w/2)*a^3=2*b^3) :
    (a/b)^3=4/(4+7*w) := by
  have c : 0 < 4+7*w := by positivity
  rw [div_pow, div_eq_div_iff (by positivity) c.ne']
  linarith

noncomputable def N (w : ℝ) := 3*(11/(4+7*w))^((4:ℝ)/3)
theorem standard : N 1=3 := by norm_num [N]

theorem slope : HasDerivAt N (-28/11) 1 := by
  let f : ℝ → ℝ := fun w => 11/(4+7*w)
  have a : HasDerivAt f (-7/11) 1 := by
    convert ((hasDerivAt_const (1:ℝ) (11:ℝ)).div (((hasDerivAt_id' (1:ℝ)).const_mul 7).const_add 4) (by norm_num)) using 1
    norm_num
  have h := (a.rpow_const (p:=(4:ℝ)/3) (Or.inl (show f 1 ≠ 0 by norm_num [f]))).const_mul 3
  convert h using 1
  norm_num [f]
theorem invert (w : ℝ) (hw : 0<w) :
    (11 / ((N w / 3)^((3:ℝ)/4)) - 4)/7 = w := by
  have a : (0:ℝ)<4+7*w := by positivity
  have b : N w / 3 = (11/(4+7*w))^((4:ℝ)/3) := by unfold N;ring
  rw [b, ← Real.rpow_mul (by positivity), show (4:ℝ)/3*(3/4)=1 by norm_num, Real.rpow_one]
  field_simp

theorem monotone (w v : ℝ) (hw : 0<w) (hv : w<v) : N v < N w := by
  unfold N
  apply mul_lt_mul_of_pos_left _ (by norm_num)
  have b : 0 < v := hw.trans hv
  apply Real.rpow_lt_rpow (by positivity) _ (by norm_num)
  exact div_lt_div_of_pos_left (by norm_num) (by positivity) (by linarith)

#print axioms invert
#print axioms monotone
#print axioms openPort
#print axioms closed
#print axioms entropyScaling
#print axioms thermalDerivative
#print axioms annihilation
#print axioms standard
#print axioms slope
end Thermal

namespace Thermal
/-- Include arbitrary ordered input and output ports i and j. -/
theorem allPorts {I G : Type*} (s : Finset G) (R : G → I → I → ℝ) (w : G → ℝ)
    (hw : ∀ g, 0 < w g) :
    (fun i j => ∑ g ∈ s, w g * (1/√(w g)) * R g i j * (1/√(w g))) =
    (fun i j => ∑ g ∈ s, R g i j) := by
  funext i j
  exact Finset.sum_congr rfl (fun g _ => openPort _ _ (hw g))

#print axioms allPorts
end Thermal
