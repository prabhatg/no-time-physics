import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Ramsey

-- q=θ/π. K is in layers, h and b in directed unwrapped turns.
theorem layers (K q h b : ℝ) (hh : h=K*q) (hb : b=K*(1/2-q)/2) :
    2*h+4*b=K := by rw [hh, hb]; ring

theorem tolerance (K h b h' b' d : ℝ) (hh : |h'-h| ≤ d)
    (hb : |b'-b| ≤ d) (hk : 2*h+4*b=K) :
    |2*h'+4*b'-K| ≤ 6*d := by
  rw [abs_le] at *
  constructor <;> linarith

theorem aliases (K q q' r : ℝ) (e : (K+4*r)*q'=K*q) :
    (K+4*r)*(1/2-q')/2=K*(1/2-q)/2+r := by linarith

-- alpha = arccos[cos(π F/K)/cos(θ)]. Equality requires the same unwrapped twist.
theorem ruler (J J' alpha beta : ℝ) (h : alpha ≠ 0)
    (l : J*alpha=beta) (r : J'*alpha=beta) :
    J=J' := mul_right_cancel₀ h (l.trans r.symm)

theorem control (J B C φ : ℝ) (h : J*B=φ) (k : J*C=2*φ) (p : φ≠0) :
    5*J*B = 5*φ ∧ 5*J*C ≠ 6*φ := by
  constructor
  · linarith
  · intro e; apply p; linarith

theorem scale (M a r : ℝ) (h : r≠0) :
    (M/r)*(r*a)=M*a := by rw [← mul_assoc, div_mul_cancel₀ M h]

end Ramsey

#print axioms Ramsey.layers
#print axioms Ramsey.tolerance
#print axioms Ramsey.aliases
#print axioms Ramsey.ruler
#print axioms Ramsey.control
#print axioms Ramsey.scale
