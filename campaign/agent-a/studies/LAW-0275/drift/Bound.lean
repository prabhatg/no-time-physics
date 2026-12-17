import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
namespace Bound

-- Every finite Darboux lower sum on [0,z], allowing arbitrary interval minorants.
inductive Lower (f : ℝ → ℝ) : ℝ → ℝ → Prop where
| zero : Lower f 0 0
| step {x y s c : ℝ} (previous : Lower f x s) (hx : 0 ≤ x) (hy : x ≤ y)
    (hc : ∀ t, x ≤ t → t ≤ y → c ≤ f t) : Lower f y (s+(y-x)*c)

def Integral (f : ℝ → ℝ) (z v : ℝ) : Prop :=
  (∀ s, Lower f z s → s ≤ v) ∧
    (∀ b, (∀ s, Lower f z s → s ≤ b) → v ≤ b)

-- For 1+z ≥ 1 this specifies log(1+z) via its defining integral.
def IsLogOnePlus (z l : ℝ) : Prop := Integral (fun t => 1/(1+t)) z l

theorem transfer {f g : ℝ → ℝ} {z s k : ℝ} (hk : 0 ≤ k)
    (minor : ∀ t, 0 ≤ t → t ≤ z → k*f t ≤ g t)
    (p : Lower f z s) : Lower g z (k*s) := by
  induction p with
  | zero => rw [mul_zero]; exact Lower.zero
  | @step x y v c _ hx hy hc ih =>
    rw [show k*(v+(y-x)*c) = k*v+(y-x)*(k*c) by ring]
    apply Lower.step (ih (fun t h h' => minor t h (le_trans h' hy))) hx hy
    intro t hu hv
    exact le_trans (mul_le_mul_of_nonneg_left (hc t hu hv) hk)
      (minor t (le_trans hx hu) hv)

theorem integral_ge {f g : ℝ → ℝ} {z k l d : ℝ} (hk : 0<k)
    (minor : ∀ t, 0 ≤ t → t ≤ z → k*f t ≤ g t)
    (h : Integral f z l) (q : Integral g z d) : k*l ≤ d := by
  rw [mul_comm, ← le_div_iff₀ hk]
  apply h.2
  intro s hs
  rw [le_div_iff₀ hk, mul_comm]
  exact q.1 _ (transfer hk.le minor hs)

-- H/(1+z) nondecreasing, expressed without denominators.
def Nonaccelerating (H : ℝ → ℝ) (z : ℝ) :=
  ∀ s t, 0 ≤ s → s ≤ t → t ≤ z → (1+t)*H s ≤ (1+s)*H t

theorem drift {H : ℝ → ℝ} {z : ℝ} (hz : 0 ≤ z) (h : Nonaccelerating H z) :
    (1+z)*H 0-H z ≤ 0 := by
  have p := h 0 z le_rfl hz le_rfl
  linarith

theorem ap {H : ℝ → ℝ} {z c d l : ℝ}
    (hz : 0 ≤ z) (hc : 0 < c)
    (hp : ∀ t, 0 ≤ t → t ≤ z → 0 < H t)
    (h : Nonaccelerating H z)
    (hm : Integral (fun t => c/H t) z d)
    (hl : IsLogOnePlus z l) :
    (1+z)*l ≤ d/(c/H z) := by
  have hze := hp z hz le_rfl
  have hd : 0<c/H z := by positivity
  rw [le_div_iff₀ hd, show (1+z)*l*(c/H z) = ((1+z)*(c/H z))*l by ring]
  apply integral_ge (by positivity) _ hl hm
  intro t ht htz
  have ht' : 0<1+t := by linarith
  have hth := hp t ht htz
  rw [← mul_div_assoc, mul_one, div_le_div_iff₀ ht' hth,
      ← mul_div_assoc, div_mul_eq_mul_div, div_le_iff₀ hze]
  nlinarith [mul_le_mul_of_nonneg_left (h t z ht htz le_rfl) hc.le]
end Bound
#print axioms Bound.transfer
#print axioms Bound.integral_ge
#print axioms Bound.drift
#print axioms Bound.ap
